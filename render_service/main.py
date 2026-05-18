from pathlib import Path

from render_service.app.assembler.assembler import (
    assemble_resume_yaml
)

from render_service.app.renderer.render_pipeline import (
    render_resume
)


USER_RESUME_PATH = Path(
    "user_resumes/ajay_resume.yaml"
)

GENERATED_EXPERIENCE_YAML_PATH = Path(
    "generated/generated_experience.yaml"
)

OUTPUT_FILENAME = (
    "ajay_resume_integrated.yaml"
)



def main():

    integrated_yaml_path = (
        assemble_resume_yaml(
            user_resume_path=
                USER_RESUME_PATH,

            generated_experience_yaml_path=
                GENERATED_EXPERIENCE_YAML_PATH,

            output_filename=
                OUTPUT_FILENAME
        )
    )

    result = render_resume(
        integrated_yaml_path
    )

    print(
        "\nResume Rendered Successfully\n"
    )

    print(
        f"Integrated YAML: "
        f"{result['integrated_yaml_path']}"
    )

    print(
        f"PDF Path: "
        f"{result['pdf_path']}"
    )


if __name__ == "__main__":
    main()