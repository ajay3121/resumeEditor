from langgraph.graph import StateGraph
from langgraph.graph import END

from generation_service.app.graph.state import (
    ResumeGenerationState
)

from generation_service.app.graph.nodes.semantic_query_synthesizer import (
    semantic_query_synthesizer_node
)

from generation_service.app.graph.nodes.retrieval_agent import (
    retrieval_agent_node
)

from generation_service.app.graph.nodes.reranker import (
    reranker_node
)

from generation_service.app.graph.nodes.evidence_selector import (
    evidence_selector_node
)

from generation_service.app.graph.nodes.coherent_rewriter import (
    coherent_rewriter_node
)

from generation_service.app.graph.nodes.deduplicator import (
deduplication_node
)

from generation_service.app.graph.nodes.yaml_compiler import (
    yaml_compiler_node
)



graph_builder = StateGraph(
    ResumeGenerationState
)


# ---------------------------------------------------
# NODES
# ---------------------------------------------------

graph_builder.add_node(
    "semantic_query_synthesizer",
    semantic_query_synthesizer_node
)

graph_builder.add_node(
    "retrieval_agent",
    retrieval_agent_node
)

graph_builder.add_node(
    "reranker",
    reranker_node
)

graph_builder.add_node(
    "evidence_selector",
    evidence_selector_node
)

graph_builder.add_node(
    "coherent_rewriter",
    coherent_rewriter_node
)

graph_builder.add_node(
    "deduplicator",
    deduplication_node
)

graph_builder.add_node(
    "yaml_compiler",
    yaml_compiler_node
)


# ---------------------------------------------------
# FLOW
# ---------------------------------------------------

graph_builder.set_entry_point(
    "semantic_query_synthesizer"
)

graph_builder.add_edge(
    "semantic_query_synthesizer",
    "retrieval_agent"
)

graph_builder.add_edge(
    "retrieval_agent",
    "reranker"
)

graph_builder.add_edge(
    "reranker",
    "evidence_selector"
)

graph_builder.add_edge(
    "evidence_selector",
    "coherent_rewriter"
)

graph_builder.add_edge(
    "coherent_rewriter",
    "deduplicator"
)

graph_builder.add_edge(
    "deduplicator",
    "yaml_compiler"
)

graph_builder.add_edge(
    "yaml_compiler",
    END
)


graph = graph_builder.compile()