from pathlib import Path

from render_service.app.assembler.yaml_loader import (
    load_user_resume_yaml,
    load_generated_experience_yaml
)

from render_service.app.assembler.experience_injector import (
    inject_experience_section
)

from render_service.app.assembler.yaml_writer import (
    write_integrated_yaml
)

from render_service.app.utils.file_utils import (
    ensure_directory
)

from render_service.app.config import (
    INTEGRATED_YAML_DIR
)



def assemble_resume_yaml(
    user_resume_path: Path,
    generated_experience_yaml_path: Path,
    output_filename: str
):

    ensure_directory(
        INTEGRATED_YAML_DIR
    )

    user_yaml = load_user_resume_yaml(
        user_resume_path
    )

    generated_experience_yaml = (
        load_generated_experience_yaml(
            generated_experience_yaml_path
        )
    )

    integrated_yaml = inject_experience_section(
        user_yaml=user_yaml,
        generated_experience_yaml=
            generated_experience_yaml
    )

    output_path = (
        INTEGRATED_YAML_DIR /
        output_filename
    )

    write_integrated_yaml(
        output_path,
        integrated_yaml
    )

    return output_path