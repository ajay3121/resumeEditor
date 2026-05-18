from pathlib import Path

from render_service.app.renderer.rendercv_runner import (
    run_rendercv
)

from render_service.app.renderer.pdf_locator import (
    locate_generated_pdf
)

from render_service.app.models.render_result import (
    RenderResult
)



def render_resume(
    integrated_yaml_path: Path
) -> RenderResult:

    run_rendercv(
        integrated_yaml_path
    )

    pdf_path = locate_generated_pdf(
        integrated_yaml_path
    )

    return {
        "integrated_yaml_path": str(
            integrated_yaml_path
        ),

        "pdf_path": str(
            pdf_path
        ),

        "render_status": "success"
    }