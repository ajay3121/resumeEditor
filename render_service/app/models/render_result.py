from typing import TypedDict


class RenderResult(TypedDict):

    integrated_yaml_path: str

    pdf_path: str

    render_status: str