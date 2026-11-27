"""Exact integer-valued normalization of selected mixed-lag minors.

For each row window, unfold the cyclic word from a declared cut at its
first row. All entries are dyadic affine functions of that one seed.
Multiply rows only by powers of two to form an integer-coefficient
polynomial P of degree <= sum of column degrees. Its non-2/3 fixed
divisor is gcd(core6(P(0)),...,core6(P(d))). Division by this gcd
is valid on every integer seed, by Newton finite differences. Powers of
two used for row clearing have norm one; no Vandermonde index is removed.
"""

from fractions import Fraction as F
from math import gcd
from arithmetic import cycle, N
from minor_windows import L2171, bareiss, windows, FAMILIES
import json
import sys

P3 = [3**2**j for j in range(16)]


def fast_core(n):
    n = abs(n)
    if not n:
        return 0
    n //= n & -n
    if n % 3:
        return n
    for p in reversed(P3):
        if n % p == 0:
            n //= p
    if not n % 3:
        raise RuntimeError("exact evidence obligation failed")
    return n


def affine(w, cut, length, mult=3, offset=1):
    out = [(1, 0, 0)]
    for j in range(length):
        u, v, E = out[-1]
        out.append((mult * u, mult * v + offset * (1 << E), E + w[(cut + j) % len(w)]))
    return out


def fixed_divisor(w, rows, cols, mult=3, offset=1):
    K = len(w)
    cut = rows[0]
    rpos = [(r - cut) % K for r in rows]
    maxlag = max((max(col, default=0) for col in cols), default=0)
    ab = affine(w, cut, max(rpos) + maxlag, mult, offset)
    degree = sum(map(len, cols))
    entries = []
    for r in rpos:
        row = []
        denominators = [sum((ab[r + lag][2] for lag in col)) for col in cols]
        rowclear = max(denominators)
        for col, e in zip(cols, denominators):
            row.append(
                ([(ab[r + lag][0], ab[r + lag][1]) for lag in col], rowclear - e)
            )
        entries.append(row)

    def evaluate(seed):
        mat = []
        for row in entries:
            rr = []
            for factors, power in row:
                z = 1 << power
                for a, b in factors:
                    z *= a * seed + b
                rr.append(z)
            mat.append(rr)
        return bareiss(mat)

    div = 0
    evaluations = []
    for seed in range(degree + 1):
        z = evaluate(seed)
        evaluations.append(z)
        div = gcd(div, fast_core(z))
        if div == 1:
            break
    if div > 1:
        for seed in (-2, -1, degree + 1, degree + 7):
            if not evaluate(seed) % div == 0:
                raise RuntimeError("exact evidence obligation failed")
    return (div, cut, max(rpos) + maxlag, len(evaluations))


def run(w, name, kinds=("cyc", "val", "ctx"), fams=FAMILIES, mult=3, offset=1):
    D, _, x = cycle(w, mult, offset)
    q = x[0].denominator
    ns = [int(t * q) for t in x]
    K = len(w)
    for family, cols in fams.items():
        d = sum(map(len, cols))
        for kind in kinds:
            ws = windows(w, len(cols), x, kind)
            cnt = nz = improved = success = 0
            best = None
            largest = 1
            seen = set()
            for rows in ws:
                key = tuple(sorted(rows))
                if key in seen:
                    continue
                seen.add(key)
                cnt += 1
                mat = []
                for r in rows:
                    rr = []
                    for col in cols:
                        z = 1
                        for lag in col:
                            z *= ns[(r + lag) % K]
                        rr.append(z)
                    mat.append(rr)
                det = bareiss(mat)
                if not det:
                    continue
                nz += 1
                raw = F(fast_core(det), q**d)
                div, cut, pathlen, evals = fixed_divisor(w, rows, cols, mult, offset)
                if not div > 0:
                    raise RuntimeError("exact evidence obligation failed")
                val = raw / div
                improved += div > 1
                success += val < 1
                largest = max(largest, div)
                if best is None or val < best[0]:
                    best = (val, raw, div, rows, cut, pathlen, evals)
                if q == 1:
                    if not val >= 1:
                        raise RuntimeError("exact evidence obligation failed")
            print(
                json.dumps(
                    dict(
                        name=name,
                        family=family,
                        window=kind,
                        count=cnt,
                        nonzero=nz,
                        improved=improved,
                        success=success,
                        largest_divisor=largest,
                        best=best,
                    ),
                    default=str,
                ),
                flush=True,
            )


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "controls":
        for name, w, m, c in [
            ("19/5", [1, 1, 3], 3, 1),
            ("minus17", [1, 1, 1, 2, 1, 1, 4], 3, -1),
            ("five13", [1, 1, 5], 5, 1),
            ("five17", [1, 3, 3], 5, 1),
            ("negative17", [1, 1, 1, 2, 1, 1, 4], 3, 1),
            ("offset5", [1, 1, 3], 3, 5),
        ]:
            run(w, name, ("cyc",), mult=m, offset=c)
    else:
        fams = {k: c for k, c in FAMILIES.items() if k.startswith(("T", "B", "V", "C"))}
        run(L2171, "L2171", fams=fams)
