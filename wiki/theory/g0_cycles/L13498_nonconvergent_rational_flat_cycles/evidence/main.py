#!/usr/bin/env python3
"""Exact and certified checks for L13498 (non-convergent rational flat cycles).

The family: for an upper convergent p/q = p_j/q_j of theta = log2 3 (j odd,
j >= 3) with preceding convergent p'/q', d is the least integer >= 2 with
phi(d) = (dq - q') (d (p - q theta) + (q' theta - p'))^2 >= 1, and
n = dp - p', K = dq - q', eta = n - K theta, t = floor(log2 K),
L = K - 2t. The exponent word is t copies of (1, 2) followed by the
differences of floor(i (n - 3t) / L), 0 <= i <= L. Integer and Fraction
arithmetic is exact; theta enters only in ball arithmetic (python-flint
arb, 1024 bits for the continued fraction, 256 bits elsewhere, 128 bits
for the larger case), where a comparison counts only when it holds for
every real number in the balls.

Checks:

0. The integer comparisons and small numbers of the proof page:
   79/50 < 198/125 < theta < 317/200 < 13/8 (2^79 < 3^50, 3^125 > 2^198,
   3^200 < 2^317), 9^5 < 2 * 8^5, ln 2 > 2/3, and the numbers of its
   sections 2.4, 3, 5.4 and 6 at K = 13 and K = 82.
1. The continued fraction of theta to 30 terms, each partial quotient a
   certified integer part: q_j increases from j = 1; the determinant
   p_j q_(j-1) - p_(j-1) q_j = (-1)^(j-1); p_j/q_j > theta exactly for odd
   j; |q_j theta - p_j| < 1/q_(j+1).
2. The first eight members (j = 3, 5, ..., 17): d is the least integer
   >= 2 with phi(d) >= 1, certified by phi(d - 1) < 1 < phi(d); d >= 3;
   p q' - p' q = 1; gcd(n, K) = 1; q n - p K = 1, so n/K > p/q; K > q;
   (n, K) is none of the first 30 convergents; 1 < K eta^2 < 9/2, its
   truncation pinned; t < n - K and t < 2K - n.
3. Exact replay of (n, K) = (21, 13), (241, 152) and (5251, 3313), with all
   n points as integers over 2^n - 3^K: the word has entries 1 and 2, last
   entry 2, sum n; every point has the parity of its numerator (2-adic
   parity, the denominator being odd) that the word prescribes; the orbit
   closes after n steps and its n points are distinct; m = n - K run
   starts; M <= R <= 2M/Q^2 and R < m in exact fractions
   (M = (9/8)^t, Q = 3^K / 2^n); no point is an integer; 8^t (x_(2t) + 5)
   = 9^t (x_0 + 5); 0 < x_0 + 5 < 8^t; x_0 < K^(3/2).
4. The larger case (1086934, 685779) (j = 9) in ball arithmetic: the word;
   the multipliers P_i; x_0 = Q S / (3 (1 - Q)); every odd point
   x_i = P_i (x_0 + (1/3) sum_(l<i) 1/P_l); the bracket of R from the run
   starts; M <= R <= 2M/Q^2; R < m; 0 < x_0 + 5 < 8^t; x_0 < K^(3/2). Not
   run with --quick.
5. Controls:
   - the cycle (241, 152) scaled by its odd common denominator D is an
     integer cycle of x -> (3x + D)/2, x/2; there 8^t divides y_0 + 5D, as
     the argument says it must for an integer cycle, and y_0 + 5D >= 8^t,
     so the size bound is what excludes the unscaled cycle;
   - with t = 2 copies of (1, 2) in place of floor(log2 K) at (241, 152),
     x_0 + 5 > 8^2 and the divisibility test decides nothing.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13498_nonconvergent_rational_flat_cycles/evidence/main.py

Runtime: about 1 s full; under 1 s with --quick, which leaves out the
larger case.

What the run does not check: the classical facts on continued fractions
are cited from Khinchin's book, not rerun beyond item 1. The claim covers
every odd j >= 3; the checks of single members accompany the proof page
and do not replace it.
"""

import sys
from fractions import Fraction
from math import gcd

from flint import arb, ctx

from tools import Checker, evidence_parser

CF_TERMS = 30
CF_PRECISION = 1024
FIRST_UPPER = [3, 5, 7, 9, 11, 13, 15, 17]
# K eta^2 at the crossing, truncated to three decimals
CROSSINGS = {3: "2.033", 5: "1.116", 7: "1.225", 9: "1.017",
             11: "1.019", 13: "1.001", 15: "1.003", 17: "1.001"}
EXACT_CASES = [(21, 13), (241, 152), (5251, 3313)]
LARGE_CASE = (1086934, 685779)
CONTROL_CASE = (241, 152)


def fraction_truncated(value: Fraction, digits: int) -> str:
    """Return the decimal truncation of a positive fraction."""
    scaled = value.numerator * 10**digits // value.denominator
    return f"{scaled // 10**digits}.{scaled % 10**digits:0{digits}d}"


def truncated(value: arb, digits: int) -> str | None:
    """Return the decimal truncation of a positive ball, if it is certain."""
    scaled = (value * 10**digits).floor().unique_fmpz()
    if scaled is None:
        return None
    scaled = int(scaled)
    return f"{scaled // 10**digits}.{scaled % 10**digits:0{digits}d}"


def continued_fraction(count: int) -> list[tuple[int, int, int]]:
    """Return (a_j, p_j, q_j) for j = 0..count-1 from a certified enclosure."""
    ctx.prec = CF_PRECISION
    x = arb(3).log() / arb(2).log()
    out = []
    # p_(j-2), p_(j-1), q_(j-2), q_(j-1), starting from j = 0
    p_two, p_one, q_two, q_one = 0, 1, 1, 0
    for _ in range(count):
        a = x.floor().unique_fmpz()
        if a is None:
            raise ArithmeticError("partial quotient not certified")
        a = int(a)
        p, q = a * p_one + p_two, a * q_one + q_two
        p_two, p_one, q_two, q_one = p_one, p, q_one, q
        out.append((a, p, q))
        x = 1 / (x - a)
    return out


def family_word(n: int, k: int, t: int | None = None) -> list[int]:
    """Return t copies of (1, 2) and the balanced suffix; t = floor(log2 K) by default."""
    if t is None:
        t = k.bit_length() - 1
    length = k - 2 * t
    rest = n - 3 * t
    word = [1, 2] * t
    word += [((i + 1) * rest) // length - (i * rest) // length for i in range(length)]
    return word


def check_constants(checker: Checker, theta: arb) -> None:
    """Check the integer comparisons and small numbers the proof page uses."""
    checker.check(
        "79/50 < 198/125 < theta < 317/200 < 13/8: 2^79 < 3^50, 3^125 > 2^198,"
        " 3^200 < 2^317",
        2**79 < 3**50
        and 3**125 > 2**198
        and 3**200 < 2**317
        and Fraction(79, 50) < Fraction(198, 125)
        and Fraction(317, 200) < Fraction(13, 8)
        and bool(theta > arb(198) / 125)
        and bool(theta < arb(317) / 200),
    )
    checker.check(
        "log2(9/8) < 1/5: 9^5 < 2 * 8^5; ln 2 > 2/3; e < 2.72 and 2.72^2 < 8",
        9**5 < 2 * 8**5
        and bool(arb(2).log() > arb(2) / 3)
        and bool(arb(1).exp() < arb(272) / 100)
        and Fraction(272, 100) ** 2 < 8,
    )
    checker.check(
        "the crossing at j = 3: 8 (41/125)^2 = 13448/15625 < 1,"
        " 13 (79/200)^2 = 81133/40000 > 1",
        8 * Fraction(41, 125) ** 2 == Fraction(13448, 15625) < 1
        and 13 * Fraction(79, 200) ** 2 == Fraction(81133, 40000) > 1
        and 13 - 8 * Fraction(198, 125) == Fraction(41, 125)
        and 21 - 13 * Fraction(317, 200) == Fraction(79, 200),
    )
    checker.check(
        "section 3 at K = 13: 13 < 2^4, (29/50) 13 = 377/50 > 4,"
        " (83/200) 13 - 1 = 879/200 > 4",
        13 < 2**4
        and Fraction(29, 50) * 13 == Fraction(377, 50) > 4
        and Fraction(83, 200) * 13 - 1 == Fraction(879, 200) > 4,
    )
    checker.check(
        "section 5.4: 9/164 < 1/16, 82^4 > 9^5, 9 > 150/29;"
        " at (21, 13): 21 - 13 (198/125) = 51/125, 4 (729/512) = 729/128 < 8",
        Fraction(9, 164) < Fraction(1, 16)
        and 82**4 > 9**5
        and 9 > Fraction(150, 29)
        and 21 - 13 * Fraction(198, 125) == Fraction(51, 125)
        and 4 * Fraction(729, 512) == Fraction(729, 128) < 8,
    )
    checker.check(
        "section 6 at K = 13: 13^3 < 47^2 (so 13^(3/2) + 5 < 52),"
        " 13^3 / 8 > 274, and 2 / (3 ln 2) < 1",
        13**3 < 47**2
        and Fraction(13**3, 8) > 274
        and bool(2 / (3 * arb(2).log()) < 1),
    )


def check_convergents(checker: Checker, theta: arb, cf: list) -> None:
    """Check the classical facts the proof cites, on the first 30 convergents."""
    increasing = all(cf[j][2] < cf[j + 1][2] for j in range(1, len(cf) - 1))
    determinant = all(
        cf[j][1] * cf[j - 1][2] - cf[j - 1][1] * cf[j][2] == (-1) ** (j - 1)
        for j in range(1, len(cf))
    )
    side = all(
        bool(cf[j][2] * theta - cf[j][1] < 0) == (j % 2 == 1)
        and bool(cf[j][2] * theta - cf[j][1] > 0) == (j % 2 == 0)
        for j in range(len(cf))
    )
    error = all(
        bool(abs(cf[j][2] * theta - cf[j][1]) * cf[j + 1][2] < 1)
        for j in range(len(cf) - 1)
    )
    terms = [a for a, _, _ in cf[:12]]
    print(f"  partial quotients a_0..a_11 = {terms}")
    denominators = [q for _, _, q in cf[:8]]
    first = denominators == [1, 1, 2, 5, 12, 41, 53, 306]
    first = first and (cf[2][1], cf[2][2]) == (3, 2) and (cf[3][1], cf[3][2]) == (8, 5)
    checker.check(
        f"continued fraction to {len(cf)} terms: q_j increases from j = 1,"
        " determinant (-1)^(j-1), odd j above theta, error below 1/q_(j+1);"
        " q_0..q_7 = 1, 1, 2, 5, 12, 41, 53, 306; p_2/q_2 = 3/2, p_3/q_3 = 8/5",
        increasing and determinant and side and error and first,
    )


def crossing(theta: arb, p: int, q: int, pp: int, qq: int) -> int:
    """Return the least d >= 2 with phi(d) >= 1, certified on both sides."""

    def phi(d: int) -> arb:
        return (d * q - qq) * (d * (p - q * theta) + (qq * theta - pp)) ** 2

    d = 2
    while True:
        value = phi(d)
        if bool(value > 1):
            break
        if not bool(value < 1):
            raise ArithmeticError(f"phi({d}) not separated from 1")
        d += 1
    if d > 2 and not bool(phi(d - 1) < 1):
        raise ArithmeticError("phi(d - 1) < 1 not certified")
    return d


def check_members(checker: Checker, theta: arb, cf: list) -> None:
    """Check the first eight members of the family."""
    convergent_pairs = {(p, q) for _, p, q in cf}
    for j in FIRST_UPPER:
        _, p, q = cf[j]
        _, pp, qq = cf[j - 1]
        d = crossing(theta, p, q, pp, qq)
        n, k = d * p - pp, d * q - qq
        eta = n - k * theta
        value = k * eta * eta
        t = k.bit_length() - 1
        shown = truncated(value, 3)
        ok = (
            d >= 3
            and p * qq - pp * q == 1
            and gcd(n, k) == 1
            and q * n - p * k == 1
            and k > q
            and (n, k) not in convergent_pairs
            and bool(value > 1)
            and bool(value < arb(9) / 2)
            and shown == CROSSINGS[j]
            and t < n - k
            and t < 2 * k - n
        )
        checker.check(
            f"j = {j}: p/q = {p}/{q}, d = {d}, (n, K) = ({n}, {k}),"
            f" K eta^2 = {shown}...",
            ok,
            f"K eta^2 truncation {shown}",
        )


def exact_replay(n: int, k: int, t: int | None = None) -> dict:
    """Replay the rational cycle of (n, K) exactly; return its data."""
    word = family_word(n, k, t)
    if t is None:
        t = k.bit_length() - 1
    rho, age = 0, 0
    for exponent in word:
        rho = 3 * rho + (1 << age)
        age += exponent
    delta = (1 << n) - 3**k
    expected = []
    for exponent in word:
        expected += [1] + [0] * (exponent - 1)
    numerators = []
    parity = True
    current = rho
    for i in range(n):
        numerators.append(current)
        parity = parity and (current & 1) == expected[i]
        current = (3 * current + delta) >> 1 if current & 1 else current >> 1
    blocks = [i for i, bit in enumerate(expected) if bit]
    odd_points = [numerators[i] for i in blocks]
    starts = [odd_points[i] for i in range(k) if word[i - 1] == 2]
    return {
        "word": word,
        "t": t,
        "rho": rho,
        "delta": delta,
        "age": age,
        "parity": parity,
        "closes": current == rho,
        "distinct": len(set(numerators)) == n,
        "numerators": numerators,
        "starts": starts,
    }


def check_exact(checker: Checker, theta: arb) -> None:
    """Check the exact replays of the three finite cases."""
    for n, k in EXACT_CASES:
        data = exact_replay(n, k)
        word, t, rho, delta = data["word"], data["t"], data["rho"], data["delta"]
        m = n - k
        word_ok = (
            len(word) == k
            and set(word) <= {1, 2}
            and word[-1] == 2
            and data["age"] == n
            and gcd(n, k) == 1
        )
        starts = data["starts"]
        spread = Fraction(max(starts), min(starts))
        big_m = Fraction(9, 8) ** t
        q_squared = Fraction(3 ** (2 * k), 2 ** (2 * n))
        spread_ok = big_m <= spread <= 2 * big_m / q_squared and spread < m
        nonintegral = all(v % delta for v in data["numerators"])
        prefix = data["numerators"][3 * t]
        prefix_ok = 8**t * (prefix + 5 * delta) == 9**t * (rho + 5 * delta)
        size_ok = 0 < rho + 5 * delta < 8**t * delta and rho**2 < k**3 * delta**2
        eta = n - k * theta
        print(
            f"  ({n}, {k}): t = {t}, m = {m}, R = {fraction_truncated(spread, 4)}...,"
            f" M = {fraction_truncated(big_m, 4)}...,"
            f" 2M/Q^2 = {fraction_truncated(2 * big_m / q_squared, 4)}...,"
            f" x_0 + 5 = {fraction_truncated(Fraction(rho, delta) + 5, 1)}...,"
            f" 8^t = {8**t}, K eta^2 = {truncated(k * eta * eta, 3)}..."
        )
        checker.check(
            f"({n}, {k}) exact: word, 2-adic parities, closure, n distinct points,"
            f" {m} run starts, M <= R <= 2M/Q^2, R < m",
            word_ok
            and data["parity"]
            and data["closes"]
            and data["distinct"]
            and len(starts) == m
            and spread_ok,
        )
        checker.check(
            f"({n}, {k}) exact: no point is an integer; 8^t (x_(2t) + 5) ="
            " 9^t (x_0 + 5); 0 < x_0 + 5 < 8^t; x_0 < K^(3/2)",
            nonintegral and prefix_ok and size_ok,
        )


def check_large(checker: Checker, theta: arb) -> None:
    """Check the larger case in ball arithmetic."""
    n, k = LARGE_CASE
    ctx.prec = 128
    word = family_word(n, k)
    t = k.bit_length() - 1
    m = n - k
    word_ok = (
        len(word) == k and sum(word) == n and set(word) <= {1, 2} and word[-1] == 2
    )
    halves = [arb(1), arb(1) / 2, arb(1) / 4]
    # first pass: S = sum_(l<K) 1/P_l and P_K
    power, total = arb(1), arb(0)
    for exponent in word:
        total += 1 / power
        power = power * 3 * halves[exponent]
    q_value = arb(3**k) / arb(2**n)
    closes = power.overlaps(q_value)
    x0 = q_value * total / (3 * (1 - q_value))
    # second pass: odd points and run starts
    power, partial = arb(1), arb(0)
    top_low = top_high = low_low = low_high = None
    run_starts = 0
    for i, exponent in enumerate(word):
        x = power * (x0 + partial / 3)
        if word[i - 1] == 2:
            run_starts += 1
            lower, upper = x.lower(), x.upper()
            if top_low is None:
                top_low, top_high, low_low, low_high = lower, upper, lower, upper
            else:
                if lower > top_low:
                    top_low = lower
                if upper > top_high:
                    top_high = upper
                if lower < low_low:
                    low_low = lower
                if upper < low_high:
                    low_high = upper
        partial += 1 / power
        power = power * 3 * halves[exponent]
    spread_low = top_low / low_high
    spread_high = top_high / low_low
    big_m = (arb(9) / 8) ** t
    ok = (
        word_ok
        and closes
        and run_starts == m
        and bool(spread_low >= big_m)
        and bool(spread_high <= 2 * big_m / (q_value * q_value))
        and bool(spread_high < m)
        and bool(x0 + 5 < arb(8) ** t)
        and bool(x0 > 0)
        and bool(x0 < arb(k) ** (arb(3) / 2))
    )
    ctx.prec = 256
    eta = n - k * theta
    ctx.prec = 128
    ceiling = 2 * big_m / (q_value * q_value)
    print(
        f"  ({n}, {k}): t = {t}, m = {m}, R in [{truncated(spread_low, 2)}...,"
        f" {truncated(spread_high, 2)}...], 2M/Q^2 = {truncated(ceiling, 4)}...,"
        f" x_0 + 5 = {truncated(x0 + 5, 1)}..., 8^t = {8**t},"
        f" x_0 / K^(3/2) = {truncated(x0 / arb(k) ** (arb(3) / 2), 3)}..."
    )
    ctx.prec = 256
    print(f"  ({n}, {k}): K eta^2 = {truncated(k * eta * eta, 3)}...")
    checker.check(
        f"({n}, {k}) balls: word, closure P_K = Q, {run_starts} run starts,"
        " M <= R <= 2M/Q^2, R < m, 0 < x_0 + 5 < 8^t, x_0 < K^(3/2)",
        ok,
    )


def check_controls(checker: Checker) -> None:
    """Run the two controls on the case (241, 152)."""
    n, k = CONTROL_CASE
    data = exact_replay(n, k)
    t, delta = data["t"], data["delta"]
    common = delta
    for v in data["numerators"]:
        common = gcd(common, v)
    denominator = delta // common
    scaled = [v // common for v in data["numerators"]]
    # the scaled points form an integer cycle of y -> (3y + D)/2, y/2
    cycle = all(
        scaled[(i + 1) % n]
        == ((3 * y + denominator) // 2 if y % 2 else y // 2)
        and (y % 2 == 0 or (3 * y + denominator) % 2 == 0)
        for i, y in enumerate(scaled)
    )
    y0 = scaled[0]
    divides = (y0 + 5 * denominator) % 8**t == 0
    large = y0 + 5 * denominator >= 8**t
    checker.check(
        f"control: ({n}, {k}) scaled by its odd common denominator D"
        f" ({denominator.bit_length()} bits) is an integer cycle of 3x + D,"
        " and 8^t divides y_0 + 5D >= 8^t",
        denominator > 1 and denominator % 2 == 1 and cycle and divides and large,
    )
    short = exact_replay(n, k, t=2)
    x0_plus = Fraction(short["rho"], short["delta"]) + 5
    checker.check(
        f"control: with t = 2 at ({n}, {k}),"
        f" x_0 + 5 = {fraction_truncated(x0_plus, 1)}... > 8^2,"
        " so the test decides nothing",
        short["closes"] and short["parity"] and x0_plus > 8**2,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split("\n")[0]).parse_args()
    checker = Checker()
    cf = continued_fraction(CF_TERMS)
    ctx.prec = 256
    theta = arb(3).log() / arb(2).log()
    check_constants(checker, theta)
    check_convergents(checker, theta, cf)
    check_members(checker, theta, cf)
    check_exact(checker, theta)
    if not args.quick:
        check_large(checker, theta)
    check_controls(checker)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
