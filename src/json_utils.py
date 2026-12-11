import json
from pathlib import Path
from typing import Any


def load_json(fname: str) -> Any:
    with open(fname, encoding="utf8") as file:
        return json.load(file)


def save_json(data: Any, fname: str, indent: int = 4, sort_keys: bool = True) -> None:
    Path(fname).parent.mkdir(parents=False, exist_ok=True)

    with open(fname, "w", encoding="utf8") as file:
        json.dump(data, file, indent=indent, sort_keys=sort_keys)
