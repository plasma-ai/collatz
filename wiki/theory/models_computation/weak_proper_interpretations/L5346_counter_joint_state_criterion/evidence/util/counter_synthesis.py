"""Construction test with a separate length clock and signed counter costs.

L'=L+1, p_i'=max(0, min/max_j(p_j+w_bij)), with p_clock=0.
Readout L+p_0 is proper. The first zero-digit row is max and its self
weight is >=-1, which proves every even inequality for all counter states.
Odd weakness still needs an actual four-comparison-state invariant.
"""

from fractions import Fraction
import time
import z3
from .mixed_synthesis import CONTROLS, check


def solve(d, timeout, bound=None, drift=False, zero_drift=False):
    solver = z3.Solver()
    solver.set(timeout=timeout, random_seed=5345)
    initial = [z3.Real(f"p_init_{i}") for i in range(d)]
    weights = [
        [[z3.Real(f"cw_{bit}_{i}_{j}") for j in range(d + 1)] for i in range(d)]
        for bit in (0, 1)
    ]
    kinds = [[z3.Bool(f"cmax_{bit}_{i}") for i in range(d)] for bit in (0, 1)]
    solver.add(*[a >= 0 for a in initial], kinds[0][0], weights[0][0][1] >= -1)
    if drift:
        solver.add(kinds[1][0], weights[1][0][1] >= 1)
        solver.add(z3.Or(*[z3.Not(kinds[b][i]) for b in (0, 1) for i in range(1, d)]))
    if zero_drift:
        solver.add(weights[0][0][1] >= 1, z3.Not(kinds[1][0]))
    if bound is not None:
        solver.add(*[a <= bound for a in initial])
        for mat in weights:
            for row in mat:
                solver.add(*[z3.And(w >= -bound, w <= bound) for w in row])
    cache = {1: initial}

    def expr(prev, bit, i):
        terms = [p + w for p, w in zip([z3.RealVal(0)] + prev, weights[bit][i])]
        if zero_drift and bit == 1 and (i == 0):
            terms = terms[1:]
        lo = hi = terms[0]
        for t in terms[1:]:
            lo = z3.If(t < lo, t, lo)
            hi = z3.If(t > hi, t, hi)
        raw = z3.If(kinds[bit][i], hi, lo)
        return z3.If(raw > 0, raw, 0)

    def counters(n):
        if n not in cache:
            prev = counters(n // 2)
            cache[n] = [z3.Real(f"cp_{n}_{i}") for i in range(d)]
            solver.add(*[cache[n][i] == expr(prev, n % 2, i) for i in range(d)])
        return cache[n]

    def value(n):
        return n.bit_length() - 1 + counters(n)[0]

    comparisons = set()

    def impose(n):
        if n > 1 and n not in comparisons:
            comparisons.add(n)
            target = (3 * n + 1) // 2 if n % 2 else n // 2
            solver.add(value(n) >= value(target))

    for n in range(2, 34):
        impose(n)
    for segment in CONTROLS:
        for n in segment[:-1]:
            impose(n)
    rounds = []
    for index in range(3):
        start = time.monotonic()
        status = solver.check()
        rec = {
            "round": index,
            "status": str(status),
            "seconds": time.monotonic() - start,
            "comparisons": sorted(comparisons),
        }
        if status == z3.unknown:
            rec["reason"] = solver.reason_unknown()
        if status != z3.sat:
            rounds.append(rec)
            break
        model = solver.model()

        def rational(expr):
            v = model.eval(expr, model_completion=True)
            return Fraction(v.numerator_as_long(), v.denominator_as_long())

        alpha = [rational(a) for a in initial]
        ww = [[[rational(w) for w in row] for row in mat] for mat in weights]
        kk = [[z3.is_true(model.eval(k)) for k in row] for row in kinds]

        def apply(p, bit):
            out = []
            for i in range(d):
                terms = [q + w for q, w in zip([0] + p, ww[bit][i])]
                if zero_drift and bit == 1 and (i == 0):
                    terms = terms[1:]
                out.append(max(0, (max if kk[bit][i] else min)(terms)))
            return out

        exact_cache = {1: alpha}

        def actual(n):
            if n not in exact_cache:
                exact_cache[n] = apply(actual(n // 2), n % 2)
            return exact_cache[n]

        def W(n):
            return n.bit_length() - 1 + actual(n)[0]

        def joint(m):
            return [
                {"length": n.bit_length() - 1, "counters": actual(n)}
                for n in (m, 3 * m, 3 * m + 1, 3 * m + 2)
            ]

        failures = []
        for n in range(2, 65537):
            image = (3 * n + 1) // 2 if n % 2 else n // 2
            slack = W(n) - W(image)
            if n % 2 == 0:
                check(slack >= 0, "universal even inequality")
            if slack < 0:
                failures.append(
                    {"n": n, "image": image, "slack": slack, "four_rows": joint(n // 2)}
                )
                if len(failures) == 12:
                    break
        for n in comparisons:
            image = (3 * n + 1) // 2 if n % 2 else n // 2
            check(W(n) >= W(image), "exact rational model checks its fitted rows")
        rec.update(
            initial=alpha,
            weights=ww,
            row_operations=[["max" if k else "min" for k in row] for row in kk],
            readout="length+counter_0",
            initial_four_rows=joint(1),
            failures=failures,
            controls=[
                {
                    "orbit": seg,
                    "values": [W(n) for n in seg],
                    "start_four_rows": joint(seg[0] // 2),
                }
                for seg in CONTROLS
            ],
        )
        rounds.append(rec)
        if not failures:
            break
        for fail in failures:
            impose(fail["n"])
    return {
        "counters": d,
        "bound": bound,
        "unbounded_one_run_condition": drift,
        "zero_drift_and_uncapped_one_min": zero_drift,
        "rounds": rounds,
    }
