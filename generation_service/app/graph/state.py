from typing import TypedDict
from typing import List
from typing import Dict
from typing import Any


# =========================================================
# SEMANTIC TARGET
# =========================================================

class SemanticTarget(TypedDict):

    source_jd_line: str

    semantic_ats_line: str

    retrieval_queries: List[str]

    capability_tags: List[str]

    technology_tags: List[str]

    architecture_tags: List[str]


# =========================================================
# RETRIEVAL CANDIDATE
# =========================================================

class RetrievalCandidate(TypedDict):

    evidence_id: str

    experience_id: str

    experience_context: Dict[str, Any]

    evidence_type: str

    raw_description: str

    metadata: Dict[str, Any]

    similarity_score: float

    matched_queries: List[str]

    query_match_count: int

    aggregated_score: float

    final_score: float


# =========================================================
# RETRIEVED EVIDENCE
# =========================================================

class RetrievedEvidence(TypedDict):

    source_jd_line: str

    semantic_ats_line: str

    retrieval_queries: List[str]

    capability_tags: List[str]

    technology_tags: List[str]

    architecture_tags: List[str]

    support_confidence: str

    retrieval_candidates: List[
        RetrievalCandidate
    ]


# =========================================================
# RANKED EVIDENCE
# =========================================================

class RankedEvidence(TypedDict):

    source_jd_line: str

    semantic_ats_line: str

    retrieval_queries: List[str]

    capability_tags: List[str]

    technology_tags: List[str]

    architecture_tags: List[str]

    support_confidence: str

    ranked_candidates: List[
        RetrievalCandidate
    ]


# =========================================================
# SELECTED EVIDENCE
# =========================================================

class SelectedEvidence(TypedDict):

    source_jd_line: str

    semantic_ats_line: str

    retrieval_queries: List[str]

    capability_tags: List[str]

    technology_tags: List[str]

    architecture_tags: List[str]

    support_confidence: str

    selected_evidence: List[
        RetrievalCandidate
    ]


# =========================================================
# GENERATED BULLET
# =========================================================

class GeneratedBullet(TypedDict):

    source_jd_line: str

    semantic_ats_line: str

    retrieval_queries: List[str]

    capability_tags: List[str]

    technology_tags: List[str]

    architecture_tags: List[str]

    support_confidence: str

    experience_id: str

    experience_context: Dict[
        str,
        Any
    ]

    generated_bullet: str

    supporting_evidence_ids: List[
        str
    ]


# =========================================================
# ROOT GRAPH STATE
# =========================================================

class ResumeGenerationState(
    TypedDict
):

    # -----------------------------------------------------
    # INPUTS
    # -----------------------------------------------------

    normalized_jd: Dict[
        str,
        List[str]
    ]

    yoe: int

    domain: str


    # -----------------------------------------------------
    # SEMANTIC SYNTHESIS
    # -----------------------------------------------------

    semantic_targets: List[
        SemanticTarget
    ]


    # -----------------------------------------------------
    # RETRIEVAL
    # -----------------------------------------------------

    retrieved_evidence: List[
        RetrievedEvidence
    ]


    # -----------------------------------------------------
    # RERANKING
    # -----------------------------------------------------

    ranked_evidence: List[
        RankedEvidence
    ]


    # -----------------------------------------------------
    # EVIDENCE SELECTION
    # -----------------------------------------------------

    selected_evidence: List[
        SelectedEvidence
    ]


    # -----------------------------------------------------
    # GENERATED BULLETS
    # -----------------------------------------------------

    generated_bullets: List[
        GeneratedBullet
    ]


    # -----------------------------------------------------
    # DEDUPLICATED BULLETS
    # -----------------------------------------------------

    final_bullets: List[
        GeneratedBullet
    ]


    # -----------------------------------------------------
    # YAML OUTPUT
    # -----------------------------------------------------

    experience_yaml: str