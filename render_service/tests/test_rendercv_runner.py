from pathlib import Path

from app.renderer.rendercv_runner import (
    run_rendercv
)


def test_rendercv_runner():

    run_rendercv(
        Path(
            "generated/integrated_yaml/test.yaml"
        )
    )

    print(
        "\nRenderCV execution successful\n"
    )


if __name__ == "__main__":

    test_rendercv_runner()