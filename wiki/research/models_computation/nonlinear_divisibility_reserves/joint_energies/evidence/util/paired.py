"""Finite exact terminal-state cover for every literal native unit edge.

Long division reads the canonical ternary source and its floor-half together.
An odd native target appends digit 2 to the floor-half's ternary word.
No independent state realizability is assumed. The cover omits energy and
height constraints; it is one component of a future global payment domain.
"""

from __future__ import annotations

import json
from pathlib import Path

from util import dominance as cd

HERE = Path(__file__).resolve().parent


def check():
    table = cd.model.transition_table()

    def extend(state, d):
        a, b, c, started = state
        t = 3 * c + d
        e = t // 2
        return (
            table[a][d],
            table[b][e] if started or e else b,
            t % 2,
            started or e != 0,
        )

    initial = (0, 0, 0, False)
    states = []
    index = {}
    representatives = []
    pairs = {0: {}, 1: {}}

    def add(state, n, d):
        if state not in index:
            cd.require(
                len(states) < 1000000, "finite resource cap, not a completion claim"
            )
            index[state] = len(states)
            states.append(state)
            representatives.append(n)
        a, b, c, started = state
        if d and started:
            target = table[b][2] if c else b
            pairs[c].setdefault((a, target), n)

    for d in (1, 2):
        add(extend(initial, d), d, d)
    for i, state in enumerate(states):
        n = representatives[i]
        for d in (0, 1, 2):
            add(extend(state, d), 3 * n + d, d)
        if (i + 1) % 100000 == 0:
            print(
                json.dumps({"processed": i + 1, "discovered": len(states)}), flush=True
            )
    # Every discovered state has an actual canonical representative. Closure
    # and initialization prove by induction that the finite graph covers all.
    for state, n in zip(states, representatives):
        a, b, c, started = state
        cd.require(
            cd.model.observations(n)[0][0] == a and n % 2 == c,
            "literal source state and remainder",
        )
        cd.require(
            started == (n > 1), "the quotient leading-zero flag is the halt guard"
        )
        if started:
            cd.require(
                cd.model.observations(n // 2)[0][0] == b, "literal floor-half state"
            )
        for d in (0, 1, 2):
            cd.require(extend(state, d) in index, "complete transition closure")
    for c, group in pairs.items():
        for (a, b), n in group.items():
            cd.require(
                n > 1 and n % 3 and n % 2 == c, "unit halt parity representative"
            )
            cd.require(
                cd.model.observations(n)[0][0] == a, "paired source representative"
            )
            cd.require(
                cd.model.observations(cd.model.step(n))[0][0] == b,
                "paired target representative",
            )
    cd.require(
        len(states) == 717067 and len(pairs[0]) == 213810 and len(pairs[1]) == 182305,
        "the exact stated closure and accepted-pair sizes",
    )
    max_height = max(n.bit_length() for n in representatives)
    cd.require(max_height == 141, "the stated representative height bound")
    return {
        "closed_states": len(states),
        "even_pairs": len(pairs[0]),
        "odd_pairs": len(pairs[1]),
        "max_representative_height": max_height,
    }
