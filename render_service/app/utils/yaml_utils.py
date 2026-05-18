import yaml

from pathlib import Path



def load_yaml_file(
    path: Path
):

    with open(path, "r") as file:

        return yaml.safe_load(file)



def write_yaml_file(
    path: Path,
    data
):

    with open(path, "w") as file:

        yaml.dump(
            data,
            file,
            sort_keys=False,
            allow_unicode=True
        )