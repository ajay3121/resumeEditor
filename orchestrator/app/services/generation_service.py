from pathlib import Path

from generation_service.app.graph.graph import (
    graph
)

from generation_service.app.graph.state import (
    ResumeGenerationState
)

from generation_service.app.utils.yaml_utils import (
    write_yaml_file
)


GENERATED_DIR = Path(
    "generation_service/generated"
)

GENERATED_EXPERIENCE_YAML = (
    GENERATED_DIR /
    "generated_experience.yaml"
)


def parse_multiline_input(
        text: str
):
    return [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]


class GenerationService:

    def __init__(self):

        GENERATED_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

    def generate_resume_experience(
        self,
        responsibilities: str,
        required_skills: str,
        yoe: int,
        domain: str
    ):

        initial_state: ResumeGenerationState = {

            # ---------------------------------------------------
            # INPUTS
            # ---------------------------------------------------

            "normalized_jd": {

                "responsibilities": parse_multiline_input(
                    responsibilities
                ),

                "required_skills": parse_multiline_input(
                    required_skills
                )
            },
            "yoe": yoe,

            "domain": domain,


            # ---------------------------------------------------
            # PIPELINE ARTIFACTS
            # ---------------------------------------------------

            "semantic_targets": [],

            "retrieved_evidence": [],

            "ranked_evidence": [],

            "selected_evidence": [],

            "generated_bullets": [],

            "final_bullets": [],

            "rendercv_yaml": ""
        }

        final_state = graph.invoke(
            initial_state
        )

        experience_yaml = final_state[
            "experience_yaml"
        ]

        self.persist_generated_yaml(
            experience_yaml
        )

        return {
            "experience_yaml": experience_yaml,
            "final_state": final_state,
            "generated_yaml_path": str(
                GENERATED_EXPERIENCE_YAML
            )
        }

    def persist_generated_yaml(
        self,
        rendercv_yaml: str
    ):

        GENERATED_EXPERIENCE_YAML.write_text(
            rendercv_yaml,
            encoding="utf-8"
        )