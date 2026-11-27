"""Use the retained native grammar, including its exact low-debt cases."""

from util.order_grammar import GO, edges

EDGES = {p: {a: q for (pp, a), q in GO.items() if pp == p} for p in range(4)}


def step(state):
    for target, a, b in edges(state):
        yield a, b, target


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)
