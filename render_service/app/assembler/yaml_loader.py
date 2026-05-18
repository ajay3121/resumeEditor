from pathlib import Path

from render_service.app.utils.yaml_utils import (
    load_yaml_file
)



def load_user_resume_yaml(
    path: Path
):

    return load_yaml_file(path)



def load_generated_experience_yaml(
    path: Path
):

    return load_yaml_file(path)