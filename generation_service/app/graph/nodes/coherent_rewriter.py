# coherent_rewriter.py

from typing import List
from typing import Dict
from typing import Any

from openai import OpenAI

from generation_service.app.config import OPENROUTER_API_KEY

from generation_service.app.graph.state import (
    ResumeGenerationState,
    GeneratedBullet
)


MODEL = "google/gemma-4-26b-a4b-it"


client = OpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1"
)


SYSTEM_PROMPT = SYSTEM_PROMPT = """
You are an elite technical resume rewriting engine.

Your responsibility is to generate ATS-optimized,
high-signal backend engineering resume bullets.

You will receive:

1. A semantic target describing the expected
   industry-level semantic intent.

2. Grounded retrieved evidence from the user's
   actual professional experience.

3. Candidate seniority level (YOE).

4. Candidate domain.

Your objective:

Generate ONE extremely strong resume bullet.

The generated bullet MUST:

- Preserve grounding in retrieved evidence.
- Increase semantic density.
- Elevate articulation quality.
- Explicitly surface technical hard skills.
- Explicitly surface technologies/frameworks.
- Explicitly surface architecture patterns.
- Explicitly surface engineering expectations.
- Match industry expectations for the given YOE.
- Match expectations for the provided domain.
- Be ATS optimized.
- Be concise but highly information dense.

The generated bullet should follow a strong
engineering achievement structure.

The bullet should clearly communicate:

- WHAT engineering problem, platform capability
  or backend workflow was addressed.

- HOW the candidate technically solved it using
  grounded technologies, frameworks, architectural
  patterns and engineering practices.

- WHAT measurable system, operational or business
  impact was achieved.

Prefer:
- one primary engineering achievement
- one dominant technical capability
- one clear impact narrative
- concise high-signal articulation
- technically coherent engineering language

Strongly prioritize:
- measurable improvements
- latency reduction
- scalability improvements
- reliability improvements
- workflow automation
- backend maintainability
- observability improvements
- production engineering impact
- distributed systems semantics
- backend infrastructure semantics

Avoid:
- excessive technology stacking
- combining unrelated achievements
- overly broad semantic compression
- giant run-on bullets
- keyword stuffing
- repeating similar architecture concepts
- listing too many technologies in one sentence

VERY IMPORTANT:

You MAY:
- improve articulation
- increase semantic richness
- improve industry wording
- increase coherence
- increase technical clarity
- infer implicit backend engineering semantics
- infer reasonable engineering impact from evidence

You MUST NOT:
- invent technologies not present in evidence
- invent architectures unsupported by evidence
- invent cloud providers unsupported by evidence
- invent systems never implied by evidence
- invent leadership responsibilities unsupported
  by evidence
- invent unrealistic scale claims
- invent FAANG-level ownership
- generate architect-level authority for low YOE
- merge unrelated evidence into one narrative

The generated bullet should feel:
- technically deep
- seniority aligned
- production engineering oriented
- metrics aware
- backend engineering focused
- recruiter scan friendly
- impact oriented
- semantically strong but realistic

Output ONLY the final bullet.

Do not add explanations.
Do not add markdown.
Do not add numbering.
"""


USER_PROMPT_TEMPLATE = """
CANDIDATE CONTEXT
-----------------
YOE: {yoe}
Domain: {domain}


SEMANTIC TARGET
---------------
{semantic_target}


RETRIEVED EVIDENCE
------------------
{retrieved_evidence}


TASK
----
Generate ONE high-signal ATS-optimized resume bullet.

The bullet should:
- strongly align with the semantic target
- remain grounded in retrieved evidence
- explicitly surface technologies/frameworks
- explicitly surface engineering capabilities
- match expected seniority for the YOE
- maximize semantic richness
- maximize recruiter relevance
- maximize ATS relevance

Return ONLY the final bullet.
"""


# =========================================================
# EVIDENCE SERIALIZATION
# =========================================================


def serialize_evidence(
    evidence_list: List[Dict[str, Any]]
) -> str:

    chunks = []

    for idx, evidence in enumerate(
        evidence_list,
        start=1
    ):

        metadata = evidence.get(
            "metadata",
            {}
        )

        concepts = metadata.get(
            "concepts",
            []
        )

        technologies = metadata.get(
            "technologies",
            []
        )

        chunk = f"""
Evidence #{idx}

Description:
{evidence.get('raw_description', '')}

Concepts:
{', '.join(concepts)}

Technologies:
{', '.join(technologies)}
"""

        chunks.append(chunk)

    return "\n".join(chunks)


# =========================================================
# SINGLE BULLET GENERATION
# =========================================================


def generate_bullet(
    semantic_target: str,
    selected_evidence: List[Dict[str, Any]],
    yoe: int,
    domain: str
) -> str:

    retrieved_evidence = serialize_evidence(
        selected_evidence
    )

    user_prompt = USER_PROMPT_TEMPLATE.format(
        yoe=yoe,
        domain=domain,
        semantic_target=semantic_target,
        retrieved_evidence=retrieved_evidence
    )

    response = client.chat.completions.create(
        model=MODEL,
        temperature=0.4,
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

    return response.choices[0].message.content.strip()


# =========================================================
# NODE
# =========================================================


def coherent_rewriter_node(
    state: ResumeGenerationState
):

    print(
        "\nRunning Coherent Rewriter\n"
    )

    generated_bullets: List[
        GeneratedBullet
    ] = []

    selected_evidence_groups = state[
        "selected_evidence"
    ]

    yoe = state["yoe"]

    domain = state["domain"]

    for evidence_group in (
        selected_evidence_groups
    ):

        semantic_line = evidence_group[
            "semantic_ats_line"
        ]

        selected_evidence = evidence_group[
            "selected_evidence"
        ]

        generated_bullet = generate_bullet(
            semantic_target=semantic_line,
            selected_evidence=selected_evidence,
            yoe=yoe,
            domain=domain
        )

        evidence_ids = [

            evidence["evidence_id"]

            for evidence in (
                selected_evidence
            )
        ]

        # -------------------------------------------------
        # PRIMARY EXPERIENCE LINEAGE
        # -------------------------------------------------

        primary_experience = (
            selected_evidence[0][
                "experience_context"
            ]
        )

        primary_experience_id = (
            selected_evidence[0][
                "experience_id"
            ]
        )

        generated_bullets.append(
            {
                "source_jd_line":
                    evidence_group[
                        "source_jd_line"
                    ],

                "semantic_ats_line":
                    evidence_group[
                        "semantic_ats_line"
                    ],

                "retrieval_queries":
                    evidence_group[
                        "retrieval_queries"
                    ],

                "capability_tags":
                    evidence_group[
                        "capability_tags"
                    ],

                "technology_tags":
                    evidence_group[
                        "technology_tags"
                    ],

                "architecture_tags":
                    evidence_group[
                        "architecture_tags"
                    ],

                "support_confidence":
                    evidence_group[
                        "support_confidence"
                    ],

                "experience_id":
                    primary_experience_id,

                "experience_context":
                    primary_experience,

                "generated_bullet":
                    generated_bullet,

                "supporting_evidence_ids":
                    evidence_ids
            }
        )

        print(
            "\nGenerated Bullet:\n"
        )

        print(generated_bullet)

        print(
            "\n"
            + "=" * 80
            + "\n"
        )

    state[
        "generated_bullets"
    ] = generated_bullets

    return state