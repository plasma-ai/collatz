"""Closure-compatible canonical-cut fixed divisors of selected minors.

Every distinct cyclic label is represented in [cut, cut+K).  This differs
from an open row+lag unfolding when a lag crosses the chosen seam.
For multiplier 3, only cuts after used phases need to be considered:
between these cuts, the change of seed is invertible modulo every p>3.
"""

from fractions import Fraction as F
from math import gcd, lcm
import json
import random
import sys
from arithmetic import cycle, det
from minor_windows import L2171, FAMILIES, windows, bareiss
from fixed_divisors import affine, fast_core, fixed_divisor


def phase_set(K, rows, cols):
    return sorted({(r + lag) % K for r in rows for col in cols for lag in col})


def canonical_data(w, rows, cols, cut, mult=3, offset=1):
    K = len(w)
    phases = phase_set(K, rows, cols)
    pos = {j: (j - cut) % K for j in phases}
    ab = affine(w, cut, max(pos.values(), default=0), mult, offset)
    entries = []
    power = 0
    for r in rows:
        denoms = [sum((ab[pos[(r + lag) % K]][2] for lag in col)) for col in cols]
        rowclear = max(denoms)
        power += rowclear
        row = []
        for col, denom in zip(cols, denoms):
            row.append(
                (
                    [
                        (ab[pos[(r + lag) % K]][0], ab[pos[(r + lag) % K]][1])
                        for lag in col
                    ],
                    rowclear - denom,
                )
            )
        entries.append(row)

    def evaluate(seed):
        mat = []
        for row in entries:
            vals = []
            for factors, b in row:
                z = 1 << b
                for u, v in factors:
                    z *= u * seed + v
                vals.append(z)
            mat.append(vals)
        return (
            det([[F(v) for v in row] for row in mat])
            if isinstance(seed, F)
            else bareiss(mat)
        )

    return (evaluate, power)


def canonical_divisor(w, rows, cols, cut, mult=3, offset=1):
    evaluate, power = canonical_data(w, rows, cols, cut, mult, offset)
    degree = sum(map(len, cols))
    g = 0
    for seed in range(degree + 1):
        g = gcd(g, fast_core(evaluate(seed)))
        if g == 1:
            break
    if g > 1:
        for seed in (-1, degree + 1):
            if evaluate(seed) % g:
                raise RuntimeError("fixed divisor failed")
    return (g, power)


def all_cuts(w, rows, cols, mult=3, offset=1, check=False):
    K = len(w)
    phases = phase_set(K, rows, cols)
    cuts = sorted({0, *((j + 1) % K for j in phases)}) if mult == 3 else list(range(K))
    divisors = {c: canonical_divisor(w, rows, cols, c, mult, offset)[0] for c in cuts}
    if check:
        full = {
            c: canonical_divisor(w, rows, cols, c, mult, offset)[0] for c in range(K)
        }
        if lcm(*full.values()) != lcm(*divisors.values()):
            raise RuntimeError("cut reduction failed")
        if mult == 3:
            for c in range(K):
                if c not in phases and full[c] != full[(c + 1) % K]:
                    raise RuntimeError("unused-phase invariance failed")
    return (lcm(*divisors.values()), divisors)


def det_num(ns, rows, cols):
    K = len(ns)
    mat = []
    for r in rows:
        vals = []
        for col in cols:
            z = 1
            for lag in col:
                z *= ns[(r + lag) % K]
            vals.append(z)
        mat.append(vals)
    return bareiss(mat)


def run(w, name, mult=3, offset=1, kinds=("cyc", "val", "ctx"), fams=None):
    if fams is None:
        fams = {k: v for k, v in FAMILIES.items() if k.startswith(("T", "B", "V", "C"))}
    _, _, x = cycle(w, mult, offset)
    q = x[0].denominator
    ns = [int(z * q) for z in x]
    for fname, cols in fams.items():
        degree = sum(map(len, cols))
        for kind in kinds:
            cnt = nz = improved = success = 0
            best = None
            largest = 1
            seen = set()
            for rows in windows(w, len(cols), x, kind):
                key = tuple(sorted(rows))
                if key in seen:
                    continue
                seen.add(key)
                cnt += 1
                z = det_num(ns, rows, cols)
                if not z:
                    continue
                nz += 1
                G, ds = all_cuts(w, rows, cols, mult, offset)
                if G == 0:
                    raise RuntimeError("nonzero determinant, zero polynomial")
                old, *_ = fixed_divisor(w, rows, cols, mult, offset)
                raw = F(fast_core(z), q**degree)
                value = raw / G
                improved += G > old
                success += value < 1
                largest = max(largest, G)
                if q == 1 and value < 1:
                    raise RuntimeError("ordinary floor failed")
                if best is None or value < best[0]:
                    best = (value, raw, G, old, rows, ds)
            print(
                json.dumps(
                    dict(
                        name=name,
                        family=fname,
                        window=kind,
                        count=cnt,
                        nonzero=nz,
                        improved_over_open=improved,
                        success=success,
                        largest_lcm=largest,
                        best=best,
                    ),
                    default=str,
                ),
                flush=True,
            )


def checks():
    cases = [
        ([1, 1, 3], 3, 1),
        ([1, 1, 3], 3, 5),
        ([1, 1, 1, 2, 1, 1, 4], 3, -1),
        ([1, 1, 1, 2, 1, 1, 4], 3, 1),
        ([1, 1, 5], 5, 1),
        ([1, 3, 3], 5, 1),
    ]
    rng = random.Random(283736)
    cases += [(L2171, 3, 1)]
    count = 0
    for w, m, c in cases:
        _, _, x = cycle(w, m, c)
        q = x[0].denominator
        ns = [int(z * q) for z in x]
        for cols in (
            [(), (0,)],
            [(), (0,), (1,)],
            [(), (0,), (3,)],
            [(), (0,), (2,), (0, 2)],
        ):
            if len(cols) > len(w):
                continue
            for _ in range(3):
                rows = rng.sample(range(len(w)), len(cols))
                G, ds = all_cuts(w, rows, cols, m, c, check=True)
                theta = F(det_num(ns, rows, cols), q ** sum(map(len, cols)))
                for cut in ds:
                    ev, pow2 = canonical_data(w, rows, cols, cut, m, c)
                    if ev(x[cut]) != theta * (1 << pow2):
                        raise RuntimeError(
                            (
                                "evaluation mismatch",
                                w,
                                m,
                                c,
                                rows,
                                cols,
                                cut,
                                ev(x[cut]),
                                theta * (1 << pow2),
                            )
                        )
                if (
                    theta
                    and q == 1
                    and (
                        F(fast_core(theta.numerator), fast_core(theta.denominator)) / G
                        < 1
                    )
                ):
                    raise RuntimeError("integer floor failed")
                count += 1
    print(json.dumps(dict(checks="all passed", count=count)), flush=True)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode == "checks":
        checks()
    elif mode == "controls":
        fams = {k: v for k, v in FAMILIES.items() if k.startswith(("T", "B", "V", "C"))}
        fams["gap"] = [(), (0,)]
        for w, name, m, c in [
            ([1, 1, 3], "19/5", 3, 1),
            ([1, 3], "5/7", 3, 1),
            ([1, 1, 3], "offset5", 3, 5),
            ([1, 3], "offset7", 3, 7),
            ([1, 2], "minus5", 3, -1),
            ([1, 1, 1, 2, 1, 1, 4], "minus17", 3, -1),
            ([1, 2], "negative5", 3, 1),
            ([1, 1, 1, 2, 1, 1, 4], "negative17", 3, 1),
            ([1, 1, 5], "five13", 5, 1),
            ([1, 3, 3], "five17", 5, 1),
        ]:
            run(w, name, m, c, ("cyc",), fams)
    else:
        run(L2171, "L2171")
