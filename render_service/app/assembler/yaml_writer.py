from pathlib import Path

from render_service.app.utils.yaml_utils import (
    write_yaml_file
)



def write_integrated_yaml(
    path: Path,
    integrated_yaml
):

    write_yaml_file(
        path,
        integrated_yaml
    )