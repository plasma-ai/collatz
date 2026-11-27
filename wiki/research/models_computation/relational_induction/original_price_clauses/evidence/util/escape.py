"""Exact native clauses and finite checks; all obligations survive Python -O."""

from .common import require, affine, crt_native, follow, V, B, PBAD, v3, step
from fractions import Fraction as Q

EXIT = 'EEEEOOEO'
CORE = 'OOOOEOOEEOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOOEOEOOEOOEEEE'
require(
    len(CORE) == 74 and CORE.count('O') == 47,
    "len(CORE) == 74 and CORE.count('O') == 47",
)


def core_family():
    A, C, D = affine(CORE)
    require(A == 3**47 and D == 2**74, 'A == 3 ** 47 and D == 2 ** 74')
    tail = B * 7 + PBAD
    AT, CT, DT = affine(tail)
    k_res = CT * pow(DT, -1, 3**81) % 3**81
    num = D * (2 * k_res + 1) - C + 5 * A
    require(v3(num) == 79, 'v3(num) == 79')
    rows = []
    for t in range(1, 6):
        allowed = []
        for r in range(37, 81):
            W = 'OOE' + V * r + B * (7 * t) + PBAD
            AW, CW, DW = affine(W)
            alpha = Q(2**123 * AW, 3**79 * DW)
            beta = Q(8, 9) ** 16 * (Q(D * (2 * CW + DW) - C * DW, A * DW) + 5) - 5
            require(beta > 0, 'beta > 0')
            n = crt_native(W + 'OOOEO')
            k = follow(n, W)
            z = Q(D * (2 * k + 1) - C, A)
            require(
                z.denominator == 1 and v3(z.numerator + 5) == 32,
                'z.denominator == 1 and v3(z.numerator + 5) == 32',
            )
            m = Q(8, 9) ** 16 * (z + 5) - 5
            require(
                m.denominator == 1 and m == alpha * n + beta and (m > 0),
                'm.denominator == 1 and m == alpha * n + beta and (m > 0)',
            )
            require(
                follow(m.numerator, 'OOE' * 16 + CORE) == 2 * k + 1,
                "follow(m.numerator, 'OOE' * 16 + CORE) == 2 * k + 1",
            )
            if alpha < 1:
                require(
                    beta / (1 - alpha) < 2 ** (11 * r),
                    'beta / (1 - alpha) < 2 ** (11 * r)',
                )
                require(m < n, 'm < n')
                allowed.append(r)
            else:
                require(m > n, 'm > n')
        rows.append(dict(t=t, allowed_r=allowed))
    return dict(
        core=CORE, ternary_valuation=32, maximum_initial_OOE=16, exact_price_region=rows
    )


def escape(r, t, s, q):
    W = 'OOE' + V * r + B * (7 * t) + PBAD
    S = W + 'O' * s + 'EO' + 'OEO' * q + EXIT
    n = crt_native(S)
    k = follow(n, W)
    require(
        k % 9 == 2 and (k + 1) % 2**s == 0 and (k + 1) // 2**s & 1,
        'k % 9 == 2 and (k + 1) % 2 ** s == 0 and (k + 1) // 2 ** s & 1',
    )
    u = (3 ** (s - 1) * ((k + 1) // 2**s) - 1) // 4
    require(
        4 * u + 1 == 3 ** (s - 1) * ((k + 1) // 2**s),
        '4 * u + 1 == 3 ** (s - 1) * ((k + 1) // 2 ** s)',
    )
    require(
        v3(u + 1) == 1 and (u + 1) % 2 ** (3 * q) == 0,
        'v3(u + 1) == 1 and (u + 1) % 2 ** (3 * q) == 0',
    )
    z = (u + 1) // 2 ** (3 * q)
    require(z & 1 and v3(z) == 1, 'z & 1 and v3(z) == 1')
    a = 2 * q + 2
    X = 3**a * z - 7
    require(follow(9 * u + 2, 'OEO' * q) == X, "follow(9 * u + 2, 'OEO' * q) == X")
    require(X % 256 == 176, 'X % 256 == 176')
    require(3**a * z % 256 == 183, '3 ** a * z % 256 == 183')
    m = 2 ** (a - 1) * (z // 3) - 1
    H = 'O' * (a - 1) + 'E' + 'O' * 5 + 'EE'
    target = follow(n, S)
    require(follow(m, H) == target, 'follow(m, H) == target')
    require(
        target == (3 ** (a + 3) * z + 179) // 256,
        'target == (3 ** (a + 3) * z + 179) // 256',
    )
    require(
        m + 1 == Q(3 ** (s - 2) * (k + 1) + 2**s, 2 ** (q + s + 1)),
        'm + 1 == Q(3 ** (s - 2) * (k + 1) + 2 ** s, 2 ** (q + s + 1))',
    )
    A, C, D = affine(W)
    lam = Q(A, D)
    require(3**521 > 2**825 and lam > 1, 'minimum full-prefix expansion')
    require(k < lam * (n + 64), 'k < lam * (n + 64)')
    criterion = 3 ** (s - 2) * lam <= 2 ** (q + s)
    if criterion:
        require(0 < m < n, '0 < m < n')
    x = n
    minimum = n
    for bit in S:
        x = follow(x, bit)
        minimum = min(minimum, x)
    b = n.bit_length() - 1
    x = n
    hard = True
    for _ in range(b):
        x = step(x)
        hard &= x >= n
    y = n - 2**b
    head_clock = 0
    while y not in (1, 2) and head_clock < 200000:
        y = step(y)
        head_clock += 1
    require(y in (1, 2), 'y in (1, 2)')
    return dict(
        r=r,
        t=t,
        s=s,
        q=q,
        n=str(n),
        bits=n.bit_length(),
        m=str(m),
        target=str(target),
        source_word=S,
        head_word=H,
        paid=0 < m < n,
        safe_price_criterion=criterion,
        m_over_n=str(Q(m, n)),
        target_over_n=str(Q(target, n)),
        no_source_descent=minimum == n,
        hard=hard,
        top_bit_head_clock=head_clock,
    )


def dlog2(target, N):
    """The unique exponent class modulo 2*3**(N-1), lifted exactly."""
    require(target % 3 in (1, 2), 'target % 3 in (1, 2)')
    e = 0 if target % 3 == 1 else 1
    period = 2
    modulus = 3
    for _ in range(1, N):
        modulus *= 3
        options = [
            e + j * period
            for j in range(3)
            if pow(2, e + j * period, modulus) == target % modulus
        ]
        require(len(options) == 1, 'len(options) == 1')
        e = options[0]
        period *= 3
    require(pow(2, e, 3**N) == target % 3**N, 'pow(2, e, 3 ** N) == target % 3 ** N')
    return (e, period)


def sign_at_power(A, B, e):
    """Sign of A*2**e+B without constructing that power."""
    if A == 0:
        return (B > 0) - (B < 0)
    require(e > abs(B).bit_length() + 2, 'e > abs(B).bit_length() + 2')
    return (A > 0) - (A < 0)


def terminal_family(r=38, t=1, s=2, q=20):
    W = 'OOE' + V * r + B * (7 * t) + PBAD
    AK, CK, DK = affine(W)
    K = W.count('O')
    L = len(W)
    a = 2 * q + 2
    den_k = 3 ** (a + s - 1)
    coeff_k = 2 ** (s + 3 * q + 2)
    const_k = coeff_k - 2**s * 3 ** (a + 1) - den_k
    N = K + a + s + 1
    modulus = 3**N
    target = (
        (den_k * CK * pow(DK, -1, modulus) - const_k)
        * pow(coeff_k, -1, modulus)
        % modulus
    )
    require(v3(target + 1) == a + 1, 'v3(target + 1) == a + 1')
    e, period = dlog2(target, N)
    require(
        e % 2 == 1 and v3(e) == a and (e > L + 100),
        'e % 2 == 1 and v3(e) == a and (e > L + 100)',
    )
    AN = DK * coeff_k
    BN = DK * const_k - den_k * CK
    DN = den_k * AK
    require(
        (AN * pow(2, e, 9 * DN) + BN) % (9 * DN) == 0,
        '(AN * pow(2, e, 9 * DN) + BN) % (9 * DN) == 0',
    )
    require(sign_at_power(AN, BN, e) > 0, 'sign_at_power(AN, BN, e) > 0')
    AM = 2 ** (a + 1)
    BM = AM - 3 ** (a + 1)
    DM = 3 ** (a + 1)
    require(
        sign_at_power(AN * DM - AM * DN, BN * DM - BM * DN, e) > 0,
        'sign_at_power(AN * DM - AM * DN, BN * DM - BM * DN, e) > 0',
    )
    require(
        sign_at_power(3 * DN - 16 * AN, -16 * DN - 16 * BN, e) > 0,
        'sign_at_power(3 * DN - 16 * AN, -16 * DN - 16 * BN, e) > 0',
    )
    require(
        sign_at_power(DN - 16 * AN, -16 * DN - 16 * BN, e) > 0,
        'sign_at_power(DN - 16 * AN, -16 * DN - 16 * BN, e) > 0',
    )
    require(sign_at_power(DN - AN, -BN, e) > 0, 'sign_at_power(DN - AN, -BN, e) > 0')
    S0 = W + 'O' * s + 'EO' + 'OEO' * q
    for j in range(1, len(S0) + 1):
        A, C, D = affine(S0[:j])
        require(A >= D and C > 0, 'A >= D and C > 0')
    aa = 6
    ee = 3**aa
    zz = (2**ee + 1) // 3**aa
    mm = 2 ** (aa + 1) * (zz // 3) - 1
    require(
        follow(mm, 'O' * (aa + 1) + 'E' * ee) == 1,
        "follow(mm, 'O' * (aa + 1) + 'E' * ee) == 1",
    )
    X = 2**ee - 6
    require(
        follow(X, 'EOEE' + 'O' * (ee - 4)) == 3 ** (ee - 3) - 1,
        "follow(X, 'EOEE' + 'O' * (ee - 4)) == 3 ** (ee - 3) - 1",
    )
    ell = 2 ** (ee - 3) - 1
    require(
        follow(X, 'EOEE') == follow(ell, 'O'), "follow(X, 'EOEE') == follow(ell, 'O')"
    )
    require(
        follow(3 ** (ee - 3) - 1, 'EE')
        == follow(2 ** (ee - 4) - 1, 'O' * (ee - 4) + 'EO'),
        "follow(3 ** (ee - 3) - 1, 'EE') == follow(2 ** (ee - 4) - 1, 'O' * (ee - 4) + 'EO')",
    )
    return dict(
        r=r,
        t=t,
        s=s,
        q=q,
        a=a,
        N=N,
        e=str(e),
        period=str(period),
        n_coeff=str(AN),
        n_const=str(BN),
        n_denom=str(DN),
        n_format='(n_coeff*2**e+n_const)/n_denom',
        helper_format='2**(a+1)*(2**e+1)/3**(a+1)-1',
        known_helper_below_original=True,
        remaining_mersenne_format='2**(e-4)-1',
        remaining_mersenne_above_original=True,
        original_hard=True,
        literal_calibration=dict(a=aa, e=ee),
    )


def rational_step(y):
    require(y.denominator & 1, 'y.denominator & 1')
    return (3 * y + 1) / 2 if y.numerator & 1 else y / 2


def finite_bank_shadow():
    r, t, s, q = (38, 1, 2, 20)
    a = 2 * q + 2
    budget = 16
    ds = range(-5, 6)
    negative = [Q(-6)]
    for _ in range(budget):
        negative.append(rational_step(negative[-1]))
    require(all((y <= -1 for y in negative)), 'all((y <= -1 for y in negative))')
    maximum_v = 0
    for d in ds:
        y = Q(2 ** (a + d), 3 ** (a + 1)) - 1
        for j in range(a + d + budget + 1):
            require(y > -1, 'y > -1')
            for x in negative:
                delta = x - y
                require(
                    delta and delta.denominator & 1, 'delta and delta.denominator & 1'
                )
                numerator = abs(delta.numerator)
                maximum_v = max(maximum_v, (numerator & -numerator).bit_length() - 1)
            y = rational_step(y)
    L = a + max(ds) + budget + maximum_v + 2
    W = 'OOE' + V * r + B * (7 * t) + PBAD
    S0 = W + 'O' * s + 'EO' + 'OEO' * q
    source_tail = 'EOEE' + 'O' * (L - 4)
    n = crt_native(S0 + source_tail)
    k = follow(n, W)
    u = (3 ** (s - 1) * ((k + 1) // 2**s) - 1) // 4
    z = (u + 1) // 2 ** (3 * q)
    M = 3**a * z
    require(M % 2**L == 1 and v3(z) == 1, 'M % 2 ** L == 1 and v3(z) == 1')
    X = M - 7
    source = [X]
    for _ in range(budget):
        source.append(step(source[-1]))
    helpers = []
    for d in ds:
        m = 2 ** (a + d) * (z // 3) - 1
        require(0 < m < n, '0 < m < n')
        y = m
        for j in range(a + d + budget + 1):
            require(y not in source, 'y not in source')
            y = step(y)
        helpers.append(dict(d=d, m=str(m), head_clock_checked=a + d + budget))
    b = n.bit_length() - 1
    x = n
    for _ in range(b):
        x = step(x)
        require(x >= n, 'x >= n')
    head = n - 2**b
    head_clock = 0
    while head not in (1, 2) and head_clock < 200000:
        head = step(head)
        head_clock += 1
    require(head in (1, 2), 'head in (1, 2)')
    return dict(
        r=r,
        t=t,
        s=s,
        q=q,
        n=str(n),
        bits=n.bit_length(),
        M=str(M),
        binary_closeness=L,
        max_model_difference_v2=maximum_v,
        source_clocks_checked=budget,
        helpers=helpers,
        hard=True,
        top_bit_head_clock=head_clock,
    )


def controls():
    m = 297
    X = 4016
    require(
        follow(m, 'OEOOOOOEE') == follow(X, EXIT) == 425,
        "follow(m, 'OEOOOOOEE') == follow(X, EXIT) == 425",
    )
    rows = []
    for mult, carry in [(3, -1), (5, 1)]:
        after = (mult * m + carry) // 2
        require(after & 1, 'after & 1')
        rows.append(
            dict(
                multiplier=mult,
                carry=carry,
                head=m,
                first_value=after,
                next_required_letter='E',
                native=False,
            )
        )
    return rows
