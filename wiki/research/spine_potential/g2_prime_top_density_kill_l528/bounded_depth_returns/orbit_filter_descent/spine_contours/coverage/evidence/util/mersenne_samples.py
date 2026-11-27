"""Literal Mersenne and matched-residue tests, with complete envelopes.

Every reported envelope uses a complete orbit down to its checked periodic
tail.  Statistics of convergent integers assert nothing about a divergent
integer.  Fixed-precision exponent distributions are checked independently.
"""

import random
from collections import Counter


def T(x, sign=1):
    return (3 * x + sign) // 2 if x & 1 else x // 2


def v2(x):
    if not x > 0:
        raise RuntimeError("x > 0")
    return (x & -x).bit_length() - 1


def orbit_stats(n, cap=200000):
    x, steps, maxbits = (n, 0, n.bit_length())
    depths = []
    while x != 1:
        if steps >= cap:
            return {"capped": True, "steps": steps}
        depths.append(v2(x + 1))
        x = T(x)
        maxbits = max(maxbits, x.bit_length())
        steps += 1
    e = 3
    small = 0
    for d in reversed(depths):
        e = max(3 * d, e - 2)
        small += e <= 6
    return {
        "capped": False,
        "steps": steps,
        "initial_envelope": e,
        "max_depth": max(depths, default=1),
        "maxbits": maxbits,
        "shallow_envelopes": small,
    }


def family_cycle(sign, d):
    x = 2**d - sign
    seen, values = ({}, [])
    while x not in seen:
        seen[x] = len(values)
        values.append(x)
        x = T(x, sign)
        if not len(values) < 200000:
            raise RuntimeError("len(values) < 200000")
    return (min(values[seen[x] :]), len(values) - seen[x])


def main(maxd):
    rnd = random.Random(4500528)
    uniform = []
    for L in range(3, 16):
        residues = [(pow(3, d, 2**L) - 1) % 2**L for d in range(1, 2 ** (L - 2), 2)]
        if not len(set(residues)) == 2 ** (L - 3):
            raise RuntimeError("len(set(residues)) == 2 ** (L - 3)")
        if not set(residues) == set(range(2, 2**L, 8)):
            raise RuntimeError("set(residues) == set(range(2, 2 ** L, 8))")
        uniform.append({"L": L, "count": len(residues), "residue_mod_8": 2})
    rows = []
    for d in range(1, maxd + 1, 2):
        n = 3**d - 1
        bits = n.bit_length()
        r = rnd.getrandbits(bits - 1) | 1 << bits - 1
        r = r & ~7 | 2 if bits >= 4 else n
        rows.append({"d": d, "mersenne": orbit_stats(n), "random": orbit_stats(r)})
    controls = [
        {"d": d, "plus": family_cycle(1, d), "minus": family_cycle(-1, d)}
        for d in range(1, 61)
    ]

    def summary(key):
        rr = [r[key] for r in rows]
        if any(r["capped"] for r in rr):
            raise RuntimeError("not any((r['capped'] for r in rr))")
        return {
            "count": len(rr),
            "initial_envelopes": dict(Counter(r["initial_envelope"] for r in rr)),
            "max_depth": max(r["max_depth"] for r in rr),
            "max_steps": max(r["steps"] for r in rr),
            "mean_steps": sum(r["steps"] for r in rr) / len(rr),
            "shallow_fraction": sum(r["shallow_envelopes"] for r in rr)
            / sum(r["steps"] for r in rr),
        }

    out = {
        "maxd": maxd,
        "exact_exponent_uniformity": uniform,
        "summaries": {key: summary(key) for key in ("mersenne", "random")},
        "controls": controls,
        "rows": rows,
    }
    return out
