"""Exact probe for the M92+ sparse-comb conductor sieve.

The driver uses only the Python standard library.  It writes its artifacts to
``--out-dir`` (default: ``output`` beside this file) so that an auditor can
rerun it without touching the recorded output.
"""

import argparse
import hashlib
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path
from random import Random


K = 205_632_218_873_398_596_256
A = 325_919_355_854_421_968_365
L = A - K
DELTA_PRIME = 17_218_217
ORDER = DELTA_PRIME - 1
ORDER_FACTORS = (2, 53, 40_609)
FLOOR_T = 11_235_001_691_093_021_257_301
X_STAR = 17_233_559_145_553_948_757_361
L229_PRINTED_LOWER = 3_745_000_000_000_000_000_000
M_BLOCKS = 92
T_MIN = 2
T_MAX = 26
R_BASE_MIN = 16
H_MIN = 2
H_MAX = 13_507
TAIL_SAFE_R = 145

# Independently recomputed below by baby-step/giant-step, then checked against
# this pinned certificate table.  Each row means p | S(w_{2,t,r}) iff
# r == EXCEPTION_H2[t] (mod p-1).
EXCEPTION_H2 = {
    2: 13_018_640,
    3: 12_212_721,
    4: 6_573_697,
    5: 2_303_880,
    6: 9_898_655,
    7: 2_614_006,
    8: 11_685_102,
    9: 1_034_043,
    10: 3_319_819,
    11: 12_637_015,
    12: 10_634_521,
    13: 4_284_955,
    14: 502_908,
    15: 9_837_018,
    16: 2_557_229,
    17: 6_828_873,
    18: 1_452_563,
    19: 1_628_201,
    20: 16_285_461,
    21: 6_699_250,
    22: 384_561,
    23: 13_491_609,
    24: 5_493_966,
    25: 15_626_290,
    26: 646_618,
}

EXPECTED_FAMILY_TOTAL = 69_431_718_702_602_833_040_578_557
EXPECTED_EXCEPTIONAL_TOTAL = 4_032_457_178_060_887_624
EXPECTED_EXCLUDED_TOTAL = 69_431_714_670_145_654_979_690_933
INTEGRAL_SURVIVOR_CAP = 0
GUARANTEED_NONINTEGRAL = EXPECTED_FAMILY_TOTAL
# Digest of the computed 337,650-row class table: the expected value of
# this deterministic computation, not a pin of a repository file (the
# table is regenerated into output/, never committed).
EXPECTED_CLASSES_SHA256 = (
    "ef716079c10408d1b3d671323c19993f767e025ed27025aecbe46c7aa2af3cef"
)
EXPECTED_CLASSES_ROWS = 337_651  # header plus 337,650 class rows

LOG_BITS = 520
T_BITS = 400


class Checks:
    def __init__(self) -> None:
        self.rows: list[tuple[bool, str]] = []

    def check(self, description: str, condition: bool) -> None:
        self.rows.append((bool(condition), description))

    @property
    def ok(self) -> bool:
        return all(ok for ok, _ in self.rows)


def is_prime_trial(n: int) -> bool:
    """Deterministic trial-division primality test (n is only 17 million)."""
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def atanh_bounds(inv_q: int, bits: int) -> tuple[int, int]:
    """Directed integer bounds for 2^bits*atanh(1/inv_q).

    This is the L369 integer-series construction, reproduced here so that the
    exceptional-class fractional separation is checked from the cell
    constants rather than from remembered decimal digits.
    """
    q2 = inv_q * inv_q
    scaled = (1 << bits) // inv_q
    total = terms = k = 0
    while scaled:
        total += scaled // (2 * k + 1)
        terms += 1
        k += 1
        scaled //= q2
    tail = (
        ((1 << bits) * q2)
        // (inv_q ** (2 * terms + 1) * (2 * terms + 1) * (q2 - 1))
        + 1
    )
    return total, total + terms + tail


def analytic_t_sandwich() -> tuple[int, int]:
    """Integers lo,hi with lo/2^400 <= T <= hi/2^400."""
    a3_lo, a3_hi = atanh_bounds(3, LOG_BITS)
    a5_lo, a5_hi = atanh_bounds(5, LOG_BITS)
    ln2_lo, ln2_hi = 2 * a3_lo, 2 * a3_hi
    ln3_lo, ln3_hi = ln2_lo + 2 * a5_lo, ln2_hi + 2 * a5_hi
    lam_lo = A * ln2_lo - K * ln3_hi
    lam_hi = A * ln2_hi - K * ln3_lo
    if not 0 < lam_lo <= lam_hi < 1 << (LOG_BITS - 1):
        raise ArithmeticError("Lambda sandwich failed")
    terms = ((1, 1), (2, 2), (3, 6), (4, 24), (5, 120))
    expm1_lo = sum(
        lam_lo**degree // (factorial << ((degree - 1) * LOG_BITS))
        for degree, factorial in terms
    )
    expm1_hi = sum(
        lam_hi**degree // (factorial << ((degree - 1) * LOG_BITS)) + 1
        for degree, factorial in terms
    )
    expm1_hi += lam_hi**6 // (1 << (5 * LOG_BITS)) + 1
    t_lo = (1 << (T_BITS + LOG_BITS)) // expm1_hi
    t_hi = (1 << (T_BITS + LOG_BITS)) // expm1_lo + 1
    return t_lo, t_hi


def bsgs_setup(generator: int, modulus: int, order: int):
    """Build the reusable table for discrete logs to one generator."""
    m = isqrt(order) + 1
    babies: dict[int, int] = {}
    value = 1
    for j in range(m):
        babies.setdefault(value, j)
        value = value * generator % modulus
    giant_step = pow(pow(generator, m, modulus), -1, modulus)
    return m, babies, giant_step


def bsgs_solve(
    target: int,
    generator: int,
    modulus: int,
    order: int,
    context,
) -> int | None:
    """Solve generator**e = target mod modulus for 0 <= e < order."""
    m, babies, giant_step = context
    gamma = target
    for i in range(m + 1):
        if gamma in babies:
            exponent = i * m + babies[gamma]
            if exponent < order and pow(generator, exponent, modulus) == target:
                return exponent
        gamma = gamma * giant_step % modulus
    return None


def carry_sum(word: tuple[int, ...]) -> int:
    """S(w) = sum_j 3^(K-1-j) 2^c_j, computed exactly."""
    k = len(word)
    partial = 0
    total = 0
    for j, letter in enumerate(word):
        total += 3 ** (k - 1 - j) * 2**partial
        partial += letter
    return total


def compositions(total: int, length: int):
    """All positive compositions of total into length parts."""
    for cuts in combinations(range(1, total), length - 1):
        points = (0,) + cuts + (total,)
        yield tuple(points[i + 1] - points[i] for i in range(length))


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0) is not used")
    return (abs(n) & -abs(n)).bit_length() - 1


def realizes(word: tuple[int, ...], c: int, start: int) -> bool:
    """Check exact realization by x -> (3x+c)/2^v2(3x+c)."""
    x = start
    for letter in word:
        numerator = 3 * x + c
        if numerator <= 0 or v2(numerator) != letter:
            return False
        x = numerator >> letter
    return x == start


def cyclic_nonunit_blocks(word: tuple[int, ...]) -> int:
    """Number of cyclic maximal runs whose letters are at least two."""
    if all(letter >= 2 for letter in word):
        return 1
    return sum(
        word[i] >= 2 and word[(i - 1) % len(word)] == 1
        for i in range(len(word))
    )


def sparse_comb_word(
    k: int, a: int, m: int, t: int, r: int, spacing: int
) -> tuple[int, ...]:
    """Small-model version of the sparse-comb word used in the theorem.

    It has one early unit-surplus letter at t, m-2 rear-comb letters at
    r,r+spacing,..., and the final (large) letter at k.
    """
    if not (m >= 3 and spacing >= 2 and 2 <= t and t + 2 <= r):
        raise ValueError("invalid sparse-comb parameters")
    last_middle = r + spacing * (m - 3)
    if last_middle > k - 2:
        raise ValueError("rear comb leaves no separator before the final block")
    excess = a - k
    final_letter = excess - m + 2
    if final_letter < 2:
        raise ValueError("not enough excess for the requested block count")
    word = [1] * k
    word[t - 1] = 2
    for j in range(m - 2):
        word[r + spacing * j - 1] = 2
    word[-1] = final_letter
    return tuple(word)


def crossing_formula(k: int, t: int, r: int, m: int, spacing: int) -> int:
    """S for the sparse comb from the crossing-level formula."""
    s0 = 3**k - 2**k

    def g(position: int) -> int:
        return 2**position * 3 ** (k - position) - 2**k

    return s0 + g(t) + sum(
        2 ** (j + 1) * g(r + spacing * j) for j in range(m - 2)
    )


def corner_affine_constants(p: int, spacing: int):
    z = 2 * pow(3, -1, p) % p
    gk = pow(3, K, p)
    ratio = 2 * pow(z, spacing, p) % p
    geom = 0
    power = 1
    for _ in range(90):
        geom = (geom + power) % p
        power = power * ratio % p
    d = 2 * gk * geom % p
    return z, gk, d


def corner_c(t: int, p: int, z: int, gk: int) -> int:
    return (gk * (1 + pow(z, t, p)) - pow(2, K + 91, p)) % p


def corner_residue_direct(t: int, r: int, spacing: int, p: int) -> int:
    """Direct modular crossing-level sum, independent of affine collection."""

    def g(position: int) -> int:
        return (
            pow(2, position, p) * pow(3, K - position, p) - pow(2, K, p)
        ) % p

    residue = (pow(3, K, p) - pow(2, K, p) + g(t)) % p
    for j in range(90):
        residue = (
            residue + pow(2, j + 1, p) * g(r + spacing * j)
        ) % p
    return residue


def corner_residue_from_definition(
    t: int, r: int, spacing: int, p: int
) -> int:
    """Sum the defining carry terms by constant-deviation intervals.

    This does not use the crossing-level G(s) identity.  It partitions
    j=0,...,K-1 at the 91 surplus-letter positions and sums the geometric
    runs in the original definition
    S=sum 3^(K-1-j) 2^(j+d_j).
    """
    z = 2 * pow(3, -1, p) % p
    one_minus_z_inv = pow(1 - z, -1, p)

    def geom(start: int, stop: int) -> int:
        """sum_{j=start}^{stop-1} z^j mod p."""
        if stop <= start:
            return 0
        return (
            (pow(z, start, p) - pow(z, stop, p)) * one_minus_z_inv
        ) % p

    events = [t, *(r + spacing * j for j in range(90))]
    normalized = 0
    start = 0
    deviation = 0
    for event in events:
        normalized = (
            normalized + pow(2, deviation, p) * geom(start, event)
        ) % p
        start = event
        deviation += 1
    normalized = (
        normalized + pow(2, deviation, p) * geom(start, K)
    ) % p
    return pow(3, K - 1, p) * normalized % p


def count_residue(lo: int, hi: int, residue: int, modulus: int) -> int:
    """Count r in [lo,hi] with r == residue mod modulus."""
    return (hi - residue) // modulus - (lo - 1 - residue) // modulus


def strip_residues(k: int, b1: int, p: int) -> tuple[int, int, int]:
    s0 = (pow(3, k, p) - pow(2, k, p)) % p
    s1 = (pow(3, k, p) - pow(2, k - 1, p)) % p
    send = (
        pow(3, k, p)
        - pow(2, k + 1, p)
        + pow(3, k - b1, p) * pow(2, b1, p)
    ) % p
    return s0, s1, send


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path(__file__).resolve().parent / "output",
    )
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)

    checks = Checks()
    lines = ["M92+ sparse-comb conductor probe", ""]

    # 1. Prime, conductor, and primitive-root certificates.
    p = DELTA_PRIME
    checks.check("p = 17218217 is prime by deterministic trial division", is_prime_trial(p))
    checks.check(
        "p-1 = 2^3 * 53 * 40609 with prime factors 2,53,40609",
        p - 1 == 2**3 * 53 * 40_609
        and all(is_prime_trial(q) for q in ORDER_FACTORS),
    )
    z, gk, d_h2 = corner_affine_constants(p, 2)
    primitive_checks = [
        pow(z, ORDER, p) == 1,
        *(pow(z, ORDER // q, p) != 1 for q in ORDER_FACTORS),
    ]
    checks.check(
        "z = 2/3 mod p has exact order p-1 (primitive-root certificate)",
        all(primitive_checks),
    )
    checks.check(
        "p divides Delta: 2^A == 3^K == 5853653 (mod p)",
        pow(2, A, p) == pow(3, K, p) == 5_853_653,
    )
    checks.check(
        "h=2 rear-comb affine coefficient is reproduced",
        d_h2 == 15_925_718,
    )

    # 2. Recompute every exceptional class for spacings h=2..13507.
    # One BSGS table serves all 337,650 targets.
    log_context = bsgs_setup(z, p, ORDER)
    classes: dict[tuple[int, int], int] = {}
    family_total = exceptional_total = 0
    all_d_nonzero = formula_ok = True
    min_exception = ORDER
    min_admissible_exception = ORDER
    class_rows = [
        "h\tt\tlo_r\thi_r\texception_mod_17218216"
        "\ttotal\texceptional\texcluded",
    ]
    d_by_h: dict[int, int] = {}
    for spacing in range(H_MIN, H_MAX + 1):
        _, _, d_h = corner_affine_constants(p, spacing)
        d_by_h[spacing] = d_h
        all_d_nonzero &= d_h != 0
        if d_h == 0:
            continue
        d_inv = pow(d_h, -1, p)
        hi_r = K - 89 * spacing - 2
        for t in range(T_MIN, T_MAX + 1):
            c_t = corner_c(t, p, z, gk)
            target = -c_t * d_inv % p
            exponent = bsgs_solve(target, z, p, ORDER, log_context)
            if exponent is None:
                formula_ok = False
                continue
            classes[(spacing, t)] = exponent
            min_exception = min(min_exception, exponent)
            formula_ok &= pow(z, exponent, p) == target
            lo_r = max(R_BASE_MIN, t + 2)
            first_admissible = (
                exponent if exponent >= lo_r else exponent + ORDER
            )
            min_admissible_exception = min(
                min_admissible_exception, first_admissible
            )
            total = hi_r - lo_r + 1
            exceptional = count_residue(lo_r, hi_r, exponent, ORDER)
            excluded = total - exceptional
            family_total += total
            exceptional_total += exceptional
            class_rows.append(
                f"{spacing}\t{t}\t{lo_r}\t{hi_r}\t{exponent}"
                f"\t{total}\t{exceptional}\t{excluded}"
            )
    excluded_total = family_total - exceptional_total
    checks.check(
        "all 13,506 spacing coefficients D_h are nonzero and all 337,650 "
        "exception classes have substitution certificates",
        all_d_nonzero
        and len(classes) == (H_MAX - H_MIN + 1) * (T_MAX - T_MIN + 1)
        and formula_ok,
    )
    checks.check(
        "h=2 exception-class table reproduces the pinned 25 rows",
        {t: classes[(2, t)] for t in range(T_MIN, T_MAX + 1)}
        == EXCEPTION_H2,
    )

    # Definition-level spot checks use a different geometric segmentation
    # from the crossing formula.
    rng = Random(20260729)
    spot_ok = True
    for spacing in (2, 3, 17, 1_000, H_MAX):
        d_h = d_by_h[spacing]
        hi_r = K - 89 * spacing - 2
        for t in (2, 11, 26):
            exponent = classes[(spacing, t)]
            lo_r = max(R_BASE_MIN, t + 2)
            first_exception = exponent
            if first_exception < lo_r:
                first_exception += ORDER
            probes = (lo_r, first_exception, rng.randrange(lo_r, hi_r + 1))
            c_t = corner_c(t, p, z, gk)
            for r in probes:
                affine = (c_t + d_h * pow(z, r, p)) % p
                direct = corner_residue_direct(t, r, spacing, p)
                from_definition = corner_residue_from_definition(
                    t, r, spacing, p
                )
                spot_ok &= direct == affine == from_definition
                spot_ok &= (direct == 0) == (r % ORDER == exponent)
    checks.check(
        "defining carry sum and crossing sum spot-check C_t+D_h z^r "
        "across five spacings; zero iff r is exceptional",
        spot_ok,
    )

    # 3. Exact size-window inequalities.  These are the finite arithmetic
    #    checks supporting the symbolic proof; no enormous powers are built.
    q = Fraction(2, 3)
    upper_comb = Fraction(4, 9) + 18 * q**16
    checks.check(
        "one-bit upper bound: 4/9 + 18(2/3)^16 < 1/2",
        upper_comb == Fraction(2_256_836, 4_782_969)
        and upper_comb < Fraction(1, 2),
    )
    checks.check(
        "(3/2)T < X*: 3(floor(T)+1) < 2X*",
        3 * (FLOOR_T + 1) < 2 * X_STAR,
    )
    checks.check(
        "lower live edge: floor(T)(2/3)^26 - 1 > 2^58",
        FLOOR_T * 2**26 > (2**58 + 1) * 3**26,
    )
    checks.check(
        "finite-tail guards: 2^91(2/3)^(K-26)<1 and "
        "T*2^91(2/3)^K<1 follow from (2/3)^3<1/2",
        K - 26 >= 3 * 92
        and FLOOR_T + 1 < 2**74
        and K // 3 > 74 + 91,
    )

    # 4. Check the exact family and residual-progression counts.
    checks.check(
        "exact sparse-comb counts match the pinned totals",
        family_total == EXPECTED_FAMILY_TOTAL
        and exceptional_total == EXPECTED_EXCEPTIONAL_TOTAL
        and excluded_total == EXPECTED_EXCLUDED_TOTAL,
    )
    # The prime-exception progressions are killed by a second, joint
    # Archimedean step.  Rebuild T at 400 fractional bits; the
    # r-independent base b_t stays at least 1/100 from either adjacent
    # integer, while the entire r-dependent rear tail is <1/100.
    t_lo, t_hi = analytic_t_sandwich()
    checks.check(
        "certified analytic T sandwich reproduces floor(T)",
        t_lo >> T_BITS == t_hi >> T_BITS == FLOOR_T,
    )
    base_rows = ["t\tbase_floor"]
    base_intervals: dict[int, tuple[Fraction, Fraction, int]] = {}
    bases_separated = True
    for t in range(T_MIN, T_MAX + 1):
        multiplier_num = 3**t + 2**t
        multiplier_den = 3**t
        # b_t = T(1+q^t) - T*2^91*q^K, and the subtracted term is
        # <2^-100 by the cube bound checked just below.
        lo = Fraction(
            t_lo * multiplier_num, (1 << T_BITS) * multiplier_den
        ) - Fraction(1, 1 << 100)
        hi = Fraction(
            t_hi * multiplier_num, (1 << T_BITS) * multiplier_den
        )
        floor_lo = lo.numerator // lo.denominator
        floor_hi = hi.numerator // hi.denominator
        bases_separated &= floor_lo == floor_hi
        bases_separated &= lo - floor_lo > Fraction(1, 100)
        bases_separated &= hi - floor_hi < Fraction(99, 100)
        base_intervals[t] = (lo, hi, floor_lo)
        base_rows.append(f"{t}\t{floor_lo}")
    # The exact sufficient inequality
    # 18*2^74*(2/3)^r < 1/100 first holds at r=145.
    # The next spacing h=13508 has an admissible exception r=97, so
    # h=13507 is the maximal consecutive spacing frontier for this
    # uniform one-cent tail argument (not necessarily for the theorem).
    _, _, next_d = corner_affine_constants(p, H_MAX + 1)
    next_c = corner_c(9, p, z, gk)
    next_exception = bsgs_solve(
        -next_c * pow(next_d, -1, p) % p,
        z,
        p,
        ORDER,
        log_context,
    )
    tail_below_cent = (
        min_exception == 154
        and min_admissible_exception == 154
        and 1_800 * 2**74 * 2**TAIL_SAFE_R < 3**TAIL_SAFE_R
        and not (1_800 * 2**74 * 2 ** (TAIL_SAFE_R - 1)
                 < 3 ** (TAIL_SAFE_R - 1))
        and K // 3 > 74 + 91 + 100
    )
    checks.check(
        "all 25 bases are in (n+1/100,n+99/100); all 337,650 "
        "exception classes start at r>=154, so rear tails are <1/100 "
        "and zero integral survivors remain",
        bases_separated
        and tail_below_cent
        and INTEGRAL_SURVIVOR_CAP == 0
        and GUARANTEED_NONINTEGRAL == EXPECTED_FAMILY_TOTAL,
    )

    # Regression for the consequence sentence that killed the predecessor.
    # This admissible small-r word is nonexceptional, hence outside the
    # repaired exceptional-only interval clause.  Its first positive rear term
    # already exceeds one, while a nonzero conductor residue still proves
    # Delta does not divide S.
    wh, wt, wr = 2, 2, 16
    wlo = max(R_BASE_MIN, wt + 2)
    whi = K - 89 * wh - 2
    wexp = classes[(wh, wt)]
    wres = corner_residue_from_definition(wt, wr, wh, p)
    wlo_base, _, wn = base_intervals[wt]
    tail_lower = Fraction(2 * FLOOR_T * 2**wr, 3**wr)
    witness_ok = (
        wlo <= wr <= whi
        and wr % ORDER != wexp
        and wres != 0
        and tail_lower > 1
        and wlo_base > wn + Fraction(1, 100)
        and wlo_base + tail_lower > wn + 1
    )
    checks.check(
        "predecessor witness (h,t,r)=(2,2,16): nonexceptional, "
        "rear tail > 1 so the old all-member interval sentence fails, "
        "but S mod p != 0 so Delta does not divide S",
        witness_ok,
    )
    checks.check(
        "spacing frontier: h=13508,t=9 has exception r=97 and its "
        "rear tail exceeds 1/100, so the uniform one-cent finish stops",
        next_exception == 97
        and 200 * FLOOR_T * 2**97 > 3**97,
    )
    next_q = Fraction(2, 3)
    next_ratio = 2 * next_q ** (H_MAX + 1)
    next_geom = (1 - next_ratio**90) / (1 - next_ratio)
    next_multiplier = (
        1 + next_q**9 + 2 * next_q**97 * next_geom
    )
    next_lo = (
        Fraction(t_lo, 1 << T_BITS) * next_multiplier
        - Fraction(1, 1 << 100)
    )
    next_hi = Fraction(t_hi, 1 << T_BITS) * next_multiplier
    next_floor = next_lo.numerator // next_lo.denominator
    checks.check(
        "first outside exception h=13508,t=9,r=97 is separately "
        "nonintegral by a full 400-bit interval",
        next_floor == next_hi.numerator // next_hi.denominator
        and next_lo - next_floor > Fraction(1, 100)
        and next_hi - next_floor < Fraction(99, 100),
    )

    # 5. Small-model identity test for the word definition.
    model_word = sparse_comb_word(
        k=24, a=38, m=4, t=2, r=6, spacing=3
    )
    checks.check(
        "small sparse-comb word has correct length/sum/block shape",
        len(model_word) == 24
        and sum(model_word) == 38
        and model_word[0] == 1
        and model_word[-1] >= 2
        and cyclic_nonunit_blocks(model_word) == 4,
    )
    checks.check(
        "crossing-level formula equals direct carry sum on small model",
        crossing_formula(24, 2, 6, 4, 3) == carry_sum(model_word),
    )

    # 6. Kill-first controls at small upper-convergent cells and genuine
    #    cycles, plus the c*=Delta saturation fixture.
    forward_12 = list(compositions(2, 1))
    checks.check(
        "upper-convergent control (K,A)=(1,2): genuine word (2) survives",
        len(forward_12) == 1
        and carry_sum(forward_12[0]) == 1
        and realizes(forward_12[0], +1, 1),
    )
    forward_24 = [
        (w, carry_sum(w) // 7)
        for w in compositions(4, 2)
        if carry_sum(w) % 7 == 0
    ]
    checks.check(
        "positive control (2,4): exactly the doubled trivial word survives",
        forward_24 == [((2, 2), 1)] and realizes((2, 2), +1, 1),
    )
    words_58 = list(compositions(8, 5))
    delta_58 = 2**8 - 3**5
    integral_58 = [w for w in words_58 if carry_sum(w) % delta_58 == 0]
    checks.check(
        "upper-convergent control (5,8): all 35 plus-map words fail "
        "closure modulo Delta=13",
        delta_58 == 13 and len(words_58) == 35 and integral_58 == [],
    )
    saturated = all(
        realizes(w, delta_58, carry_sum(w)) for w in words_58
    )
    checks.check(
        "saturation fixture: at c*=Delta=13 all 35 (5,8) words are realized",
        saturated,
    )

    twin_33 = (1, 1, 1)
    checks.check(
        "twin control (3,3): x=1 word has S=Delta'=19 and is realized",
        carry_sum(twin_33) == 19 and realizes(twin_33, -1, 1),
    )
    twin_23 = [
        (w, carry_sum(w))
        for w in compositions(3, 2)
        if realizes(w, -1, carry_sum(w))
    ]
    checks.check(
        "twin control (2,3): both realized words x=5,7 are admitted",
        twin_23 == [((1, 2), 5), ((2, 1), 7)],
    )
    twin_711 = []
    delta_twin = 3**7 - 2**11
    for w in compositions(11, 7):
        s = carry_sum(w)
        if s % delta_twin == 0:
            x = s // delta_twin
            if realizes(w, -1, x):
                twin_711.append(x)
    checks.check(
        "twin 17-cycle control (7,11): exactly its seven rotations survive",
        delta_twin == 139 and sorted(twin_711) == [17, 25, 37, 41, 55, 61, 91],
    )

    # 7. L371(iv) control family: corner and spine multipliers j<=8.
    b1_values = (74, 73, 72, 72, 71, 71, 71, 71)
    spine_rows = []
    spine_ok = True
    for j, b1 in zip(range(1, 9), b1_values):
        kj, aj = j * K, j * A
        residues = strip_residues(kj, b1, p)
        divides = pow(2, aj, p) == pow(3, kj, p)
        spine_ok &= divides and all(value != 0 for value in residues)
        spine_rows.append((j, b1, *residues))
    checks.check(
        "L371(iv) controls j=1..8: p divides every spine Delta and "
        "all three strip residues are nonzero",
        spine_ok and spine_rows[0][2:] == (10_992_628, 17_032_249, 13_945_886),
    )

    # 8. Docket arithmetic: exact odd-integer measure already excluded.
    original_odds = (X_STAR - L229_PRINTED_LOWER + 1) // 2
    below_floor_odds = (FLOOR_T - L229_PRINTED_LOWER + 1) // 2
    l369_odds = 2**57
    standing_excluded = below_floor_odds + l369_odds
    standing_remaining = original_odds - standing_excluded
    fraction = Fraction(standing_excluded, original_odds)
    checks.check(
        "docket measure: exact original/excluded/remaining odd counts",
        original_odds == 6_744_279_572_776_974_378_681
        and standing_excluded == 3_745_144_960_734_586_484_523
        and standing_remaining == 2_999_134_612_042_387_894_158,
    )
    checks.check(
        "L370 W92* count reconciles: (X*-floor(T))/2 minus 2^57",
        (X_STAR - FLOOR_T) // 2 - 2**57 == standing_remaining,
    )

    # Materialize the large table before rendering the check report, then
    # read its bytes back.  This makes the expected digest an exit gate rather
    # than documentation beside an unchecked artifact.
    classes_text = "\n".join(class_rows) + "\n"
    base_floors_text = "\n".join(base_rows) + "\n"
    classes_path = args.out_dir / "classes.tsv"
    base_floors_path = args.out_dir / "base_floors.tsv"
    classes_path.write_text(classes_text)
    base_floors_path.write_text(base_floors_text)
    classes_bytes = classes_path.read_bytes()
    classes_lines = classes_bytes.splitlines()
    checks.check(
        "generated classes.tsv has the expected digest, row count, and header",
        hashlib.sha256(classes_bytes).hexdigest() == EXPECTED_CLASSES_SHA256
        and len(classes_lines) == EXPECTED_CLASSES_ROWS
        and classes_lines[0]
        == b"h\tt\tlo_r\thi_r\texception_mod_17218216"
        b"\ttotal\texceptional\texcluded",
    )

    # Render recorded artifacts.
    lines.extend(
        [
            f"p={p}; p-1={ORDER}; z={z}; D_h2={d_h2}",
            f"spacing_range={H_MIN}..{H_MAX}",
            f"exception_class_count={len(classes)}",
            f"minimum_exception={min_exception}",
            f"minimum_admissible_exception={min_admissible_exception}",
            "uniform_tail_safe_r=145",
            "first_outside_tail_obstruction=h=13508,t=9,e=97",
            f"first_outside_candidate_floor={next_floor}",
            f"family_total={family_total}",
            f"exceptional_total={exceptional_total}",
            f"excluded_total={excluded_total}",
            f"integral_survivor_cap={INTEGRAL_SURVIVOR_CAP}",
            f"guaranteed_nonintegral={GUARANTEED_NONINTEGRAL}",
            f"original_window_odds={original_odds}",
            f"standing_excluded_odds={standing_excluded}",
            f"standing_remaining_odds={standing_remaining}",
            f"standing_excluded_fraction={fraction.numerator}/{fraction.denominator}",
            f"standing_excluded_percent={float(fraction) * 100:.12f}",
            "",
            "h=2 exception classes:",
        ]
    )
    for t in range(T_MIN, T_MAX + 1):
        lines.append(f"t={t:2d}: r == {classes[(2, t)]} (mod {ORDER})")
    lines.extend(["", "L371 spine controls (j,b1,S0,S1,S_end):"])
    for row in spine_rows:
        lines.append(" ".join(map(str, row)))
    lines.extend(["", "checks:"])
    for ok, description in checks.rows:
        lines.append(f"{'PASS' if ok else 'FAIL'}  {description}")
    lines.append("")
    lines.append("ALL CHECKS PASS" if checks.ok else "CHECK FAILURE")

    (args.out_dir / "probe.txt").write_text("\n".join(lines) + "\n")

    print("\n".join(lines))
    return 0 if checks.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
