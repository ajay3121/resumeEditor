import yaml

from pathlib import Path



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