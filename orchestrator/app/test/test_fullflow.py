from pathlib import Path

from render_service.app.assembler.assembler import (
    assemble_resume_yaml
)

from render_service.app.renderer.render_pipeline import (
    render_resume
)


TEST_EXPERIENCE_YAML = """
experience:
- company: CognitivZen Technologies
  position: Software Engineer
  start_date: '2026-02-01'
  end_date: present
  highlights:
    - Refactored legacy backend workflows using Java and Spring Boot.
    - Optimized PostgreSQL query performance and Redis caching.

- company: Gainsight
  position: Associate Software Engineer
  start_date: '2023-08-01'
  end_date: '2025-07-31'
  highlights:
    - Built scalable backend services using Java and Spring Boot.
    - Developed Kafka-based event driven microservices.
"""


def test_full_render_flow():

    print(
        "\n"
        + "=" * 100
    )

    print(
        "\nSTARTING FULL RENDER FLOW TEST\n"
    )

    print(
        "=" * 100
        + "\n"
    )

    # =====================================================
    # STEP 1
    # CREATE TEST EXPERIENCE YAML
    # =====================================================

    generated_yaml_path = Path(
        "generation_service/generated/test_experience.yaml"
    )

    generated_yaml_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    generated_yaml_path.write_text(
        TEST_EXPERIENCE_YAML,
        encoding="utf-8"
    )

    print(
        "Generated test experience YAML:\n"
    )

    print(
        generated_yaml_path
    )

    print(
        "\n"
        + "=" * 100
        + "\n"
    )

    # =====================================================
    # STEP 2
    # ASSEMBLE FULL RENDERCV YAML
    # =====================================================

    integrated_yaml_path = (
        assemble_resume_yaml(

            user_resume_path=Path(
                "render_service/user_resumes/ajay_resume.yaml"
            ),

            generated_experience_yaml_path=
                generated_yaml_path,

            output_filename=
                "test_render_resume.yaml"
        )
    )

    print(
        "Integrated RenderCV YAML:\n"
    )

    print(
        integrated_yaml_path
    )

    print(
        "\n"
        + "=" * 100
        + "\n"
    )

    # =====================================================
    # STEP 3
    # RENDER PDF
    # =====================================================

    render_result = render_resume(
        integrated_yaml_path
    )

    print(
        "Render Result:\n"
    )

    print(
        render_result
    )

    print(
        "\n"
        + "=" * 100
        + "\n"
    )

    # =====================================================
    # STEP 4
    # ASSERTIONS
    # =====================================================

    assert (
        render_result[
            "render_status"
        ]
        == "success"
    )

    pdf_path = Path(
        render_result[
            "pdf_path"
        ]
    )

    assert pdf_path.exists()

    print(
        "PDF Generated Successfully:\n"
    )

    print(
        pdf_path
    )

    print(
        "\n"
        + "=" * 100
        + "\n"
    )


if __name__ == "__main__":

    test_full_render_flow()