"""Exact scope tests and the source-preserving dyadic curvature ladder.

The rational point checks verify algebra, not Haar inequalities. The one
Haar sign certificate uses the retained rational root/logarithm helpers
and a proved strip bound. No floating-point sample decides another sign.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import factorial


def step(x, a=3, c=1):
    return x // 2 if x % 2 == 0 else (a * x + c) // 2


def history(n, N, a=3, c=1):
    xs = [n]
    for _ in range(N):
        xs.append(step(xs[-1], a, c))
    return xs


def collision_scope():
    xs = history(27, 69)
    witnesses = []
    for h in range(1, len(xs)):
        seen = {}
        for t in range(len(xs) - h):
            d = xs[t + h] - xs[t]
            if d and d in seen:
                for t0 in seen[d]:
                    kicks = [j for j in range(t0, t) if xs[j] % 2 != xs[j + h] % 2]
                    if not kicks:
                        raise AssertionError('Required mathematical check: kicks')
                    if xs[t - 1] % 2 == xs[t + h - 1] % 2:
                        witnesses.append(
                            dict(
                                h=h,
                                t=t0,
                                u=t,
                                d=d,
                                four_states=[xs[t0], xs[t0 + h], xs[t], xs[t + h]],
                                last_pair=[xs[t - 1], xs[t + h - 1]],
                                kicks=kicks,
                            )
                        )
            seen.setdefault(d, []).append(t)
    if not witnesses:
        raise AssertionError('Required mathematical check: witnesses')
    cyc = history(1, 5)
    if not (cyc[0] == cyc[2] and all((cyc[j + 2] - cyc[j] == 0 for j in range(3)))):
        raise AssertionError(
            'Required mathematical check: cyc[0] == cyc[2] and all((cyc[j + 2] - cyc[j] == 0 for j in range(3)))'
        )
    return dict(
        diagonal_final_step=witnesses[0],
        repeated_state_exception=dict(
            source=1, k=0, kprime=2, L=3, differences=[0, 0, 0]
        ),
    )


def four_row_relation(a):
    d = [-a, 2 * a + 2, -a - 4, 2]
    k = 2 * a + 4
    if not sum(d) == sum((i * v for i, v in enumerate(d))) == 0:
        raise AssertionError(
            'Required mathematical check: sum(d) == sum((i * v for i, v in enumerate(d))) == 0'
        )
    if not sum((Q(a, 2) ** i * v for i, v in enumerate(d))) == 0:
        raise AssertionError(
            'Required mathematical check: sum((Q(a, 2) ** i * v for i, v in enumerate(d))) == 0'
        )
    eta = 2 * factorial(k) ** 2
    for v in d:
        eta //= factorial(abs(v))
    pos = factorial(k)
    neg = factorial(k)
    for v in d:
        if v > 0:
            pos //= factorial(v)
        elif v < 0:
            neg //= factorial(-v)
    if not eta == 2 * pos * neg:
        raise AssertionError('Required mathematical check: eta == 2 * pos * neg')
    n = (
        16
        if a == 1
        else next((n for n in range(1, 64) if all((x % 2 for x in history(n, 3, a)))))
    )
    xs = history(n, 3, 3 if a == 1 else a)
    if not sum((v * x for v, x in zip(d, xs))) == 0:
        raise AssertionError(
            'Required mathematical check: sum((v * x for v, x in zip(d, xs))) == 0'
        )
    if not len(set(xs)) == 4:
        raise AssertionError('Required mathematical check: len(set(xs)) == 4')
    for h in range(1, 4):
        ds = [xs[t + h] - xs[t] for t in range(4 - h)]
        if not len(set(ds)) == len(ds):
            raise AssertionError('Required mathematical check: len(set(ds)) == len(ds)')
    if not xs[2] - 2 * xs[1] + xs[0] != 0:
        raise AssertionError(
            'Required mathematical check: xs[2] - 2 * xs[1] + xs[0] != 0'
        )
    lam = Q(1, 2 ** (4 * k + 8))
    upper = -Q(eta, k) * lam**k + Q(4 ** (2 * (k + 1)), k + 1) * lam ** (k + 1)
    if not upper < 0:
        raise AssertionError('Required mathematical check: upper < 0')
    return dict(
        a=a,
        source=n,
        states=xs,
        relation=d,
        first_order=k,
        endpoint_relation_count=eta,
        lambda_value=str(lam),
        endpoint_phase_upper=str(upper),
        no_pair_collisions=True,
    )


def ladder_checks():
    from transport import C, F

    s = C(Q(1, 7), Q(4, 7))
    u = C(Q(13, 14), Q(3, 14))
    if not s.norm() == u.norm() == 1:
        raise AssertionError('Required mathematical check: s.norm() == u.norm() == 1')

    def density(xs, q, offset=0):
        groups = defaultdict(lambda: C())
        for t, x in enumerate(xs):
            groups[x % 2**q] += s ** (t + offset) * u**x
        return sum((v.norm() for v in groups.values()), Q(0))

    def w(y):
        return y / (1 + y)

    cases = [
        ('ternary27', 27, 12, 3, 1),
        ('ternary9', 9, 6, 3, 1),
        ('power_two', 2**8, 16, 3, 1),
        ('cycle', 1, 12, 3, 1),
        ('signed5', 5, 12, 3, -1),
        ('signed17', 17, 12, 3, -1),
        ('quinary7', 7, 12, 5, 1),
    ]
    cases += [
        ('odd_completion' + str(j), (4**j - 1) // 3, 2 * j + 2, 3, 1) for j in (2, 4, 8)
    ]
    out = []
    for name, n, B, a, c in cases:
        xs = history(n, B, a, c)
        u = C(Q(13, 14), Q(3, 14)) if max(xs) < 500 else C(Q(-1, 2), Q(1, 2))
        diagonal = Q(0)
        joins = Q(0)
        reset = Q(0)
        heads = Q(0)
        points = 0
        for N in range(B):
            q = B - 1 - N
            A = defaultdict(lambda: C())
            odd_rows = defaultdict(lambda: C())
            for t, x in enumerate(xs[:N]):
                y = step(x, a, c)
                target = A if x % 2 == 0 else odd_rows
                target[y % 2**q] += s ** (t + 1) * u**y
            keys = set(A) | set(odd_rows)
            Z = sum((A[r].norm() + odd_rows[r].norm() for r in keys), Q(0))
            R = sum((2 * (A[r] * odd_rows[r].conj()).a for r in keys), Q(0))
            before = density(xs[:N], q + 1)
            shifted = density(xs[1 : N + 1], q, 1)
            after = density(xs[: N + 1], q)
            if not shifted == Z + R:
                raise AssertionError('Required mathematical check: shifted == Z + R')
            if not F(xs[:N], s, u) + s**N * u ** xs[N] - u**n == s * F(
                xs[1 : N + 1], s, u
            ):
                raise AssertionError(
                    'Required mathematical check: F(xs[:N], s, u) + s ** N * u ** xs[N] - u ** n == s * F(xs[1:N + 1], s, u)'
                )
            curvature = (shifted - Z) ** 2 / ((1 + Z) ** 2 * (1 + shifted))
            if not w(shifted) - w(Z) == R / (1 + Z) ** 2 - curvature:
                raise AssertionError(
                    'Required mathematical check: w(shifted) - w(Z) == R / (1 + Z) ** 2 - curvature'
                )
            delta = w(Z) - w(before)
            gamma_minus_curvature = R / (1 + Z) ** 2 - curvature
            head = w(after) - w(shifted)
            term = delta + gamma_minus_curvature + head
            if not term == w(after) - w(before):
                raise AssertionError(
                    'Required mathematical check: term == w(after) - w(before)'
                )
            diagonal += term
            joins += delta
            reset += gamma_minus_curvature
            heads += head
            points += 1
        if not diagonal == w(density(xs[:B], 0)):
            raise AssertionError(
                'Required mathematical check: diagonal == w(density(xs[:B], 0))'
            )
        out.append(
            dict(
                control=name,
                N=B,
                exact_points=points,
                actual_forcing=True,
                diagonal_identity=True,
            )
        )
    controls = {
        'quadratic': [4 * (t + 5) ** 2 + 1 for t in range(10)],
        'formal_marking': [1, 1, 2, 1, 1, 2, 1, 1, 2, 2],
    }
    failures = {}
    for name, xs in controls.items():
        t = next((t for t in range(len(xs) - 1) if xs[t + 1] != step(xs[t])))
        failures[name] = dict(index=t, old=xs[t], given=xs[t + 1], forced=step(xs[t]))
    return dict(originals=out, nonorbit_forcing_failures=failures)


def source_nine_certificate():
    import numpy as np
    from phase_certificate import helper
    from low_modes import potential

    Ls, Lu = (512, 1024)
    rr, ii, _ = helper.roots(Lu)
    si = np.arange(Ls, dtype=np.int64)[:, None]
    ui = np.arange(Lu, dtype=np.int64)[None, :]
    xs = history(9, 6)
    dx = [x - 3 * t - 1 for t, x in enumerate(xs[:6])]
    terms = []
    for t, x in enumerate(dx):
        idx = (2 * t * si + x * ui) % Lu
        terms.append(rr[idx] + 1j * ii[idx])

    def density(N, q):
        groups = {}
        for t in range(N):
            r = xs[t] % 2**q
            groups[r] = groups.get(r, 0) + terms[t]
        return sum((v.real * v.real + v.imag * v.imag for v in groups.values()))

    value = float(np.mean(potential(density(6, 0)) - potential(density(5, 1))))
    denom = helper.exp_lower(Q(64, 5), 80) - 1
    error = Q(400) / denom + Q(1, 10**7)
    lo, hi = (Q(value) - error, Q(value) + error)
    if not lo > Q(1, 30):
        raise AssertionError('Required mathematical check: lo > Q(1, 30)')
    return dict(
        source=9,
        N=5,
        q=0,
        B=6,
        sizes=[Ls, Lu],
        grid=value,
        error=float(error),
        lower=float(lo),
        upper=float(hi),
        certified_positive=True,
        scope='Retained binary64 model and the two-variable Phi strip bound.',
    )


def homogeneous_useful_scale():
    import numpy as np
    from phase_certificate import helper, log_positive

    Ls, Lu = (512, 1024)
    rr, ii, _ = helper.roots(Lu)
    si = np.arange(Ls, dtype=np.int64)[:, None]
    ui = np.arange(Lu, dtype=np.int64)[None, :]

    def monomial(t, x):
        idx = (2 * t * si + x * ui) % Lu
        return rr[idx] + 1j * ii[idx]

    f = monomial(0, 2) + monomial(1, 0) + monomial(2, 0)
    Y = f.real * f.real + f.imag * f.imag
    baseline = log_positive((Y + 2 + np.sqrt(Y * Y + 4)) / 2)
    out = []
    for a in (1, 3, 5):
        g = f + monomial(3, a)
        value = float(
            np.mean(log_positive(1 + g.real * g.real + g.imag * g.imag) - baseline)
        )
        dx = max(2, a)
        analytic = Q(24) / (helper.exp_lower(Q(Ls, 24), 80) - 1)
        analytic += Q(24) / (helper.exp_lower(Q(Lu, 8 * dx), 80) - 1)
        error = analytic + Q(1, 10**7)
        lo, hi = (Q(value) - error, Q(value) + error)
        if a == 1:
            if not hi < Q(-1, 6500):
                raise AssertionError('Required mathematical check: hi < Q(-1, 6500)')
        if a == 3:
            if not hi < Q(-1, 320000):
                raise AssertionError('Required mathematical check: hi < Q(-1, 320000)')
        if a == 5:
            if not lo > Q(1, 20000000):
                raise AssertionError('Required mathematical check: lo > Q(1, 20000000)')
        out.append(
            dict(
                a=a,
                lambda_value=1,
                grid=value,
                error=float(error),
                lower=float(lo),
                upper=float(hi),
                certified_sign='negative'
                if hi < 0
                else 'positive'
                if lo > 0
                else 'undecided',
            )
        )
    return out


def actual_background_certificate():
    import numpy as np
    from itertools import combinations_with_replacement
    from phase_certificate import helper, log_positive
    from orbit_data import orbit, full_pd

    xs = history(72, 9)
    N = 8
    if not xs[N - 3 : N + 1] == [7, 11, 17, 26]:
        raise AssertionError(
            'Required mathematical check: xs[N - 3:N + 1] == [7, 11, 17, 26]'
        )
    etas = []
    for k in (2, 3):
        groups = defaultdict(Counter)
        for inds in combinations_with_replacement(range(N + 1), k):
            weight = factorial(k)
            for count in Counter(inds).values():
                weight //= factorial(count)
            groups[sum(inds), sum((xs[i] for i in inds))][inds.count(N)] += weight
        etas.append(
            sum(
                (
                    sum(v.values()) ** 2 - sum((z * z for z in v.values()))
                    for v in groups.values()
                )
            )
        )
    if not etas == [0, 36]:
        raise AssertionError('Required mathematical check: etas == [0, 36]')
    complete, (K, _) = orbit(72)
    if not full_pd(complete, K, 9):
        raise AssertionError('Required mathematical check: full_pd(complete, K, 9)')
    lam = Q(1, 2**24)
    weak_lower = 12 * lam**3 - Q(9**8, 4) * lam**4
    if not weak_lower > 0:
        raise AssertionError('Required mathematical check: weak_lower > 0')
    Ls, Lu = (1024, 8192)
    rr, ii, _ = helper.roots(Lu)
    ui = np.arange(Lu, dtype=np.int64)[None, :]
    dx = [x + 6 * t - 27 for t, x in enumerate(xs[: N + 1])]
    if not dx == [45, 15, 3, 0, 11, 10, 20, 32, 47]:
        raise AssertionError(
            'Required mathematical check: dx == [45, 15, 3, 0, 11, 10, 20, 32, 47]'
        )
    total = 0.0
    for start in range(0, Ls, 32):
        si = np.arange(start, start + 32, dtype=np.int64)[:, None]
        f = np.zeros((32, Lu), dtype=np.complex128)
        for t, x in enumerate(dx[:-1]):
            idx = (8 * t * si + x * ui) % Lu
            f += rr[idx] + 1j * ii[idx]
        Y = f.real * f.real + f.imag * f.imag
        idx = (8 * N * si + dx[-1] * ui) % Lu
        g = f + rr[idx] + 1j * ii[idx]
        val = log_positive(1 + g.real * g.real + g.imag * g.imag)
        val -= log_positive((Y + 2 + np.sqrt(Y * Y + 4)) / 2)
        total += float(np.sum(val))
    value = total / (Ls * Lu)
    error = Q(32) / (helper.exp_lower(Q(Ls, 8 * N), 80) - 1)
    error += Q(32) / (helper.exp_lower(Q(Lu, 8 * 47), 80) - 1) + Q(1, 10**7)
    lo, hi = (Q(value) - error, Q(value) + error)
    if not lo > Q(1, 2000):
        raise AssertionError('Required mathematical check: lo > Q(1, 2000)')
    return dict(
        source=72,
        N=N,
        states=xs[: N + 1],
        endpoint_moments=etas,
        weak_lambda=str(lam),
        weak_lower=str(weak_lower),
        sizes=[Ls, Lu],
        grid=value,
        error=float(error),
        lower=float(lo),
        upper=float(hi),
        certified_lower='1/2000',
        full_pd_cut=9,
        strict_count=False,
        scope='Counterexample to importing the isolated block sign into its original background.',
    )


def dyadic_packet_checks():
    from transport import C
    from orbit_data import packet_labels, orbit, full_pd

    s = C(Q(1, 7), Q(4, 7))
    omega = C(Q(-1, 2), Q(1, 2))
    rows = []
    for n, N in [(1, 12), (9, 6), (27, 61), (5, 6), (85, 10), (21845, 18)]:
        xs = history(n, N)
        labels = packet_labels(xs[:N])
        u = C(Q(13, 14), Q(3, 14)) if n == 9 else omega
        points = 0
        for q in (0, 1, 2, 3, 6):

            def parts(v):
                groups = defaultdict(lambda: C())
                for t, label in enumerate(labels):
                    y = xs[t + 1]
                    groups[label, y % 2**q] += s ** (t + 1) * v**y
                residues = {r for _, r in groups}
                S = R10 = R0B = Z = U = W = Q(0)
                for r in residues:
                    a, b, c = [groups[label, r] for label in ('A1', 'A0', 'B')]
                    S += a.norm() + b.norm() + c.norm()
                    R10 += 2 * (a * b.conj()).a
                    R0B += 2 * (b * c.conj()).a
                    Z += (a + b).norm() + c.norm()
                    U += a.norm() + (b + c).norm()
                    W += (a + b + c).norm()
                if not (Z == S + R10 and U == S + R0B):
                    raise AssertionError(
                        'Required mathematical check: Z == S + R10 and U == S + R0B'
                    )
                return (S, R10, R0B, Z, U, W)

            values = [parts(u * omega**j) for j in range(3)]
            S, _, R0B, _, U, _ = values[0]
            if not all(
                (row[0] == S and row[2] == R0B and (row[4] == U) for row in values)
            ):
                raise AssertionError(
                    'Required mathematical check: all((row[0] == S and row[2] == R0B and (row[4] == U) for row in values))'
                )
            if not sum((row[1] for row in values)) == 0:
                raise AssertionError(
                    'Required mathematical check: sum((row[1] for row in values)) == 0'
                )
            if not sum((row[5] for row in values)) / 3 == U:
                raise AssertionError(
                    'Required mathematical check: sum((row[5] for row in values)) / 3 == U'
                )

            def w(y):
                return y / (1 + y)

            K0B = R0B * R0B / ((1 + S) ** 2 * (1 + U))
            K10 = (
                sum((row[1] ** 2 / ((1 + S) ** 2 * (1 + row[3])) for row in values)) / 3
            )
            psi = w(U) - sum((w(row[3]) for row in values)) / 3
            if not psi == R0B / (1 + S) ** 2 - K0B + K10:
                raise AssertionError(
                    'Required mathematical check: psi == R0B / (1 + S) ** 2 - K0B + K10'
                )
            D3 = w(U) - sum((w(row[5]) for row in values)) / 3
            if not D3 >= 0:
                raise AssertionError('Required mathematical check: D3 >= 0')
            points += 1
        complete, (K, _) = orbit(n)
        p = len(complete) - K
        idx = N if N < len(complete) else K + (N - K) % p
        if not full_pd(complete, K, idx):
            raise AssertionError(
                'Required mathematical check: full_pd(complete, K, idx)'
            )
        rows.append(
            dict(
                source=n,
                N=N,
                dyadic_levels=points,
                full_pd_cut=True,
                exact_packet_reset=True,
                separate_joining_retained=True,
            )
        )
    front = []
    for n, B, a in [(27, 61, 3), (7, 61, 5)]:
        K = 0
        while K < B and (n + 1) * a ** (K + 1) < 2**B:
            K += 1
        xs = history(n, B, a)
        if not len(set(xs[:B])) == B:
            raise AssertionError('Required mathematical check: len(set(xs[:B])) == B')
        if not max(xs[: K + 1]) < 2 ** (B - K):
            raise AssertionError(
                'Required mathematical check: max(xs[:K + 1]) < 2 ** (B - K)'
            )
        front.append(
            dict(
                source=n,
                B=B,
                a=a,
                K=K,
                distinct_prefix=True,
                source_height_resolution=True,
            )
        )
    return dict(packet_rows=rows, resolved_front=front)


def mixed_block_scope():
    import numpy as np
    from math import gcd
    from phase_certificate import helper, log_positive

    exact = []
    for m in (0, 1, 7):
        n = 8 * m + 3
        xs = history(n, 3)
        d = [-15 * m - 7, 28 * m + 13, -11 * m - 5, -2 * m - 1]
        k = 28 * m + 13
        if (
            not sum(d)
            == sum((t * v for t, v in enumerate(d)))
            == sum((x * v for x, v in zip(xs, d)))
            == 0
        ):
            raise AssertionError(
                'Required mathematical check: sum(d) == sum((t * v for t, v in enumerate(d))) == sum((x * v for x, v in zip(xs, d))) == 0'
            )
        if not gcd(2 * m + 1, 15 * m + 7) == 1:
            raise AssertionError(
                'Required mathematical check: gcd(2 * m + 1, 15 * m + 7) == 1'
            )
        if not (sum((v for v in d if v > 0)) == k and k % 2 == 1):
            raise AssertionError(
                'Required mathematical check: sum((v for v in d if v > 0)) == k and k % 2 == 1'
            )
        exact.append(dict(source=n, states=xs, relation=d, first_order=k))
    Ls, Lu = (1024, 2048)
    rr, ii, _ = helper.roots(Lu)
    si = np.arange(Ls, dtype=np.int64)[:, None]
    ui = np.arange(Lu, dtype=np.int64)[None, :]
    f = np.zeros((Ls, Lu), dtype=np.complex128)
    for t, x in enumerate((2, 3, 5)):
        idx = (2 * t * si + x * ui) % Lu
        f += rr[idx] + 1j * ii[idx]
    Y = f.real * f.real + f.imag * f.imag
    idx = (6 * si + np.zeros_like(ui)) % Lu
    g = f + rr[idx] + 1j * ii[idx]
    vals = log_positive(1 + g.real * g.real + g.imag * g.imag)
    vals -= log_positive((Y + 2 + np.sqrt(Y * Y + 4)) / 2)
    vals = vals.ravel()
    while len(vals) > 1:
        vals = vals[::2] + vals[1::2]
    value = float(vals[0]) / (Ls * Lu)
    analytic = Q(24) / (helper.exp_lower(Q(Ls, 24), 80) - 1)
    analytic += Q(24) / (helper.exp_lower(Q(Lu, 40), 80) - 1)
    error = analytic + Q(1, 10**10)
    lower = Q(value) - error
    if not lower > Q(1, 2000000000):
        raise AssertionError('Required mathematical check: lower > Q(1, 2000000000)')
    return dict(
        primitive_relations=exact,
        source3=dict(
            grid=value,
            error=float(error),
            lower=float(lower),
            certified_lower='1/2000000000',
            arithmetic='Pointwise error below 2^-34 and 21 explicitly paired additions.',
        ),
    )


def collect():
    out = dict(
        collision_scope=collision_scope(),
        homogeneous_relations=[four_row_relation(a) for a in (1, 3, 5)],
        ladder=ladder_checks(),
        source_nine=source_nine_certificate(),
        homogeneous_useful_scale=homogeneous_useful_scale(),
        actual_background=actual_background_certificate(),
        dyadic_packets=dyadic_packet_checks(),
        mixed_block=mixed_block_scope(),
    )
    return out
