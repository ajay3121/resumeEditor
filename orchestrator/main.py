from pathlib import Path

from orchestrator.app.pipelines.resume_pipeline import (
    ResumePipeline
)


RESPONSIBILITIES = """
Design, develop and maintain scalable backend platform functionalities.
Implement distributed backend workflows.
Optimize backend performance and scalability.
"""


REQUIRED_SKILLS = """
Java
Spring Boot
Kafka
PostgreSQL
Redis
Microservices
AWS
CI/CD
"""


YOE = 2

DOMAIN = "Backend Engineering"

USER_RESUME_YAML = Path(
    "render_service/user_resumes/ajay_resume.yaml"
)

OUTPUT_FILENAME = (
    "ajay_backend_resume.yaml"
)


pipeline = ResumePipeline()


result = pipeline.run(
    responsibilities=RESPONSIBILITIES,

    required_skills=REQUIRED_SKILLS,

    yoe=YOE,

    domain=DOMAIN,

    user_resume_yaml_path=
        USER_RESUME_YAML,

    output_filename=
        OUTPUT_FILENAME
)


print(
    "\nResume Generation Complete\n"
)

print(
    f"PDF Path: "
    f"{result['render_result']['pdf_path']}"
)