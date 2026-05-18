import subprocess

from pathlib import Path

from render_service.app.config import (
    RENDERCV_COMMAND
)



def run_rendercv(
    yaml_path: Path
):

    subprocess.run(
        [
            RENDERCV_COMMAND,
            "render",
            yaml_path.name
        ],
        check=True,
        cwd=yaml_path.parent
    )