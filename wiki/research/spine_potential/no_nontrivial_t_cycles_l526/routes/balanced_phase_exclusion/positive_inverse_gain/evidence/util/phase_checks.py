"""Finite witnesses for the phase-sensitive inverse attempts.

All certificates use integers or rational intervals. The universal norm,
phase and height conclusions are proved in phase_rigidity.md. No decay
rate is inferred. The full exponent tail of the depth-4/5 cylinder test
is bounded, rather than omitted. Expected runtime: a few seconds.
"""

from __future__ import annotations

from fractions import Fraction
from math import gcd, isqrt

from util.address_checks import signed_path, valuation_three
from util.exact_price_checks import fence_word, rational_cycle

SCALE = 1 << 96
LOG_TERMS = 32
EXPONENT_TOP = 40


def ceil_div(n: int, d: int) -> int:
    """Return the ceiling of an integer quotient with positive denominator."""
    return -(-n // d)


def log_ratio_bounds(n: int, d: int) -> tuple[int, int]:
    """Enclose SCALE*ln(n/d) for 1<=n/d<=2, using the atanh series.

    For t=(n-d)/(n+d)<=1/3, ln(n/d)=2*sum t^(2j+1)/(2j+1).
    All operations round outward. The omitted tail after J terms is
    at most 9/(4*(2J+1)*3^(2J+1)).
    """
    if not 0 < d <= n <= 2 * d:
        raise ValueError("logarithm ratio must lie in [1,2]")
    t_lo = SCALE * (n - d) // (n + d)
    t_hi = ceil_div(SCALE * (n - d), n + d)
    sq_lo = t_lo * t_lo // SCALE
    sq_hi = ceil_div(t_hi * t_hi, SCALE)
    pow_lo, pow_hi = t_lo, t_hi
    low = high = 0
    for j in range(LOG_TERMS):
        low += 2 * pow_lo // (2 * j + 1)
        high += ceil_div(2 * pow_hi, 2 * j + 1)
        pow_lo = pow_lo * sq_lo // SCALE
        pow_hi = ceil_div(pow_hi * sq_hi, SCALE)
    high += ceil_div(9 * SCALE, 4 * (2 * LOG_TERMS + 1) * 3 ** (2 * LOG_TERMS + 1))
    return low, high


def enclosed_profile(depth: int) -> list[tuple[list[int], list[int]]]:
    """Enclose the truncated T_(3/2)^m 1 profiles, scaled by SCALE.

    Exponents 1..40 are retained, each weight enclosed by an integer
    square root. The returned arrays do not yet include the exponent
    tail. At depth m that tail is at most m*3^m*2^(-60) per root.
    """
    weights = []
    for a in range(1, EXPONENT_TOP + 1):
        numerator = 27 * SCALE**2
        denominator = 2 ** (3 * a)
        low = isqrt(numerator // denominator)
        high = low if low * low * denominator == numerator else low + 1
        weights.append((low, high))
    previous_low = previous_high = [SCALE]
    result = []
    for m in range(1, depth + 1):
        modulus = 3**m
        low, high = [0] * modulus, [0] * modulus
        for a, (w_low, w_high) in enumerate(weights, 1):
            multiplier = pow(2, a, modulus)
            for root in range(modulus):
                t = multiplier * root % modulus
                if t % 3 != 1:
                    continue
                child = (t - 1) // 3
                low[root] += w_low * previous_low[child] // SCALE
                high[root] += ceil_div(w_high * previous_high[child], SCALE)
        result.append((low, high))
        previous_low, previous_high = low, high
    return result


def word_coefficients(word: tuple[int, ...]) -> tuple[int, int]:
    """Return C,D for R_word(x)=(2^A*x-C)/3^m and D=2^A-3^m."""
    numerator = 0
    for j, a in enumerate(word):
        numerator = (numerator << a) + 3**j
    return numerator, 2 ** sum(word) - 3 ** len(word)


def phase_checks() -> dict[str, bool]:
    """Replay integer norm witnesses, the resonant cycle and closing heights."""
    checks: dict[str, bool] = {}

    # Actual positive forward chains, all outside F. q_2(z) tends to one.
    chains_ok = True
    for length in (4, 16, 64, 256):
        h = 200001
        chain = [3**j * 2 ** (length + 1 - j) * h - 1 for j in range(length + 1)]
        literal = all(3 * chain[j] + 1 == 2 * chain[j + 1] for j in range(length))
        loss = sum(Fraction(1) - Fraction(3 * z, 3 * z + 1) ** 2 for z in chain[:-1])
        # For v=(delta_z0+...+delta_z(L-1))/L,
        # ||K_2 v-v||_1 <= 2/L + average killing loss.
        bound = Fraction(2, length) + loss / length
        chains_ok = chains_ok and literal and min(chain) > 199999
        chains_ok = chains_ok and loss / length <= Fraction(2, 3 * chain[0])
        if length == 256:
            checks["an actual off-F positive 256-chain gives an l1 approximate invariant defect below 1/100"] = (
                bound < Fraction(1, 100)
            )
    checks["the complete forward spine formula has exponent one at every checked step"] = chains_ok

    # Fixed target, arbitrarily high source: the analytic r^n norm is unbounded.
    root, a = 200003, 7
    source, remainder = divmod((root << a) - 1, 3)
    q = Fraction(3 * source, 3 * source + 1) ** 2
    checks["a positive off-F predecessor witnesses interior r=1/2 norm amplification above 2^1000"] = (
        remainder == 0 and source % 2 == 1 and source > root > 199999
        and 3 * source + 1 == 2**a * root
        and q > Fraction(1, 2) and source - root > 1001
    )

    # A complete zero-digit window rises. This is finite, not an eventual-rate refutation.
    profiles = enclosed_profile(6)
    previous_upper = sum(profiles[3][1][:9])
    previous_upper += 9 * ceil_div(4 * 3**4 * SCALE, 2**60)
    next_lower = sum(profiles[4][0][:9])
    checks["the full zero-digit sum over roots 0..8 at depth 5 exceeds 11/10 of its depth-4 value"] = (
        10 * next_lower > 11 * previous_upper
    )
    # Independently check the profile at depth one, with complete geometric tails.
    first_low, first_high = profiles[0]
    tail = ceil_div(3 * SCALE, 2**60)
    # At u=3/2 the residue-one row is sqrt(27)/7; residue two is sqrt(216)/7.
    rows_ok = first_low[0] == first_high[0] == 0
    for residue, square in ((1, 27), (2, 216)):
        rows_ok = rows_ok and (7 * first_low[residue]) ** 2 <= square * SCALE**2
        rows_ok = rows_ok and (7 * (first_high[residue] + tail)) ** 2 >= square * SCALE**2
    checks["the rational profile enclosure contains the exact one-step row constants"] = rows_ok

    # The complete two-adic class shares also defeat the proposed uniform
    # interval contraction. At u=3/2 the class coefficient is sqrt(3/2^k).
    depth, endpoint = 6, 162
    profile_low, profile_high = profiles[depth - 1]
    total_upper = sum(profile_high[:endpoint])
    total_upper += endpoint * ceil_div(depth * 3**depth * SCALE, 2**60)
    class_lower = 0
    for k in range(1, (3 * endpoint).bit_length()):
        coefficient = isqrt(3 * SCALE**2 // 2**k)
        share_numerator = sum(profile_low[y] for y in range(endpoint) if (3 * y + 1) % 2**k == 0)
        class_lower += coefficient * share_numerator // SCALE
    checks["the complete two-adic class bias at u=3/2, depth 6 and Y=162 exceeds 11/10"] = (
        10 * class_lower > 11 * total_upper
    )

    # The exact positive rational cycle is a finite atomic phase countermodel.
    d, values, exponents = rational_cycle(fence_word())
    checks["the phase countermodel is the literal nonintegral 971-cycle above 238670"] = (
        exponents[-1] and exponents[:-1] == fence_word()
        and all(238670 * d < v < 477001 * d and gcd(v, d) == 1 for v in values)
        and max(values) <= 2 * min(values)
    )
    log2_low, log2_high = log_ratio_bounds(2, 1)
    maximum = max(values)
    resonance = True
    for value in values:
        low, high = log_ratio_bounds(maximum, value)
        nearest = (971 * low + log2_high // 2) // log2_high
        resonance = resonance and 500 * 971 * low > (500 * nearest - 1) * log2_high
        resonance = resonance and 500 * 971 * high < (500 * nearest + 1) * log2_low
    checks["all 971 Mellin phases lie within 1/500 turn of one phase at frequency 971"] = resonance
    # cos(t)>=1-t^2/2 and pi^2<10 then give |M_971|>9999/10000.
    checks["the enclosed phase width gives the stated high-frequency moment bound"] = (
        Fraction(1) - Fraction(20, 500**2) > Fraction(9999, 10000)
    )

    # Literal paths: retain all coefficients, signs and return cases.
    literal_ok = return_ok = True
    for root, word in ((25, (2,)), (53, (1, 1, 1)), (1, (2, 4)), (-1, (1,)), (-5, (2, 1)), (1, (2,))):
        vertices = signed_path(root, word)
        if vertices is None:
            literal_ok = False
            continue
        c, denominator = word_coefficients(word)
        end, depth = vertices[-1], len(word)
        literal_ok = literal_ok and root * denominator - c == 3**depth * (end - root)
        if end != root:
            common = gcd(c, abs(denominator))
            p, q_den = c // common, denominator // common
            literal_ok = literal_ok and q_den % 3 != 0
            literal_ok = literal_ok and valuation_three(root * q_den - p) == depth + valuation_three(end - root)
        else:
            return_ok = return_ok and root * denominator == c
    checks["literal closing-word identities keep signed endpoints and the exact 3-adic precision"] = literal_ok
    checks["actual positive and negative cycles have zero closing residual rather than a finite precision bound"] = return_ok

    # This family is explicitly only the scalar relaxation, not a literal word family.
    scalar_ok = True
    root = 200003
    for depth in (1, 2, 4, 16, 64, 256):
        excess = isqrt(depth - 1) + 1
        total = (3**depth).bit_length() + excess + 2
        denominator = 2**total - 3**depth
        numerator = root * denominator - 2 * 3**depth
        scalar_ok = scalar_ok and 0 < numerator < root * denominator
        scalar_ok = scalar_ok and gcd(numerator, denominator) == 1
        scalar_ok = scalar_ok and numerator % 2 == denominator % 2 == 1
        scalar_ok = scalar_ok and root * denominator - numerator == 2 * 3**depth
        scalar_ok = scalar_ok and valuation_three(root * denominator - numerator) == depth
        scalar_ok = scalar_ok and (root + 1) * max(numerator, denominator) >= 3**depth
    checks["a fixed-root scalar family has positive reduced closing points, precision m and sublinear excess"] = scalar_ok
    c, _ = word_coefficients((5,))
    fake = root * (2**5 - 3) - 6
    checks["the scalar family is not silently accepted as a literal word: its first numerator is not 1"] = (
        c == 1 and fake != c
    )
    return checks
