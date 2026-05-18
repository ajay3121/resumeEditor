from pathlib import Path

from orchestrator.app.services.generation_service import (
    GenerationService
)

from orchestrator.app.services.render_service import (
    RenderService
)


class ResumePipeline:

    def __init__(self):

        self.generation_service = (
            GenerationService()
        )

        self.render_service = (
            RenderService()
        )

    def run(
        self,
        responsibilities: str,
        required_skills: str,
        yoe: int,
        domain: str,
        user_resume_yaml_path: Path,
        output_filename: str
    ):

        # ---------------------------------------------------
        # STEP 1
        # SEMANTIC RESUME GENERATION
        # ---------------------------------------------------

        generation_result = (
            self.generation_service
            .generate_resume_experience(
                responsibilities=
                    responsibilities,

                required_skills=
                    required_skills,

                yoe=yoe,

                domain=domain
            )
        )

        generated_yaml_path = Path(
            generation_result[
                "generated_yaml_path"
            ]
        )


        # ---------------------------------------------------
        # STEP 2
        # RENDERCV INTEGRATION
        # ---------------------------------------------------

        render_result = (
            self.render_service
            .generate_final_resume(
                user_resume_yaml_path=
                    user_resume_yaml_path,

                generated_experience_yaml_path=
                    generated_yaml_path,

                output_filename=
                    output_filename
            )
        )

        return {
            "generation_result": generation_result,
            "render_result": render_result
        }