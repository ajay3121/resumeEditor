from generation_service.app.graph.graph import graph


initial_state = {

    "required_skills":
        """
        4+ years hands on experience with Java, J2EE and related frameworks and technologies (Spring, Restful services, Spring Boot, Spring JPA, Spring Security, MVC etc.).

        1+ years of experience with designing and building microservices based distributed systems in serverless environment (containers platforms).

        1+ years of experience in Active MQ or other related JMS providers.

        Experience with Performance tuning, Thread dump analysis and code refactoring.

        Experience in different database technologies (RDBMS, NoSQL).

        Experience in Containerization, cloud platforms, CI/CD pipelines, and AWS services like S3, EKS, EC2.

        Knowledge of GenAI Platforms and tech stacks.

        Distributed systems programming.

        Hands on experience with Redis search.

        Hands on experience in Python.

        Hands on experience in Vaadin/React Framework.
        """,

    "responsibilities":
        """
        Design, develop and maintain functionalities to create new solutions on the platform.

        Be responsible for implementation of new features and iterations of your project.

        Implement security measures and compliance standards to protect sensitive data and ensure adherence to industry regulations.

        Ensure the use of standards, governance and best practices in the industry to deliver high quality scalable solutions.

        Be technically deep and able to write high quality code using industry best practices.

        Maintain comprehensive documentation of platform, processes and procedures for reference and knowledge sharing.
        """,

    "yoe": 2,

    "domain": "backend",

    "semantic_targets": [],

    "retrieved_evidence": [],

    "ranked_evidence": [],

    "selected_evidence": [],

    "generated_bullets": [],

    "final_bullets": [],

    "rendercv_yaml": ""
}


result = graph.invoke(initial_state)

print(result["rendercv_yaml"])