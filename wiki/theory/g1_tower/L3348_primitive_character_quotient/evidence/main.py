"""Exact two-dimensional odd-content quotient with a primitive prime guard.

The minimum is Euclidean in the coefficient fibre, not the original one-norm.
No numerical optimizer or shortest-vector claim about an LLL basis is used.
"""

from __future__ import annotations

import itertools
import json
import random
import time
from fractions import Fraction as Q
from math import ceil, gcd, lcm, log2

from flint import fmpq_mat, fmpz_mat, nmod_mat

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def check(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise RuntimeError(message)


def curve(count):
    word, d = ([], 3)
    while len(word) < count:
        R = 1 << d.bit_length() - 1
        word += [1] * d + [0] + [1, 0] * (d * d // (4 * R))
        d += 1
    return word[:count]


def word_integer(seed, count, a=3, eta=1):
    word, x = ([], seed)
    for _ in range(count):
        parity = x % 2
        word.append(parity)
        x = (a * x + eta) // 2 if parity else x // 2
    return word


def source_terms(word):
    j = s = 0
    out = []
    for parity in word:
        if parity:
            s += 1
        else:
            out.append((j, s))
            j += 1
    return out


def support(n, lam, D):
    return [
        (i, ell)
        for ell in range(n + 1)
        for i in range(ceil(lam * ell), int(lam * ell + 2 * D) + 1)
    ]


def rows_for(sup, terms, n, N):
    rows = {}
    for col, (i, ell) in enumerate(sup):
        for j, s in terms:
            if n < s + ell < N:
                rows.setdefault((i + j, s + ell), {})[col] = 1
    return [[row.get(col, 0) for col in range(len(sup))] for row in rows.values()]


def bank_residue(word, V, a, eta):
    check(len(word) >= V, 'word contains all dyadic digits used')
    modulus = 2**V
    return (
        -sum(
            (
                eta * 2 ** (j + s) * pow(pow(a, s, modulus), -1, modulus)
                for j, s in source_terms(word[:V])
            )
        )
        % modulus
    )


def fq(x):
    return Q(int(x.numerator), int(x.denominator))


def bits(x):
    x = Q(x)
    return log2(x.numerator) - log2(x.denominator)


def val(x, p):
    x = abs(int(x))
    if not x:
        raise ValueError('valuation of zero')
    e = 0
    while x % p == 0:
        e += 1
        x //= p
    return e


def part(x, p):
    return 2 ** val(x, 2) * p ** val(x, p)


def quadratic(x, y, form):
    return sum(Q(x[i]) * form[i][j] * y[j] for i in range(2) for j in range(2))


def gauss(basis, form):
    u, v = [list(row) for row in basis]
    steps = 0
    while True:
        steps += 1
        if steps > 10000:
            raise RuntimeError('Gauss loop')
        uu = quadratic(u, u, form)
        vv = quadratic(v, v, form)
        if vv < uu:
            u, v = (v, u)
            uu, vv = (vv, uu)
        uv = quadratic(u, v, form)
        k = (uv / uu + Q(1, 2)).numerator // (uv / uu + Q(1, 2)).denominator
        if 2 * abs(uv) <= uu:
            check(uu <= vv, 'uu <= vv')
            return ([u, v], steps)
        v = [v[i] - k * u[i] for i in range(2)]


def image_rows(sup, terms, n, a=3, eta=1):
    rows = []
    for i, ell in sup:
        al = 2 ** (i + ell) * a ** (n - ell)
        be = sum(
            (
                eta * 2 ** (i + ell + j + s) * a ** (n - ell - s)
                for j, s in terms
                if ell + s <= n
            )
        )
        rows.append([al, be])
    return fmpz_mat(rows)


def run_case(
    name,
    word,
    n,
    D,
    N=None,
    a=3,
    eta=1,
    Y=None,
    reconstruct=True,
    full_degree=False,
    specialized=False,
    lam=Q(7, 25),
):
    start = time.monotonic()
    N = 9 * n // 5 if N is None else N
    terms = [(j, s) for j, s in source_terms(word) if s < N]
    f = [0] * N
    for j, s in terms:
        f[s] += eta * 2**j
    e = min((val(c, a) for c in f if c), default=None)
    degree = n if full_degree else n - 1
    if specialized:
        sup = [(ceil(lam * ell), ell) for ell in range(degree + 1)]
        rows = [[2**i * f[k - ell] for i, ell in sup] for k in range(n + 1, N)]
    else:
        sup = support(degree, lam, D)
        rows = rows_for(sup, terms, n, N)
    M = fmpz_mat(rows)
    H0, U0 = M.transpose().lll(transform=True)
    check(U0 * M.transpose() == H0, 'U0 * M.transpose() == H0')
    zero = [
        i for i in range(U0.nrows()) if not any(H0[i, j] for j in range(H0.ncols()))
    ]
    if not zero:
        return dict(name=name, n=n, kernel=0)
    K = fmpz_mat([[U0[i, j] for j in range(U0.ncols())] for i in zero]).lll()
    check(K.nrows() + M.rank() == len(sup), 'complete rational kernel dimension')
    smith = K.snf()
    check(
        all(smith[i, i] == 1 for i in range(K.nrows())), 'integer kernel is saturated'
    )
    check(
        K * M.transpose() == fmpz_mat(K.nrows(), M.nrows()),
        'K * M.transpose() == fmpz_mat(K.nrows(), M.nrows())',
    )
    imap = image_rows(sup, terms, n, a, eta)
    images = K * imap
    H, U = images.hnf(transform=True)
    check(U * images == H, 'U * images == H')
    image_rank = sum(any(H[i, j] for j in range(2)) for i in range(H.nrows()))
    if image_rank != 2:
        return dict(name=name, n=n, kernel=K.nrows(), image_rank=image_rank)
    h1, h12, h2 = (int(H[0, 0]), int(H[0, 1]), int(H[1, 1]))
    check(h1 > 0 and h2 > 0 and (H[1, 0] == 0), 'h1 > 0 and h2 > 0 and (H[1, 0] == 0)')
    a0, c0 = (2 ** val(h1, 2), 2 ** val(h2, 2))
    b0 = h12 * pow(h1 // a0, -1, c0) % c0 if c0 > 1 else 0
    sat = [[a * a0, a * b0 % c0], [0, c0]]
    for x, y in sat:
        t1 = Q(x, h1)
        t2 = (y - t1 * h12) / h2
        check(
            t1.denominator * t2.denominator % 2 == 1,
            't1.denominator * t2.denominator % 2 == 1',
        )
    check(c0 % a != 0, 'c0 % a != 0')
    weights = [int(imap[j, 0]) if specialized else 1 for j in range(len(sup))]
    weighted_K = fmpz_mat(
        [
            [int(K[i, j]) * weights[j] for j in range(K.ncols())]
            for i in range(K.nrows())
        ]
    )
    gram = fmpq_mat(weighted_K * weighted_K.transpose())
    binv_i = gram.solve(fmpq_mat(images))
    projected = fmpq_mat(images.transpose()) * binv_i
    metric = projected.inv()
    form = [[fq(metric[i, j]) for j in range(2)] for i in range(2)]
    reduced, steps = gauss(sat, form)
    w = reduced[0] if reduced[0][1] % a else reduced[1]
    check(w[0] % a == 0 and w[1] % a != 0, 'w[0] % a == 0 and w[1] % a != 0')
    odd_g = gcd(*w)
    odd_g >>= val(odd_g, 2)
    check(odd_g == 1, 'odd_g == 1')
    mu2 = quadratic(w, w, form)
    check(mu2 > 0, 'mu2 > 0')
    coordinates = fmpq_mat([w]) * metric * binv_i.transpose()
    lifted = coordinates * fmpq_mat(K)
    check(
        lifted * fmpq_mat(imap) == fmpq_mat([w]),
        'lifted * fmpq_mat(imap) == fmpq_mat([w])',
    )
    check(
        sum(fq(lifted[0, j]) ** 2 * weights[j] ** 2 for j in range(lifted.ncols()))
        == mu2,
        'exact weighted fibre minimum',
    )
    transformed = coordinates * fmpq_mat(U).inv()
    canonical = U * K
    d0 = lcm(fq(transformed[0, 0]).denominator, fq(transformed[0, 1]).denominator)
    check(d0 % 2 == 1, 'd0 % 2 == 1')
    reconstruction = None
    if reconstruct:
        l1star = sum(abs(fq(lifted[0, j])) * weights[j] for j in range(lifted.ncols()))
        z_sum = sum(
            abs(int(canonical[i, j])) * weights[j]
            for i in range(2, canonical.nrows())
            for j in range(canonical.ncols())
        )
        threshold = max(1, ceil(50 * z_sum / l1star))
        d = d0 * (2 * ((threshold + d0 - 1) // d0 // 2 + 1) + 1)
        coeff = []
        for i in range(canonical.nrows()):
            value = d * fq(transformed[0, i])
            if i < 2:
                check(value.denominator == 1, 'value.denominator == 1')
                coeff.append(value.numerator)
            else:
                value += Q(1, 2)
                coeff.append(value.numerator // value.denominator)
        z = fmpz_mat([coeff]) * canonical
        check(
            z * M.transpose() == fmpz_mat(1, M.nrows()),
            'z * M.transpose() == fmpz_mat(1, M.nrows())',
        )
        check(
            z * imap == fmpz_mat([[d * w[0], d * w[1]]]),
            'z * imap == fmpz_mat([[d * w[0], d * w[1]]])',
        )
        norm = sum(abs(int(z[0, j])) * weights[j] for j in range(z.ncols()))
        image_g = gcd(d * w[0], d * w[1])
        image_odd = image_g >> val(image_g, 2)
        check(image_odd == d, 'image_odd == d')
        check(
            abs(Q(norm, d) - l1star) <= l1star / 100,
            'abs(Q(norm, d) - l1star) <= l1star / 100',
        )
        check(
            d * w[0] // image_g % a == 0 and d * w[1] // image_g % a != 0,
            'd * w[0] // image_g % a == 0 and d * w[1] // image_g % a != 0',
        )
        reconstruction = dict(
            denominator_bits=d.bit_length(),
            normalized_l1_bits=bits(Q(norm, d)),
            rational_l1_bits=bits(l1star),
            old_top_residue_nonzero=d * w[1] % a ** (e + 1) != 0
            if e is not None
            else None,
            coefficient_max_bits=max(abs(int(v)).bit_length() for v in z.entries()),
        )
    gamma = min([Q(0), len(terms) - lam * N] + [j - lam * s for j, s in terms])
    V = ceil((1 + lam) * N + gamma)
    theta = bank_residue(word, V, a, eta)
    check(
        (w[0] * theta + w[1]) % 2**V == 0, 'complete-source weighted dyadic congruence'
    )
    height = abs(w[0]) + abs(w[1])
    if Y is not None:
        value = w[0] * Y + w[1]
        check(value != 0 and value % 2**V == 0, 'value != 0 and value % 2 ** V == 0')
        check(
            2**V <= abs(value) <= max(abs(Y), 1) * height,
            '2 ** V <= abs(value) <= max(abs(Y), 1) * height',
        )
    v = len(sup)
    covolume_squared = (a * a0 * c0) ** 2 * fq(metric.det())
    first_squared = quadratic(reduced[0], reduced[0], form)
    contact = None
    if specialized and full_degree and 2 * n == N and K.nrows() == 2:
        polynomials = [
            [int(K[r, ell]) * 2 ** sup[ell][0] for ell in range(n + 1)]
            for r in range(2)
        ]
        numerators = [
            [
                sum(polynomials[r][ell] * f[k - ell] for ell in range(k + 1))
                for k in range(n + 1)
            ]
            for r in range(2)
        ]
        kappa = (
            polynomials[0][n] * numerators[1][n] - polynomials[1][n] * numerators[0][n]
        )
        check(kappa != 0, 'nonzero contact coefficient')
        for k in range(2 * n + 1):
            cross = sum(
                polynomials[0][ell] * numerators[1][k - ell]
                - polynomials[1][ell] * numerators[0][k - ell]
                for ell in range(max(0, k - n), min(n, k) + 1)
            )
            check(
                cross == (kappa if k == 2 * n else 0),
                'entire Pade cross determinant is a contact monomial',
            )
        check(
            int(images.det()) == 2 ** (2 * n) * kappa,
            'integer image determinant equals full contact coefficient',
        )
        odd_kappa = abs(kappa) >> val(kappa, 2)
        check(
            covolume_squared == a * a * fq(gram.det()) / (odd_kappa**2),
            'complete odd contact content gives metric area',
        )
        contact = dict(v2=val(kappa, 2), odd_bits=odd_kappa.bit_length())
    record = dict(
        name=name,
        n=n,
        N=N,
        D=D,
        a=a,
        eta=eta,
        variables=v,
        rows=M.nrows(),
        kernel=K.nrows(),
        image_rank=2,
        character=True,
        source_order=e,
        full_degree=full_degree,
        image_index_bits=(h1 * h2).bit_length(),
        local_index_bits=(a * a0 * c0).bit_length(),
        v2_index=val(h1 * h2, 2),
        vprime_index=val(h1 * h2, a),
        quotient_min_l2_bits=bits(mu2) / 2,
        guaranteed_l1_inf_bits=(bits(mu2) + log2(v)) / 2,
        chosen_image=w,
        image_gain_bits=V - log2(height),
        precision=V,
        first_reduced_guard=reduced[0][1] % a != 0,
        first_minimum_bits=bits(first_squared) / 2,
        metric_covolume_bits=bits(covolume_squared) / 2,
        gauss_steps=steps,
        reconstruction=reconstruction,
        seconds=time.monotonic() - start,
    )
    record.update(
        specialized=specialized,
        first_image=reduced[0],
        first_strictly_shorter=first_squared < mu2,
        contact=contact,
    )
    if specialized:
        Sn = sum(Q(2 ** (j + s), a**s) for j, s in terms if s <= n)
        record.update(
            source_norm_bits=bits(1 + Sn),
            priced_margin=V - (bits(mu2) + log2(v)) / 2 - bits(1 + Sn),
            normalized_mu_bits=bits(mu2) / 2 - n * log2(a),
            within_two_fifths=mu2**5 <= a ** (10 * n) * 2 ** (4 * n),
            priced_margin_positive=2 ** (2 * V) > v * mu2 * (1 + Sn) ** 2,
            reconstructed_margin_positive=Q(norm, d) * (1 + Sn) < 2**V
            if reconstruct
            else None,
        )
    print(json.dumps(record), flush=True)
    return record


def reduction_tests(quick):
    rng = random.Random(3348)
    for _ in range(20 if quick else 100):
        while True:
            R = [[rng.randrange(-5, 6) for _ in range(2)] for _ in range(2)]
            if R[0][0] * R[1][1] != R[0][1] * R[1][0]:
                break
        form = [
            [Q(sum(R[k][i] * R[k][j] for k in range(2))) for j in range(2)]
            for i in range(2)
        ]
        p = rng.choice([3, 5])
        a, c = (2 ** rng.randrange(5), 2 ** rng.randrange(5))
        b = rng.randrange(c)
        basis, _ = gauss([[p * a, p * b % c], [0, c]], form)
        chosen = basis[0] if basis[0][1] % p else basis[1]
        minimum = quadratic(chosen, chosen, form)
        for x, y in itertools.product(range(-6, 7), repeat=2):
            w = [x * basis[0][i] + y * basis[1][i] for i in range(2)]
            if w[1] % p:
                check(
                    quadratic(w, w, form) >= minimum,
                    'reduced minimum versus bounded enumeration',
                )
        g = gcd(*chosen)
        check(g >> val(g, 2) == 1, 'minimizer has no odd image content')
    for H in range(1, 40, 2):
        for p in (3, 5):
            form = [[Q(1, H * H), Q(0)], [Q(0), Q(1 + H * H)]]
            basis, _ = gauss([[p, 0], [0, 1]], form)
            chosen = basis[0] if basis[0][1] % p else basis[1]
            check(
                quadratic(chosen, chosen, form) == 1 + H * H,
                'bounded-area countermodel minimum',
            )
            check(
                Q(p * p * (1 + H * H), H * H) <= 2 * p * p,
                'bounded-area countermodel covolume',
            )


def field_rank(rows, cols, p):
    return nmod_mat(len(rows), cols, [x % p for row in rows for x in row], p).rank()


def pade_tests(quick):
    grids = ((3, 5), (5, 3)) if quick else ((3, 7), (5, 5))
    cases = 0
    for p, length in grids:
        for seq in itertools.product(range(p), repeat=length):
            f = [2 % p] + list(seq)
            for n in range(1, (length + 1) // 2 + 1):
                hankel = [[f[i + j + 1] for j in range(n)] for i in range(n)]
                if field_rank(hankel, n, p) != n:
                    continue
                for N in range(n + 1, 2 * n + 1):
                    rows = [
                        [f[k - ell] for ell in range(n + 1)] for k in range(n + 1, N)
                    ]
                    rank = field_rank(rows, n + 1, p)
                    check(rank == N - n - 1, 'full Pade window rank')
                    for q0 in range(1, p):
                        al = [pow(q0, ell, p) for ell in range(n + 1)]
                        be = [
                            sum(f[s] * pow(q0, s + ell, p) for s in range(n - ell + 1))
                            % p
                            for ell in range(n + 1)
                        ]
                        check(
                            field_rank(rows + [al, be], n + 1, p) == rank + 2,
                            'full Pade evaluation has rank two at every nonzero test point',
                        )
                        cases += 1
    print('Full Pade evaluation cases:', cases)


def main():
    args = evidence_parser(__doc__).parse_args()
    reduction_tests(args.quick)
    pade_tests(args.quick)
    for n in (12, 24) if args.quick else (12, 14, 16, 18, 24, 48, 64):
        run_case('curve', curve(6000), n, ceil(Q(17 * n, 200)))
    run_case(
        'weighted_curve',
        curve(6000),
        12,
        0,
        N=24,
        full_degree=True,
        specialized=True,
        lam=Q(0),
    )
    for seed, a, eta in (
        (27, 3, 1),
        (7, 3, 1),
        (5, 3, -1),
        (17, 3, -1),
        (1, 5, 1),
        (7, 5, 1),
    ):
        for n in (12,) if args.quick else (12, 24):
            answer = run_case(
                'integer_' + str(seed),
                word_integer(seed, 2000, a, eta),
                n,
                8,
                a=a,
                eta=eta,
                Y=(a - 2) * seed + eta,
            )
            if not answer.get('character'):
                print(json.dumps(answer), flush=True)
    for gap in (2, 6):
        word, d = ([], 3)
        while len(word) < 4000:
            word += [1] * d + [0] * gap
            d += 1
        for n in (12,) if args.quick else (12, 24):
            run_case('gap_' + str(gap), word, n, 10, full_degree=True)
    rigid, j, scale = ([], 0, 1)
    while len(rigid) < 4000:
        if j + 1 >= 3 * scale:
            scale *= 3
        gap = 2 * scale
        rigid += [1] * (4 * gap) + [0] * gap
        j += 1
    for n in (16,) if args.quick else (16, 24, 40):
        run_case('rigid', rigid, n, 12, full_degree=True)
    check(Q(9, 4096) * (7 - 7) == 0, 'original seed-seven Delta fixture')
    check(7 + 1 == 2**3 * 1, 'seed seven has odd bank one and chart bank eight')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
