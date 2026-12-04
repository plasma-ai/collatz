"""Shared durable paths and optimization-independent evidence checks."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / 'output'
OUTPUT.mkdir(exist_ok=True)
FIXTURES = HERE.parents[2] / 'evidence/assets/fixtures.json'


def need(condition, description):
    if not condition:
        raise ArithmeticError(description)
