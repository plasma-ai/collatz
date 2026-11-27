"""Finite fitting test of complete mixed min/max digit maps.

Positive weights give properness. Finite constraints do not give canonical
weakness. Every reported model is checked on actual integer comparison rows;
UNSAT is only for the explicitly bounded parameter box and imposed rows.
"""

import time
from fractions import Fraction
import z3


def check(p, message):
    if not p:
        raise RuntimeError(message)


def orbit_segment(start, end):
    out = [start]
    while out[-1] != end:
        n = out[-1]
        out.append((3 * n + 1) // 2 if n % 2 else n // 2)
        check(len(out) < 1000, "retained control is an actual finite segment")
    return out


CONTROLS = [orbit_segment(a, b) for a, b in ((3, 5), (27, 445), (41, 167))]


def run(d, bound, timeout, rounds=5, real=False, pattern=None, initial_limit=130):
    solver = z3.Solver()
    solver.set(timeout=timeout, random_seed=5344)
    scalar = z3.Real if real else z3.Int
    alpha = [scalar(f"alpha_{i}") for i in range(d)]
    solver.add(alpha[0] == 0)
    if bound is not None:
        for a in alpha:
            solver.add(a >= -2 * bound, a <= 2 * bound)
    weights = [
        [[scalar(f"w_{b}_{i}_{j}") for j in range(d)] for i in range(d)] for b in (0, 1)
    ]
    kinds = [[z3.Bool(f"max_{b}_{i}") for i in range(d)] for b in (0, 1)]
    for rows in weights:
        for row in rows:
            for w in row:
                solver.add(w >= 1)
                if bound is not None:
                    solver.add(w <= bound)
    if pattern is not None:
        for bit in (0, 1):
            for i in range(d):
                solver.add(kinds[bit][i] == pattern[bit][i])

    def expr(row, bit, i):
        terms = [row[j] + weights[bit][i][j] for j in range(d)]
        lo = hi = terms[0]
        for t in terms[1:]:
            lo = z3.If(t < lo, t, lo)
            hi = z3.If(t > hi, t, hi)
        return z3.If(kinds[bit][i], hi, lo)

    rows = {1: alpha}

    def row(n):
        if n not in rows:
            prev = row(n // 2)
            rows[n] = [scalar(f"x_{n}_{i}") for i in range(d)]
            solver.add(*[rows[n][i] == expr(prev, n % 2, i) for i in range(d)])
        return rows[n]

    imposed = set()

    def impose(n):
        if n > 1 and n not in imposed:
            imposed.add(n)
            dest = (3 * n + 1) // 2 if n % 2 else n // 2
            solver.add(row(n)[0] >= row(dest)[0])

    for n in range(2, initial_limit):
        impose(n)
    for segment in CONTROLS:
        for n in segment[:-1]:
            impose(n)
    records = []
    for round_no in range(rounds):
        start = time.monotonic()
        status = solver.check()
        rec = {
            "round": round_no,
            "status": str(status),
            "seconds": time.monotonic() - start,
            "imposed_comparisons": len(imposed),
        }
        if status == z3.unknown:
            rec["reason"] = solver.reason_unknown()
        if status != z3.sat:
            records.append(rec)
            break
        model = solver.model()

        def exact(expr):
            val = model.eval(expr, model_completion=True)
            return (
                Fraction(val.numerator_as_long(), val.denominator_as_long())
                if real
                else val.as_long()
            )

        aa = [exact(a) for a in alpha]
        ww = [[[exact(w) for w in rr] for rr in mat] for mat in weights]
        kk = [[z3.is_true(model.eval(k)) for k in r] for r in kinds]

        def apply(x, bit):
            return [
                (max if kk[bit][i] else min)((x[j] + ww[bit][i][j] for j in range(d)))
                for i in range(d)
            ]

        cache = {1: aa}

        def actual(n):
            if n not in cache:
                cache[n] = apply(actual(n // 2), n % 2)
            return cache[n]

        def joint(m):
            return [actual(m), actual(3 * m), actual(3 * m + 1), actual(3 * m + 2)]

        failures = []
        for n in range(2, 32769):
            dest = (3 * n + 1) // 2 if n % 2 else n // 2
            slack = actual(n)[0] - actual(dest)[0]
            if slack < 0:
                failures.append(
                    {"n": n, "image": dest, "slack": slack, "four_rows": joint(n // 2)}
                )
                if len(failures) >= 12:
                    break
        for n in imposed:
            dest = (3 * n + 1) // 2 if n % 2 else n // 2
            check(actual(n)[0] >= actual(dest)[0], "independent exact fit check")
        for m in (1, 2, 3, 13, 20, 222):
            a, b, c, dd = joint(m)
            check(
                joint(2 * m) == [apply(a, 0), apply(b, 0), apply(b, 1), apply(c, 0)],
                "even four-row recurrence",
            )
            check(
                joint(2 * m + 1)
                == [apply(a, 1), apply(c, 1), apply(dd, 0), apply(dd, 1)],
                "odd four-row recurrence",
            )
        rec.update(
            initial=aa,
            readout_coordinate=0,
            weights=ww,
            row_operations=[["max" if k else "min" for k in rr] for rr in kk],
            initial_four_rows=joint(1),
            failures=failures,
            controls=[
                {
                    "orbit": segment,
                    "values": [actual(n)[0] for n in segment],
                    "start_four_rows": joint(segment[0] // 2),
                }
                for segment in CONTROLS
            ],
        )
        records.append(rec)
        if not failures:
            break
        for failure in failures:
            impose(failure["n"])
    return {
        "dimension": d,
        "weight_interval": [1, bound],
        "initial_interval": [-2 * bound, 2 * bound] if bound is not None else None,
        "domain": "rational/real" if real else "integer",
        "pattern": pattern,
        "rounds": records,
    }
