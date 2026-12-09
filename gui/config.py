# "modules/config.py", licensed under the MIT license
# Copyright 2024-2026 NinjaCheetah & Contributors

import os
import json
import pathlib
import platform
from typing import Any


def get_config_file() -> pathlib.Path:
    if platform.system() == "Windows":
        config_dir = pathlib.Path(os.environ.get("APPDATA"), "teal.rpc")
    elif platform.system() == "Darwin":
        config_dir = pathlib.Path(
            os.environ["HOME"], "Library", "Application Support", "teal.rpc"
        )
    else:
        if os.environ.get("XDG_CONFIG_HOME"):
            config_dir = pathlib.Path(os.environ.get("XDG_CONFIG_HOME"), "teal.rpc")
        else:
            config_dir = pathlib.Path(os.environ["HOME"], ".config", "teal.rpc")
    config_dir.mkdir(exist_ok=True, parents=True)
    return config_dir.joinpath("config.json")


def save_config(config_data: dict) -> None:
    config_file = get_config_file()
    print(f"writing data: {config_data}")
    config_file.write_text(json.dumps(config_data, indent=4))


def read_config() -> dict[str, Any]:
    config_file = get_config_file()
    config = json.loads(config_file.read_text())
    return config
