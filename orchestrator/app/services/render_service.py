from pathlib import Path

from render_service.app.assembler.assembler import (
    assemble_resume_yaml
)

from render_service.app.renderer.render_pipeline import (
    render_resume
)


class RenderService:

    def generate_final_resume(
        self,
        user_resume_yaml_path: Path,
        generated_experience_yaml_path: Path,
        output_filename: str
    ):

        integrated_yaml_path = (
            assemble_resume_yaml(
                user_resume_path=
                    user_resume_yaml_path,

                generated_experience_yaml_path=
                    generated_experience_yaml_path,

                output_filename=
                    output_filename
            )
        )

        render_result = render_resume(
            integrated_yaml_path
        )

        return {
            "integrated_yaml_path": str(
                integrated_yaml_path
            ),

            "pdf_path": render_result[
                "pdf_path"
            ],

            "render_status": render_result[
                "render_status"
            ]
        }