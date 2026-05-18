from typing import List
from typing import Dict
from typing import Any
from generation_service.app.utils.json_utils import (
    parse_llm_json
)

import json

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


MAX_BULLETS = 8


SYSTEM_PROMPT = """
You are an elite resume deduplication and
semantic compression engine specialized in
software engineering resumes.

Your responsibility is NOT rewriting.

Your responsibility is:
select which generated bullets should survive
into the final resume.

You are optimizing:
- semantic information density
- capability diversity
- ATS coverage diversity
- professional narrative quality
- resume-level signal efficiency

VERY IMPORTANT:

You are NOT performing:
- textual deduplication
- string matching
- bullet rewriting
- bullet merging
- summarization

You ARE performing:
- semantic capability deduplication
- capability overlap detection
- ATS dimension preservation
- resume-level signal optimization
- professional narrative compression

Your goal:
maximize UNIQUE engineering signal.

IMPORTANT:

If multiple bullets communicate the same
underlying capability cluster:

KEEP:
- the strongest semantic representative
- the most ATS-rich articulation
- the most technically deep articulation
- the most professionally believable articulation

REMOVE:
- redundant capability signaling
- repetitive engineering semantics
- repetitive architecture semantics
- repetitive async/distributed wording
- low marginal signal bullets

VERY IMPORTANT:

You MUST preserve diversity across:
- distributed systems
- backend engineering
- integrations
- performance engineering
- observability
- caching
- CI/CD
- cloud systems
- APIs
- scalability
- architecture
- reliability

You MUST avoid:
- overrepresentation from one capability cluster
- overrepresentation from one company
- repetitive semantic patterns
- ATS keyword stuffing behavior

You SHOULD:
- preserve strongest backend engineering signals
- preserve strongest ATS semantic density
- preserve strongest architecture articulation
- preserve strongest operational engineering signal

Return ONLY valid JSON.

Schema:

{
  "selected_bullet_ids": [
    "..."
  ]
}
"""


USER_PROMPT_TEMPLATE = """
CANDIDATE CONTEXT
-----------------

YOE:
{yoe}

DOMAIN:
{domain}


GENERATED BULLETS
-----------------
{generated_bullets}


TASK
----
Select the bullets that should survive into
the final resume.

Optimize for:
- unique engineering signal
- capability diversity
- ATS coverage diversity
- semantic information density
- professional narrative quality

Avoid:
- semantic overlap
- repetitive capability signaling
- repetitive architecture signaling
- repetitive distributed systems wording
- repetitive async processing wording
- low-value repetition

Return ONLY valid JSON.
"""


# =========================================================
# SERIALIZATION
# =========================================================

def serialize_generated_bullets(
    generated_bullets: List[Dict[str, Any]]
) -> str:

    chunks = []

    for idx, bullet in enumerate(
        generated_bullets,
        start=1
    ):

        capability_tags = bullet.get(
            "capability_tags",
            []
        )

        technology_tags = bullet.get(
            "technology_tags",
            []
        )

        architecture_tags = bullet.get(
            "architecture_tags",
            []
        )

        chunk = f"""
Bullet ID:
bullet_{idx}

Company:
{bullet['experience_context']['company_name']}

Role:
{bullet['experience_context']['role_title']}

Generated Bullet:
{bullet['generated_bullet']}

Capability Tags:
{", ".join(capability_tags)}

Technology Tags:
{", ".join(technology_tags)}

Architecture Tags:
{", ".join(architecture_tags)}
"""

        chunks.append(chunk)

    return "\n".join(chunks)


# =========================================================
# DEDUPLICATION
# =========================================================

def deduplicate_bullets(
    generated_bullets: List[Dict[str, Any]],
    yoe: int,
    domain: str
) -> List[Dict[str, Any]]:

    serialized_bullets = (
        serialize_generated_bullets(
            generated_bullets
        )
    )

    user_prompt = USER_PROMPT_TEMPLATE.format(
        yoe=yoe,
        domain=domain,
        generated_bullets=serialized_bullets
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

    try:

        parsed = parse_llm_json(
            content
        )

        selected_bullet_ids = parsed[
            "selected_bullet_ids"
        ]

    except Exception as e:

        print(
            "\nFailed to parse deduplication output\n"
        )

        print(content)

        raise e

    bullet_lookup = {}

    for idx, bullet in enumerate(
        generated_bullets,
        start=1
    ):

        bullet_lookup[
            f"bullet_{idx}"
        ] = bullet

    selected_bullets = []

    for bullet_id in selected_bullet_ids:

        bullet = bullet_lookup.get(
            bullet_id
        )

        if bullet:

            selected_bullets.append(
                bullet
            )

    # -----------------------------------------------------
    # HARD LIMIT SAFETY
    # -----------------------------------------------------

    selected_bullets = (
        selected_bullets[
            :MAX_BULLETS
        ]
    )

    # -----------------------------------------------------
    # FALLBACK
    # -----------------------------------------------------

    if not selected_bullets:

        selected_bullets = (
            generated_bullets[
                :MAX_BULLETS
            ]
        )

    return selected_bullets


# =========================================================
# NODE
# =========================================================

def deduplication_node(
    state: ResumeGenerationState
):

    print(
        "\nRunning Deduplication Agent\n"
    )

    generated_bullets = state[
        "generated_bullets"
    ]

    yoe = state["yoe"]

    domain = state["domain"]

    selected_bullets = deduplicate_bullets(
        generated_bullets=generated_bullets,
        yoe=yoe,
        domain=domain
    )

    state[
        "final_bullets"
    ] = selected_bullets

    print(
        "\nFinal Selected Bullets:\n"
    )

    for idx, bullet in enumerate(
        selected_bullets,
        start=1
    ):

        print(
            "\n"
            + "=" * 100
        )

        print(
            f"\n[{idx}] "
            f"{bullet['experience_context']['company_name']}"
        )

        print(
            "\nGenerated Bullet:\n"
        )

        print(
            bullet[
                "generated_bullet"
            ]
        )

        print(
            "\nCapability Tags:\n"
        )

        print(
            ", ".join(
                bullet.get(
                    "capability_tags",
                    []
                )
            )
        )

        print(
            "\n"
            + "=" * 100
        )

    return state