"""Exact full-tail, inverse and filtered-boundary checks."""

import math
from fractions import Fraction as F
from flint import fmpz_mat
from contact import c, emit, inspect, log, seed, check


def inverse_tail(f, n):
    B = f[n]
    check(B != 0, "nonzero tail pivot")
    t = [F(f[n + j], B) for j in range(n)]
    g = [F(1)]
    for m in range(1, n):
        g.append(-sum((t[s] * g[m - s] for s in range(1, m + 1))))
    return g


def schur(f, n):
    B = f[n]
    r = max((k for k in range(1, n) if f[k]), default=0)
    g = inverse_tail(f, n)
    T = [
        [
            sum(
                (f[k] * g[n + i - k - j] for k in range(i + 1, r + 1) if n + i - k >= j)
            )
            for j in range(r)
        ]
        for i in range(r)
    ]
    det = (
        c.fq(
            c.qm(
                [[T[i][j] + (B if i == j else 0) for j in range(r)] for i in range(r)]
            ).det()
        )
        if r
        else F(1)
    )
    expected = (-1) ** (n * (n - 1) // 2) * B ** (n - r) * det
    check(c.hankel(f, n) == expected, "complete-tail Schur determinant")
    return (r, g, T)


def packet():
    total = 0
    for original_seed in (9, 27):
        f0, clock, _ = c.orbit_source(original_seed, 100)
        for n in (8, 12, 16, 24, 32):
            for r in sorted({n // 2, 3 * n // 4, n - 1}):
                for z in (-2, -6, -30):
                    B = 1 << clock[r]
                    f = f0[: r + 1] + [0] * (2 * n + 1 - r - 1)
                    f[n], f[n + 1] = (B, -B * z)
                    d = [F(1)]
                    for m in range(1, n + 1):
                        d.append(
                            sum(
                                (
                                    F(f[n - k + 1], B) * z ** (k - 1) * d[m - k]
                                    for k in range(1, m + 1)
                                )
                            )
                        )
                    check(
                        c.hankel(f, n) == (-1) ** (n * (n - 1) // 2) * B**n * d[n],
                        "Hessenberg determinant recurrence",
                    )
                    base = [F(0)] * (n + 1)
                    for k in range(1, r + 1):
                        base[n - k + 1] = F(f[k], B) * z ** (n - k)
                    power = [F(1)] + [F(0)] * n
                    expansion = F(1)
                    pieces = [F(1)]
                    for j in range(1, n // (n - r + 1) + 1):
                        power = [
                            sum((power[l] * base[k - l] for l in range(k + 1)))
                            for k in range(n + 1)
                        ]
                        piece = sum(
                            (power[k] * math.comb(n - k + j, j) for k in range(n + 1))
                        )
                        pieces.append(piece)
                        expansion += piece
                    check(expansion == d[n], "complete prefix convolution expansion")
                    M = fmpz_mat(
                        [[f[k - l] for l in range(n + 1)] for k in range(n + 1, 2 * n)]
                    )
                    sn = M.snf()
                    minor = math.prod((abs(int(sn[i, i])) for i in range(n - 1)))
                    check(c.odd(minor) == 1, "all-overlap odd minor gcd")
                    rr, g, T = schur(f, n)
                    check(
                        g == [F(z) ** j for j in range(n)],
                        "packet inverse specialization",
                    )
                    total += 1
                    if r == n - 1 and n in (16, 32) and (z == -2):
                        emit(
                            dict(
                                name="overlap_packet",
                                seed=original_seed,
                                n=n,
                                r=r,
                                orders=len(pieces) - 1,
                                odd_minor=c.odd(minor),
                                odd_h=c.odd(int(c.hankel(f, n))),
                                pieces=[str(q) for q in pieces],
                            )
                        )
    emit(dict(name="packet_summary", exact_cases=total, passed=True))


def actual():
    for x, a, eta in ((27, 3, 1), (6171, 3, 1), (7, 5, 1), (17, 3, -1)):
        f, clock, states = c.orbit_source(x, 90, a, eta)
        Y = (a - 2) * x + eta
        cases = 0
        for n in range(4, 33):
            if not f[n] or not c.hankel(f, n):
                continue
            r, g, T = schur(f, n)
            check(
                all((t.denominator % 2 == 1 and t.numerator % 2 == 0 for t in g[1:])),
                "legal source inverse is two-divisible",
            )
            N = 2 * n
            R = max((k for k in range(N) if f[k]), default=0)
            S = sum((F(f[k]) * F(2, a) ** k for k in range(R + 1)))
            check(
                F(Y) + S == F(2 ** (R + clock[R]) * states[R], a**R),
                "full actual bank identity",
            )
            if states[R] > 0:
                check(
                    (F(Y) + S) * a**R >= 2 ** (N + clock[R]),
                    "last deposit depth lower bound",
                )
            M = fmpz_mat(
                [[f[k - l] for l in range(n + 1)] for k in range(n + 1, 2 * n)]
            )
            sn = M.snf()
            minor = math.prod((abs(int(sn[i, i])) for i in range(n - 1)))
            if (x, a, eta, n) == (27, 3, 1, 13):
                check(
                    minor == 13 * 2**38,
                    "actual-source odd maximal-minor counterexample",
                )
            row = dict(
                name="actual_tail",
                seed=x,
                a=a,
                eta=eta,
                n=n,
                r=r,
                R=R,
                rank=c.qm(T).rank() if r else 0,
                odd_minor=c.odd(minor),
                inverse_price=log(sum((abs(g[k]) * F(2, a) ** k for k in range(n)))),
            )
            if n in (8, 16, 24, 32):
                row["minimum"] = inspect(f, clock, n, a, Y, "unchanged", True)
            emit(row)
            cases += 1
        emit(dict(name="actual_tail_summary", seed=x, a=a, eta=eta, cases=cases))


def paired_word(count=100):
    word = []
    deposits = []
    m = 0
    for j in range(1, count + 1):
        d = 8 + j.bit_length() - 1
        word.extend([1] * d + [0] + [1] + [0] * 2)
        m += d
        deposits.append(m)
        m += 1
    return (word, deposits)


def paired():
    word, deposits = paired_word()
    f, clock = c.word_source(word, 220)
    Y = 256
    total_time = total_odd = 0
    previous_score = None
    for j in range(1, 65):
        d = 8 + j.bit_length() - 1
        dn = 8 + (j + 1).bit_length() - 1
        score = 3 * d - 2 * total_time
        if previous_score is not None:
            check(score < previous_score, "all deep anchor scores decrease")
        shallow_score = 3 - 2 * (total_time + d + 1)
        next_score = 3 * dn - 2 * (total_time + d + 4)
        check(next_score > shallow_score, "shallow anchors are not present-dominated")
        check(3 * dn - 8 >= 3 * d - 8, "deep clearance lower bound")
        for a, eta in ((3, 1), (3, -1), (5, 1)):
            h = F(2**total_time, a**total_odd)
            if total_odd <= 220:
                S = sum((eta * F(f[k]) * F(2, a) ** k for k in range(total_odd + 1)))
                check(Y + S >= h * 2**d, "full formal anchor real envelope")
        previous_score = score
        total_time += d + 4
        total_odd += d + 1
    check(
        sum((F(f[k]) * F(2, 3) ** k for k in range(len(f)))) <= F(3840, 15587),
        "uniform positive source price bound",
    )
    delta = F(8, 6**9 - 16)
    for n in deposits[:8]:
        r, g, T = schur(f, n)
        for m, value in enumerate(g):
            check(
                abs(value) >= (1 - delta) * 6**m,
                "uniform signed inverse exponential lower bound",
            )
        row = dict(
            name="paired_inverse",
            n=n,
            r=r,
            rank=c.qm(T).rank() if r else 0,
            inverse_price=log(sum((abs(g[m]) * F(2, 3) ** m for m in range(n)))),
            h=int(c.hankel(f, n)),
        )
        if row["h"]:
            row["minimum"] = inspect(f, clock, n, 3, Y, "formal_pair", False)
            if n in (28, 61, 72):
                check(
                    row["minimum"]["certificate"],
                    "fixed-pair full-metric bank mismatch",
                )
        emit(row)
    for a, eta in ((3, 1), (3, -1), (5, 1)):
        g = inverse_tail([eta * x for x in f], deposits[3])
        check(
            all(
                (
                    abs(g[m]) * F(2, a) ** m >= (1 - delta) * F(12, a) ** m
                    for m in range(len(g))
                )
            ),
            "control weighted inverse lower bound",
        )
        prefix, length = seed(word[:64], a, eta)
        check(
            prefix != Y, "fixed formal envelope bank differs from actual word residue"
        )
        emit(
            dict(
                name="paired_control",
                a=a,
                eta=eta,
                fixed_bank=Y,
                prefix_realizer=prefix,
                word_length=length,
                inverse_growth=str(F(12, a)),
            )
        )
    emit(dict(name="paired_summary", formal_anchors=64, delta=str(delta), passed=True))


def alternating_word(count=100):
    word = []
    deposits = []
    m = 0
    for j in range(1, count + 1):
        d = 8 + j.bit_length() - 1
        second_gap = 2 if j % 2 else 3
        word.extend([1] * d + [0] + [1] + [0] * second_gap)
        m += d
        deposits.append(m)
        m += 1
    return (word, deposits)


def deflation():
    word, deposits = paired_word()
    f, clock = c.word_source(word, 180)
    h = []
    for value in f:
        h.append(value - 6 * (h[-1] if h else 0))
    check(
        all((v >= 0 for v in h)),
        "fixed paired factor division has nonnegative coefficients",
    )
    check(
        [i for i, v in enumerate(h) if v] == [n for n in deposits if n <= 180],
        "division removes exactly the second member of every pair",
    )
    C = 8 * F(2, 3) ** 9
    uniform = (1 - C) / (1 - 2 * C)
    for n in deposits[:7]:
        inv = inverse_tail(h, n)
        price = sum((abs(inv[m]) * F(2, 3) ** m for m in range(n)))
        check(price <= uniform, "fixed-factor deflated inverse uniform bound")
        emit(dict(name="deflated_inverse", n=n, price=str(price), bound=str(uniform)))
    for a, eta in ((3, 1), (3, -1), (5, 1)):
        n = 28
        ff = [eta * x for x in f]
        hh = [eta * x for x in h]
        kernel, im, metric, sat = c.lattice(ff, n, a)
        for row in range(2):
            p = [F(int(kernel[row, j])) for j in range(n + 1)]
            conv = c.convolution(p, ff, 2 * n)
            pp = [p[j] if j <= n else F(0) for j in range(n + 2)]
            for j in range(1, n + 2):
                pp[j] += 6 * p[j - 1]
            newconv = c.convolution(pp, hh, 2 * n)
            check(newconv == conv, "exact deflation retains every contact equation")
            u, v = c.image(p, conv[: n + 1], n, a)
            uu, vv = c.image(pp, conv[: n + 1], n + 1, a)
            check((uu, vv) == ((a + 12) * u, a * v), "full deflation image change")
            rational_bank = F(a * 256, a + 12)
            check(
                rational_bank * uu + vv == a * (256 * u + v),
                "original bank value retained",
            )
            old = sum((abs(p[j]) * 2**j * a ** (n - j) for j in range(n + 1)))
            new = sum((abs(pp[j]) * 2**j * a ** (n + 1 - j) for j in range(n + 2)))
            check(new <= (a + 12) * old, "deflation coefficient cost is paid")
            emit(
                dict(
                    name="deflation_image",
                    a=a,
                    eta=eta,
                    row=row,
                    transformed_bank=str(rational_bank),
                    norm_ratio=str(new / old),
                    image_content_ratio=str(
                        F(math.gcd(int(uu), int(vv)), math.gcd(int(u), int(v)))
                    ),
                )
            )
    word, deposits = alternating_word()
    f, clock = c.word_source(word, 220)
    total_time = total_odd = 0
    previous_score = None
    for j in range(1, 65):
        d = 8 + j.bit_length() - 1
        dn = 8 + (j + 1).bit_length() - 1
        e = 2 if j % 2 else 3
        score = 3 * d - 2 * total_time
        if previous_score is not None:
            check(score < previous_score, "alternating deep scores decrease")
        shallow = 3 - 2 * (total_time + d + 1)
        next_score = 3 * dn - 2 * (total_time + d + e + 2)
        check(next_score > shallow, "alternating shallow anchors are not pd")
        check(
            3 * dn - 2 * (e + 2) >= 3 * d - 10,
            "alternating clearance tends to infinity",
        )
        if total_odd <= 220:
            for a, eta in ((3, 1), (3, -1), (5, 1)):
                S = sum((eta * F(f[k]) * F(2, a) ** k for k in range(total_odd + 1)))
                check(
                    256 + S >= F(2**total_time, a**total_odd) * 2**d,
                    "alternating complete real envelope",
                )
        previous_score = score
        total_time += d + e + 2
        total_odd += d + 1
    check(
        sum((F(f[k]) * F(2, 3) ** k for k in range(len(f)))) <= F(7936, 11491),
        "alternating uniformly bounded positive source",
    )
    tail_bound = F(304, 5 * (5**9 - 16))
    check(tail_bound < F(1, 7), "uniform negative-root sign control")
    for j in (1, 3, 5, 7):
        n = deposits[j - 1]
        B = f[n]
        values = [
            sum((F(f[n + k], B) * q**k for k in range(len(f) - n)))
            for q in (F(-1, 5), F(-1, 7), F(-1, 6))
        ]
        check(values[0] < 0 < values[1], "alternating inverse has a negative pole")
        check(values[2] != 0, "the previous fixed factor does not divide this tail")
        r, g, T = schur(f, n)
        check(
            all(((-1) ** m * g[m] >= 5**m for m in range(n))),
            "uniform alternating-tail inverse growth",
        )
        next_gap = deposits[j] - deposits[j - 1]
        deflated = [g[0]] + [g[m] + 6 * g[m - 1] for m in range(1, n)]
        check(
            all(
                (
                    abs(deflated[m]) >= 55 * 5 ** (m - next_gap - 1)
                    for m in range(next_gap + 1, n)
                )
            ),
            "fixed-factor repair still has uniform exponential growth",
        )
        row = dict(
            name="alternating_inverse",
            n=n,
            sign_values=[str(v) for v in values],
            inverse_price=log(sum((abs(g[m]) * F(2, 3) ** m for m in range(n)))),
            deflated_price=log(
                sum((abs(deflated[m]) * F(2, 3) ** m for m in range(n)))
            ),
        )
        if c.hankel(f, n):
            row["minimum"] = inspect(f, clock, n, 3, 256, "alternating_pair", False)
            if n in (28, 50, 72):
                check(
                    row["minimum"]["certificate"],
                    "alternating-pair full-metric bank mismatch",
                )
        emit(row)
    emit(
        dict(
            name="deflation_summary",
            fixed_uniform_bound=str(uniform),
            alternating_tail_error_bound=str(tail_bound),
            passed=True,
        )
    )


def low_toeplitz(coefficients, n):
    return c.qm(
        [
            [
                coefficients[i - j] if 0 <= i - j < len(coefficients) else 0
                for j in range(n)
            ]
            for i in range(n)
        ]
    )


def boundary_identity(f, n, A, D, a=3):
    r, g, T = schur(f, n)
    B = f[n]
    An = low_toeplitz(A, n)
    Ar = low_toeplitz(A, r)
    Gn = low_toeplitz(g, n)
    Dn = low_toeplitz(D, n)
    check(An * Gn == Dn, "finite inverse filter identity")
    prices = dict(
        filter_price=str(sum((abs(A[j]) * F(2, a) ** j for j in range(len(A))))),
        filtered_price=str(sum((abs(D[j]) * F(2, a) ** j for j in range(len(D))))),
    )
    if not r:
        return dict(
            r=0,
            filter_degree=len(A) - 1,
            correction_rank=0,
            base_rank=0,
            base_invertible=True,
            **prices,
        )
    E = c.qm([[int(i == j) for j in range(r)] for i in range(n)])
    R = c.qm(
        [
            [f[n + i - j] if 1 <= n + i - j < n else 0 for j in range(n)]
            for i in range(r)
        ]
    )
    check(R * Gn * E == c.qm(T), "complete retained-prefix Schur matrix")
    boundary = An * E - E * Ar
    d = len(A) - 1
    check(
        all(
            (
                not boundary[i, j]
                for i in range(n)
                for j in range(r)
                if i < r or j < r - d
            )
        ),
        "filter boundary support",
    )
    correction = R * Gn * boundary
    S = c.qm([[T[i][j] + (B if i == j else 0) for j in range(r)] for i in range(r)])
    base = B * Ar + R * Dn * E
    check(S * Ar == base - correction, "exact filtered Schur boundary identity")
    check(Ar.det() == 1, "Schur right multiplier preserves determinant")
    check(
        correction.rank() <= min(d, n - r),
        "inverse-dependent correction has bounded rank",
    )
    inverse_checked = False
    if n <= 40 and base.det() and S.det():
        k = min(d, n - r)
        if k:
            selector = c.qm([[int(i == r + j) for j in range(k)] for i in range(n)])
            V = R * Gn * selector
            W = c.qm([[c.fq(boundary[r + i, j]) for j in range(r)] for i in range(k)])
            check(V * W == correction, "full boundary rank factorization")
            H = base.inv()
            small = (
                c.qm([[int(i == j) for j in range(k)] for i in range(k)]) - W * H * V
            )
            check(S.det() == base.det() * small.det(), "complete reduced determinant")
            inverse = Ar * (H + H * V * small.inv() * W * H)
        else:
            inverse = Ar * base.inv()
        check(
            S * inverse == c.qm([[int(i == j) for j in range(r)] for i in range(r)]),
            "full inverse recovery including the boundary correction",
        )
        inverse_checked = True
    return dict(
        r=r,
        filter_degree=d,
        correction_rank=correction.rank(),
        base_rank=base.rank(),
        base_invertible=bool(base.det()),
        inverse_checked=inverse_checked,
        **prices,
    )


def minimal_filter(g):
    n = len(g)
    for s in range(n):
        rows = [[g[m - i] for i in range(1, s + 1)] + [-g[m]] for m in range(s + 1, n)]
        if rows:
            reduced, rank = c.qm(rows).rref()
            if any(
                (
                    all((not reduced[i, j] for j in range(s))) and reduced[i, s]
                    for i in range(reduced.nrows())
                )
            ):
                continue
            A = [F(1)] + [F(0)] * s
            for i in range(reduced.nrows()):
                pivot = next((j for j in range(s) if reduced[i, j]), None)
                if pivot is not None:
                    A[pivot + 1] = c.fq(reduced[i, s])
        else:
            A = [F(1)] + [F(0)] * s
        D = [sum((A[i] * g[m - i] for i in range(min(s, m) + 1))) for m in range(n)]
        check(
            all((not value for value in D[s + 1 :])), "minimal balanced rational filter"
        )
        while len(A) > 1 and (not A[-1]):
            A.pop()
        while len(D) > 1 and (not D[-1]):
            D.pop()
        return (s, A, D)
    raise RuntimeError("constant polynomial inverse filter should always exist")


def filters():
    word, deposits = alternating_word(160)
    f, clock = c.word_source(word, 800)
    for j in (2, 4, 8, 16):
        n = deposits[j - 1]
        d = 9 + j.bit_length() - 1
        A = [0] * (d + 2)
        A[0], A[1], A[d], A[d + 1] = (1, 14, 16, 96)
        D = [0] * (2 * d + 1)
        D[0], D[-1] = (1, -128)
        row = boundary_identity(f, n, A, D)
        h = int(c.hankel(f, n))
        check(F(row["filter_price"]) < 13, "uniform short-filter weighted price")
        check(F(row["filtered_price"]) < 2, "uniform filtered inverse price")
        check(h != 0, "tested phase-boundary cut is normal")
        emit(
            dict(
                name="paired_phase_filter",
                j=j,
                n=n,
                normal=True,
                odd_h_bits=c.odd(h).bit_length(),
                **row,
            )
        )
    for x, a, eta, orders in (
        (27, 3, 1, (8, 13, 17, 23, 29)),
        (6171, 3, 1, (8, 16, 24)),
        (7, 5, 1, (16, 31, 32)),
        (17, 3, -1, (4, 7)),
    ):
        f, clock, _ = c.orbit_source(x, 80, a, eta)
        for n in orders:
            g = inverse_tail(f, n)
            s, A, D = minimal_filter(g)
            row = boundary_identity(f, n, A, D, a)
            emit(
                dict(
                    name="actual_minimal_filter",
                    seed=x,
                    a=a,
                    eta=eta,
                    n=n,
                    s=s,
                    A=[str(v) for v in A],
                    D=[str(v) for v in D],
                    log_price=log(
                        sum((abs(A[j]) * F(2, a) ** j for j in range(len(A))))
                    ),
                    even_denominator=max((c.v2(v.denominator) for v in A)),
                    **row,
                )
            )
    emit(dict(name="filter_summary", passed=True))
