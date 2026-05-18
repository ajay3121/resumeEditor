from typing import List
from typing import Dict
from typing import Any

from openai import OpenAI

from generation_service.app.config import OPENROUTER_API_KEY

from generation_service.app.graph.state import (
    ResumeGenerationState
)


MODEL = "google/gemma-4-26b-a4b-it"


client = OpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1"
)


SYSTEM_PROMPT = """
You are an expert semantic evidence reranker
for AI-driven ATS resume optimization systems.

Your responsibility is NOT generation.

Your responsibility is:
evaluate which retrieved evidence MOST
plausibly supports a semantic ATS line.

You will receive:
- a semantic ATS-optimized engineering line
- candidate YOE
- engineering domain
- retrieved evidence candidates

Your task:
rerank the evidence candidates from:
MOST semantically supportive
to
LEAST semantically supportive.

VERY IMPORTANT:

You are evaluating:
- semantic plausibility
- architectural alignment
- technology alignment
- engineering expectation alignment
- seniority alignment
- backend engineering coherence

You are NOT evaluating:
- writing quality
- ATS keyword density
- lexical similarity only

Strong evidence:
- demonstrates architectures implied
- demonstrates systems implied
- demonstrates technologies implied
- plausibly supports the semantic line

Weak evidence:
- vaguely related only
- operationally unrelated
- semantically nearby but unsupported
- lacks architecture alignment

You MUST NOT:
- generate new evidence
- modify evidence
- summarize evidence
- rewrite text

Return ONLY ranked evidence IDs in order.

Example:
id_3
id_7
id_1
"""


USER_PROMPT_TEMPLATE = """
CANDIDATE CONTEXT
-----------------

YOE:
{yoe}

DOMAIN:
{domain}


SEMANTIC ATS LINE
-----------------
{semantic_line}


RETRIEVED EVIDENCE CANDIDATES
-----------------------------
{retrieval_candidates}


TASK
----
Rank the evidence candidates from:
MOST supportive
to
LEAST supportive

Return ONLY evidence IDs in ranked order.
"""


# =========================================================
# SERIALIZATION
# =========================================================

def serialize_candidates(
    candidates: List[Dict[str, Any]]
) -> str:

    chunks = []

    for candidate in candidates:

        metadata = candidate.get(
            "metadata",
            {}
        )

        technologies = metadata.get(
            "technologies",
            []
        )

        concepts = metadata.get(
            "concepts",
            []
        )

        chunk = f"""
Evidence ID:
{candidate['evidence_id']}

Company:
{candidate['experience_context']['company_name']}

Role:
{candidate['experience_context']['role_title']}

Evidence Type:
{candidate['evidence_type']}

Description:
{candidate['raw_description']}

Concepts:
{", ".join(concepts)}

Technologies:
{", ".join(technologies)}

Initial Similarity Score:
{candidate['similarity_score']}
"""

        chunks.append(chunk)

    return "\n".join(chunks)


# =========================================================
# LLM RERANKING
# =========================================================

def rerank_candidates(
    semantic_line: str,
    retrieval_candidates: List[Dict[str, Any]],
    yoe: int,
    domain: str
) -> List[Dict[str, Any]]:

    serialized_candidates = (
        serialize_candidates(
            retrieval_candidates
        )
    )

    user_prompt = USER_PROMPT_TEMPLATE.format(
        yoe=yoe,
        domain=domain,
        semantic_line=semantic_line,
        retrieval_candidates=serialized_candidates
    )

    response = client.chat.completions.create(
        model=MODEL,
        temperature=0.1,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ]
    )

    content = (
        response
        .choices[0]
        .message
        .content
        .strip()
    )

    ranked_ids = [
        line.strip()
        for line in content.split("\n")
        if line.strip()
    ]

    # -----------------------------------------------------
    # BUILD LOOKUP MAP
    # -----------------------------------------------------

    candidate_map = {
        candidate["evidence_id"]: candidate
        for candidate in retrieval_candidates
    }

    ranked_candidates = []

    for evidence_id in ranked_ids:

        candidate = candidate_map.get(
            evidence_id
        )

        if candidate:

            ranked_candidates.append(
                candidate
            )

    # -----------------------------------------------------
    # FALLBACK
    # -----------------------------------------------------

    if not ranked_candidates:

        ranked_candidates = (
            retrieval_candidates
        )

    return ranked_candidates


# =========================================================
# NODE
# =========================================================

def reranker_node(
    state: ResumeGenerationState
):

    print(
        "\nRunning Reranker\n"
    )

    retrieved_evidence = state[
        "retrieved_evidence"
    ]

    yoe = state["yoe"]

    domain = state["domain"]

    ranked_evidence = []

    for retrieval_group in retrieved_evidence:

        semantic_line = retrieval_group[
            "semantic_ats_line"
        ]

        retrieval_candidates = retrieval_group[
            "retrieval_candidates"
        ]

        print(
            "\n"
            + "=" * 100
        )

        print(
            "\nReranking For:\n"
        )

        print(semantic_line)

        ranked_candidates = rerank_candidates(
            semantic_line=semantic_line,
            retrieval_candidates=retrieval_candidates,
            yoe=yoe,
            domain=domain
        )

        ranked_evidence.append(
            {
                "source_jd_line":
                    retrieval_group[
                        "source_jd_line"
                    ],

                "semantic_ats_line":
                    retrieval_group[
                        "semantic_ats_line"
                    ],

                "retrieval_queries":
                    retrieval_group[
                        "retrieval_queries"
                    ],

                "capability_tags":
                    retrieval_group[
                        "capability_tags"
                    ],

                "technology_tags":
                    retrieval_group[
                        "technology_tags"
                    ],

                "architecture_tags":
                    retrieval_group[
                        "architecture_tags"
                    ],

                "support_confidence":
                    retrieval_group[
                        "support_confidence"
                    ],

                "ranked_candidates":
                    ranked_candidates
            }
        )

        print(
            "\nTop Ranked Candidates:\n"
        )

        for idx, candidate in enumerate(
            ranked_candidates[:3],
            start=1
        ):

            print(
                f"[{idx}] "
                f"{candidate['experience_context']['company_name']}"
            )

            print(
                candidate[
                    "raw_description"
                ]
            )

            print()

        print(
            "=" * 100
        )

    state[
        "ranked_evidence"
    ] = ranked_evidence

    return state