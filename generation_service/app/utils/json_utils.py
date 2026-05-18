import json


def parse_llm_json(
    content: str
):

    content = content.strip()

    # -----------------------------------------------------
    # REMOVE MARKDOWN JSON FENCES
    # -----------------------------------------------------

    if content.startswith("```json"):

        content = content.replace(
            "```json",
            "",
            1
        )

    elif content.startswith("```"):

        content = content.replace(
            "```",
            "",
            1
        )

    if content.endswith("```"):

        content = content.rsplit(
            "```",
            1
        )[0]

    content = content.strip()

    return json.loads(content)