#!/usr/bin/env python3
"""Exact checks for L13496 (counting bound and collective margin of cycles).

Notation: T(x) = x/2 (x even), (3x+1)/2 (x odd); P is the set of points of
the nontrivial cycles of T; F(V) = #(P in [1, V]); V_j = 3 * 2^j;
theta = log2 3. Integer and Fraction arithmetic is exact. Logarithms and
ln 2 enter only in ball arithmetic (python-flint arb, 256 bits): a
comparison counts only when it holds for every real number in the balls.

Checks:

1. The lemmas of clause (a) on every start x <= 3 * 2^j, for every
   length j <= 14 (j <= 10 with --quick): the parity word of length j
   depends only on x mod 2^j and is a bijection on the classes; the
   affine form 2^j T^j(x) = 3^o x + c with 0 <= c <= 2^(j-o) (3^o - 2^o);
   T^j(x) < 3^(o+1) for x < 2^(j+1); T^j(x) < 3^o (3 + 2^(-o)) for
   x <= V_j.
2. The constants of clause (a), as integer comparisons: 3^6309 < 2^10000;
   27^10000 < 2^9500 17^6309 10^3691; 2 (17/10)^2 < 6;
   3^19 2^20 > 5^20; and the weighted binomial bound
   sum_{3^(o+2) > 2^j} binom(j, o) <= (289/100) 2^(19j/20) for every
   j <= 400, compared in twentieth powers.
3. The certificate for the reciprocal mass of P, first construction (the
   one the proof page writes out): b_j = 0 for j <= 66 and, for j >= 67,
   b_j = min over d = 1..4 of b_(j-d) + 2 sum_{o >= o_*(j, d)} binom(j, o),
   with o_*(j, d) found by a linear search and the tails by cumulative
   sums; the sum of b_j / V_j over j = 67..400 in exact fractions.
4. A second certificate by a different enumeration: o_* by bisection, each
   tail as a direct sum of binomials, the sum again in fractions. The two
   constructions must give the same b_j for every j and the same sum,
   which must lie strictly between 683/1000 and 684/1000; its first eight
   decimals are pinned to 0.68352701. Also b_j <= 10 V_j^(19/20) for every
   j = 67..400 (twentieth powers) and b_j nondecreasing.
5. Tail and total: 31^20 < 2 * 30^20, so the terms j >= 401 add less than
   300 / 2^20, which is below 1/1000 (300000 < 2^20); the total is below
   685/1000 < 56/81 < ln 2, with 56/81 the sum of the first two terms of
   2 artanh(1/3); hence the sum of margins is below 685 / (4000 ln 2)
   < 1/4. The spare fraction (ln 2 - bound) / ln 2 and the bound
   (50 / ln 2) 2^(-68/20) of the first sentence of clause (b) at Z = 2^68
   are bracketed.
6. The table of floors on the claim page: for each floor 2^f, the
   certificate with b_j = 0 only through j = f - 2, plus the same tail,
   compared with ln 2 and with 4 ln 2; the printed truncations are
   pinned. With --quick, three rows.
7. Clause (c): the constant 50 10^(1/19) / ln 2 lies in (81, 82);
   324^2 > 10^5; B(10^958) > 1/4 > B(10^959); and a bisection brackets the
   crossing K_* with B(K_*) = 1/4 in (4 * 10^958, 5 * 10^958).
8. The margin identity and the even/odd comparison on the positive
   rational cycles (n, K) = (21, 13), (241, 152) in exact fractions:
   the product over odd points of 1 + 1/(3x) equals 2^n / 3^K; the sum
   over even points of 1/x equals the sum over odd points of
   (x+1)/(x(3x+1)) and exceeds a third of the sum of 1/x over odd
   points; eta < (sum of 1/x) / (4 ln 2). On (5251, 3313), in ball
   arithmetic (not with --quick): the sum of log2(1 + 1/(3x)) over odd
   points contains eta, the two sums of the identity overlap, and the two
   inequalities hold.
9. Controls, each of which must fail the conclusion it is named for:
   - one drop d = 1 only, three points per class in place of two, and a
     floor of 2^67 each leave the certified mass above ln 2;
   - the trivial cycle {1, 2} has margin 2 - theta > 1/4 and reciprocal
     mass 3/2 > ln 2, so nontriviality is needed;
   - the map x -> x + 1 (x odd), x - 1 (x even) has every positive integer
     periodic, and its count 2^70 at V = 2^70 exceeds 10 V^(19/20);
   - the cycles of x -> (3x-1)/2 through 5 and 17 have (n, K) = (3, 2) and
     (11, 7) and 2^n < 3^K (negative margin); the cycles of
     x -> (5x+1)/2 through 13 and 17 are distinct with the same
     (n, K) = (7, 3), and for 5x+1 the binomial tail above the threshold
     j log_5 2 holds more than half of all words at j = 400.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13496_collective_cycle_margin/evidence/main.py

Runtime: about 2 s full; about 1 s with --quick, which shortens the lemma
checks to j <= 10, keeps three rows of the table of floors (2^68, 2^67,
2^40) and leaves out the cycle (5251, 3313). The certificate itself runs
in full in both modes.

What the run does not check. The published report that every positive
integer below 2^68 reaches 1 is the hypothesis (H68) of the second
sentence of clause (b) and of the last sentence of clause (c); it is not
rerun, and the corpus has not audited it. The claim rests on the proof
page; the finite checks above accompany that proof and do not replace
it.
"""

import sys
from fractions import Fraction
from math import comb

from flint import arb, ctx

from tools import Checker, evidence_parser

# largest length j of the exhaustive lemma checks
LEMMA_J = 14
QUICK_LEMMA_J = 10
# the certificate: b_j = 0 through j = 66, explicit terms through j = 400
ZERO_THROUGH = 66
LAST = 400
DROPS = (1, 2, 3, 4)
# the published floor 2^68 and the bracket the certificate must land in
FLOOR_BITS = 68
BRACKET = (Fraction(683, 1000), Fraction(684, 1000))
PINNED_DIGITS = "0.68352701"
TAIL_BOUND = Fraction(300, 2**20)
TOTAL_BOUND = Fraction(685, 1000)
# the table of floors: exponent f, truncation printed on the claim page,
# whether the bound is below ln 2, whether it is below 4 ln 2
FLOOR_TABLE = [
    (71, "0.6022", True, True),
    (68, "0.6838", True, True),
    (67, "0.6956", False, True),
    (66, "0.7265", False, True),
    (64, "0.7808", False, True),
    (60, "0.9285", False, True),
    (50, "1.3897", False, True),
    (40, "2.1499", False, True),
    (22, "4.6128", False, False),
]
QUICK_FLOORS = (68, 67, 40)
# rational cycles of the claim L13498 family used for the identities
EXACT_CYCLES = [(21, 13), (241, 152)]
BALL_CYCLES = [(5251, 3313)]


def log2(value) -> arb:
    """Return the base-2 logarithm as a ball."""
    return arb(value).log() / arb(2).log()


def truncated(value: Fraction, digits: int) -> str:
    """Return the decimal truncation of a positive fraction."""
    scaled = value.numerator * 10**digits // value.denominator
    return f"{scaled // 10**digits}.{scaled % 10**digits:0{digits}d}"


def ball_truncated(value: arb, digits: int) -> str | None:
    """Return the decimal truncation of a positive ball, if it is certain."""
    scaled = (value * 10**digits).floor().unique_fmpz()
    if scaled is None:
        return None
    scaled = int(scaled)
    return f"{scaled // 10**digits}.{scaled % 10**digits:0{digits}d}"


def ball(value: Fraction) -> arb:
    """Return an exact fraction as a ball."""
    return arb(value.numerator) / value.denominator


def step(x: int) -> int:
    """Return T(x) for a positive integer x."""
    return (3 * x + 1) >> 1 if x & 1 else x >> 1


# ------ clause (a): lemmas on finite ranges


def check_lemmas(checker: Checker, top: int) -> None:
    """Check the parity-class bijection and the affine form for j <= top."""
    bijection = affine = size = 0
    for j in range(top + 1):
        modulus = 1 << j
        words = {}
        for x in range(1, 3 * modulus + 1):
            value, odd, word = x, 0, 0
            for i in range(j):
                bit = value & 1
                word |= bit << i
                odd += bit
                value = step(value)
            words.setdefault(x % modulus, set()).add(word)
            # 2^j T^j(x) = 3^o x + c, 0 <= c <= 2^(j-o) (3^o - 2^o)
            c = (value << j) - 3**odd * x
            affine += not (0 <= c <= ((3**odd - 2**odd) << (j - odd)))
            # T^j(x) < 3^(o+1) for x < 2^(j+1)
            if x < 2 * modulus:
                size += not (value < 3 ** (odd + 1))
            # 2^o T^j(x) < 3^o (3 * 2^o + 1) for x <= 3 * 2^j
            size += not ((value << odd) < 3**odd * ((3 << odd) + 1))
        one_word = all(len(found) == 1 for found in words.values())
        distinct = len({next(iter(found)) for found in words.values()}) == modulus
        bijection += not (one_word and distinct and len(words) == modulus)
    checker.check(
        f"Lemma 1: parity words modulo 2^j are a bijection, j = 0..{top}",
        bijection == 0,
        f"{bijection} lengths failed",
    )
    checker.check(
        f"Lemma 2: affine form with its cap on every x <= 3 * 2^j, j = 0..{top}",
        affine == 0,
        f"{affine} starts failed",
    )
    checker.check(
        "Lemma 2: T^j(x) < 3^(o+1) (x < 2^(j+1)), < 3^o (3 + 2^-o) (x <= V_j)",
        size == 0,
        f"{size} starts failed",
    )


def check_constants(checker: Checker) -> None:
    """Check the integer comparisons behind the binomial tail step."""
    checker.check("log_3 2 > 6309/10000: 3^6309 < 2^10000", 3**6309 < 2**10000)
    checker.check(
        "(27/10) (17/10)^(-6309/10000) < 2^(19/20): "
        "27^10000 < 2^9500 17^6309 10^3691",
        27**10000 < 2**9500 * 17**6309 * 10**3691,
    )
    checker.check("2 (17/10)^2 = 289/50 < 6", 2 * Fraction(17, 10) ** 2 < 6)
    checker.check("3^(19/20) > 5/2: 3^19 2^20 > 5^20", 3**19 * 2**20 > 5**20)
    checker.check(
        "induction closes: 10 (2/5) + 6 <= 10", 10 * Fraction(2, 5) + 6 <= 10
    )
    bad = 0
    for j in range(LAST + 1):
        tail = sum(comb(j, o) for o in range(j + 1) if 3 ** (o + 2) > 2**j)
        # tail <= (289/100) 2^(19j/20), raised to the twentieth power
        bad += not ((100 * tail) ** 20 <= 289**20 * 2 ** (19 * j))
    checker.check(
        f"weighted binomial bound for every j = 0..{LAST}",
        bad == 0,
        f"{bad} lengths failed",
    )
    # how tight the tilt s = 17/10 is: (1+s) s^(-log_3 2) against 2^(19/20)
    alpha = arb(2).log() / arb(3).log()
    s = arb(17) / 10
    value = (1 + s) * s ** (-alpha)
    entropy = -alpha * log2(alpha) - (1 - alpha) * log2(1 - alpha)
    checker.check(
        "(1 + s) s^(-log_3 2) < 2^(19/20) at s = 17/10 (ball arithmetic)",
        bool(value < arb(2) ** (arb(19) / 20)),
    )
    print(
        f"  (1+s) s^(-log_3 2) = {ball_truncated(value, 7)}...,"
        f" 2^(19/20) = {ball_truncated(arb(2) ** (arb(19) / 20), 7)}...,"
        f" 2^H(log_3 2) = {ball_truncated(arb(2) ** entropy, 7)}..."
    )


# ------ clause (b): the certificate


def certificate_linear(
    zero_through: int, last: int, drops: tuple[int, ...], per_class: int = 2
) -> tuple[Fraction, dict[int, int]]:
    """Return the certified sum and the b_j, first construction."""
    bounds: dict[int, int] = {}
    total = Fraction(0)
    for j in range(zero_through + 1, last + 1):
        tails = [0] * (j + 2)
        for odd in range(j, -1, -1):
            tails[odd] = tails[odd + 1] + comb(j, odd)
        options = []
        for drop in drops:
            target = 3 << (j - drop)
            # least o with 3^o (3 * 2^o + 1) >= V_(j-d) 2^o
            odd = 0
            while 3**odd * ((3 << odd) + 1) < (target << odd):
                odd += 1
            previous = bounds.get(j - drop, 0)
            options.append(previous + per_class * tails[min(odd, j + 1)])
        bounds[j] = min(options)
        total += Fraction(bounds[j], 3 << j)
    return total, bounds


def o_star(j: int, drop: int) -> int:
    """Return the least o >= 0 with 3^o (3 * 2^o + 1) >= V_(j-d) 2^o, by bisection."""

    def reaches(o: int) -> bool:
        return 3**o * (3 * 2**o + 1) >= 3 * 2 ** (j - drop + o)

    low, high = 0, j + 1
    if not reaches(high):
        raise ArithmeticError(f"no threshold below j + 1 at j = {j}, d = {drop}")
    while low < high:
        middle = (low + high) // 2
        if reaches(middle):
            high = middle
        else:
            low = middle + 1
    return low


def certificate_bisection(
    zero_through: int, last: int, drops: tuple[int, ...]
) -> tuple[Fraction, dict[int, int]]:
    """Return the certified sum and the b_j, second construction."""
    bounds: dict[int, int] = {}
    for j in range(zero_through + 1, last + 1):
        best = None
        for drop in drops:
            previous = bounds[j - drop] if j - drop > zero_through else 0
            tail = sum(comb(j, o) for o in range(o_star(j, drop), j + 1))
            value = previous + 2 * tail
            if best is None or value < best:
                best = value
        bounds[j] = best
    total = sum((Fraction(b, 3 * 2**j) for j, b in bounds.items()), Fraction(0))
    return total, bounds


def check_certificate(checker: Checker) -> Fraction:
    """Check the certificate by both constructions and return its sum."""
    aligned = (3 << ZERO_THROUGH) < (1 << FLOOR_BITS) <= (3 << (ZERO_THROUGH + 1))
    checker.check("V_66 = 3 * 2^66 < 2^68 <= V_67", aligned)
    first, bounds_first = certificate_linear(ZERO_THROUGH, LAST, DROPS)
    second, bounds_second = certificate_bisection(ZERO_THROUGH, LAST, DROPS)
    checker.check(
        "both constructions give the same b_j for j = 67..400",
        bounds_first == bounds_second,
    )
    checker.check("both constructions give the same exact sum", first == second)
    checker.check(
        "683/1000 < sum_(j=67..400) b_j / V_j < 684/1000",
        BRACKET[0] < first < BRACKET[1],
    )
    digits = truncated(first, 8)
    checker.check(
        f"the sum begins {PINNED_DIGITS}", digits == PINNED_DIGITS, f"got {digits}"
    )
    print(f"  sum_(j=67..400) b_j / V_j = {truncated(first, 14)}...")
    bad = sum(
        not (b**20 <= 10**20 * (3 * 2**j) ** 19) for j, b in bounds_first.items()
    )
    checker.check(
        "b_j <= 10 V_j^(19/20) for every j = 67..400", bad == 0, f"{bad} failed"
    )
    ordered = [bounds_first[j] for j in sorted(bounds_first)]
    checker.check(
        "b_j is nondecreasing in j", all(a <= b for a, b in zip(ordered, ordered[1:]))
    )
    pair, _ = certificate_linear(ZERO_THROUGH, LAST, (1, 2))
    print(f"  drops d = 1, 2 alone give the same sum: {pair == first}")
    return first


def check_total(checker: Checker, partial: Fraction) -> None:
    """Check the tail, the total and the quarter bound."""
    checker.check("2^(1/20) > 31/30: 31^20 < 2 * 30^20", 31**20 < 2 * 30**20)
    ln2 = arb(2).log()
    # the tail: sum_(j >= 401) 10 V_j^(-1/20) < 10 * 2^(-20) / (2^(1/20) - 1)
    tail = 10 * arb(2) ** (arb(-401) / 20) / (1 - arb(2) ** (arb(-1) / 20))
    checker.check(
        "sum_(j>=401) 10 * 2^(-j/20) < 300/2^20 (ball arithmetic)",
        bool(tail < ball(TAIL_BOUND)),
    )
    total = partial + TAIL_BOUND
    checker.check("300/2^20 < 1/1000: 300000 < 2^20", 300000 < 2**20)
    checker.check("partial + 300/2^20 < 685/1000", total < TOTAL_BOUND)
    checker.check("685/1000 < 56/81", TOTAL_BOUND < Fraction(56, 81))
    checker.check(
        "56/81 = 2 (1/3 + 1/81), the first two terms of 2 artanh(1/3)",
        2 * (Fraction(1, 3) + Fraction(1, 81)) == Fraction(56, 81),
    )
    checker.check("56/81 < ln 2 (ball arithmetic)", bool(ball(Fraction(56, 81)) < ln2))
    quarter = ball(TOTAL_BOUND) / (4 * ln2)
    checker.check("685 / (4000 ln 2) < 1/4", bool(quarter < arb(1) / 4))
    print(f"  sum of margins < 685 / (4000 ln 2) = {ball_truncated(quarter, 4)}...")
    spare = (ln2 - ball(total)) / ln2
    print(
        f"  certified mass bound {truncated(total, 6)}..., spare fraction of ln 2"
        f" = {ball_truncated(spare, 4)}..."
    )
    checker.check(
        "the spare fraction (ln 2 - bound) / ln 2 lies in (13/1000, 14/1000)",
        bool(spare > arb(13) / 1000) and bool(spare < arb(14) / 1000),
    )
    first_sentence = 50 / ln2 * arb(2) ** (arb(-68) / 20)
    checker.check(
        "first sentence of (b) at Z = 2^68 gives only (50/ln 2) 2^(-68/20) in (6, 7)",
        bool(first_sentence > 6) and bool(first_sentence < 7),
    )


def check_floor_table(checker: Checker, floors: tuple[int, ...] | None) -> None:
    """Check the claim page's table of floors."""
    ln2 = arb(2).log()
    for exponent, printed, below_one, below_four in FLOOR_TABLE:
        if floors is not None and exponent not in floors:
            continue
        zero_through = exponent - 2
        # F = 0 below 2^f covers [1, V_(f-2)] and not V_(f-1)
        aligned = (3 << zero_through) < (1 << exponent) <= (3 << (zero_through + 1))
        partial, _ = certificate_linear(zero_through, LAST, DROPS)
        value = partial + TAIL_BOUND
        digits = truncated(value, 4)
        under_one = bool(ball(value) < ln2)
        over_one = bool(ball(value) > ln2)
        under_four = bool(ball(value) < 4 * ln2)
        over_four = bool(ball(value) > 4 * ln2)
        decided = (under_one or over_one) and (under_four or over_four)
        checker.check(
            f"floor 2^{exponent}: mass bound {digits}..., below ln 2: {under_one},"
            f" below 4 ln 2: {under_four}",
            aligned
            and decided
            and digits == printed
            and under_one == below_one
            and under_four == below_four,
            f"got {digits}, {under_one}, {under_four}",
        )


# ------ clause (c): the flat bound


def flat_bound(log10_k: arb) -> arb:
    """Return B(K) for K = 10^log10_k as a ball."""
    k = arb(10) ** log10_k
    constant = 50 * arb(10) ** (arb(1) / 19) / arb(2).log()
    return constant * (2 * log2(2 * k) / k) ** (arb(1) / 380)


def check_flat(checker: Checker) -> None:
    """Check the constant of B(K) and where B(K) falls below 1/4."""
    constant = 50 * arb(10) ** (arb(1) / 19) / arb(2).log()
    checker.check(
        f"50 10^(1/19) / ln 2 = {ball_truncated(constant, 2)}... lies in (81, 82)",
        bool(constant > 81) and bool(constant < 82),
    )
    checker.check(
        "(1/324)^380 < 10^(-950): 324^2 > 10^5", 324**2 > 10**5
    )
    quarter = arb(1) / 4
    checker.check(
        "B(10^958) > 1/4 and B(10^959) < 1/4",
        bool(flat_bound(arb(958)) > quarter) and bool(flat_bound(arb(959)) < quarter),
    )
    # bisection on log10 K for the crossing B(K) = 1/4; B decreases for K >= 2
    low, high = Fraction(958), Fraction(959)
    for _ in range(20):
        middle = (low + high) / 2
        value = flat_bound(ball(middle))
        if bool(value > quarter):
            low = middle
        elif bool(value < quarter):
            high = middle
        else:
            break
    mantissa_low = arb(10) ** ball(low - 958)
    mantissa_high = arb(10) ** ball(high - 958)
    checker.check(
        "the crossing K_* with B(K_*) = 1/4 lies in (4 * 10^958, 5 * 10^958)",
        bool(mantissa_low > 4) and bool(mantissa_high < 5),
        f"log10 K_* in ({float(low)}, {float(high)})",
    )
    print(
        f"  K_* lies in ({ball_truncated(mantissa_low, 3)}... * 10^958,"
        f" {ball_truncated(mantissa_high, 3)}... * 10^958)"
    )


# ------ the margin identity on rational cycles


def family_word(n: int, k: int) -> list[int]:
    """Return t copies of (1, 2) and the balanced suffix, t = floor(log2 K)."""
    t = k.bit_length() - 1
    length = k - 2 * t
    rest = n - 3 * t
    word = [1, 2] * t
    word += [((i + 1) * rest) // length - (i * rest) // length for i in range(length)]
    return word


def rational_points(n: int, k: int) -> tuple[list[int], list[int], int]:
    """Return the numerators of all n points over 2^n - 3^K, their parities, and 2^n - 3^K."""
    word = family_word(n, k)
    rho, age = 0, 0
    for exponent in word:
        rho = 3 * rho + (1 << age)
        age += exponent
    delta = (1 << n) - 3**k
    numerators, parities = [], []
    current = rho
    for _ in range(n):
        numerators.append(current)
        parities.append(current & 1)
        current = (3 * current + delta) >> 1 if current & 1 else current >> 1
    if current != rho or age != n:
        raise ArithmeticError(f"({n}, {k}) does not close")
    return numerators, parities, delta


def check_rational_cycles(checker: Checker, quick: bool) -> None:
    """Check the margin identity and the even/odd comparison on rational cycles."""
    theta = log2(3)
    ln2 = arb(2).log()
    for n, k in EXACT_CYCLES:
        numerators, parities, delta = rational_points(n, k)
        points = [Fraction(v, delta) for v in numerators]
        odd = [x for x, p in zip(points, parities) if p]
        even = [x for x, p in zip(points, parities) if not p]
        product = Fraction(1)
        for x in odd:
            product *= 1 + 1 / (3 * x)
        identity = product == Fraction(2**n, 3**k)
        s_even = sum((1 / x for x in even), Fraction(0))
        s_odd = sum((1 / x for x in odd), Fraction(0))
        weighted = sum(((x + 1) / (x * (3 * x + 1)) for x in odd), Fraction(0))
        eta = n - k * theta
        margin = bool(eta < ball(s_even + s_odd) / (4 * ln2))
        checker.check(
            f"({n}, {k}) exact: product identity, even sum = weighted odd sum"
            f" > odd sum / 3, eta < mass / (4 ln 2)",
            identity and s_even == weighted and 3 * s_even > s_odd and margin
            and len(odd) == k,
        )
    if quick:
        return
    for n, k in BALL_CYCLES:
        numerators, parities, delta = rational_points(n, k)
        s_even = s_odd = weighted = log_sum = arb(0)
        for v, parity in zip(numerators, parities):
            x = arb(v) / delta
            if parity:
                s_odd += 1 / x
                weighted += (x + 1) / (x * (3 * x + 1))
                log_sum += log2(1 + 1 / (3 * x))
            else:
                s_even += 1 / x
        eta = n - k * theta
        checker.check(
            f"({n}, {k}) balls: sum log2(1 + 1/(3x)) contains eta, even sum"
            f" overlaps weighted odd sum, exceeds odd sum / 3,"
            f" eta < mass / (4 ln 2)",
            log_sum.overlaps(eta)
            and s_even.overlaps(weighted)
            and bool(3 * s_even > s_odd)
            and bool(eta < (s_even + s_odd) / (4 * ln2)),
        )


# ------ controls


def shortcut_cycle(
    seed: int, multiplier: int, offset: int
) -> tuple[int, int, set[int]]:
    """Return (n, K, points) for the cycle through seed of x -> (a x + b)/2, x/2."""
    points: list[int] = []
    current = seed
    while current not in points:
        points.append(current)
        current = (multiplier * current + offset) // 2 if current % 2 else current // 2
    if current != seed:
        raise ArithmeticError(f"{seed} is not periodic")
    return len(points), sum(x % 2 for x in points), set(points)


def check_controls(checker: Checker) -> None:
    """Run the controls: each must fail the conclusion it names."""
    ln2 = arb(2).log()
    theta = log2(3)
    single, _ = certificate_linear(ZERO_THROUGH, LAST, (1,))
    checker.check(
        f"control: d = 1 alone gives {truncated(single + TAIL_BOUND, 4)}... > ln 2",
        bool(ball(single + TAIL_BOUND) > ln2),
    )
    three, _ = certificate_linear(ZERO_THROUGH, LAST, DROPS, per_class=3)
    checker.check(
        f"control: three points per class give {truncated(three + TAIL_BOUND, 4)}..."
        " > ln 2",
        bool(ball(three + TAIL_BOUND) > ln2),
    )
    n, k, points = shortcut_cycle(1, 3, 1)
    eta = n - k * theta
    checker.check(
        "control: trivial cycle {1, 2} has 2 - theta > 1/4 and mass 3/2 > ln 2",
        points == {1, 2}
        and (n, k) == (2, 1)
        and bool(eta > arb(1) / 4)
        and bool(ball(Fraction(3, 2)) > ln2),
    )
    # the pair map: every positive integer is periodic, count floor(V)

    def pair(x: int) -> int:
        return x + 1 if x % 2 else x - 1

    pair_periodic = all(pair(x) >= 1 and pair(pair(x)) == x for x in range(1, 10001))
    checker.check(
        "control: x -> x+1 (odd), x-1 (even) has all of [1, 10^4] periodic and"
        " count 2^70 > 10 (2^70)^(19/20)",
        pair_periodic and 2**70 > 10**20,
    )
    fixtures = [
        (3, -1, 5, 3, 2),
        (3, -1, 17, 11, 7),
        (5, 1, 13, 7, 3),
        (5, 1, 17, 7, 3),
    ]
    found = []
    for multiplier, offset, seed, length, odd in fixtures:
        n, k, points = shortcut_cycle(seed, multiplier, offset)
        found.append((n, k, points))
        checker.check(
            f"fixture: cycle of x -> ({multiplier}x{offset:+d})/2 through {seed} has"
            f" (n, K) = ({length}, {odd})",
            (n, k) == (length, odd),
        )
    checker.check(
        "control: the 3x-1 cycles have 2^n < 3^K (negative margin)",
        all(2**n < 3**k for n, k, _ in found[:2]),
    )
    checker.check(
        "fixture: the two 5x+1 cycles with (n, K) = (7, 3) are disjoint",
        not (found[2][2] & found[3][2]),
    )
    j = LAST
    five_tail = sum(comb(j, o) for o in range(j + 1) if 5 ** (o + 2) > 2**j)
    checker.check(
        "control: for 5x+1 the tail over 5^(o+2) > 2^j holds more than half of"
        " all words at j = 400",
        2 * five_tail > 2**j,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split("\n")[0]).parse_args()
    ctx.prec = 256
    checker = Checker()
    check_lemmas(checker, QUICK_LEMMA_J if args.quick else LEMMA_J)
    check_constants(checker)
    partial = check_certificate(checker)
    check_total(checker, partial)
    check_floor_table(checker, QUICK_FLOORS if args.quick else None)
    check_flat(checker)
    check_rational_cycles(checker, args.quick)
    check_controls(checker)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
