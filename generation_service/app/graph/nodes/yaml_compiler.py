from typing import Dict
from typing import List
from typing import Any

from collections import defaultdict

import yaml
import json
import uuid

from generation_service.app.db.connection import get_connection

from generation_service.app.graph.state import (
    ResumeGenerationState
)


# =========================================================
# EXPERIENCE GROUPING
# =========================================================

def group_bullets_by_experience(
    final_bullets: List[Dict[str, Any]]
):

    grouped = defaultdict(list)

    experience_lookup = {}

    for bullet in final_bullets:

        experience_id = bullet[
            "experience_id"
        ]

        grouped[
            experience_id
        ].append(
            bullet
        )

        experience_lookup[
            experience_id
        ] = bullet[
            "experience_context"
        ]

    return (
        grouped,
        experience_lookup
    )


# =========================================================
# EXPERIENCE SORTING
# =========================================================

def sort_experience_ids(
    grouped_bullets,
    experience_lookup
):

    def sort_key(
        experience_id
    ):

        context = experience_lookup[
            experience_id
        ]

        return context.get(
            "start_date"
        ) or ""

    return sorted(
        grouped_bullets.keys(),
        key=sort_key,
        reverse=True
    )


# =========================================================
# EXPERIENCE YAML GENERATION
# =========================================================

def build_experience_yaml(
    final_bullets: List[Dict[str, Any]]
) -> str:

    grouped_bullets, experience_lookup = (
        group_bullets_by_experience(
            final_bullets
        )
    )

    sorted_experience_ids = (
        sort_experience_ids(
            grouped_bullets,
            experience_lookup
        )
    )

    experience_entries = []

    for experience_id in (
        sorted_experience_ids
    ):

        context = experience_lookup[
            experience_id
        ]

        bullets = grouped_bullets[
            experience_id
        ]

        highlights = [

            bullet["generated_bullet"]

            for bullet in bullets
        ]

        experience_entry = {

            "company":
                context[
                    "company_name"
                ],

            "position":
                context[
                    "role_title"
                ],

            "start_date":
                context.get(
                    "start_date"
                ),

            "end_date":
                (
                    context.get(
                        "end_date"
                    )

                    if context.get(
                        "end_date"
                    ) not in [
                           None,
                           "None",
                           ""
                       ]

                    else "present"
                ),

            "highlights":
                highlights
        }

        experience_entries.append(
            experience_entry
        )

    yaml_structure = {
        "experience":
            experience_entries
    }

    return yaml.dump(
        yaml_structure,
        sort_keys=False,
        allow_unicode=True
    )


# =========================================================
# GENERATION HISTORY STORAGE
# =========================================================

def persist_generation_output(
    state: ResumeGenerationState,
    experience_yaml: str
):

    conn = get_connection()

    try:

        with conn.cursor() as cur:

            cur.execute(
                """
                INSERT INTO generation_history (
                    id,
                    company_name,
                    role_title,
                    jd_input,
                    generated_yaml,
                    generated_summary,
                    generation_metadata
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                """,
                (
                    str(uuid.uuid4()),

                    None,

                    None,

                    json.dumps(
                        {
                            "normalized_jd":
                                state[
                                    "normalized_jd"
                                ],

                            "yoe":
                                state["yoe"],

                            "domain":
                                state["domain"]
                        }
                    ),

                    experience_yaml,

                    None,

                    json.dumps(
                        {
                            "num_final_bullets":
                                len(
                                    state[
                                        "final_bullets"
                                    ]
                                ),

                            "num_experiences":
                                len(
                                    set(
                                        bullet[
                                            "experience_id"
                                        ]
                                        for bullet in state[
                                            "final_bullets"
                                        ]
                                    )
                                )
                        }
                    )
                )
            )

        conn.commit()

    except Exception as e:

        conn.rollback()

        raise e

    finally:

        conn.close()


# =========================================================
# NODE
# =========================================================

def yaml_compiler_node(
    state: ResumeGenerationState
):

    print(
        "\nRunning YAML Compiler\n"
    )

    final_bullets = state[
        "final_bullets"
    ]

    experience_yaml = (
        build_experience_yaml(
            final_bullets
        )
    )

    persist_generation_output(
        state=state,
        experience_yaml=experience_yaml
    )

    state[
        "experience_yaml"
    ] = experience_yaml

    print(
        "\nGenerated Experience YAML:\n"
    )

    print(experience_yaml)

    return state