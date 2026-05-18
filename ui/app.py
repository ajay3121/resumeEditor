import streamlit as st

from pathlib import Path

from orchestrator.app.pipelines.resume_pipeline import (
    ResumePipeline
)


st.set_page_config(
    page_title="AI Resume Generator",
    layout="wide"
)


pipeline = ResumePipeline()


st.title(
    "AI Resume Generation Platform"
)


# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------

with st.sidebar:

    st.header("Candidate Context")

    yoe = st.number_input(
        "Years of Experience",
        min_value=0,
        max_value=20,
        value=2
    )

    domain = st.text_input(
        "Engineering Domain",
        value="Backend Engineering"
    )

    uploaded_yaml = st.file_uploader(
        "Upload RenderCV YAML",
        type=["yaml", "yml"]
    )


# ---------------------------------------------------
# MAIN INPUTS
# ---------------------------------------------------

left_col, right_col = st.columns(2)


with left_col:

    responsibilities = st.text_area(
        "Responsibilities",
        height=350,
        placeholder="Paste JD responsibilities here..."
    )


with right_col:

    required_skills = st.text_area(
        "Required Skills",
        height=350,
        placeholder="Paste required skills here..."
    )


# ---------------------------------------------------
# GENERATE BUTTON
# ---------------------------------------------------

if st.button(
    "Generate Resume",
    use_container_width=True
):

    if uploaded_yaml is None:

        st.error(
            "Please upload a RenderCV YAML file."
        )

        st.stop()

    if not responsibilities.strip():

        st.error(
            "Responsibilities cannot be empty."
        )

        st.stop()

    if not required_skills.strip():

        st.error(
            "Required skills cannot be empty."
        )

        st.stop()


    # ---------------------------------------------------
    # SAVE UPLOADED YAML
    # ---------------------------------------------------

    uploaded_yaml_path = Path(
        "render_service/user_resumes/uploaded_resume.yaml"
    )

    uploaded_yaml_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(uploaded_yaml_path, "wb") as file:

        file.write(
            uploaded_yaml.getbuffer()
        )


    # ---------------------------------------------------
    # PIPELINE EXECUTION
    # ---------------------------------------------------

    with st.spinner(
        "Generating ATS-optimized resume..."
    ):

        result = pipeline.run(
            responsibilities=responsibilities,

            required_skills=required_skills,

            yoe=yoe,

            domain=domain,

            user_resume_yaml_path=
                uploaded_yaml_path,

            output_filename=
                "generated_resume.yaml"
        )


    generation_result = result[
        "generation_result"
    ]

    render_result = result[
        "render_result"
    ]


    # ---------------------------------------------------
    # OUTPUTS
    # ---------------------------------------------------

    st.success(
        "Resume generated successfully."
    )


    st.subheader(
        "Generated Experience YAML"
    )

    st.code(
        generation_result[
            "experience_yaml"
        ],
        language="yaml"
    )


    pdf_path = render_result[
        "pdf_path"
    ]


    with open(pdf_path, "rb") as pdf_file:

        st.download_button(
            label="Download Resume PDF",
            data=pdf_file,
            file_name="generated_resume.pdf",
            mime="application/pdf",
            use_container_width=True
        )