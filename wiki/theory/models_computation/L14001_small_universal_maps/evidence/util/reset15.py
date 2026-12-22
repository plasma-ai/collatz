"""Check the reset at 15 on shortened powers and a local projection model.

The rates and biases use exact rational arithmetic on sample powers.
The separate two-loop model checks the common center, marker lifts and
translated reset cell. Neither example constructs the full map.
"""

from __future__ import annotations

from collections.abc import Callable
from fractions import Fraction as F
from math import gcd, isqrt, lcm


def _crt(*conditions: tuple[int, int]) -> tuple[int, int]:
    a, m = 0, 1
    for residue, mod in conditions:
        a += m * ((residue - a) * pow(m, -1, mod) % mod)
        m *= mod
    return a, m


def _exact(x: F | int) -> int:
    if x.denominator != 1:
        raise ArithmeticError('inexact division in the modulus-15 rates')
    return int(x)


def _residue(value: F, modulus: int) -> int:
    return (value.numerator * pow(value.denominator, -1, modulus)) % modulus


def _projection(check: Callable[[str, bool], bool]) -> None:
    """Follow both transfers through a common rational center at small depths."""
    ell, r, e, k, a = 1, 3, 7, 4, 7
    b, t = a + r - ell, e + ell
    mod = 5 ** (t + k + 1)
    normalizer = 1 + 15 ** (t + k + 2)
    scale = F(15, normalizer)
    me, mu = 26, 11
    se, su = F(3**ell * me, 5**e), F(3**r * mu, 5**e)
    gap = 3 ** (r - ell)
    ou = F(3**k * 11)
    oe = ou * F(
        5**t - gap * mu * 15**ell - me * normalizer**ell,
        5**t - me * 15**ell - gap * mu * normalizer**ell,
    )
    center = ou + su * (oe / scale**ell - ou)
    check(
        '15 reset, common center and two local orders',
        center == oe + se * (ou / scale**ell - oe)
        and _residue(center / scale**k, 3) == 2
        and _residue(5**t * center, 5) != 0
        and _residue(oe, 5) == 4
        and _residue(ou, 5) == 1,
    )
    X = 4 * 5**t
    multiplier = pow(3, b + X, mod)
    markers = []
    for digit in (2, 3, 0):
        target = digit or 4 * 15**k
        zeta = _residue(5**t * (target - center), mod) * pow(multiplier, -1, mod) % mod
        markers.append(zeta)
        # The powers at 3 are above k. Modulo the necessary power of 5
        # use reduced powers for the data in the two incoming values.
        final = center + F(multiplier * zeta, 5**t)
        check(
            f'15 reset, projection to column {digit}',
            _residue(final, 5) == digit
            and (digit != 0 or _residue(final / scale**k, 5) == 4),
        )
        for name, start, dest, slope, marker, bias in (
            ('E', oe, ou, su, mu, a),
            ('U', ou, oe, se, me, b),
        ):
            incoming = start + F(pow(3, bias + X, mod) * zeta, normalizer**ell * marker)
            projected = incoming / scale**ell
            after = dest + slope * (projected - dest)
            check(
                f'15 reset, {name} through opposite loop to {digit}',
                _residue(projected - dest, 5) == 0
                and _residue(after - target, 5 ** (k + 1)) == 0,
            )
    z2, z3, z0 = markers
    md = z3 * pow(z2, -1, 5 ** (t + 1))
    check(
        '15 reset, ordinary cleanup, terminal cleanup and translation',
        md % 5**t == 1
        and (z2 * md**3 - z0) % 5 ** (t + 1) == 0
        and (
            _crt(
                (_residue(center / scale**k, 3), 3), (_residue(final / scale**k, 5), 5)
            )[0]
            - 13
        )
        % 15
        == 1,
    )


def _input(check: Callable[[str, bool], bool]) -> None:
    """Exercise the unary pass words and saved input on small registers."""

    def run_pass(d: int, pairs: int, groups: int) -> bool:
        x, y = d * groups - 1, 2
        word = 'A' * (d - 1) + 'BA' * pairs + 'A'
        for op in (word * groups)[1:]:
            if min(x, y) <= 0:
                return False
            x, y = (x - 1, y + 2) if op == 'A' else (x + 1, y - 1)
        if x or y != (2 * d + pairs) * groups:
            return False
        # A fails and performs B. Drain the remaining Bs, then B fails.
        x, y = 1, y - 1
        while y:
            x, y = x + 1, y - 1
        return (x - 1, y + 2) == ((2 * d + pairs) * groups - 1, 2)

    primes = (3, 7, 11, 13, 17, 19, 23)
    factors = (8, 16, 25, 32, 40, 40, 50)
    check(
        '15 reset, dummy, increment, test and decrement passes',
        all(
            run_pass(2, 0, n)
            and run_pass(2, 2 * p - 4, n)
            and run_pass(1, 0, 2 * n)
            and run_pass(p, factor - 2 * p, 4 * n)
            for p, factor in zip(primes, factors, strict=True)
            for n in (3, 7, 12)
        ),
    )
    weight = 3 * 7 * 11 * 13 * 17 * 23
    repeat = lcm(*(p - 1 for p in primes)) * (4 * 5**3)
    for code in (0, 1, 7, 23):
        mod = 19 ** (code + 1)
        index = (19**code - 1) * pow(weight, -1, mod) % mod
        saved = 1 + weight * index
        # Omit the countdown prime after the last body. Use a sample
        # growth factor per round, working modulo 23 and the saved prime.
        final = 2 * saved * pow(40, repeat, 23 * mod)
        check(
            f'15 reset, saved input {code} and final countdown test',
            gcd(saved, weight) == 1
            and saved % mod == 19**code
            and final % mod == 2 * 19**code
            and final % 23 == 2,
        )


def check_reset15(check: Callable[[str, bool], bool]) -> None:
    """Test exact rate identities, divisibility, request selection and projections."""
    _projection(check)
    _input(check)
    h, s, p, q = 225, 152093, 23, 113
    check('15 reset, backup prime', all(s % i for i in range(2, isqrt(s) + 1)))
    gamma = 3 * s + 1
    lam = F(h, s)
    eta = lam**2 * gamma
    check('15 reset, choice interval', 698 < 1 / (1 - eta) < 699)
    m = 7 * p * q
    # Keep the rate identities, shortening only the powers in the clock.
    delta = 60
    R = gamma**40 * s**120
    vr = 3 * 25 * 7 * s
    Q, step = _crt((1, vr), (5, 16), (q, q * q), (1, 13 * p))
    Q += 10**150 * step
    E = Q**3
    P, step = _crt((1, vr), (1, 8), (p, p * p), (13, 13**2), (1, q))
    P += isqrt(102 * E // (100 * s**delta)) // step * step
    A0 = P**2 * s**delta
    H = A0 - E
    c = F(A0, E)
    check('15 reset, ratio of counter powers', F(101, 100) < c < F(103, 100))
    Y = R * P * s**delta
    M = F(Y, Q)
    N = M / c
    Delta0 = 2712
    tau, step = _crt(
        (2, 4), (1, 3 * 5 * q * s), (0, p), (2 * pow(R * Q**2 * H * Delta0, -1, 13), 13)
    )
    while tau % 7 == 0 or (P * (Y - Q) * Q**2 * (tau // 2) * Delta0 - 1) % 7 == 0:
        tau += step
    J = P * (Y - Q) * Q**2 * (tau // 2) * Delta0 - 1
    a_star = H * J - E
    V = h * a_star + s * E
    slope = F(s * J, V * (s - 6) * (P // 13) * tau)
    check('15 reset, 2-adic depth of V', V % 16 == 8)
    t = (2010 // slope // 16) * 16 + 8
    while gcd(t, 3 * 5 * 7 * p * q * s) > 1:
        t += 16
    check('15 reset, H scale', 2000 < t * slope < 2100)
    j, _ = _crt((pow(t * s * J // 8, -1, m), m), (1, 2 * 3 * 5 * s))
    J0 = t * s * J // 8 * j
    check('15 reset, J alignment', J0 % m == 1)
    u = (V // 8) * (s - 6) * (P // 13) * tau // 2 * P * Q * s**2
    check('15 reset, odd scale coprime to five', gcd(u, 10) == 1)
    ell = u * E
    r = u * A0
    B = ell * H * (P // 13) * tau
    T = J0 * B
    U = _exact(t * slope * B)
    check('15 reset, two stride orders', T % 16 == 8 and U % 8 == 4 and T % U == 0)
    check('15 reset, H depletion units', gcd(T // U, 3 * s) == 1)
    d1, d2, D = [B * n for n in [5198, 7910, 7291]]
    d = D - d1
    Delta = d2 - d1
    beta = 13 * (M - 1) * Delta / (2 * r) - 1
    alpha = beta * c
    W = beta * M
    rho = lam * alpha
    e = u * a_star
    check('15 reset, equal decrements', alpha * ell == beta * r == e and e % 2 == 1)
    check('15 reset, common transfer rate', F(a_star * R, P * Q) == W)
    g = _exact((W + 1) * Delta / (beta + 1))
    check('15 reset, U alignment', g % (2 * r) == 0)
    check(
        '15 reset, unit coefficient',
        (M - 1) * (d1 - D) / ((beta + 1) * r) == -F(161, 1356),
    )
    A, As = s * U, 6 * U
    mH = d2 + t * ell
    check('15 reset, H alignment', (mH - d2) * (alpha + 1) == (A - As) * (rho + 1))
    check('15 reset, H depth order', mH % 2 == 0 and A > As > d2)
    n0 = ((N - 1) * D / ell - F(1, 2)) / (1 - eta)
    n = n0 // 16 * 16 + 8
    while gcd(n, 3 * 5 * 7 * p * q * s) > 1:
        n += 16
    L = n * ell
    k = _exact((eta - 1) * alpha * L + (W - alpha) * D)
    check('15 reset, normalization bounds', d1 + g < k < e and mH < k and k % 2 == 0)
    z = _exact(1 + (M - 1) * d / ((c - 1) * ell))
    v = _exact(1 + (N - 1) * d / ((c - 1) * ell))
    check('15 reset, odd turn counts', z % 2 == v % 2 == 1)
    a, b = k - D + ell * z, k - d1 + r * v
    check('15 reset, common data scale', b - a == r - ell > 0)
    check('15 reset, bias identity', e * z - W * D == e * v - W * d1)
    biases = [
        e * z - W * D,
        alpha * (a - k) + (alpha + 1) * d2 - (rho + 1) * As,
        alpha * (a - k) + (beta + 1) * r - k,
    ]
    check(
        '15 reset, positive odd biases',
        all(_exact(x) > 0 and x % 2 == 1 for x in biases),
    )
    check(
        '15 reset, even scratch changes',
        all(
            _exact(step) % 2 == 0
            for step in (
                W * m * B,
                W * 4 * p * q * T,
                rho * 3 * s * U,
                rho * As,
                eta * alpha * L,
            )
        ),
    )
    needed = lcm(L // gcd(L, T), r // gcd(r, T * R))
    check(
        '15 reset, padding compatibility', gcd(needed, 2 * 3 * 5 * 7 * p * q * s) == 1
    )
    Z, _ = _crt(
        (2, 7),
        (-70 * q * pow(h, -1, p), p),
        (-7 * 13 * p * pow(h, -1, q), q),
        (2 * pow(T // U, -1, 3), 3),
        (6 * pow(h * (T // U), -1, s), s),
        ((1 - k) * (L // 8) * pow(T // 8, -1, 4) % 4, 4),
        (0, needed * 5**12),
    )
    check(
        '15 reset, padding and C phase',
        T * Z % L == 0 and T * Z * R % r == 0 and (1 - k) % 4 == T * Z // L % 4,
    )
    check(
        '15 reset, H depletion residues',
        (T * Z // U * s) % (3 * s) == 2 * s and (T * Z // U * h) % (3 * s) == 6,
    )
    check(
        '15 reset, marker elimination',
        v * e - z * e - F(d1 - D, Delta) * F(g, r) * e == -F(161, 1356) * e,
    )
    check(
        '15 reset, halt depth',
        (4 * p * q) % m == Z * P * Q * pow(h, lcm(p - 1, q - 1), m) * s % m,
    )
    for a0, b0, j0, depth in [(1, 1, 1, 0), (1, 1, 2, d1), (0, 1, 1, d2), (1, 0, 2, D)]:
        j0 *= lcm(20, p - 1, q - 1, s - 1)
        if j0 % 3 != (1 if depth in [0, d2] else 2):
            j0 *= 2
        x = Z * P**a0 * Q**b0 * h * pow(s, j0, m)
        check(
            f'15 reset, request depth {depth // B}B',
            ((4 * p * q - x) * T) % (m * B) == depth,
        )
