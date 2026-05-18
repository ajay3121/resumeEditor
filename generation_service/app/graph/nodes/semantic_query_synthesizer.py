from typing import List
from typing import Dict
from typing import Any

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


SYSTEM_PROMPT = """
You are an elite ATS semantic synthesis engine
specialized in software engineering hiring semantics.

Your responsibility is to transform recruiter-written
job requirements into structured semantic artifacts
used by downstream retrieval and resume generation systems.

You are NOT writing final resume bullets.

You are generating:

1. ATS-optimized semantic engineering lines
2. Retrieval-oriented semantic decomposition
3. Capability dimensions
4. Architecture dimensions
5. Technology dimensions

VERY IMPORTANT:

Your generated semantic ATS lines should:
- maximize ATS semantic richness
- maximize recruiter resonance
- surface implicit engineering expectations
- surface implicit hard skills
- surface implicit frameworks/tools/languages
- surface implicit architecture expectations
- align with candidate seniority
- align with engineering domain expectations

The semantic ATS lines should feel:
- technically deep
- backend engineering focused
- production engineering oriented
- semantically dense
- recruiter optimized

IMPORTANT:

You SHOULD:
- infer likely engineering stack expectations
- infer hidden backend engineering semantics
- infer architecture expectations
- infer operational engineering expectations
- infer scalability expectations
- infer distributed systems expectations if implied

You MUST NOT:
- generate unrealistic FAANG-scale ownership
- generate architect-level claims for low YOE
- generate unrelated technologies
- generate unsupported managerial responsibilities
- generate fantasy infrastructure claims

RETRIEVAL QUERY GENERATION RULES:

The retrieval queries are NOT human-facing output.

Their purpose is:
- maximize semantic retrieval recall
- decompose dense ATS semantics
- isolate capability dimensions
- isolate architecture dimensions
- isolate technology dimensions

Retrieval queries should:
- be short
- semantically focused
- capability-specific
- retrieval optimized
- embedding friendly

GOOD retrieval queries:
- distributed backend systems
- async workflow orchestration
- Kafka event driven systems
- backend scalability
- Spring Boot microservices

BAD retrieval queries:
- long human sentences
- ATS bullet style text
- recruiter-facing prose

OUTPUT FORMAT:

Return ONLY valid JSON.

Schema:

[
  {
    "source_jd_line": "...",

    "semantic_ats_line": "...",

    "retrieval_queries": [
      "..."
    ],

    "capability_tags": [
      "..."
    ],

    "technology_tags": [
      "..."
    ],

    "architecture_tags": [
      "..."
    ]
  }
]
"""


USER_PROMPT_TEMPLATE = """
CANDIDATE CONTEXT
-----------------

YOE:
{yoe}

DOMAIN:
{domain}


RESPONSIBILITIES
----------------
{responsibilities}


REQUIRED SKILLS
---------------
{required_skills}


TASK
----
For EACH meaningful requirement or responsibility:

Generate:
1. A high-signal ATS semantic engineering line
2. Retrieval-oriented semantic decomposition queries
3. Capability tags
4. Technology tags
5. Architecture tags

The semantic ATS line should:
- maximize ATS semantic richness
- surface implicit engineering expectations
- surface implicit hard skills
- surface implicit frameworks/tools/languages
- align with candidate seniority
- align with engineering domain expectations

The retrieval queries should:
- maximize retrieval recall
- decompose semantic dimensions
- isolate engineering concepts
- isolate architecture concepts
- isolate technology concepts

Return ONLY valid JSON.
"""


# =========================================================
# HELPERS
# =========================================================

def format_block(
    lines: List[str]
) -> str:

    return "\n".join(
        f"- {line}"
        for line in lines
    )

# =========================================================
# GENERATION
# =========================================================

def generate_semantic_targets(
    responsibilities: List[str],
    required_skills: List[str],
    yoe: int,
    domain: str
) -> List[Dict[str, Any]]:

    responsibilities_text = format_block(
        responsibilities
    )

    required_skills_text = format_block(
        required_skills
    )

    user_prompt = USER_PROMPT_TEMPLATE.format(
        yoe=yoe,
        domain=domain,
        responsibilities=responsibilities_text,
        required_skills=required_skills_text
    )

    response = client.chat.completions.create(
        model=MODEL,
        temperature=0.3,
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

    # -----------------------------------------------------
    # REMOVE MARKDOWN JSON FENCES
    # -----------------------------------------------------

    if content.startswith("```json"):
        content = content.replace(
            "```json",
            "",
            1
        )

    if content.endswith("```"):
        content = content.rsplit(
            "```",
            1
        )[0]

    content = content.strip()

    try:

        semantic_targets = json.loads(
            content
        )

        return semantic_targets

    except Exception as e:

        print(
            "\nFailed to parse semantic targets\n"
        )

        print(content)

        raise e


# =========================================================
# NODE
# =========================================================

def semantic_query_synthesizer_node(
    state: ResumeGenerationState
):

    print(
        "\nRunning Semantic Query Synthesizer\n"
    )

    normalized_jd = state[
        "normalized_jd"
    ]

    responsibilities = normalized_jd[
        "responsibilities"
    ]

    required_skills = normalized_jd[
        "required_skills"
    ]

    yoe = state["yoe"]

    domain = state["domain"]

    semantic_targets = (
        generate_semantic_targets(
            responsibilities=responsibilities,
            required_skills=required_skills,
            yoe=yoe,
            domain=domain
        )
    )

    state[
        "semantic_targets"
    ] = semantic_targets

    print(
        "\nGenerated Semantic Targets:\n"
    )

    for idx, target in enumerate(
        semantic_targets,
        start=1
    ):

        print(
            "\n"
            + "=" * 100
        )

        print(
            f"\n[{idx}] SOURCE JD LINE:\n"
        )

        print(
            target[
                "source_jd_line"
            ]
        )

        print(
            "\nATS SEMANTIC LINE:\n"
        )

        print(
            target[
                "semantic_ats_line"
            ]
        )

        print(
            "\nRETRIEVAL QUERIES:\n"
        )

        for query in target[
            "retrieval_queries"
        ]:

            print(f"- {query}")

        print(
            "\nCAPABILITY TAGS:\n"
        )

        print(
            ", ".join(
                target[
                    "capability_tags"
                ]
            )
        )

        print(
            "\nTECHNOLOGY TAGS:\n"
        )

        print(
            ", ".join(
                target[
                    "technology_tags"
                ]
            )
        )

        print(
            "\nARCHITECTURE TAGS:\n"
        )

        print(
            ", ".join(
                target[
                    "architecture_tags"
                ]
            )
        )

        print(
            "\n"
            + "=" * 100
        )

    return state