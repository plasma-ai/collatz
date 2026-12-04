"""Shared exact-check and disposable-output support."""

import json
import os
from pathlib import Path
from tools import Checker

CHECKER = Checker(quiet=True)


def require(condition, name):
    if not CHECKER.check(name, bool(condition)):
        raise RuntimeError(name)


def write_output(name, value):
    output = Path(
        os.environ.get(
            'P5_KERNEL_OUTPUT', Path(__file__).resolve().parents[1] / 'output'
        )
    )
    output.mkdir(parents=True, exist_ok=True)
    (output / (name + '.json')).write_text(json.dumps(value, indent=2) + '\n')
