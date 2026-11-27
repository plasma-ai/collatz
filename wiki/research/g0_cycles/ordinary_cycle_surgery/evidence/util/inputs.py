"""Exact source words and accepted witnesses; all paths are owner-relative."""

import json
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"


def load_asset(name):
    return json.loads((ASSETS / name).read_text())


FIXTURES = {name: tuple(word) for name, word in load_asset("sources.json").items()}
