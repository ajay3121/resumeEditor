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


MAX_SELECTED_EVIDENCE = 2


SYSTEM_PROMPT = """
You are an expert evidence selection engine
for AI-driven ATS resume optimization systems.

Your responsibility is NOT generation.

Your responsibility is:
select the MINIMAL believable evidence set
required to plausibly support a semantic ATS line.

You will receive:
- semantic ATS line
- candidate YOE
- engineering domain
- reranked evidence candidates

Your task:
select ONLY the evidence required to:
- plausibly support the semantic line
- maintain professional realism
- avoid semantic overcomposition
- avoid capability inflation
- avoid architecture blending
- preserve coherent professional narrative

VERY IMPORTANT:

You are optimizing:
- minimal believable support
- semantic coherence
- experience lineage coherence
- professional plausibility
- evidence sufficiency

You are NOT optimizing:
- semantic richness
- ATS keyword stuffing
- retrieval recall

Strong evidence selection behavior:
- prefer strongest support evidence
- avoid redundant evidence
- avoid overlapping capabilities
- avoid unnecessary evidence expansion
- prefer coherent experience clusters
- prefer semantically focused support

You MUST NOT:
- generate text
- rewrite evidence
- summarize evidence
- merge evidence
- invent capabilities

Return ONLY selected evidence IDs.
One ID per line.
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


RERANKED EVIDENCE CANDIDATES
----------------------------
{ranked_candidates}


TASK
----
Select the MINIMAL believable evidence set
required to plausibly support the semantic ATS line.

Avoid:
- evidence redundancy
- semantic overlap
- capability blending
- architecture inflation
- unnecessary evidence expansion

Prefer:
- strongest support evidence
- coherent experience lineage
- semantically focused evidence

Return ONLY selected evidence IDs.
"""


# =========================================================
# SERIALIZATION
# =========================================================

def serialize_ranked_candidates(
    ranked_candidates: List[Dict[str, Any]]
) -> str:

    chunks = []

    for idx, candidate in enumerate(
        ranked_candidates,
        start=1
    ):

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
Rank Position:
{idx}

Evidence ID:
{candidate['evidence_id']}

Experience ID:
{candidate['experience_id']}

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

Similarity Score:
{candidate['similarity_score']}
"""

        chunks.append(chunk)

    return "\n".join(chunks)


# =========================================================
# EVIDENCE SELECTION
# =========================================================

def select_evidence(
    semantic_line: str,
    ranked_candidates: List[Dict[str, Any]],
    yoe: int,
    domain: str
) -> List[Dict[str, Any]]:

    serialized_candidates = (
        serialize_ranked_candidates(
            ranked_candidates
        )
    )

    user_prompt = USER_PROMPT_TEMPLATE.format(
        yoe=yoe,
        domain=domain,
        semantic_line=semantic_line,
        ranked_candidates=serialized_candidates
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

    selected_ids = [
        line.strip()
        for line in content.split("\n")
        if line.strip()
    ]

    # -----------------------------------------------------
    # BUILD LOOKUP MAP
    # -----------------------------------------------------

    candidate_map = {
        candidate["evidence_id"]: candidate
        for candidate in ranked_candidates
    }

    selected_evidence = []

    for evidence_id in selected_ids:

        candidate = candidate_map.get(
            evidence_id
        )

        if candidate:

            selected_evidence.append(
                candidate
            )

    # -----------------------------------------------------
    # HARD LIMIT SAFETY
    # -----------------------------------------------------

    selected_evidence = (
        selected_evidence[
            :MAX_SELECTED_EVIDENCE
        ]
    )

    # -----------------------------------------------------
    # FALLBACK
    # -----------------------------------------------------

    if not selected_evidence:

        selected_evidence = (
            ranked_candidates[:1]
        )

    return selected_evidence


# =========================================================
# NODE
# =========================================================

def evidence_selector_node(
    state: ResumeGenerationState
):

    print(
        "\nRunning Evidence Selector\n"
    )

    ranked_evidence = state[
        "ranked_evidence"
    ]

    yoe = state["yoe"]

    domain = state["domain"]

    selected_evidence_groups = []

    for ranked_group in ranked_evidence:

        semantic_line = ranked_group[
            "semantic_ats_line"
        ]

        ranked_candidates = ranked_group[
            "ranked_candidates"
        ]

        print(
            "\n"
            + "=" * 100
        )

        print(
            "\nSelecting Evidence For:\n"
        )

        print(semantic_line)

        selected_evidence = select_evidence(
            semantic_line=semantic_line,
            ranked_candidates=ranked_candidates,
            yoe=yoe,
            domain=domain
        )

        # -------------------------------------------------
        # PRESERVE FULL SEMANTIC LINEAGE
        # -------------------------------------------------

        selected_evidence_groups.append(
            {
                "source_jd_line":
                    ranked_group[
                        "source_jd_line"
                    ],

                "semantic_ats_line":
                    ranked_group[
                        "semantic_ats_line"
                    ],

                "retrieval_queries":
                    ranked_group[
                        "retrieval_queries"
                    ],

                "capability_tags":
                    ranked_group[
                        "capability_tags"
                    ],

                "technology_tags":
                    ranked_group[
                        "technology_tags"
                    ],

                "architecture_tags":
                    ranked_group[
                        "architecture_tags"
                    ],

                "support_confidence":
                    ranked_group[
                        "support_confidence"
                    ],

                "selected_evidence":
                    selected_evidence
            }
        )

        print(
            "\nSelected Evidence:\n"
        )

        for idx, evidence in enumerate(
            selected_evidence,
            start=1
        ):

            print(
                f"[{idx}] "
                f"{evidence['experience_context']['company_name']}"
            )

            print(
                evidence[
                    "raw_description"
                ]
            )

            print()

        print(
            "=" * 100
        )

    state[
        "selected_evidence"
    ] = selected_evidence_groups

    return state