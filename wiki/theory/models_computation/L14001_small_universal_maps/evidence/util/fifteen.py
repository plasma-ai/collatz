"""Check the fifteen-row table on sample arithmetic parameters.

Use exact rates with a sample clock, smaller helper depths and three
precisions for the 5-adic projections. The samples test local identities.
They do not realize a program clock, choose the final positive biases or
iterate the full map.
"""

from __future__ import annotations

from collections.abc import Callable
from fractions import Fraction
from math import gcd, lcm

_Check = Callable[[str, bool], bool]


def _int(value: int | Fraction, divisor: int = 1) -> int:
    result = Fraction(value, divisor)
    if result.denominator != 1:
        raise ArithmeticError('inexact division in the fifteen-row table')
    return result.numerator


def _crt(a: int, m: int, b: int, n: int) -> int:
    return a + (b - a) * pow(m, -1, n) % n * m


def _log(value: int, digits: int) -> int:
    """Read the principal-unit logarithm to base 81, one digit at a time."""
    order = 5**digits
    mod = 5 * order
    target = pow(value, 4, mod)
    exponent = 0
    for j in range(digits):
        exponent = next(
            x
            for x in (exponent + i * 5**j for i in range(5))
            if pow(81, x, 5 ** (j + 2)) == target % 5 ** (j + 2)
        )
    result = exponent * pow(4, -1, order) % order
    if pow(value, order, mod) * pow(81, result, mod) % mod != value % mod:
        raise ArithmeticError('unit reconstruction failed')
    return result


def _helpers(check: _Check) -> tuple[int, int, int, int, int, int]:
    """Check all helper offsets with 3^k removed, including the stop error."""
    D, d1, d2, c, short, A, mh, r = 1, 2, 3, 5, 6, 7, 10, 11
    ratio = Fraction(15 ** (d2 - d1) - 1, 15 ** (2 * r) - 1)
    f = (ratio - 1) / 15 ** (d2 - d1)
    # y0 = 4 has the required residues at both primes.
    t = 15 ** (mh - D) - 1
    nu = t * (4 * 15 ** (short - d2) + f) / (4 * 15 ** (A - D) - 1)
    scale = 16 * (13 * pow(nu.denominator, -1, 15) % 15)
    pe, pu = scale * nu.numerator, scale * nu.denominator
    oj = -16 * (13 * pow(ratio.denominator, -1, 15) % 15) * ratio.denominator
    oh = 4 * oj
    ou = _int(pu * ratio * oj)
    oe = _int(pu * (15 ** (short - d2) * oh + f * oj))
    be = 15**D * (Fraction(oe, pe) - oj)
    bu = 15**d1 * (ratio - 1) * oj
    check(
        '15, helper units, offset residues and signs',
        (pu % 15, pe % 15) == (13, 2)
        and (pe + pu) % 25 == 0
        and all(v % 2 == 0 for v in (pu, pe, oh, oj, oe, ou))
        and (oh % 15, oj % 15, oe % 15, ou % 15) == (8, 2, 4, 11)
        and max(oh, oj, oe, ou) < 0 < min(be, bu),
    )
    check(
        '15, five normalized helper transfers',
        all(
            multiplier * (15**depth * source + added) == 15**turns * target
            for multiplier, added, depth, source, turns, target in (
                (pu, bu, d1, oj, d1, ou),
                (pu, bu, d2, oj, d1 + 2 * r, ou),
                (pu, bu, short, oh, d2, oe),
                (pe, be, D, oj, D, oe),
                (pe, be, A, oh, mh, oe),
            )
        ),
    )
    error = (1 - 15 ** (c - D)) * (15 ** (mh - A) * oe - pe * oh)
    check(
        '15, stop correction and exact orders at 3 and 5',
        gcd(error, 15) == 1
        and pe * (15**c * oj + be) == 15**c * (oe + 15 ** (A - c) * error),
    )
    return pe, pu, ou, oe, oh, error


def check_fifteen(check: _Check) -> None:
    """Test the rates, depths, affine offsets and marker equations."""
    p, q = 7151, 243101
    s0, m = 5215245753, 7 * p * q
    fixed = 8 * 125 * 7 * 11 * 5023
    P, Q = (
        _crt(_crt(1, fixed, residue, 9), fixed * 9, prime, p**2 * q**2)
        for residue, prime in ((4, p), (1, q))
    )
    while gcd(P, Q) != 1:
        Q += fixed * 9 * p**2 * q**2
    h, gamma, clock, M, delta = 225, 100, 1000, 201, 180
    R = gamma**clock * 11 ** (M - 1)
    f = P**2 * 11**delta
    e, ell = 2 * f, Q**3
    G = e + ell
    B = 19 * ell * f
    D, d1, d2, c = (x * B for x in (21453, 1034637856, 3476830502, s0))
    alpha = Fraction(e, ell)
    rho = alpha * Fraction(h, 11)
    eta = Fraction(h, 11) ** 2 * gamma
    W = Fraction(2 * R * P * 11**delta, Q)
    r = _int((W + 1) * (d2 - d1), 6)
    check(
        '15, counter primes, periods and output valuation',
        all(
            all(prime % i for i in range(2, bound + 1)) and 243100 % (prime - 1) == 0
            for prime, bound in ((p, 84), (q, 493))
        )
        and P % p**2 == p
        and gcd(p, Q * h * 11) == 1,
    )
    check(
        '15, rates and cleanup stride',
        alpha > 10**6
        and R % 9 == 4
        and gcd(G, 20 * m) == gcd(r, 30) == 1
        and r == _int(2 * R * P * 11**delta + Q, 3) * Q**2 * 1221096323 * 19 * f
        and W / alpha == Fraction(R * Q**2, P)
        and Fraction(R * P * 11**delta, Q) == W / 2,
    )

    t = _crt(_crt(_crt(7, 8, 0, 3), 24, 2, 5), 120, 1, 11)
    t = _crt(t, 1320, 5323009 * pow(G, -1, m), m)
    stride = 1320 * m
    lower = Fraction(105, 100) * W * D / alpha
    t += stride * (1 + (lower * e / G + c) // (11 * B * G * stride))
    J0 = G * t
    T = J0 * B
    A, short, step = 11 * T, 6 * T, 33 * T
    n = _int(A - c, e)
    L = G * n
    F = _int(eta * alpha * L)
    k = _int(F - alpha * L + (W - alpha) * D)
    mh = _int(d2 + (rho + 1) * (A - short) / (alpha + 1))
    check(
        '15, clock bounds and stop length',
        lower < L < Fraction(106, 100) * W * D / alpha
        and n * ell > c
        and n % 4 == n % 5 == 1
        and L % 4 == T % 4 == B % 4 == 3
        and D < d1 < d2 < c < short < A < mh < k < F
        and d1 + 2 * r < k < 3 * r
        and (mh - d2) % 5 == k % 4 == 0
        and mh % 2 == 1
        and all(x % ell == 0 for x in (mh, d2, D, L)),
    )
    v0 = 5 * r**2
    z = _int(r * v0 + W * (D - d1) / 2, f) - D // ell
    jump = _int(5 * r, f)
    advance = (3 - z) * pow(jump, -1, 4) % 4
    v0 += 5 * advance
    z += jump * advance
    a, b = k + ell * z, k - d1 + r * v0
    hh = _int(alpha * (a - k) + (alpha + 1) * d2 - (rho + 1) * short)
    hj = _int(alpha * (a - k) + (alpha - W) * D)
    hd = _int(alpha * (a - k) + 3 * r - k)
    check(
        '15, exact J and D returns, biases and subtraction parities',
        min(hh, hj, hd, z) > 0
        and hh % 2 == hj % 2 == 0
        and hd % 2 == 1
        and hj == 2 * (b - k) + (2 - W) * d1
        and hj + k - F == alpha * (a - k - L)
        and hd + k - 3 * r == alpha * (a - k)
        and z % 4 == 3
        and v0 % 5 == 0
        and all(
            _int(rate * length) % 2 == 0
            for rate, length in (
                (rho, step),
                (rho, short),
                (W, m * B),
                (W, s0 * T),
                (alpha / h, h**2 * T * gamma**clock),
            )
        ),
    )
    check(
        '15, five overrun depth identities',
        all(
            bias + (rate + 1) * depth - turns == cost * (dest - k + turns)
            for rate, bias, depth, turns, cost, dest in (
                (rho, hh, A, mh, alpha, a),
                (rho, hh, short, d2, alpha, a),
                (W, hj, D, D, alpha, a),
                (W, hj, d1, d1, 2, b),
                (W, hj, d2, d1 + 2 * r, 2, b),
            )
        ),
    )
    pe, pu, raw_u, raw_e, oh, error = _helpers(check)
    base = 4 * 3 * 7 * 11 * p * q
    required = _crt(
        _crt(_crt(_crt(3, 4, 2, 3), 12, 1, 7), 84, 6 * pow(h, -1, 11), 11),
        924,
        15 * pow(h, -1, p * q),
        p * q,
    )

    def test_digits(digits: int) -> None:
        label = f'15, {digits} digits'
        order, mod = 5**digits, 5 ** (digits + 1)
        Z = lcm(L // gcd(L, T), 4 * r // gcd(4 * r, T * gamma), 5 ** (digits + 5))
        Z *= pow(Z, -1, base) * required % base
        check(
            f'{label}, padding and stop data separation',
            Z % 4 == 3
            and Z % 3 == 2
            and Z % 7 == 1
            and h * Z % 11 == 6
            and h * Z % (p * q) == 15
            and T * Z % L == T * Z * gamma % (4 * r) == 0
            and hj + W * (T * Z + c) + c - A > hh + k,
        )
        # A representative exponent in each address class suffices for
        # the J depths and turn counts modulo the unit group order.
        turns = {}
        S = 2431000
        d = 1 + 10 * S
        for idx, data, residue, depth, phase in (
            (1, P * Q, s0, 0, 2),
            (1, Q**11, 3539064358, d1, 2),
            (2, P * Q, 8692076255, d2, 0),
            (2, P**11, 1748619728, D, 3),
            (3, P * Q, 10430491506, c, None),
        ):
            j = idx * S
            V = data * pow(h, d - j, 4 * m) * pow(11, j, 4 * m)
            count = _int(J0 * (Z * V - s0) + depth // B, m)
            check(
                f'{label}, J residue {residue}',
                Z * V % m == residue
                and T * Z * V % 4 == 1
                and (s0 - residue) * J0 % m * B == depth
                and (phase is None or count % 4 == phase),
            )
            turns[depth] = count

        def pw(value: int, exponent: int) -> int:
            return pow(value, exponent, mod)

        def unit(low: int, high: int) -> int:
            return pw(low, order) * pw(81, high) % mod

        def log(value: int) -> int:
            return _log(value, digits)

        def divide(num: int, den: int) -> int:
            return num * pow(den, -1, order) % order

        def lift(x: int) -> tuple[int, int]:
            # Replace h_H by 6 and k by digits in the powers of 5 alone.
            big = 5 ** (digits + 7)
            scale = pow(3, k, big) * order
            target = scale * (oh - 5**6 * pow(3, -x, 5))
            offset = pow(3, k, big) * raw_e
            correction = pow(3, k + L, big) * error
            rhs = (target - offset) * pow(correction, -1, big) % big
            root = pow(rhs, pow(n, -1, 4 * (big // 5)), big)
            result = (offset + correction * pow(root, n, big)) % big
            state = _int(result, order) * pow(3, -k, 5**7) % 5**7
            return root % mod, _int(state - oh, 5**6) % 5

        ou, oe = pw(3, k) * raw_u % mod, pw(3, k) * raw_e % mod
        me = lift(0)[0]
        i = log(me)
        eu = (4 * pw(3, k) * order - ou) * pw(3, -b) % mod
        ee = (2 * pw(3, k - 1) * (order // 5) - oe) * pw(3, -a) % mod
        slope = divide(d1 - D - v0 * (d2 - d1) // 2, m * B)
        jlog = divide(log(eu) - log(ee) - log(pu) + log(pe) + i * (z + D // ell), slope)
        mj = unit(pw(3, 1 + D + L), jlog)
        mc = unit(1, log(pe) + divide(jlog * D, m * B) + i * ((D + L) // ell))
        mu = unit(pw(3, -r), -divide(jlog * (d2 - d1), 2 * m * B))
        entry = ee * pw(mj, -turns[0]) * pw(mc, -1) * pw(me, L // ell - z) % mod
        check(
            f'{label}, four J transfers and projected U exit',
            all(
                entry * pw(mj, turns[depth]) * factor * pw(mult, ticks) % mod == target
                for depth, factor, mult, ticks, target in (
                    (0, mc, me, z - L // ell, ee),
                    (D, pe, me, z + D // ell, ee),
                    (d1, pu, mu, v0, eu),
                    (d2, pu, mu, v0 + 2, eu),
                )
            )
            and (ou + pw(3, b) * eu) % mod == 4 * pw(3, k) * order % mod
            and (z - L // ell) % 2 == (z + D // ell) % 2 == 0,
        )

        def column(marker: int) -> int:
            projected = (oe + pw(3, a) * marker) % order
            return _int(projected, order // 5) * pow(3, 1 - k, 5) % 5

        multipliers = [pw(81, 5 ** (digits - 2) * i0) for i0 in range(5)]
        columns = [column(ee * mult) for mult in multipliers]
        check(
            f'{label}, E projection and cleanup digit',
            columns[0] == 2 and set(columns) == set(range(5)),
        )
        md = multipliers[columns.index(3)]
        end = ee * md % mod
        ed = pw(mu * pw(me, z), -1)
        ud = ee * pw(eu, -1) * ed % mod

        def cleanup(initial: int, height: int) -> bool:
            marker = initial
            for exponent in range(height, 1, -1):
                count = P**height * Q**3 * 11 ** (5 * height) * h ** (exponent - 2)
                link = ud if exponent == height and initial == eu else ed
                restored = _int(h * T * Z * gamma**clock * count, ell)
                marker = marker * link * pw(md, count) * mu * pw(me, z + restored) % mod
                if count % 25 != int(exponent == 2) or column(marker) != (
                    3 if exponent == 2 else 2
                ):
                    return False
            return marker == end

        check(
            f'{label}, D cleanup from both arrivals',
            all(cleanup(start, height) for start in (ee, eu) for height in (3, 6, 12)),
        )
        ratio = pu * pw(pe, -1) * pw(me, (d2 - mh) // ell) % mod
        mh_unit = unit(pow(ratio, 33, 5), _int(log(ratio) * 33, 5))
        direct = (
            end
            * pw(pe, -1)
            * pw(me, -z - mh // ell)
            * pw(mh_unit, -11 * pow(33, -1, 4 * order))
            % mod
        )
        shifted = direct * pw(mh_unit, 6 * pow(33, -1, 4 * order)) % mod
        x = next(x for x in range(1, 5) if pw(3, x) * direct % 5 == 4)
        check(f'{label}, H fifth root', pw(mh_unit, 5) == pw(ratio, 33))
        for shift, depth, height in (
            (0, A, 0),
            (short, short, 3),
            (0, 0, 4),
            (short, 0, 11),
        ):
            for ticks in (1, 2) if shift == depth == 0 else (2,):
                X = T * Z * P**2 * Q * h**height * 11 ** (11 - height) * gamma**ticks
                count_h = _int(X - shift + depth, step)
                marker = (shifted if shift else direct) * pw(mh_unit, count_h) % mod
                if depth:
                    helper, extra = (pe, mh) if depth == A else (pu, d2)
                    count_e = z + _int(h * X, 11 * ell) + extra // ell
                    check(
                        f'{label}, H overrun at height {height}',
                        marker * helper * pw(me, count_e) % mod == end
                        and count_e % 2 == int(depth == short),
                    )
                else:
                    count_c = _int(11 * X, h * gamma * L)
                    check(
                        f'{label}, H exact at height {height} with {ticks} ticks',
                        marker * pw(mc, count_c) % mod == direct
                        and count_c % 2 == int(ticks == 1)
                        and (2 + pw(3, x + L * count_c) * direct) % 5
                        == (4 if ticks == 1 else 1),
                    )

        # Combine the lifted digit with the sign at 3. Use the resulting
        # unit to follow both inverse rows after their divisions.
        x += 4  # Preserve the column and exclude the normalized output 1.
        lifted, digit = lift(x)
        u = _crt(2, 3, digit, 5) + 15 * abs(oh)
        oc = -8
        h_state = oh + 5**6 * u
        c_state = oc + _int(3**x * (h_state - oh), 5**6)
        returned = oh + _int(5**6 * (c_state - oc), 3**x)
        check(
            f'{label}, stop lift and inverse residues 13 and 1',
            lifted == me
            and me % 5 == 2
            and h_state % 15 == 13
            and c_state % 15 == 1
            and returned == h_state
            and min(h_state, c_state) > 1,
        )
        check(
            f'{label}, inverse rules cannot land on powers of 15',
            oc % 3 != 0 and 3**x > 1 + abs(oc) and oh % 5 == 3,
        )

    for digits in (3, 5, 11):
        test_digits(digits)
