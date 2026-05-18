from app.db.connection import get_connection

from app.embeddings.embedding_provider import (
    generate_embedding
)


TOP_K = 3


TEST_QUERIES = [

    "async processing",

    "distributed systems",

    "observability",

    "payment systems",

    "backend scalability",

    "performance optimization",

    "event driven architecture",

    "caching",

    "Kafka workflows"
]


def search(query: str):

    print("\n")
    print("=" * 100)
    print(f"QUERY: {query}")
    print("=" * 100)

    query_embedding = generate_embedding(query)

    conn = get_connection()

    try:

        with conn.cursor() as cur:

            cur.execute(
                """
                SELECT
                    e.company_name,
                    eu.evidence_type,
                    eu.raw_description,
                    eu.embedding <=> %s::vector AS distance
                FROM evidence_units eu
                JOIN experiences e
                    ON eu.experience_id = e.id
                ORDER BY distance ASC
                LIMIT %s
                """,
                (
                    query_embedding,
                    TOP_K
                )
            )

            results = cur.fetchall()

            for idx, row in enumerate(results, start=1):

                (
                    company_name,
                    evidence_type,
                    description,
                    distance
                ) = row

                similarity = 1 - distance

                print("\n")
                print(f"RESULT #{idx}")
                print("-" * 80)

                print(f"Company   : {company_name}")

                print(f"Type      : {evidence_type}")

                print(
                    f"Similarity: {similarity:.4f}"
                )

                print("\nDescription:")
                print(description)

    finally:

        conn.close()


def main():

    print("\nRunning retrieval benchmark...\n")

    for query in TEST_QUERIES:

        search(query)


if __name__ == "__main__":
    main()