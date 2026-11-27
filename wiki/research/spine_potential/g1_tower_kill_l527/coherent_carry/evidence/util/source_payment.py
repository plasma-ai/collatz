"""Exact finite checks of depth-payment equivalence and fresh moments.

No universal upper estimate is inferred from these finite panels."""

from fractions import Fraction


def v2(x):
    if not x > 0:
        raise RuntimeError('source_payment.v2: exact obligation')
    return (x & -x).bit_length() - 1


def step(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def phi(x):
    d = v2(x + 1)
    return d * (d + 1) // 2


def phase(x, by_odds=False):
    b = x.bit_length()
    z, h, s, D, best, win = (x, 0, 0, 0, 0, 0)
    while s < 2 * b if by_odds else h < max(0, 2 * b - 5):
        s += z & 1
        D += v2(z + 1)
        z = step(z)
        h += 1
        F = D - 2 * h - s * s
        if F > best:
            best, win = (F, h)
    return (best, win)


def check_E():
    for x in range(1, 8192):
        if not phase(x) == phase(x, by_odds=True):
            raise RuntimeError(
                (
                    'source_payment.check_E: exact obligation',
                    (x, phase(x), phase(x, True)),
                )
            )
    out = []
    for M in (1, 7, 27, 169, 703, 5673, 77031, 103561, 837799, 2**31 - 1):
        N = 180
        xs = [M]
        for _ in range(3 * N + 2 * M.bit_length() + 5):
            xs.append(step(xs[-1]))
        A = [0]
        for x in xs[:-1]:
            A.append(A[-1] + v2(x + 1) - 2)
        W0 = phase(M)[0]
        for n in range(N):
            h = max(0, 2 * xs[n].bit_length() - 5)
            rhs = max(A[n : n + h + 1])
            bill = phase(xs[n])[0] - W0 + A[n]
            if not bill <= rhs - W0:
                raise RuntimeError(
                    ('source_payment.check_E: exact obligation', (M, n, bill, rhs, W0))
                )
        out.append((M, N))
    return out


def fresh_stats(M, N=200000):
    x, D, F, Q = (M, 0, 0, 0)
    maxQ, maxD, maxN = (0, 0, 0)
    first_triangle_failure = None
    b = M.bit_length()
    for n in range(N):
        d = v2(x + 1)
        f = v2(x + 2) - 1 if not x & 1 else 0
        if not f >= 0:
            raise RuntimeError('source_payment.fresh_stats: exact obligation')
        D += d
        F += f
        Q += f * f
        x = step(x)
        if not 2 * D == 2 * phi(M) - 2 * phi(x) + Q + F:
            raise RuntimeError('source_payment.fresh_stats: exact obligation')
        if Q - 2 * (n + 1) > maxQ:
            maxQ, maxN = (Q - 2 * (n + 1), n + 1)
        maxD = max(maxD, D - 2 * (n + 1))
        if first_triangle_failure is None and Q - 2 * (n + 1) > b * (b + 1) // 2:
            first_triangle_failure = (n + 1, x, Q, Q - 2 * (n + 1), b * (b + 1) // 2)
        if x == 1:
            return dict(
                M=M,
                B=b,
                steps=n + 1,
                max_Q_minus_2N=maxQ,
                maximizing_N=maxN,
                max_D_minus_2N=maxD,
                first_triangle_failure=first_triangle_failure,
                closed=True,
            )
    return dict(
        M=M,
        B=b,
        steps=N,
        max_Q_minus_2N=maxQ,
        maximizing_N=maxN,
        max_D_minus_2N=maxD,
        first_triangle_failure=first_triangle_failure,
        closed=False,
    )


def fresh_tests():
    first = None
    for M in range(1, 2048, 2):
        row = fresh_stats(M, 3000)
        if not row['closed']:
            raise RuntimeError(('fresh-moment finite panel did not close', M))
        if first is None and row['first_triangle_failure'] is not None:
            first = row
    family = []
    for d in range(7, 64, 2):
        M = (2 ** (d + 2) - 5) // 3
        if not step(M) == 2 ** (d + 1) - 2:
            raise RuntimeError('source_payment.fresh_tests: exact obligation')
        if not step(step(M)) == 2**d - 1:
            raise RuntimeError('source_payment.fresh_tests: exact obligation')
        B = M.bit_length()
        if not B == d + 1:
            raise RuntimeError('source_payment.fresh_tests: exact obligation')
        if not d * d - 4 > B * (B + 1) // 2:
            raise RuntimeError('source_payment.fresh_tests: exact obligation')
        family.append((d, B, d * d - 4 - B * (B + 1) // 2))
    mersenne = [fresh_stats(2**B - 1) for B in range(1, 257)]
    worst = max(mersenne, key=lambda r: Fraction(r['max_Q_minus_2N'], r['B'] ** 2))
    return dict(
        first_counterexample=first,
        symbolic_family_checks=family,
        mersenne_range=[1, 256],
        unclosed=[r for r in mersenne if not r['closed']],
        largest_ratio=worst,
        sampled=[mersenne[b - 1] for b in (8, 16, 31, 32, 64, 128, 256)],
    )


def free_windows():
    if not 3**12 > 2**19:
        raise RuntimeError('source_payment.free_windows: exact obligation')
    for j in range(65, 128):
        k, r = (j.bit_length(), j // 4)
        S = k * j - 2**k + 1
        lower_lambda = Fraction(3) + Fraction(7, 12) * S - (j - 1)
        L = (j + r).bit_length()
        if not r * (L + 1) <= lower_lambda:
            raise RuntimeError(
                (
                    'source_payment.free_windows: exact obligation',
                    (j, lower_lambda, r * (L + 1)),
                )
            )
    y = Fraction(8)
    min_slack = None
    for j in range(1, 257):
        d = j.bit_length()
        if not y >= 2**d:
            raise RuntimeError('source_payment.free_windows: exact obligation')
        if min_slack is None or y - 2**d < min_slack:
            min_slack = y - 2**d
        y = 3**d * y / 2 ** (d + 1) + Fraction(1, 2)
    return dict(
        finite_j_range=[65, 127], real_source=7, minimum_head_slack=str(min_slack)
    )


def affine(word, q=3, c=1):
    A, S = (0, 0)
    for n, w in enumerate(word):
        if w:
            A = q * A + c * 2**n
            S += 1
    return (len(word), S, A)


def controls():
    if not affine([1, 1, 0], 3, -1) == (3, 2, -5):
        raise RuntimeError('source_payment.controls: exact obligation')
    if not affine([1, 1, 0, 0, 0], 5, 1) == (5, 2, 7):
        raise RuntimeError('source_payment.controls: exact obligation')
    for M in range(1, 50, 2):
        U = (
            Fraction(M + 1, 8),
            Fraction(27 * M + 35, 32),
            Fraction(81 * M + 201, 256),
            Fraction(243 * M + 2395, 4096),
        )
        if not 9 * 629 * U[0] - 963 * U[1] + 295 * U[2] + 195 * U[3] == Fraction(
            9 * (M - 7), 4096
        ):
            raise RuntimeError('source_payment.controls: exact obligation')
    x = Fraction(-1, 11)
    orbit = [x]
    for _ in range(7):
        w = x.numerator & 1
        x = (3 * x + 1) / 2 if w else x / 2
        orbit.append(x)
    if not orbit == list(
        map(
            Fraction, ('-1/11', '4/11', '2/11', '1/11', '7/11', '16/11', '8/11', '4/11')
        )
    ):
        raise RuntimeError('source_payment.controls: exact obligation')
    return [str(x) for x in orbit]
