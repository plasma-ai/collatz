"""Exact finite checks for the unrestricted 110 zero-shadow optimum.

The all-parameter proof is in the owning contact-accounting and shadow-quota proofs. The finite routine below independently
enumerates all inverse words until the binary denominator is exhausted, then
closes the remaining integer ancestry using positivity and the stated small
ordinary orbits. It does not impose a maximum number of later even inverses.
"""

import json
from fractions import Fraction as F
from pathlib import Path

from checks import need
from press_inverse import ar, run

OWNER = Path(__file__).resolve().parents[1]
HERE = OWNER / "output"


def full_shadow(word):
    L, A, C = ar.data(word)
    P = F(3**A, 2**L)
    states = {C: (0, "")}
    best = F(1)
    best_word = ""
    for d in range(L, 0, -1):
        new = {}
        for z, (a, w) in states.items():
            successors = [(z, a, "0" + w)]
            if (z - 2 ** (d - 1)) % 3 == 0:
                successors.append(((z - 2 ** (d - 1)) // 3, a + 1, "1" + w))
            for zz, aa, ww in successors:
                if zz not in new or aa > new[zz][0]:
                    new[zz] = (aa, ww)
                g = F(3**aa, 2 ** (L - d + 1))
                if g > best:
                    best, best_word = (g, ww)
        states = new
    negatives = {
        str(c): {"odds": a, "word": w} for c, (a, w) in states.items() if c < 0
    }
    unbounded = any(
        (
            c in states
            for c in (
                -1,
                -5,
                -7,
                -10,
                -17,
                -25,
                -37,
                -55,
                -82,
                -41,
                -61,
                -91,
                -136,
                -68,
                -34,
            )
        )
    )
    complete = not any((c < 0 and c % 3 for c in states))
    positive_bound = (C - 1) // 3**A
    need(positive_bound <= 4, "press_shadow: positive_bound <= 4")
    for b in range(1, positive_bound + 1):
        c = b
        prefix = ""
        prefix_P = F(1)
        visited = {}
        while c not in visited:
            visited[c] = prefix_P
            if c in states:
                a, V = states[c]
                g = prefix_P * F(3**a, 2**L)
                if g > best:
                    best, best_word = (g, prefix + V)
            bit = c % 2
            prefix += str(bit)
            c = (3 * c + 1) // 2 if bit else c // 2
            prefix_P *= F(3 if bit else 1, 2)
        need(prefix_P < visited[c], "press_shadow: prefix_P < visited[c]")
    if best_word:
        lv, av, cv = ar.data(best_word)
        ancestor = (F(C, 2**L) * 2**lv - cv) / 3**av
        need(
            ancestor.denominator & ancestor.denominator - 1 == 0,
            "press_shadow: ancestor.denominator & ancestor.denominator - 1 == 0",
        )
    return {
        "word": word,
        "price": str(P),
        "integer_states": len(states),
        "minimum_integer": min(states),
        "negative_endpoints": negatives,
        "positive_ancestor_cutoff": positive_bound,
        "all_lengths_closed": complete,
        "unbounded_via_known_negative_cycle": unbounded,
        "maximum": str(best) if complete else None,
        "ratio": str(best / P) if complete else None,
        "best_finite_word": best_word,
    }


if __name__ == "__main__":
    need(F(27, 26) ** 3 < F(9, 8), "press_shadow: F(27, 26) ** 3 < F(9, 8)")
    need(F(21, 20) ** 3 < F(9, 8) ** 2, "press_shadow: F(21, 20) ** 3 < F(9, 8) ** 2")
    states = {(5, 0)}
    native_count = 0
    for L in range(19):
        for u, a in states:
            need(
                u >= 5 and u**3 * 3 ** (3 * a) <= 125 * 3 ** (2 * L),
                "press_shadow: u >= 5 and u ** 3 * 3 ** (3 * a) <= 125 * 3 ** (2 * L)",
            )
            native_count += 1
        nxt = set()
        for u, a in states:
            nxt.add((2 * u, a))
            if (2 * u + 1) % 3 == 0:
                nxt.add(((2 * u + 1) // 3, a + 1))
        states = nxt
    periodic = []
    for t in range(1, 31):
        W = ("110" * 10)[:t]
        result = full_shadow(W)
        need(
            result["all_lengths_closed"] and F(result["ratio"]) == 1,
            "press_shadow: result['all_lengths_closed'] and F(result['ratio']) == 1",
        )
        periodic.append(result)
    departures = []
    for r in range(1, 13):
        row = full_shadow("110" * r + "0")
        if 2 <= r <= 9:
            need(
                row["all_lengths_closed"] and F(row["maximum"]) == F(3, 2),
                "press_shadow: row['all_lengths_closed'] and F(row['maximum']) == F(3, 2)",
            )
        if r >= 10:
            need(
                row["all_lengths_closed"] and F(row["ratio"]) == 1,
                "press_shadow: row['all_lengths_closed'] and F(row['ratio']) == 1",
            )
        departures.append(row)
        print(
            json.dumps(
                {
                    k: v
                    for k, v in row.items()
                    if k not in ("word", "best_finite_word", "negative_endpoints")
                }
            ),
            flush=True,
        )
    escape = full_shadow("111100")
    need(
        escape["unbounded_via_known_negative_cycle"],
        "press_shadow: escape['unbounded_via_known_negative_cycle']",
    )
    V = "011101"
    need(ar.data(V) == (6, 4, 146), "press_shadow: ar.data(V) == (6, 4, 146)")
    need(F(-81 + 146, 64) == F(65, 64), "press_shadow: F(-81 + 146, 64) == F(65, 64)")
    n, m = (15, 9)
    need(
        run(n, "111100") == run(m, "1" + V) == 20,
        "press_shadow: run(n, '111100') == run(m, '1' + V) == 20",
    )
    controls = {}
    for q, s in ((3, 1), (3, -1), (5, 1)):
        l, a, c = ar.data("111100", q=q, sign=s)
        ll, aa, cc = ar.data("1" + V, q=q, sign=s)
        controls[f"{q},{s}"] = (q**a * n + c) * 2 ** (ll - l) - (q**aa * m + cc)
    need(
        controls == {"3,1": 0, "3,-1": 486, "5,1": -10438},
        "press_shadow: controls == {'3,1': 0, '3,-1': 486, '5,1': -10438}",
    )
    result = {
        "native_basin_checks": native_count,
        "periodic_prefixes": periodic,
        "single_even_departures": departures,
        "escape_word": escape,
        "escape_controls": controls,
    }
    (HERE / "press_shadow.json").write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            {
                "native_basin_checks": native_count,
                "periodic_prefixes": len(periodic),
                "escape_controls": controls,
            }
        ),
        flush=True,
    )
