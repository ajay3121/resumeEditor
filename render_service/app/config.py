from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

USER_RESUMES_DIR = (
    BASE_DIR / "user_resumes"
)

GENERATED_DIR = (
    BASE_DIR / "generated"
)

INTEGRATED_YAML_DIR = (
    GENERATED_DIR / "integrated_yaml"
)

PDF_OUTPUT_DIR = (
    GENERATED_DIR / "pdfs"
)

RENDERCV_COMMAND = "rendercv"