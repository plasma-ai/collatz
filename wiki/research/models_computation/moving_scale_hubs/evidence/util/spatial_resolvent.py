"""Complete finite tests: exact escape masks and a certified spatial resolvent.

The auxiliary chain is derived from a count identity, not assumed to be the
law of any Collatz orbit. Integer fixed-point enclosures certify its costs.
"""

from __future__ import annotations

from fractions import Fraction

from .climbers import Reach, require

SCALE = 1 << 55


def g(n):
    return n * (n + 1)


def masks(H, c):
    graph = Reach(H, 3, c)
    last = (3 * (H - 1) + 1) // 2
    F, Fr = [0] * (last + 1), [0] * (last + 1)
    residue = (3 + c) // 2
    for n in range(1, last + 1):
        flag = n >= H or graph.label(n) >= H
        F[n] = F[n - 1] + flag
        Fr[n] = Fr[n - 1] + (flag and n % 3 == residue)
    require(F[1] == 0, 'low boundary is a killed cycle for both ternary signs')
    rows = []
    first_positive = first_negative = None
    for n in range(2, H):
        a, b = n // 2, (3 * n + 1) // 2
        require(F[n] == F[a] + Fr[b], 'exact complete-mask recurrence')
        require(3 * g(a) + g(b) == 3 * g(n), 'quadratic harmonic weight')
        d = 3 * Fr[b] - F[b]
        if d > 0 and first_positive is None:
            first_positive = [n, b, d]
        if d < 0 and first_negative is None:
            first_negative = [n, b, d]
        rows.append((n, a, b, 3 * g(a), g(b), 3 * g(n), d))
    return (
        F,
        Fr,
        rows,
        dict(first_positive=first_positive, first_negative=first_negative),
    )


def resolvent(H, c, source_cutoffs):
    F, Fr, rows, witnesses = masks(H, c)
    last = len(F) - 1
    # Three separate lower arrays: positive cost, negative cost, terminal cost.
    arr = [[0] * len(F) for _ in range(3)]
    for n in range(H, len(F)):
        arr[2][n] = SCALE * F[n] // g(n)
    # E(tau) <= 36 log(last) <= 36 bit_length(last), proved in L5449.
    clock = 36 * last.bit_length()
    for iteration in range(1, 1801):
        changed = 0
        new = [a.copy() for a in arr]
        for n, a, b, wa, wb, den, d in rows:
            for kind, charge in ((0, max(d, 0)), (1, max(-d, 0)), (2, 0)):
                val = (wa * arr[kind][a] + wb * arr[kind][b] + SCALE * charge) // den
                require(val >= arr[kind][n], 'monotone lower iteration')
                new[kind][n] = val
                changed = max(changed, val - arr[kind][n])
        arr = new
        if changed <= 8:
            break
    errors = []
    for kind in range(3):
        residual = 0
        for n, a, b, wa, wb, den, d in rows:
            charge = max(d, 0) if kind == 0 else max(-d, 0) if kind == 1 else 0
            num = (
                wa * arr[kind][a]
                + wb * arr[kind][b]
                + SCALE * charge
                - den * arr[kind][n]
            )
            require(num >= 0, 'lower Bellman residual')
            residual = max(residual, (num + den - 1) // den)
        errors.append(clock * residual + (kind == 2))
    panel = []
    for R in source_cutoffs:
        n = R - 1
        require(1 < n < H, 'source range')
        values = [
            [
                Fraction(arr[k][n] * g(n), SCALE),
                Fraction((arr[k][n] + errors[k]) * g(n), SCALE),
            ]
            for k in range(3)
        ]
        lo = values[2][0] + values[0][0] - values[1][1]
        hi = values[2][1] + values[0][1] - values[1][0]
        require(lo <= F[n] <= hi, 'signed full Green representation enclosure')
        upper = Fraction(g(n), H) + values[0][1]
        require(F[n] <= upper, 'positive-cost boundary upper bound')
        panel.append(
            dict(
                R=R,
                N=F[n],
                positive=[str(v) for v in values[0]],
                negative=[str(v) for v in values[1]],
                boundary=[str(v) for v in values[2]],
                positive_approx=[float(v) for v in values[0]],
                negative_approx=[float(v) for v in values[1]],
                boundary_approx=[float(v) for v in values[2]],
                positive_bound=str(upper),
                positive_bound_approx=float(upper),
            )
        )
    return dict(
        H=H,
        c=c,
        scale=SCALE,
        clock_bound=clock,
        iterations=iteration,
        scaled_errors=errors,
        panel=panel,
        witnesses=witnesses,
        harmonic_rows=len(rows),
    )


def boxed_kernel():
    result = []
    for d in range(1, 6):
        Q, D = 3**d, 3 ** (d + 3)
        modulus = 9 * D
        v = 2
        h = 1
        while v % modulus != (-10) % modulus:
            v *= 2
            h += 1
        z = (v + 10) // modulus
        n = 8 * D * z - 10
        path = [n]
        for _ in range(3):
            x = path[-1]
            path.append((3 * x + 1) // 2 if x & 1 else x // 2)
        require(path[-1] == v and all(x <= v for x in path), 'boxed 011 path')
        require(n % Q == v % Q == (-10) % Q, 'same residue')
        require((n + 1) % 9 == (v + 1) % 9 == 0, 'valuation at least two')
        require((n + 1) % 27 and (v + 1) % 27, 'valuation exactly two')
        result.append(
            dict(
                Q=Q,
                exponent=h,
                path_hex=[hex(x) for x in path],
                small_lift=[8 * D - 10, 4 * D - 5, 6 * D - 7, 9 * D - 10],
            )
        )
    return result
