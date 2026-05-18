import uuid
import yaml
import json

from pathlib import Path

from app.db.connection import get_connection

from app.embeddings.embedding_provider import (
    generate_embedding,
    EMBEDDING_MODEL
)


PROJECTS_DIR = Path("kb/projects")

def build_semantic_representation(
    description: str,
    metadata: dict
):

    concepts = metadata.get(
        "concepts",
        []
    )

    technologies = metadata.get(
        "technologies",
        []
    )

    text = description

    if concepts:

        text += "\n\nConcepts:\n"

        for concept in concepts:
            text += f"- {concept}\n"

    if technologies:

        text += "\nTechnologies:\n"

        for tech in technologies:
            text += f"- {tech}\n"

    return text


def ingest_project_file(file_path: Path):

    with open(file_path, "r") as f:
        data = yaml.safe_load(f)

    embedding_text = build_semantic_representation(
        data["description"],
        data.get("metadata", {})
    )

    embedding = generate_embedding(
        embedding_text
    )

    conn = get_connection()

    try:

        with conn.cursor() as cur:

            cur.execute(
                """
                INSERT INTO projects (
                    id,
                    title,
                    description,
                    embedding,
                    embedding_model,
                    github_url,
                    metadata
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                """,
                (
                    str(uuid.uuid4()),
                    data["title"],
                    data["description"],
                    embedding,
                    EMBEDDING_MODEL,
                    data.get("github_url"),
                    json.dumps(data.get("metadata", {}))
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

    for file_path in PROJECTS_DIR.glob("*.yaml"):
        ingest_project_file(file_path)


if __name__ == "__main__":
    main()