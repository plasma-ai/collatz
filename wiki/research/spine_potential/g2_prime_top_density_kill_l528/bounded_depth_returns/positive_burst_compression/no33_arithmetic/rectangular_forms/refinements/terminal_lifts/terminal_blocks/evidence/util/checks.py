"""Finite arithmetic obligations for the terminal parity arguments."""

from fractions import Fraction as F
import itertools
import math
import flint
from core import (
    require,
    word,
    exponents,
    local_word,
    int_rows,
    kernel_hnf,
    small_kernel,
    moment,
    val,
    int_val,
    profile,
    construct,
    budget,
    norm,
)
from formulas import corner, gaussian
from dual import certificate


def terminal_case(n, eps):
    _, u, K = construct(n, eps)
    b, c = (n + 1) // 2, n - (n + 1) // 2 + 1
    expected = 3 * u[1 - c]
    pp = [profile(r, n, u) for r in K]
    require(min(p['a'] for p in pp) == expected, 'Exact weighted lattice minimum')
    require(
        min(p['beta'] for p in pp if p['beta'] is not None) == expected,
        'Exact first-tail image valuation',
    )
    for r, p in zip(K, pp):
        require(
            (p['beta'] == expected) == bool(r[c + n] % 2),
            'Prescribed coordinate is the normalized tail character',
        )
    require(any(r[c + n] % 2 for r in K), 'Inhabited odd class')
    for size in (n, n + 1):
        mat = []
        for i in range(1, size + 1):
            es = [u[i - k] for k in range(c, c + size)]
            hi = max(es)
            mat.append([8**e * 9 ** (hi - e) for e in es])
        require(
            int_val(int(flint.fmpz_mat(mat).det()), 2) == size * expected,
            'Unscaled consecutive determinant has the claimed valuation',
        )
    require(b == len(K), 'Terminal rank')
    return K


def parity_checks(quick):
    words = (
        ('000000000', '001000100')
        if quick
        else (format(code, '09b') for code in range(512))
    )
    count = 0
    for bits in words:
        terminal_case(3, local_word(3, bits))
        count += 1
    require(count == (2 if quick else 512), 'Complete declared local coverage')
    for n in (6,) if quick else (6, 12, 18, 24):
        for name in ('tm', 'p10', 'rand', 'zero'):
            K = terminal_case(n, word(name, 20 * n + 4))
            c = n - (n + 1) // 2 + 1
            require(
                min(norm(r) for r in K if r[c + n] % 2) <= budget(n),
                'Finite paid odd witness',
            )


def initial_failures():
    cases = [
        (2, '010010', [0, 3, 4], 3, 12),
        (5, '000010101000000', [0, 4, 5, 6, 7, 8, 9, 10], 6, 12),
    ]
    for n, bits, cols, alpha, beta in cases:
        _, u, K = construct(n, local_word(n, bits), cols)
        pp = [profile(r, n, u) for r in K]
        require(min(p['a'] for p in pp) == alpha, 'Adaptive-support alpha')
        require(
            min(p['beta'] for p in pp if p['beta'] is not None) == beta,
            'Adaptive-support beta exceeds alpha',
        )


def saturation_checks(quick):
    count = 0
    for n in (3,) if quick else (3, 6, 12):
        for name in ('zero', 'tm', 'p10', 'rand'):
            _, u = exponents(n, word(name, 20 * n + 4))
            c = n - (n + 1) // 2 + 1
            for b in (2, 3):
                cols = list(range(c, min(2 * n + 1, c + n + b)))
                mat = int_rows(u, range(1, n + 1), cols)
                K, L = kernel_hnf(mat, len(cols)), small_kernel(mat, len(cols))
                require(
                    flint.fmpz_mat(K).hnf() == flint.fmpz_mat(L).hnf(),
                    'The full integral row lattices agree with augmented HNF',
                )
                count += 1
    require(count == (8 if quick else 24), 'Saturation comparison domain')


def formula_checks(quick):
    for n in (3, 12) if quick else (3, 6, 9, 12, 15, 24, 48, 96):
        r, u = corner(n)
        c = n - (n + 1) // 2 + 1
        require(
            all(moment(r, i, u) == 0 for i in range(1, n + 1)),
            'Explicit corner formula annihilates every original row',
        )
        require(
            math.gcd(*r) == 1 and r[c + n] % 2 == 1,
            'Primitive corner formula lies in the actual odd class',
        )
        p = profile(r, n, u)
        require(
            p['delta'] == 0 and p['beta'] == 3 * u[1 - c],
            'Corner formula has exactly the predicted weighted tail',
        )
        bound = 2 ** (2 * n) * 9 ** (2 * n * n + 2 * n + 1)
        require(norm(r) <= bound <= budget(n), 'All corner formula costs are paid')
    for n in (40,) if quick else (40, 48):
        r = gaussian(n)
        u = {h: h * (h - 1) // 2 for h in range(-2 * n, 2 * n + 2)}
        require(
            all(moment(r, i, u) == 0 for i in range(1, n + 1)),
            'Gaussian rows vanish exactly',
        )
        p = profile(r, n, u)
        require(
            p['a'] == p['beta'] == 3 * n * (n - 1) // 2,
            'Gaussian weighted excess is zero',
        )
        require(
            min(val(x, 2) for x in r if x) == 0 and p['beta'] >= 54 * n + 7,
            'The old common-coordinate test fails on this paid vector',
        )
        require(norm(r) <= budget(n), 'Primitive Gaussian height is fully paid')


def packet_checks():
    n, M, b, c = 48, 864, 24, 25
    eps = [0] * (20 * n + 4)
    for j in range(24):
        eps[M + b - 2 - j] = 1 - j % 2
    for rank, expected_bits in ((1, 54239), (2, 29286), (4, 16903)):
        cols = list(range(c, c + n + rank))
        _, u, K = construct(n, eps, cols, small=True)
        require(len(K) == rank, 'Exact packet kernel rank')
        odd = [r for r in K if r[c + n] % 2]
        require(bool(odd), 'Packet has an odd integral vector')
        r = min(odd, key=norm)
        require(profile(r, n, u)['delta'] == 0, 'Packet weighted excess is zero')
        require(
            norm(r).bit_length() == expected_bits, 'Reconstructed full vector height'
        )
        if rank == 1:
            require(
                math.gcd(*r) == 1 and norm(r) > budget(n),
                'Primitive rank-one generator refutes every smaller integral ray member',
            )
        else:
            require(
                norm(r) <= budget(n),
                'Additional jointly saturated coordinates repair price',
            )
    require(budget(n).bit_length() == 44171, 'Unchanged original budget')


def content_checks(quick):
    for n, name, expected in (
        (12, 'tm', True),
        (18, 'tm', False),
        (18, 'p10', False),
        (24, 'tm', False),
        (24, 'p10', False),
        (24, 'zero', False),
    ):
        if quick and n == 24:
            continue
        _, u, K = construct(n, word(name, 20 * n + 4))
        cols = [k for k in range(2 * n + 1) if any(r[k] for r in K)]
        gg = [math.gcd(*(r[k] for r in K)) for k in cols]
        Gamma = flint.fmpz_mat([[r[k] // g for k, g in zip(cols, gg)] for r in K])
        mat = int_rows(u, range(1, n + 1), cols)
        AG = flint.fmpz_mat([[a * g for a, g in zip(row, gg)] for row in mat])
        require(
            AG * Gamma.transpose() == flint.fmpz_mat(n, len(K)),
            'Exact residual lattice keeps all coordinate contents',
        )
        det = int((Gamma * Gamma.transpose()).det())
        left_squared = len(K) ** 2 * max(gg) ** 2 * det
        require(
            (left_squared <= budget(n) ** 2) == expected,
            'The proposed complete covolume bound has the stated finite outcome',
        )
        if n == 24 and name in ('tm', 'p10'):
            require(det > budget(n) ** 2, 'Residual covolume alone exceeds full budget')


def dual_checks(quick):
    for name in ('tm', 'p10'):
        n = 12 if quick else 24
        upper, lower = certificate(n, name)
        require(upper <= budget(n), 'Finite odd primal certificate is paid')
        if not quick:
            require(
                upper <= 5 * lower, 'Exact primal-dual bracket is within factor five'
            )


def rank_mod(A, p=65537):
    A = [list(row) for row in A]
    row = 0
    for j in range(len(A[0])):
        k = next((k for k in range(row, len(A)) if A[k][j] % p), None)
        if k is None:
            continue
        A[k], A[row] = (A[row], A[k])
        inv = pow(A[row][j], -1, p)
        A[row] = [x * inv % p for x in A[row]]
        for k in range(row + 1, len(A)):
            t = A[k][j]
            if t:
                A[k] = [(x - t * y) % p for x, y in zip(A[k], A[row])]
        row += 1
        if row == len(A):
            break
    return row


def compare(n, name):
    M = 18 * n
    eps = word(name, M + 4 * n, 17)
    C = [0]
    for e in eps:
        C.append(C[-1] + e)
    p = 65537
    q = 8 * pow(9, -1, p) % p
    A = [
        [
            pow(q, (i - k) * (i - k - 1) // 2 + C[M + i - k] - C[M], p)
            for k in range(2 * n + 1)
        ]
        for i in range(1, n + 1)
    ]
    A0 = [
        [pow(q, (i - k) * (i - k - 1) // 2, p) for k in range(2 * n + 1)]
        for i in range(1, n + 1)
    ]
    ranks = []
    for c in [0, 1]:
        R = [
            [(eps[M + i - k] - c) * A[i - 1][k] % p for k in range(2 * n + 1)]
            for i in range(1, n + 1)
        ]
        ranks.append(rank_mod(R, p))
    return dict(
        test='gaussian_comparison',
        n=n,
        word=name,
        stacked_rank_mod_prime=rank_mod(A + A0, p),
        intersection_dimension_upper=2 * n + 1 - rank_mod(A + A0, p),
        binary_q_difference_residual_ranks=ranks,
        prime=p,
    )


def local_word_matrix(D):
    q = F(8, 9)
    words = [[0] * D] + [[int(j == k) for j in range(D)] for k in range(D)]
    A = [[q ** (-sum(w[:k])) for k in range(D + 1)] for w in words]
    mat = flint.fmpq_mat(
        [[flint.fmpq(x.numerator, x.denominator) for x in row] for row in A]
    )
    dd = mat.det()
    det = F(int(dd.p), int(dd.q))
    require(det == (1 / q - 1) ** D, 'Exact arithmetic obligation')
    return dict(test='q_difference_local_independence', D=D, det=str(det))


def structural_checks(quick):
    for n in (4,) if quick else (4, 8, 16, 32):
        for name in ('tm', 'p10', 'rand'):
            result = compare(n, name)
            require(
                result['stacked_rank_mod_prime'] == 2 * n
                and result['binary_q_difference_residual_ranks'] == [n, n],
                'Full Gaussian defect and exact one-dimensional kernel intersection',
            )
    for degree in range(1, 11):
        local_word_matrix(degree)


def native_controls():
    cases = [
        (3, -1, [1]),
        (3, -1, [5, 7, 10]),
        (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
        (5, 1, [1, 3, 8, 4, 2]),
        (5, 1, [13, 33, 83, 208, 104, 52, 26]),
        (5, 1, [17, 43, 108, 54, 27, 68, 34]),
    ]
    for a, sign, cycle in cases:
        successor = [x // 2 if x % 2 == 0 else (a * x + sign) // 2 for x in cycle]
        require(
            successor == cycle[1:] + cycle[:1], 'Every native shortcut cycle closes'
        )
    require(
        2**524 > 3**330 and 2**524 < 5**330,
        'Multiplier three pays the leading full price; multiplier five does not',
    )
    require(3**41 < 2**65, 'Exact log bound in the full integer consumer')
    r = [-999936, 1262080, 0, 0, -531441]
    u = {h: h * (h - 1) // 2 for h in range(-4, 5)}
    require(
        moment(r, 1, u) == moment(r, 2, u) == 0 and math.gcd(*r) == 1,
        'Full non-S graph denominator witness',
    )
    require(r[1] == 2**9 * 5 * 17 * 29, 'All primitive non-S factors retained')


def graph_ray_checks():
    n = 32
    pivot = list(range(8)) + list(range(41, 65))
    free = [k for k in range(65) if k not in pivot]
    for name, expected_bits in (('tm', 39737), ('p10', 32929)):
        _, u = exponents(n, word(name, 20 * n + 4))
        A = flint.fmpq_mat(
            [
                [flint.fmpq(8 ** u[i - k], 9 ** u[i - k]) for k in range(65)]
                for i in range(1, 33)
            ]
        )
        B = flint.fmpq_mat([[A[i, k] for k in pivot] for i in range(32)])
        D = flint.fmpq_mat([[A[i, k] for k in free] for i in range(32)])
        H = -(B.inv() * D)
        require(
            all(
                val(F(int(H[i, j].numerator), int(H[i, j].denominator)), 3) >= 0
                for i in range(32)
                for j in range(33)
                if H[i, j]
            ),
            'Complete graph verifies 3-maximality of the chosen pivot',
        )
        heights = []
        for j, k in enumerate(free):
            xs = [
                F(int(H[i, j].numerator), int(H[i, j].denominator)) for i in range(32)
            ]
            den = math.lcm(*(x.denominator for x in xs))
            r = [0] * 65
            r[k] = den
            for a, x in zip(pivot, xs):
                r[a] = int(x * den)
            require(math.gcd(*r) == 1, 'Complete denominator gives the primitive ray')
            require(
                all(moment(r, i, u) == 0 for i in range(1, 33)),
                'Every graph ray satisfies the original rational rows',
            )
            require(
                norm(r) > budget(32), 'Every elementary 3-adic ray exceeds the budget'
            )
            heights.append(norm(r))
        require(
            min(heights).bit_length() == expected_bits,
            'Exact smallest graph-ray height',
        )


def pair_checks(quick):
    q, z = F(8, 9), F(128, 243)
    for n in (4,) if quick else (4, 8):
        M, d = 18 * n, 2 * n
        base = M - d
        t = q**M * z
        for name in ('tm', 'p10', 'rand'):
            C, u, K = construct(n, word(name, 20 * n + 4), list(range(d + 1)))
            v, w = K[:2]
            tails = [F(0)]
            for h in range(1, d + 1):
                tails.append(
                    tails[-1]
                    + q ** (base * h + h * (h - 1) // 2 + C[base + h] - C[base]) * z**h
                )

            def evaluate(r):
                return (
                    sum((r[k] * t**k * tails[d - k] for k in range(d + 1)), F(0)),
                    sum((r[k] * t**k for k in range(d + 1)), F(0)),
                )

            pv, qv = evaluate(v)
            pw, qw = evaluate(w)
            es = [
                sum(
                    v[k] * moment(w, n + 1 + i - k, u)
                    - w[k] * moment(v, n + 1 + i - k, u)
                    for k in range(i + 1)
                )
                for i in range(n)
            ]
            predicted = (
                z ** (M + n + 1 - base)
                * q
                ** (
                    M * (M - 1) // 2
                    + C[M]
                    + M * (n + 1)
                    - base * (base - 1) // 2
                    - C[base]
                )
                * sum((e * t**i for i, e in enumerate(es)), F(0))
            )
            require(
                pv * qw - pw * qv == predicted,
                'Independently evaluated prefix determinant equals the finite tail polynomial',
            )
