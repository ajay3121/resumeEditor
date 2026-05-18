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


# =========================================================
# SAMPLE JD
# =========================================================

RESPONSIBILITIES = [

    "Support and foster a quality-first agile engineering culture built on collaboration, trust and knowledge sharing.",

    "Design, develop and maintain scalable backend platform functionalities and enterprise-grade software solutions.",

    "Understand framework internals, platform architecture and end-to-end project deliverables across backend systems.",

    "Write high-quality production-grade code using software engineering best practices, clean architecture principles and coding standards.",

    "Implement and iterate on backend features, platform enhancements and distributed service workflows.",

    "Implement application security measures, authentication mechanisms and compliance standards to protect sensitive enterprise data.",

    "Maintain technical documentation, engineering processes and operational procedures for knowledge sharing and maintainability.",

    "Ensure governance, engineering standards and scalable architecture best practices across backend platform development.",

    "Contribute to technical problem solving, system design discussions and backend engineering decision-making processes.",

    "Design and build microservices-based distributed backend systems using containerized deployment environments.",

    "Develop asynchronous messaging workflows using ActiveMQ, JMS providers and event-driven communication patterns.",

    "Optimize backend system performance through thread dump analysis, JVM tuning, query optimization and code refactoring.",

    "Build and deploy containerized backend applications using CI/CD pipelines and cloud-native deployment workflows.",

    "Work with AWS cloud services including EC2, S3 and EKS for backend infrastructure and deployment management.",

    "Collaborate within Agile and Scrum-based software development environments for iterative backend delivery."
]


REQUIRED_SKILLS = [

    "Java",

    "J2EE",

    "Spring Boot",

    "Spring Framework",

    "Spring JPA",

    "Spring Security",

    "REST APIs",

    "Microservices",

    "Distributed Systems",

    "Event Driven Architecture",

    "ActiveMQ",

    "JMS",

    "Kafka",

    "Backend Engineering",

    "System Design",

    "Data Structures and Algorithms",

    "PostgreSQL",

    "RDBMS",

    "NoSQL",

    "Redis",

    "Performance Optimization",

    "Thread Dump Analysis",

    "Code Refactoring",

    "Docker",

    "Containerization",

    "CI/CD",

    "AWS",

    "EC2",

    "EKS",

    "S3",

    "Git",

    "Azure DevOps",

    "Unit Testing",

    "Observability",

    "Application Security",

    "OAuth2",

    "JWT",

    "Cloud Native Architecture",

    "Agile",

    "Scrum",

    "GenAI Platforms"
]


# =========================================================
# INITIAL STATE
# =========================================================

initial_state: ResumeGenerationState = {

    "normalized_jd": {

        "responsibilities":
            RESPONSIBILITIES,

        "required_skills":
            REQUIRED_SKILLS
    },

    "yoe": 2,

    "domain": "backend",

    # -----------------------------------------------------
    # PIPELINE OUTPUTS
    # -----------------------------------------------------

    "semantic_targets": [],

    "retrieved_evidence": [],

    "ranked_evidence": [],

    "selected_evidence": [],

    "generated_bullets": [],

    "final_bullets": [],

    "experience_yaml": ""
}


# =========================================================
# EXECUTION
# =========================================================

def run_pipeline():

    state = initial_state

    print(
        "\n"
        + "=" * 120
    )

    print(
        "\nSTARTING RESUME GENERATION PIPELINE\n"
    )

    print(
        "=" * 120
    )

    # -----------------------------------------------------
    # 1. SEMANTIC QUERY SYNTHESIZER
    # -----------------------------------------------------

    state = semantic_query_synthesizer_node(
        state
    )

    # -----------------------------------------------------
    # 2. RETRIEVAL
    # -----------------------------------------------------

    state = retrieval_agent_node(
        state
    )

    # -----------------------------------------------------
    # 3. RERANKER
    # -----------------------------------------------------

    state = reranker_node(
        state
    )

    # -----------------------------------------------------
    # 4. EVIDENCE SELECTOR
    # -----------------------------------------------------

    state = evidence_selector_node(
        state
    )

    # -----------------------------------------------------
    # 5. COHERENT REWRITER
    # -----------------------------------------------------

    state = coherent_rewriter_node(
        state
    )

    # -----------------------------------------------------
    # 6. DEDUPLICATION
    # -----------------------------------------------------

    state = deduplication_node(
        state
    )

    # -----------------------------------------------------
    # 7. YAML COMPILER
    # -----------------------------------------------------

    state = yaml_compiler_node(
        state
    )

    print(
        "\n"
        + "=" * 120
    )

    print(
        "\nPIPELINE EXECUTION COMPLETED\n"
    )

    print(
        "=" * 120
    )

    print(
        "\nFINAL EXPERIENCE YAML\n"
    )

    print(
        state["experience_yaml"]
    )

    return state


# =========================================================
# ENTRYPOINT
# =========================================================

if __name__ == "__main__":

    run_pipeline()