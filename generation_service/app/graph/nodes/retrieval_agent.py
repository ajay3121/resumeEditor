from typing import List
from typing import Dict
from typing import Any

from collections import defaultdict

from generation_service.app.db.connection import (
    get_connection
)

from generation_service.app.embeddings.embedding_provider import (
    generate_embedding
)

from generation_service.app.graph.state import (
    ResumeGenerationState
)


TOP_K_PER_QUERY = 6

FINAL_TOP_K = 12

MIN_SIMILARITY_THRESHOLD = 0.30


# =========================================================
# VECTOR SEARCH
# =========================================================

def vector_search(
    query: str,
    top_k: int
):

    query_embedding = generate_embedding(
        query
    )

    conn = get_connection()

    try:

        with conn.cursor() as cur:

            cur.execute(
                """
                SELECT
                    eu.id,

                    eu.experience_id,

                    e.company_name,

                    e.role_title,

                    e.start_date,

                    e.end_date,

                    e.domain,

                    eu.evidence_type,

                    eu.raw_description,

                    eu.metadata,

                    eu.embedding <=> %s::vector
                        AS distance

                FROM evidence_units eu

                JOIN experiences e
                    ON eu.experience_id = e.id

                ORDER BY distance ASC

                LIMIT %s
                """,
                (
                    query_embedding,
                    top_k
                )
            )

            rows = cur.fetchall()

            candidates = []

            for row in rows:

                (
                    evidence_id,
                    experience_id,
                    company_name,
                    role_title,
                    start_date,
                    end_date,
                    experience_domain,
                    evidence_type,
                    raw_description,
                    metadata,
                    distance
                ) = row

                similarity_score = (
                    1 - distance
                )

                if (
                    similarity_score <
                    MIN_SIMILARITY_THRESHOLD
                ):
                    continue

                candidates.append(
                    {
                        "evidence_id":
                            str(evidence_id),

                        "experience_id":
                            str(experience_id),

                        "experience_context": {

                            "company_name":
                                company_name,

                            "role_title":
                                role_title,

                            "start_date":
                                str(start_date),

                            "end_date":
                                str(end_date),

                            "domain":
                                experience_domain
                        },

                        "evidence_type":
                            evidence_type,

                        "raw_description":
                            raw_description,

                        "metadata":
                            metadata,

                        "similarity_score":
                            similarity_score,

                        "matched_query":
                            query
                    }
                )

            return candidates

    finally:

        conn.close()


# =========================================================
# MULTI QUERY RETRIEVAL FUSION
# =========================================================

def multi_query_retrieval(
    retrieval_queries: List[str]
):

    evidence_map = {}

    query_match_counts = defaultdict(int)

    for query in retrieval_queries:

        candidates = vector_search(
            query=query,
            top_k=TOP_K_PER_QUERY
        )

        for candidate in candidates:

            evidence_id = candidate[
                "evidence_id"
            ]

            # -----------------------------------------
            # FIRST OCCURRENCE
            # -----------------------------------------

            if evidence_id not in evidence_map:

                evidence_map[
                    evidence_id
                ] = {

                    **candidate,

                    "matched_queries": [
                        query
                    ],

                    "query_match_count": 1,

                    "aggregated_score":
                        candidate[
                            "similarity_score"
                        ]
                }

            # -----------------------------------------
            # CROSS QUERY REINFORCEMENT
            # -----------------------------------------

            else:

                existing = evidence_map[
                    evidence_id
                ]

                existing[
                    "matched_queries"
                ].append(query)

                existing[
                    "query_match_count"
                ] += 1

                existing[
                    "aggregated_score"
                ] += candidate[
                    "similarity_score"
                ]

    # -----------------------------------------------------
    # SCORE NORMALIZATION
    # -----------------------------------------------------

    merged_candidates = list(
        evidence_map.values()
    )

    for candidate in merged_candidates:

        reinforcement_bonus = (
            candidate[
                "query_match_count"
            ] * 0.08
        )

        candidate[
            "final_score"
        ] = (
            candidate[
                "aggregated_score"
            ]
            +
            reinforcement_bonus
        )

    # -----------------------------------------------------
    # FINAL SORTING
    # -----------------------------------------------------

    merged_candidates.sort(
        key=lambda x: x["final_score"],
        reverse=True
    )

    return merged_candidates[
        :FINAL_TOP_K
    ]


# =========================================================
# RETRIEVAL PIPELINE
# =========================================================

def retrieve_semantic_target(
    semantic_target: Dict[str, Any]
):

    retrieval_queries = semantic_target[
        "retrieval_queries"
    ]

    retrieval_candidates = (
        multi_query_retrieval(
            retrieval_queries
        )
    )

    support_confidence = "low"

    if len(retrieval_candidates) >= 8:

        support_confidence = "high"

    elif len(retrieval_candidates) >= 4:

        support_confidence = "medium"

    return {

        "source_jd_line":
            semantic_target[
                "source_jd_line"
            ],

        "semantic_ats_line":
            semantic_target[
                "semantic_ats_line"
            ],

        "retrieval_queries":
            retrieval_queries,

        "capability_tags":
            semantic_target[
                "capability_tags"
            ],

        "technology_tags":
            semantic_target[
                "technology_tags"
            ],

        "architecture_tags":
            semantic_target[
                "architecture_tags"
            ],

        "support_confidence":
            support_confidence,

        "retrieval_candidates":
            retrieval_candidates
    }


# =========================================================
# NODE
# =========================================================

def retrieval_agent_node(
    state: ResumeGenerationState
):

    print(
        "\nRunning Retrieval Agent\n"
    )

    semantic_targets = state[
        "semantic_targets"
    ]

    retrieved_evidence = []

    for semantic_target in semantic_targets:

        print(
            "\n"
            + "=" * 100
        )

        print(
            "\nSemantic ATS Target:\n"
        )

        print(
            semantic_target[
                "semantic_ats_line"
            ]
        )

        print(
            "\nRetrieval Queries:\n"
        )

        for query in semantic_target[
            "retrieval_queries"
        ]:

            print(f"- {query}")

        retrieval_result = (
            retrieve_semantic_target(
                semantic_target
            )
        )

        retrieved_evidence.append(
            retrieval_result
        )

        print(
            "\nRetrieved Candidates:\n"
        )

        for idx, candidate in enumerate(
            retrieval_result[
                "retrieval_candidates"
            ],
            start=1
        ):

            print(
                f"\n[{idx}] "
                f"{candidate['experience_context']['company_name']}"
            )

            print(
                f"Final Score: "
                f"{candidate['final_score']:.4f}"
            )

            print(
                f"Matched Queries: "
                f"{candidate['query_match_count']}"
            )

            print(
                f"Description:\n"
                f"{candidate['raw_description']}"
            )

        print(
            "\n"
            + "=" * 100
        )

    state[
        "retrieved_evidence"
    ] = retrieved_evidence

    return state