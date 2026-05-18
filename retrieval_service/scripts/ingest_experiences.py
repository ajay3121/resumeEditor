import uuid
import yaml
import json
from pathlib import Path

from app.db.connection import get_connection
from app.embeddings.embedding_provider import (
    generate_embedding,
    EMBEDDING_MODEL
)


EXPERIENCES_DIR = Path("kb/experiences")

def build_embedding_text(evidence):

    metadata = evidence.get("metadata", {})

    concepts = metadata.get(
        "concepts",
        []
    )

    technologies = metadata.get(
        "technologies",
        []
    )

    text = evidence["description"]

    if concepts:

        text += "\n\nConcepts:\n"

        for concept in concepts:
            text += f"- {concept}\n"

    if technologies:

        text += "\nTechnologies:\n"

        for tech in technologies:
            text += f"- {tech}\n"

    return text


def ingest_experience_file(file_path: Path):

    with open(file_path, "r") as f:
        data = yaml.safe_load(f)

    conn = get_connection()

    try:

        with conn.cursor() as cur:

            experience_id = str(uuid.uuid4())

            cur.execute(
                """
                INSERT INTO experiences (
                    id,
                    company_name,
                    role_title,
                    employment_type,
                    start_date,
                    end_date,
                    domain,
                    location
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                """,
                (
                    experience_id,
                    data["company_name"],
                    data["role_title"],
                    data.get("employment_type"),
                    data.get("start_date"),
                    data.get("end_date"),
                    data.get("domain"),
                    data.get("location"),
                )
            )

            for evidence in data["evidence"]:
                embedding_text = build_embedding_text(
                    evidence
                )

                embedding = generate_embedding(
                    embedding_text
                )

                cur.execute(
                    """
                    INSERT INTO evidence_units (
                        id,
                        experience_id,
                        evidence_type,
                        raw_description,
                        embedding,
                        embedding_model,
                        metadata
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        str(uuid.uuid4()),
                        experience_id,
                        evidence["type"],
                        evidence["description"],
                        embedding,
                        EMBEDDING_MODEL,
                        json.dumps(
                            evidence.get("metadata", {})
                        )
                    )
                )

        conn.commit()

        print(f"Ingested: {file_path.name}")

    except Exception as e:

        conn.rollback()

        print(f"Failed: {file_path.name}")
        print(e)

    finally:

        conn.close()


def main():

    for file_path in EXPERIENCES_DIR.glob("*.yaml"):
        ingest_experience_file(file_path)


if __name__ == "__main__":
    main()