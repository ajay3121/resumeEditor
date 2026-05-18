from pathlib import Path

from app.renderer.render_pipeline import (
    render_resume
)


def test_render_pipeline():

    result = render_resume(
        Path(
            "generated/integrated_yaml/test.yaml"
        )
    )

    assert (
        result[
            "render_status"
        ]
        == "success"
    )

    print(result)


if __name__ == "__main__":

    test_render_pipeline()