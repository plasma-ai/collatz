"""Direct verification of the primitive guarded donor singleton.

The retained exact input replaces its discovery search. All 252 donor
choices are recomputed, together with the integer source rows."""

from __future__ import annotations

from . import donor_symmetry as p

from .core import require as need


def run(witness):
    e = tuple(witness["source"])
    need(len(e) == 17 and sum(e) == 27 and set(e) == {1, 2}, "guarded source domain")
    need(
        len({e[i:] + e[:i] for i in range(len(e))}) == len(e),
        "guarded source primitive",
    )
    found = p.exact_words(e)
    need(found is not None, "guarded complete donor enumeration available")
    delta, divisor, states = p.source(e)
    integer_states = [x * found["forcing"] for x in states]
    need(
        all(x.denominator == 1 and x > 0 and x.numerator % 2 for x in integer_states),
        "guarded positive odd integer phases",
    )
    integer_states = [int(x) for x in integer_states]
    need(integer_states == witness["integer_states"], "retained exact source phases")
    need(
        delta == witness["delta"]
        and divisor == witness["gcd"]
        and found["forcing"] == witness["forcing"],
        "retained source arithmetic",
    )
    need(
        all(
            3 * x + found["forcing"] == (1 << e[i]) * integer_states[(i + 1) % len(e)]
            for i, x in enumerate(integer_states)
        ),
        "complete native source rows",
    )
    need(min(states) > 88, "strong normalized minimum guard")
    need(
        found["choices"] == 252 and len(found["zeros"]) == 1,
        "all 252 donors admit exactly one word",
    )
    need(found["zeros"][0]["target"] == list(e), "unique donor is canonical")
    found["integer_states"] = integer_states
    return dict(singleton=found)
