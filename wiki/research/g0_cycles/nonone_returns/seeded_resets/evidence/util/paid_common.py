"""Use the established native paired grammar for paid continuation checks."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evidence"))
from util.order_grammar import GO, edges

EDGES = {p: {a: q for (pp, a), q in GO.items() if pp == p} for p in range(4)}


def step(state):
    """Return left exponent, right exponent and target from the canonical core."""
    for target, left, right in edges(state):
        yield left, right, target
