def inject_experience_section(
    user_yaml,
    generated_experience_yaml
):

    generated_experience = (
        generated_experience_yaml[
            "experience"
        ]
    )

    user_yaml[
        "cv"
    ][
        "sections"
    ][
        "experience"
    ] = generated_experience

    return user_yaml