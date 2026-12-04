"""Exact coherent bases, primitive quotient witnesses and complete source exchanges.

Finite fixtures assert no infinite ordinary native history.
"""

from fractions import Fraction as F
from math import gcd

from .checks import require as checked_require

checks = 0


def require(condition, message):
    global checks
    checks += 1
    checked_require(condition, message)


def determinant(M):
    a, b, c = M
    return (
        a[0] * (b[1] * c[2] - b[2] * c[1])
        - a[1] * (b[0] * c[2] - b[2] * c[0])
        + a[2] * (b[0] * c[1] - b[1] * c[0])
    )


def mm(A, B):
    return [
        [sum((A[i][k] * B[k][j] for k in range(3)), F(0)) for j in range(3)]
        for i in range(3)
    ]


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), F(0))


def inverse(M):
    A = [[F(t) for t in row] + [F(i == j) for j in range(3)] for i, row in enumerate(M)]
    for j in range(3):
        i = next(i for i in range(j, 3) if A[i][j])
        A[i], A[j] = A[j], A[i]
        p = A[j][j]
        A[j] = [t / p for t in A[j]]
        for i in range(3):
            if i != j:
                p = A[i][j]
                A[i] = [x - p * y for x, y in zip(A[i], A[j])]
    return [row[3:] for row in A]


def native_word(gaps):
    return [e for k in gaps for e in [0] * (k - 1) + [1]]


def carry(P, Q, c0, c1, tape):
    C = 0
    for n, e in enumerate(tape):
        C = P * C + Q**n * (c1 if e else c0)
    return C


def source(P, Q, c0, c1, tape):
    C, H = carry(P, Q, c0, c1, tape), len(tape)
    mod = Q**H
    m = -C * pow(P**H, -1, mod) % mod
    if m == 0:
        m = mod
    x = m
    for e in tape:
        numerator = P * x + (c1 if e else c0)
        require(numerator % Q == 0, 'original ordinary source at every depth')
        x = numerator // Q
    require(Q**H * x == P**H * m + C, 'complete original-source affine row')
    return m, x, C


def basis_test(K):
    a, b = F(9, 8) ** K, F(9, 8) ** (K + 1)
    E0, E1 = [F(0), 1 - a, F(-1, 8)], [F(0), 1 - b, F(-1, 8)]
    eps = [0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0]
    gaps = [K + e for e in eps]
    tape = native_word(gaps)
    m, x, Cfull = source(9, 8, 5, 7, tape)
    # A native x-cylinder alone need not have an odd final endpoint. The z
    # coordinate must retain that additional terminal condition explicitly.
    if x % 2 == 0:
        m += 8 ** len(tape)
        x += 9 ** len(tape)
    require(
        x % 2 == 1 and 8 ** len(tape) * x == 9 ** len(tape) * m + Cfull,
        'terminal odd lift is paid in the original source',
    )
    require(m % 2 == 1, 'native original source odd')
    z0 = F(m + 5, 2)
    require(z0.denominator == 1, 'integer shifted source')
    r = [F(1), F(1), F(0)]
    B = [r, E0, E1]
    Uprod = [[F(i == j) for j in range(3)] for i in range(3)]
    B0 = [row[:] for row in B]
    H, Cz, z = 0, 0, z0
    # Each K uses one unchanged source for all twelve tested returns.
    for k, e in zip(gaps, eps):
        ae = a if e == 0 else b
        U = [[ae, F(1 - e), F(e)], [F(0), F(1), F(0)], [F(0), F(0), F(1)]]
        nextB = mm(U, B)
        Cz = 9**k * Cz + 8 ** (H + k - 1)
        H += k
        R = [F(9, 8) ** H, F(1), -F(Cz, 8**H)]
        require(nextB == [R, E0, E1], 'exact overlapping coherent basis')
        require(mm(nextB, inverse(B)) == U, 'basis transition independently solved')
        require(
            determinant(nextB) == ae * determinant(B), 'unpaid determinant multiplier'
        )
        require(
            determinant(nextB) == -(F(9, 8) ** H) * F(9**K, 8 ** (K + 2)),
            'full coherent determinant',
        )
        z = ae * z + F(1, 8)
        require(z.denominator == 1, 'same-source event endpoint integral')
        require(dot(R, [z0, 0, -1]) == z, 'source evaluation retained')
        require(
            dot(E0, [z0, 0, -1]) == dot(E1, [z0, 0, -1]) == F(1, 8),
            'both defect source values positive',
        )
        Uprod = mm(U, Uprod)
        require(mm(Uprod, B0) == nextB, 'whole finite transfer with initial basis')
        require(Uprod[0][0] == F(9, 8) ** H, 'unstable original-source coefficient')
        require(
            Uprod[0][1] >= 0 and Uprod[0][2] >= 0,
            'signed cancellation not supplied by triangular coefficients',
        )
        require(
            z / F(9, 8) ** H == z0 + F(Uprod[0][1] + Uprod[0][2], 8) / F(9, 8) ** H,
            'terminal source value in coherent telescope',
        )
        B = nextB
    require(2 * z - 5 == x, 'return basis reconnects to original Collatz endpoint')
    return dict(
        K=K,
        source=str(m),
        source_bits=m.bit_length(),
        H=H,
        gaps=gaps,
        terminal_z=str(z),
        determinant=str(determinant(B)),
        terminal_product=[str(t) for t in Uprod[0]],
    )


def primitive(v):
    g = 0
    for t in v:
        g = gcd(g, abs(t))
    return [t // g for t in v], g


def general_content(P, Q, c0, c1, K):
    Delta, d = c1 - c0, P - Q
    rows = []
    contents = []
    for k in (K, K + 1):
        C = c0 * ((P**k - Q**k) // d) + Delta * Q ** (k - 1)
        row = [0, Q**k - P**k, -C]
        row, g = primitive(row)
        rows.append(row)
        contents.append(g)
    raw = -Delta * d * P**K * Q ** (K - 1)
    dt = determinant([[1, 1, 0]] + rows)
    require(
        dt * contents[0] * contents[1] == raw,
        'general family full raw and primitive content',
    )
    return dict(
        P=P,
        Q=Q,
        K=K,
        Delta=Delta,
        d=d,
        row_contents=contents,
        primitive_det=str(dt),
        raw_det=str(raw),
    )


def native_z_prefix(z, cap=100):
    tape = []
    for _ in range(cap):
        if z % 8 == 0:
            e = 0
        elif z % 8 == 7:
            e = 1
        else:
            break
        tape.append(e)
        z = (9 * z + e) // 8
    return tape, z


def descent_test():
    k, l, h = 2, 2, 271
    hp = (9**k * h + 1) // 8**l
    require(
        h % 8 == hp % 8 == 7 and 8**l * hp == 9**k * h + 1,
        'exact quotient-descent fixture',
    )
    z = 8 ** (k - 1) * h
    actual, end = native_z_prefix(z)
    proposed, badend = native_z_prefix(h)
    require(actual[:4] == [0, 1, 0, 1], 'actual source has two complete returns')
    require(
        proposed == [1] and badend % 8 not in (0, 7),
        'smaller quotient fails next native block',
    )
    prices = []
    for K in (10, 20, 40, 44):
        # A finite two-return source with the prescribed primitive residues.
        modulus = 8 ** (K + 1)
        h = ((7 * 8**K - 1) * pow(9**K, -1, modulus)) % modulus
        require(
            h % 8 == 7 and (9**K * h + 1) % 8**K == 0, 'long-gap fixed finite source'
        )
        require(h % 64 == (8 * K - 1) % 64, 'exact first quotient carry phase')
        r = (K - 1) % 8
        removed = K - 1 - r
        if removed:
            diff = 9 ** (K - 1) * h - 9**r * h
            v = (diff & -diff).bit_length() - 1
            expected = 3 + (removed & -removed).bit_length() - 1
            require(v == expected, 'full phase cost after repaired quotient shift')
            actual_x, proposed_x = 2 * 9 ** (K - 1) * h - 5, 2 * 9**r * h - 5
            agree = 0
            while actual_x % 2 == proposed_x % 2:
                actual_x = (3 * actual_x + 1) // 2 if actual_x % 2 else actual_x // 2
                proposed_x = (
                    (3 * proposed_x + 1) // 2 if proposed_x % 2 else proposed_x // 2
                )
                agree += 1
            require(agree == v + 1, 'exact original shortcut parity agreement')
            prices.append(
                dict(
                    K=K,
                    r=r,
                    removed=removed,
                    v2_difference=v,
                    integral_z_blocks=v // 3,
                    original_parity_blocks=(v + 1) // 3,
                    required_following_run=K - 1,
                )
            )
    return dict(
        original_x=2 * z - 5,
        quotient_x=2 * 271 - 5,
        original_tape=actual,
        quotient_tape=proposed,
        forbidden_quotient_endpoint=2 * badend - 5,
        phase_prices=prices,
    )


def exchange(P, Q, c0, c1, K, u, v):
    # Prefix and suffix are fixed zero carries; only adjacent return gaps swap.
    w = [0] * u + native_word((K, K + 1)) + [0] * v
    wp = [0] * u + native_word((K + 1, K)) + [0] * v
    m, x, C = source(P, Q, c0, c1, w)
    mp, xp, Cp = source(P, Q, c0, c1, wp)
    H = len(w)
    Delta, d = c1 - c0, P - Q
    A = Delta * d * Q ** (u + K - 1)
    B = P ** (u + K + 1)
    D = mp - m
    require(
        C - Cp == Delta * d * P ** (K + v) * Q ** (u + K - 1),
        'signed adjacent-gap commutator',
    )
    require((B * D - A) % Q**H == 0, 'full original-source exchange congruence')
    t = (B * D - A) // Q**H
    require(t != 0, 'nonzero integer transport debit')
    require(xp - x == t * P ** (H - u - K - 1), 'complete original endpoint debit')
    require(F(D) - F(A, B) == F(t * Q**H, B), 'real shift and integer lift separated')
    # A fixed source cutoff can contain only one endpoint of this exchange.
    N = min(m, mp)
    require(
        (m <= N) != (mp <= N), 'internal exchange alone loses a genuine source-cut term'
    )
    cut = N + F(c1, d)
    theta, theta_p = F(x * Q**H, P**H), F(xp * Q**H, P**H)
    require(
        (theta <= cut) != (theta_p <= cut),
        'complete fixed-cut mass has a one-sided boundary',
    )
    require(max(m, mp) > cut, 'excluded partner is outside original support')
    if (P, Q, c0, c1, K, u, v) == (9, 8, 5, 7, 2, 0, 0):
        require(
            (m, mp, H, D, A, B, t, xp - x, cut, theta_p)
            == (
                21739,
                11131,
                5,
                -10608,
                16,
                729,
                -236,
                -19116,
                F(11138),
                F(657424384, 59049),
            ),
            'pinned ordinary source and fixed-cut boundary witness',
        )
    return dict(
        P=P,
        Q=Q,
        K=K,
        u=u,
        v=v,
        H=H,
        m=str(m),
        mp=str(mp),
        D=str(D),
        A=str(A),
        B=str(B),
        t=str(t),
        endpoint_difference=str(xp - x),
        source_order=1 if D > 0 else -1,
        fixed_cut=str(cut),
        theta=str(theta),
        theta_p=str(theta_p),
        canonical_small=(3 * N + 1) // 2 if P != 5 else None,
        canonical_cut=str(F(3, 2) * cut) if P != 5 else None,
        smaller_source_bits=N.bit_length(),
        outside_inside_ratio=float(F(max(m, mp), N)),
    )


def run():
    global checks
    checks = 0
    result = {}
    result['basis'] = [basis_test(K) for K in (2, 10, 20, 40, 44)]
    result['descent'] = descent_test()
    families = [
        (9, 8, 5, 7),
        (243, 128, 251, 287),
        (2187, 2048, 2363, 2491),
        (5, 4, 1, 2),
    ]
    result['content'] = [
        general_content(*fam, K) for fam in families for K in (2, 10, 20, 40)
    ]
    result['exchanges'] = [
        exchange(*fam, K, u, v)
        for fam in families
        for K in (2, 10, 20, 40)
        for u, v in ((0, 0), (1, 3), (4, 2))
    ]
    # The ordinary positive source 27/31 fixture remains entirely separate
    # from the formal return phases and from the changing exchange realizers.
    result['checks'] = checks
    return result
