import json

from app.db.connection import get_connection


def normalize_skill(skill: str) -> str:

    return skill.strip().lower()


def ingest_skills():

    conn = get_connection()

    try:

        with conn.cursor() as cur:

            cur.execute(
                """
                SELECT
                    id,
                    metadata
                FROM evidence_units
                """
            )

            evidence_rows = cur.fetchall()

            for evidence_id, metadata in evidence_rows:

                if metadata is None:
                    continue

                if isinstance(metadata, str):
                    metadata = json.loads(metadata)

                technologies = metadata.get(
                    "technologies",
                    []
                )

                concepts = metadata.get(
                    "concepts",
                    []
                )

                derived_skills = set()

                for skill in technologies + concepts:

                    normalized = normalize_skill(skill)

                    if normalized:
                        derived_skills.add(normalized)

                for skill_name in derived_skills:

                    # -------------------------------------------------
                    # UPSERT SKILL
                    # -------------------------------------------------

                    cur.execute(
                        """
                        INSERT INTO skills (
                            skill_name
                        )
                        VALUES (%s)
                        ON CONFLICT (skill_name)
                        DO NOTHING
                        """,
                        (skill_name,)
                    )

                    # -------------------------------------------------
                    # FETCH SKILL ID
                    # -------------------------------------------------

                    cur.execute(
                        """
                        SELECT id
                        FROM skills
                        WHERE skill_name = %s
                        """,
                        (skill_name,)
                    )

                    skill_id = cur.fetchone()[0]

                    # -------------------------------------------------
                    # LINK EVIDENCE <-> SKILL
                    # -------------------------------------------------

                    cur.execute(
                        """
                        INSERT INTO evidence_skill_links (
                            evidence_id,
                            skill_id,
                            confidence
                        )
                        VALUES (%s, %s, %s)
                        ON CONFLICT (
                            evidence_id,
                            skill_id
                        )
                        DO NOTHING
                        """,
                        (
                            evidence_id,
                            skill_id,
                            1.0
                        )
                    )

        conn.commit()

        print("Skills ingestion complete.")

    except Exception as e:

        conn.rollback()

        print("Skill ingestion failed.")
        print(e)

    finally:

        conn.close()


if __name__ == "__main__":
    ingest_skills()