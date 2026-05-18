from pathlib import Path

from app.assembler.assembler import (
    assemble_resume_yaml
)


def test_assembler():

    output_path = assemble_resume_yaml(
        user_resume_path=Path(
            "user_resumes/ajay_resume.yaml"
        ),

        generated_experience_yaml_path=Path(
            "generated/generated_experience.yaml"
        ),

        output_filename="test.yaml"
    )

    assert output_path.exists()

    print(
        f"\nGenerated YAML: {output_path}\n"
    )


if __name__ == "__main__":

    test_assembler()