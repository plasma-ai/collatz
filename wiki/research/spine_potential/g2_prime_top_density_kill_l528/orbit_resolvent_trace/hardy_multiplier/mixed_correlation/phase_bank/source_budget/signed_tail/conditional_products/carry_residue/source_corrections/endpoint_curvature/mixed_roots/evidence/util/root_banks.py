"""Two-root likelihood rectangles on one original integer source.

Exact rational products check the finite telescopes. Numerical inequalities
use rational phase tables, finite logarithm series, and explicit strip and
binary64 error bounds. No exploratory random sample decides a sign.
"""

from collections import defaultdict
from fractions import Fraction as Q
from phase_channels import history, step
from transport import C


def exact_rectangles():
    s = C(Q(1, 7), Q(4, 7))
    omega = C(Q(-1, 2), Q(1, 2))
    controls = [
        ('ternary27', 27, 61, 3, 1),
        ('ternary9', 9, 6, 3, 1),
        ('power_two', 256, 16, 3, 1),
        ('cycle1', 1, 12, 3, 1),
        ('signed5', 5, 12, 3, -1),
        ('signed17', 17, 22, 3, -1),
        ('quinary7', 7, 20, 5, 1),
    ]
    controls += [
        ('odd_completion' + str(j), (4**j - 1) // 3, 2 * j + 2, 3, 1) for j in [2, 4, 8]
    ]
    out = []
    for name, n, N, a, c in controls:
        xs = history(n, N, a, c)
        if not all((y == step(x, a, c) for x, y in zip(xs, xs[1:]))):
            raise AssertionError(
                'Required mathematical check: all((y == step(x, a, c) for x, y in zip(xs, xs[1:])))'
            )
        u = C(Q(13, 14), Q(3, 14)) if max(xs) < 100 else omega
        terms = [s**t * u**x for t, x in enumerate(xs[:N])]
        width = max(xs[:N]) - min(xs[:N])
        qmax = width.bit_length()
        rmax = 0
        while a**rmax <= width:
            rmax += 1

        def density(modulus):
            row = defaultdict(lambda: C())
            for x, z in zip(xs[:N], terms):
                row[x % modulus] += z
            return sum((z.norm() for z in row.values()), Q(0))

        g = {
            (q, r): 1 + density(2**q * a**r)
            for q in range(qmax + 2)
            for r in range(rmax + 2)
        }
        bank = Q(1)
        nonunit = 0
        for q in range(qmax):
            for r in range(rmax):
                rho = g[q, r] * g[q + 1, r + 1] / (g[q + 1, r] * g[q, r + 1])
                bank *= rho
                nonunit += rho != 1
        if not bank == g[0, 0] * g[qmax, rmax] / (g[qmax, 0] * g[0, rmax]):
            raise AssertionError(
                'Required mathematical check: bank == g[0, 0] * g[qmax, rmax] / (g[qmax, 0] * g[0, rmax])'
            )
        if not g[qmax, rmax] == g[qmax, 0] == g[0, rmax]:
            raise AssertionError(
                'Required mathematical check: g[qmax, rmax] == g[qmax, 0] == g[0, rmax]'
            )
        for r in range(rmax + 1):
            if not g[qmax, r] * g[qmax + 1, r + 1] == g[qmax + 1, r] * g[qmax, r + 1]:
                raise AssertionError(
                    'Required mathematical check: g[qmax, r] * g[qmax + 1, r + 1] == g[qmax + 1, r] * g[qmax, r + 1]'
                )
        for q in range(qmax + 1):
            if not g[q, rmax] * g[q + 1, rmax + 1] == g[q + 1, rmax] * g[q, rmax + 1]:
                raise AssertionError(
                    'Required mathematical check: g[q, rmax] * g[q + 1, rmax + 1] == g[q + 1, rmax] * g[q, rmax + 1]'
                )
        distinct = len(set(xs[:N])) == N
        if distinct:
            if not g[qmax, rmax] == N + 1:
                raise AssertionError(
                    'Required mathematical check: g[qmax, rmax] == N + 1'
                )
        else:
            groups = defaultdict(lambda: C())
            for t, x in enumerate(xs[:N]):
                groups[x] += s**t
            if not g[qmax, rmax] == 1 + sum((z.norm() for z in groups.values()), Q(0)):
                raise AssertionError(
                    'Required mathematical check: g[qmax, rmax] == 1 + sum((z.norm() for z in groups.values()), Q(0))'
                )
        out.append(
            dict(
                control=name,
                N=N,
                a=a,
                qmax=qmax,
                rmax=rmax,
                distinct_states=distinct,
                nonunit_cells_at_test_phase=nonunit,
                exact_product_telescope=True,
                zero_padded_boundary=True,
            )
        )
    fronts = []
    for a, n, m in [(3, 27, 31), (3, 9, 16), (5, 7, 31)]:
        bound = Q(n + 1) * Q(a, 4) ** m
        xs = history(n, 2 * m, a)
        fronts.append(
            dict(
                a=a,
                source=n,
                B=2 * m,
                front_ratio=str(bound),
                bound_resolves_both_axes=bound < 1,
                actual_odd_axis_resolved=max(xs) < a**m,
                actual_binary_axis_resolved=max(xs) < 2 ** (2 * m),
            )
        )
    if not fronts[0]['bound_resolves_both_axes']:
        raise AssertionError(
            "Required mathematical check: fronts[0]['bound_resolves_both_axes']"
        )
    if not not fronts[-1]['bound_resolves_both_axes']:
        raise AssertionError(
            "Required mathematical check: not fronts[-1]['bound_resolves_both_axes']"
        )
    if not all(
        front['actual_odd_axis_resolved'] and front['actual_binary_axis_resolved']
        for front in fronts
    ):
        raise AssertionError(
            'Every stated finite resolution control must resolve both axes'
        )
    failures = {}
    for label, xs in [
        ('product', [1, 3, 4, 6]),
        ('shallow_product', [33, 41, 45, 53]),
        ('quadratic', [4 * (t + 5) ** 2 + 1 for t in range(5)]),
        ('formal', [1, 1, 2, 1, 1, 2]),
    ]:
        t = next((t for t in range(len(xs) - 1) if step(xs[t]) != xs[t + 1]))
        failures[label] = dict(index=t, given=xs[t + 1], forced=step(xs[t]))
    tape = [33, 41, 45] + [4 * t + 41 for t in range(3, 64)]
    if not all(((x + 1) % 4 == 2 for x in tape)):
        raise AssertionError(
            'Required mathematical check: all(((x + 1) % 4 == 2 for x in tape))'
        )
    if not all((Q(x) < 34 * Q(3, 2) ** t for t, x in enumerate(tape))):
        raise AssertionError(
            'Required mathematical check: all((Q(x) < 34 * Q(3, 2) ** t for t, x in enumerate(tape)))'
        )
    if not 5 * (Q(1, 3) ** 2 + Q(1, 3) ** 2) - 1 == Q(1, 9):
        raise AssertionError(
            'Required mathematical check: 5 * (Q(1, 3) ** 2 + Q(1, 3) ** 2) - 1 == Q(1, 9)'
        )
    return dict(
        originals=out,
        fronts=fronts,
        nonorbit_failures=failures,
        product_ratio_excess_exact='1/9',
        shallow_product_depth=1,
        shallow_product_forcing=False,
    )


def grid_certificate(xs, dx, Ls, Lu, product=False):
    import numpy as np
    from phase_certificate import helper, log_positive
    from low_modes import potential

    if not Lu % Ls == 0:
        raise AssertionError('Required mathematical check: Lu % Ls == 0')
    rr, ii, _ = helper.roots(Lu)

    def pairwise(v):
        v = np.asarray(v).reshape(-1)
        while v.size > 1:
            if not v.size % 2 == 0:
                raise AssertionError('Required mathematical check: v.size % 2 == 0')
            v = v[0::2] + v[1::2]
        return float(v[0])

    partials = [[], [], []]
    ui = np.arange(Lu, dtype=np.int64)[None, :]
    for start in range(0, Ls, 32):
        si = np.arange(start, start + 32, dtype=np.int64)[:, None]
        terms = []
        for t, x in enumerate(dx):
            idx = (Lu // Ls * t * si + x * ui) % Lu
            terms.append(rr[idx] + 1j * ii[idx])
        Y = {}
        for m in [1, 2, 3, 6]:
            groups = {}
            for t, x in enumerate(xs):
                groups.setdefault(x % m, np.zeros(terms[0].shape, dtype=complex))
                groups[x % m] += terms[t]
            Y[m] = sum((z.real * z.real + z.imag * z.imag for z in groups.values()))
        ratio = (1 + Y[1]) * (1 + Y[6]) / ((1 + Y[2]) * (1 + Y[3]))
        lr = (
            log_positive(1 + Y[1])
            + log_positive(1 + Y[6])
            - log_positive(1 + Y[2])
            - log_positive(1 + Y[3])
        )
        pr = potential(Y[1]) + potential(Y[6]) - potential(Y[2]) - potential(Y[3])
        partials[0].append(pairwise(ratio - 1))
        partials[1].append(pairwise(lr))
        partials[2].append(pairwise(pr))
    means = [pairwise(p) / (Ls * Lu) for p in partials]
    ds = len(xs) - 1
    du = max(dx) - min(dx)
    inverse_sum = 1 / (helper.exp_lower(Q(Ls, 8 * ds), 100) - 1)
    inverse_sum += 1 / (helper.exp_lower(Q(Lu, 8 * du), 100) - 1)
    err_ratio = 20000 * inverse_sum + Q(1, 10**7)
    err_log = 48 * inverse_sum + Q(1, 10**7)
    err_phi = 400 * inverse_sum + Q(1, 10**7)
    intervals = [
        (Q(v) - e, Q(v) + e) for v, e in zip(means, [err_ratio, err_log, err_phi])
    ]
    if product:
        if not intervals[1][0] > Q(1, 50):
            raise AssertionError(
                'Required mathematical check: intervals[1][0] > Q(1, 50)'
            )
        if not intervals[2][0] > Q(1, 100):
            raise AssertionError(
                'Required mathematical check: intervals[2][0] > Q(1, 100)'
            )
    else:
        if not intervals[0][0] > Q(1, 200):
            raise AssertionError(
                'Required mathematical check: intervals[0][0] > Q(1, 200)'
            )
        if not intervals[1][1] < Q(-1, 20):
            raise AssertionError(
                'Required mathematical check: intervals[1][1] < Q(-1, 20)'
            )
        if not intervals[2][1] < Q(-1, 20):
            raise AssertionError(
                'Required mathematical check: intervals[2][1] < Q(-1, 20)'
            )
        from orbit_data import orbit, full_pd

        complete, (start, _) = orbit(9)
        if not full_pd(complete, start, 6):
            raise AssertionError(
                'Required mathematical check: full_pd(complete, start, 6)'
            )
        if not 10 * sum((x % 2 for x in xs)) > 17 * sum((x % 2 == 0 for x in xs)):
            raise AssertionError(
                'Required mathematical check: 10 * sum((x % 2 for x in xs)) > 17 * sum((x % 2 == 0 for x in xs))'
            )
    return dict(
        states=xs,
        phase_exponents=dx,
        grid=[Ls, Lu],
        ratio_excess=dict(
            mean=means[0],
            error=float(err_ratio),
            interval=[float(x) for x in intervals[0]],
        ),
        log_rectangle=dict(
            mean=means[1],
            error=float(err_log),
            interval=[float(x) for x in intervals[1]],
        ),
        phi_rectangle=dict(
            mean=means[2],
            error=float(err_phi),
            interval=[float(x) for x in intervals[2]],
        ),
        certificate='Rational phase/log helpers, analytic strips, binary64 round-to-nearest.',
    )


def run():
    exact = exact_rectangles()
    product = grid_certificate([1, 3, 4, 6], [0, 2, 3, 5], 512, 1024, True)
    source9 = grid_certificate(history(9, 5), [8, 10, 0, 1, 4, 10], 1024, 2048)
    return dict(
        exact=exact,
        product_control=product,
        original_source9=source9,
        standing='Author finite identities and certified controls; permanent payment remains open.',
    )
