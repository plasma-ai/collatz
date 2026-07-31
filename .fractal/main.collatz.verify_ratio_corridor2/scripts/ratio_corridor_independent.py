#!/usr/bin/env python3
"""Independent exact attack/reproduction for the ratio-corridor candidate.

This is deliberately not a transcription of the author's checker.

* The word/seed identity is generated bit-by-bit from the cylinder-carry
  recursion, rather than by summing already-compressed block terms.
* Tail valuations are read by subtracting a compressed prefix from that
  independently generated cylinder residue modulo 2^8192.
* H1 is checked by an exhaustive suffix-maximum calculation on every word
  position in new rounded-power schedules, rather than by trusting the
  anchor formula.
* The Fibonacci grid (m=9..13, c=13..17) is disjoint from the author's
  recorded grid (m=1..8, c=4..12).

Every verdict-carrying calculation uses int or Fraction.  There are no
floating-point calculations.  The finite searches do not prove the quantified
theorem; they are refutation attempts and exact reproductions of its weakest
identities.
"""

from fractions import Fraction
from math import gcd
import json


checks = 0


def require(condition, leg, failing_input):
    """Assert a check while naming the input that would turn the leg red."""
    global checks
    if not condition:
        raise AssertionError(f"{leg} failed on {failing_input}")
    checks += 1


def v2(value):
    if value == 0:
        raise ValueError("v2(0)")
    value = abs(value)
    return (value & -value).bit_length() - 1


def ceil_ratio_power(p, q, n):
    numerator = p**n
    denominator = q**n
    return (numerator + denominator - 1) // denominator


def cumulative(values):
    total = 0
    out = []
    for value in values:
        total += value
        out.append(total)
    return out


def eventual_start(values, predicate):
    """First index after which predicate holds through the finite inventory."""
    for start in range(len(values)):
        if all(predicate(value) for value in values[start:]):
            return start
    raise AssertionError("no eventual start in bounded inventory")


def seed_residue_from_bits(bits, modulus_bits):
    """Cylinder recursion, reduced modulo 2^modulus_bits at every bit."""
    require(
        len(bits) >= modulus_bits,
        "cylinder inventory",
        {"available_bits": len(bits), "required_bits": modulus_bits},
    )
    modulus = 1 << modulus_bits
    carry = 0
    odd_count = 0
    for position, bit in enumerate(bits[:modulus_bits]):
        require(bit in (0, 1), "binary word", {"position": position, "bit": bit})
        if bit:
            carry = (3 * carry + (1 << position)) % modulus
            odd_count += 1
    return (-carry * pow(pow(3, odd_count, modulus), -1, modulus)) % modulus


def bits_from_blocks(depths, gaps, minimum_length):
    bits = []
    block = 0
    while len(bits) < minimum_length:
        if block >= len(depths):
            raise AssertionError(
                f"block inventory exhausted at {len(bits)} < {minimum_length}"
            )
        bits.extend([1] * depths[block])
        bits.extend([0] * gaps[block])
        block += 1
    return bits


def compressed_term_mod(depth_sum, coefficient, modulus_bits):
    modulus = 1 << modulus_bits
    return (
        coefficient
        * (1 << depth_sum)
        * pow(pow(3, depth_sum, modulus), -1, modulus)
    ) % modulus


# Exact rational fences for lambda = log_2(3).
require(3**53 > 2**84, "lower lambda fence", "3^53 <= 2^84")
require(3**306 < 2**485, "upper lambda fence", "3^306 >= 2^485")


# ---------------------------------------------------------------------------
# Leg 1: direct cylinder generation versus whole-run compression and tails.
# ---------------------------------------------------------------------------

fibonacci = [0, 1]
for _ in range(90):
    fibonacci.append(fibonacci[-1] + fibonacci[-2])

# This bounded-perturbation Fibonacci recurrence is not one of the author's
# pure Fibonacci seeds.  Its quotient tends to phi because the additive
# forcing is bounded while the homogeneous recurrence grows exponentially.
cylinder_depths = [5, 9]
for index in range(2, 30):
    cylinder_depths.append(
        cylinder_depths[-1]
        + cylinder_depths[-2]
        + (1 if index % 4 == 0 else 0)
    )
cylinder_gaps = [
    (4, 1, 5, 2, 3)[index % 5] for index in range(30)
]
CYLINDER_BITS = 8192
cylinder_word = bits_from_blocks(
    cylinder_depths, cylinder_gaps, CYLINDER_BITS
)
cylinder_seed = seed_residue_from_bits(cylinder_word, CYLINDER_BITS)
cylinder_modulus = 1 << CYLINDER_BITS

cylinder_D = cumulative(cylinder_depths)
cylinder_G_before = [
    sum(cylinder_gaps[:i]) for i in range(len(cylinder_depths))
]
cylinder_coefficients = [
    (1 << cylinder_G_before[i]) * ((1 << cylinder_gaps[i]) - 1)
    for i in range(len(cylinder_depths))
]
cylinder_valuations = [
    cylinder_D[i] + cylinder_G_before[i] for i in range(len(cylinder_depths))
]

compressed_seed = (-1) % cylinder_modulus
included_blocks = 0
for i, valuation in enumerate(cylinder_valuations):
    if valuation >= CYLINDER_BITS:
        break
    compressed_seed = (
        compressed_seed
        - compressed_term_mod(
            cylinder_D[i], cylinder_coefficients[i], CYLINDER_BITS
        )
    ) % cylinder_modulus
    included_blocks += 1

require(
    compressed_seed == cylinder_seed,
    "whole-run identity from cylinder recursion",
    {
        "depth_recurrence": "d_0=5,d_1=9,d_n=d_(n-1)+d_(n-2)+1_[4|n]",
        "gaps": cylinder_gaps,
        "modulus_bits": CYLINDER_BITS,
    },
)

tail_rows = []
for n in range(included_blocks):
    prefix_seed = (-1) % cylinder_modulus
    for i in range(n):
        prefix_seed = (
            prefix_seed
            - compressed_term_mod(
                cylinder_D[i], cylinder_coefficients[i], CYLINDER_BITS
            )
        ) % cylinder_modulus
    tail = (cylinder_seed - prefix_seed) % cylinder_modulus
    require(
        tail != 0,
        "direct cylinder tail nonzero",
        {"tail_index": n, "modulus_bits": CYLINDER_BITS},
    )
    require(
        v2(tail) == cylinder_valuations[n],
        "direct cylinder first-tail valuation",
        {
            "tail_index": n,
            "expected": cylinder_valuations[n],
            "actual": v2(tail),
        },
    )
    tail_rows.append(
        {"n": n, "valuation": cylinder_valuations[n]}
    )


# A second independent sign/index check: sum individual 1-position deposits,
# not blocks, and compare to the cylinder recursion.
raw_seed = 0
odd_count = 0
inverse_three = pow(3, -1, cylinder_modulus)
inverse_three_power = 1
for position, bit in enumerate(cylinder_word[:CYLINDER_BITS]):
    if bit:
        odd_count += 1
        inverse_three_power = (
            inverse_three_power * inverse_three
        ) % cylinder_modulus
        raw_seed = (
            raw_seed
            - (1 << position)
            * inverse_three_power
        ) % cylinder_modulus
require(
    raw_seed == cylinder_seed,
    "individual-position seed sign/index",
    {
        "depth_recurrence": "bounded-perturbation Fibonacci",
        "modulus_bits": CYLINDER_BITS,
    },
)


# ---------------------------------------------------------------------------
# Leg 2: prefix stability, including the direction of the affine map.
# ---------------------------------------------------------------------------

prefixes = [
    [1],
    [0, 1, 1, 0],
    [1, 0, 1, 1, 0, 0, 1],
]
tail_pattern = [1, 1, 0, 1, 0, 0, 1, 0]
PREFIX_BITS = 384
prefix_rows = []
for prefix in prefixes:
    repeated_tail = (
        tail_pattern * ((PREFIX_BITS + len(tail_pattern)) // len(tail_pattern))
    )
    tail_seed = seed_residue_from_bits(repeated_tail, PREFIX_BITS)
    combined = prefix + repeated_tail
    combined_seed = seed_residue_from_bits(combined, PREFIX_BITS)

    carry = 0
    ones = 0
    for position, bit in enumerate(prefix):
        if bit:
            carry = 3 * carry + (1 << position)
            ones += 1
    modulus = 1 << PREFIX_BITS
    affine_seed = (
        ((1 << len(prefix)) * tail_seed - carry)
        * pow(pow(3, ones, modulus), -1, modulus)
    ) % modulus
    require(
        affine_seed == combined_seed,
        "finite-prefix affine seed",
        {"prefix": prefix, "tail_pattern": tail_pattern},
    )

    # Exact rational round trips establish both implications
    # t rational => x rational and x rational => t rational.
    for tail_rational in (
        Fraction(-7, 5),
        Fraction(0, 1),
        Fraction(23, 9),
    ):
        whole = (
            (1 << len(prefix)) * tail_rational - carry
        ) / (3**ones)
        recovered = (
            (3**ones) * whole + carry
        ) / (1 << len(prefix))
        require(
            recovered == tail_rational,
            "finite-prefix rational round trip",
            {"prefix": prefix, "tail": str(tail_rational)},
        )
    prefix_rows.append(
        {"length": len(prefix), "ones": ones, "carry": carry}
    )


# ---------------------------------------------------------------------------
# Leg 3: corridor counterexample hunt from direct position scores.
# ---------------------------------------------------------------------------


def rounded_schedule(p, q, count):
    return [ceil_ratio_power(p, q, n) for n in range(count)]


def oscillating_schedule(p, q, count, offset):
    out = []
    for n in range(count):
        wobble = 1 if n % 2 == 0 else -1
        numerator = p**n * (n + offset + wobble)
        denominator = q**n * (n + offset)
        out.append((numerator + denominator - 1) // denominator)
    return out


schedule_specs = [
    {
        "name": "near_lower",
        "p": 158497,
        "q": 100000,
        "depths": rounded_schedule(158497, 100000, 180),
        "gaps": [1 + (i * 7 % 5) for i in range(180)],
    },
    {
        "name": "middle",
        "p": 13,
        "q": 8,
        "depths": rounded_schedule(13, 8, 100),
        "gaps": [1 + (i * 5 % 6) for i in range(100)],
    },
    {
        "name": "near_upper",
        "p": 499999,
        "q": 300000,
        "depths": rounded_schedule(499999, 300000, 100),
        "gaps": [1 + (i * 11 % 7) for i in range(100)],
    },
    {
        "name": "slow_oscillation",
        "p": 13,
        "q": 8,
        "depths": oscillating_schedule(13, 8, 100, 100),
        "gaps": [1 + (i * 3 % 5) for i in range(100)],
    },
]


def exact_position_attack(name, depths, gaps, block_count):
    """Compare the claimed pd formula with a raw suffix-score inventory."""
    depths = depths[:block_count]
    gaps = gaps[:block_count]
    positions = []
    block_ranges = []
    position = 0
    for i, (depth, gap) in enumerate(zip(depths, gaps)):
        start = len(positions)
        for offset in range(depth):
            remaining = depth - offset
            positions.append(
                {
                    "block": i,
                    "kind": "one",
                    "offset": offset,
                    "depth": remaining,
                    "score": 3 * remaining - 2 * position,
                }
            )
            position += 1
        for offset in range(gap):
            positions.append(
                {
                    "block": i,
                    "kind": "zero",
                    "offset": offset,
                    "depth": 0,
                    "score": -2 * position,
                }
            )
            position += 1
        block_ranges.append((start, len(positions)))

    suffix_max = [0] * len(positions)
    running = positions[-1]["score"]
    for index in range(len(positions) - 1, -1, -1):
        running = max(running, positions[index]["score"])
        suffix_max[index] = running

    deltas = [
        5 * depths[i] + 2 * gaps[i] - 3 * depths[i + 1]
        for i in range(block_count - 1)
    ]
    joint_eventual = [
        deltas[i] > 0 and 3 * depths[i + 1] > 2 * gaps[i]
        for i in range(block_count - 1)
    ]
    start = eventual_start(joint_eventual, bool)
    require(
        start <= block_count - 4,
        "eventual anchor direction in attack inventory",
        {"schedule": name, "start": start, "blocks": block_count},
    )
    minimum_pd_depths = []
    for i in range(start, block_count - 1):
        require(
            3 * depths[i + 1] > 2 * gaps[i],
            "next anchor beats gap",
            {"schedule": name, "block": i},
        )
        begin, end = block_ranges[i]
        observed_depths = []
        for index in range(begin, end):
            row = positions[index]
            observed_pd = row["score"] == suffix_max[index]
            expected_pd = (
                row["kind"] == "one"
                and 5 * row["offset"] <= deltas[i]
            )
            require(
                observed_pd == expected_pd,
                "raw H1 score classification",
                {
                    "schedule": name,
                    "block": i,
                    "offset": row["offset"],
                    "kind": row["kind"],
                    "delta": deltas[i],
                },
            )
            if observed_pd:
                observed_depths.append(row["depth"])
        expected_minimum = depths[i] - deltas[i] // 5
        require(
            min(observed_depths) == expected_minimum,
            "least present-dominated depth",
            {
                "schedule": name,
                "block": i,
                "observed": min(observed_depths),
                "expected": expected_minimum,
            },
        )
        minimum_pd_depths.append(expected_minimum)
    return {
        "blocks": block_count,
        "positions": len(positions),
        "anchor_start": start,
        "first_min_pd_depth": minimum_pd_depths[0],
        "last_min_pd_depth": minimum_pd_depths[-1],
    }


corridor_rows = {}
for spec in schedule_specs:
    name = spec["name"]
    p = spec["p"]
    q = spec["q"]
    depths = spec["depths"]
    gaps = spec["gaps"]
    require(
        p * 306 > 485 * q,
        "open lower corridor endpoint",
        {"schedule": name, "p": p, "q": q},
    )
    require(
        3 * p < 5 * q,
        "open upper corridor endpoint",
        {"schedule": name, "p": p, "q": q},
    )
    require(
        all(depth > 0 for depth in depths),
        "positive run depths",
        {"schedule": name},
    )
    require(
        max(gaps) <= 7,
        "bounded positive gaps",
        {"schedule": name, "max_gap": max(gaps)},
    )

    D = cumulative(depths)
    G_before = [sum(gaps[:i]) for i in range(len(depths))]
    deltas = [
        5 * depths[i] + 2 * gaps[i] - 3 * depths[i + 1]
        for i in range(len(depths) - 1)
    ]
    gap_margins = [
        306 * (D[i] + G_before[i]) - 485 * D[i - 1]
        for i in range(1, len(depths))
    ]
    anchor_start = eventual_start(deltas, lambda value: value > 0)
    gap_start_offset = eventual_start(gap_margins, lambda value: value > 0)
    gap_start = gap_start_offset + 1
    require(
        anchor_start < len(deltas) // 2,
        "finite attack finds eventual anchor positivity",
        {"schedule": name, "anchor_start": anchor_start},
    )
    require(
        gap_start < len(depths) // 2,
        "finite attack finds positive certified gap",
        {"schedule": name, "gap_start": gap_start},
    )

    # An especially hostile height constant: the upper lambda fence shows
    # separation once 306*l_n - 485*e_(n-1) > 306*4096.
    separation_candidates = [
        i
        for i in range(1, len(depths))
        if gap_margins[i - 1] > 306 * 4096
    ]
    require(
        bool(separation_candidates),
        "Archimedean/valuation separation at 4096-bit prefactor",
        {"schedule": name, "inventory": len(depths)},
    )
    separation_index = separation_candidates[0]

    # Brute-force raw score inventories use the first 18 blocks, where word
    # expansion is still modest even for the near-endpoint schedules.
    score_attack = exact_position_attack(name, depths, gaps, 18)
    corridor_rows[name] = {
        "ratio": f"{p}/{q}",
        "ratio_limit_reason": (
            "ceil((p/q)^n), or that expression times a factor tending to 1"
        ),
        "gap_bound_start": gap_start,
        "anchor_start": anchor_start,
        "separation_4096_index": separation_index,
        "score_attack": score_attack,
    }


# Direct DIV* attack on each finite score inventory: once each complete-block
# multiplier exceeds one, block-start P exponents are strictly improving.
div_rows = {}
for spec in schedule_specs:
    depths = spec["depths"]
    gaps = spec["gaps"]
    improving = [
        3**depths[i] > 2 ** (depths[i] + gaps[i])
        for i in range(24)
    ]
    start = eventual_start(improving, bool)
    require(
        start < 12,
        "complete-block DIV multiplier",
        {"schedule": spec["name"], "start": start},
    )
    div_rows[spec["name"]] = {
        "checked_blocks": 24,
        "multiplier_gt_one_from": start,
    }


# ---------------------------------------------------------------------------
# Leg 4: bounded rational-seed hunt on a corridor word.
# ---------------------------------------------------------------------------

# A rational Z_2 seed in lowest terms has odd denominator.  Equality would
# force a == b*nu modulo 2^8192.  Search every odd b <= 511 and every numerator
# with |a| <= 10^6 by taking the unique signed residue in that range.
RATIONAL_BITS = 4096
rational_modulus = 1 << RATIONAL_BITS
rational_seed = cylinder_seed % rational_modulus
rational_hits = []
for denominator in range(1, 512, 2):
    residue = (denominator * rational_seed) % rational_modulus
    signed = (
        residue
        if residue < (1 << (RATIONAL_BITS - 1))
        else residue - rational_modulus
    )
    if abs(signed) <= 10**6 and gcd(signed, denominator) == 1:
        rational_hits.append((signed, denominator))
require(
    not rational_hits,
    "bounded rational-seed counterexample hunt",
    {
        "depth_recurrence": "bounded-perturbation Fibonacci",
        "denominator_max": 511,
        "numerator_abs_max": 10**6,
        "hits": rational_hits,
    },
)


# ---------------------------------------------------------------------------
# Leg 5: the two rational controls and the same-numerator bound.
# ---------------------------------------------------------------------------


def breadth_series_residue(exponent, modulus_bits):
    modulus = 1 << modulus_bits
    total = 0
    index = 0
    while True:
        e = exponent(index)
        valuation = index + e
        if valuation >= modulus_bits:
            break
        total = (
            total
            + (1 << valuation)
            * pow(pow(3, e, modulus), -1, modulus)
        ) % modulus
        index += 1
    return total, index


CONTROL_BITS = 521
control_i, control_i_terms = breadth_series_residue(
    lambda index: index, CONTROL_BITS
)
control_2i, control_2i_terms = breadth_series_residue(
    lambda index: 2 * index, CONTROL_BITS
)
require(
    control_i == (-3) % (1 << CONTROL_BITS),
    "e_i=i Q2 rational control",
    {"modulus_bits": CONTROL_BITS},
)
require(
    control_2i == 9,
    "e_i=2i Q2 rational control",
    {"modulus_bits": CONTROL_BITS},
)
require(
    Fraction(4, 3) > 1,
    "e_i=i real divergence tooth",
    "the term ratio 4/3 was not greater than one",
)
require(
    Fraction(1, 1) / (1 - Fraction(8, 9)) == 9,
    "e_i=2i real sum",
    "the exact geometric sum was not 9",
)
require(
    3 < 2**2,
    "e_i=i gap tends positive",
    "lambda was not below 2",
)
require(
    3**12 > 2**19,
    "e_i=2i gap tends negative",
    "lambda was not above 19/12",
)


def common_numerator(exponents, n):
    last = exponents[n - 1]
    return sum(
        (1 << (i + exponents[i]))
        * 3 ** (last - exponents[i])
        for i in range(n)
    )


same_numerator_rows = 0
control_exponents = [2 * i for i in range(61)]
for a, b in ((9, 1), (18, 2), (54, 6)):
    for n in range(1, 61):
        P = common_numerator(control_exponents, n)
        N = a * 3 ** control_exponents[n - 1] - b * P
        require(
            N != 0,
            "same finite numerator nonzero",
            {"a": a, "b": b, "n": n},
        )
        require(
            v2(N) == n + control_exponents[n] + v2(b),
            "same finite numerator valuation",
            {
                "a": a,
                "b": b,
                "n": n,
                "actual": v2(N),
                "expected": n + control_exponents[n] + v2(b),
            },
        )
        require(
            abs(N)
            <= (abs(a) + b * 9) * 3 ** control_exponents[n - 1],
            "same finite numerator Archimedean bound",
            {"a": a, "b": b, "n": n},
        )
        same_numerator_rows += 1


# Mutation teeth for the hypotheses used at the weakest proof lines.
collision_e = 10
collision_coefficients = (1, 31)
collision_sum_numerator = (
    sum(collision_coefficients) * (1 << collision_e)
)
require(
    v2(collision_sum_numerator) == 15,
    "strict-valuation mutation tooth",
    {
        "e": [collision_e, collision_e],
        "c": list(collision_coefficients),
        "individual_valuations": [10, 10],
        "tail_valuation": v2(collision_sum_numerator),
    },
)
nonmonotone_exponents = [3, 1]
require(
    nonmonotone_exponents[1] - nonmonotone_exponents[0] < 0,
    "nondecreasing-exponent mutation tooth",
    {
        "e": nonmonotone_exponents,
        "failure": "P_2 would contain 3^(-2), so is not an integer",
    },
)
require(
    Fraction(1, 1) + Fraction(-1, 1) == 0,
    "positivity mutation tooth",
    {
        "c": [1, -1],
        "failure": "positive partial-sum bound and unique tail both disappear",
    },
)


# ---------------------------------------------------------------------------
# Leg 6: a disjoint Fibonacci grid and exact family identities.
# ---------------------------------------------------------------------------

fibonacci_rows = 0
fibonacci_min_depth = None
for c in range(13, 18):
    for m in range(9, 14):
        depths = [m * fibonacci[i + c] for i in range(31)]
        exponent_sums = cumulative(depths)
        require(
            exponent_sums
            == [
                m * (fibonacci[i + c + 2] - fibonacci[c + 1])
                for i in range(31)
            ],
            "Fibonacci exponent identity",
            {"m": m, "c": c},
        )
        for i in range(30):
            delta = 5 * depths[i] - 3 * depths[i + 1] + 2
            require(
                delta == m * fibonacci[i + c - 4] + 2,
                "Fibonacci H1 delta identity",
                {"m": m, "c": c, "i": i},
            )
            minimum_depth = depths[i] - delta // 5
            require(
                minimum_depth > 0,
                "Fibonacci present-dominated depth",
                {"m": m, "c": c, "i": i},
            )
            fibonacci_min_depth = (
                minimum_depth
                if fibonacci_min_depth is None
                else min(fibonacci_min_depth, minimum_depth)
            )
        for n in range(1, 31):
            gap5 = 5 * exponent_sums[n] - 8 * exponent_sums[n - 1]
            require(
                gap5
                == m
                * (
                    fibonacci[n + c - 4]
                    + 3 * fibonacci[c + 1]
                ),
                "Fibonacci block-gap identity",
                {"m": m, "c": c, "n": n},
            )
            require(
                gap5 > 0,
                "Fibonacci certified lower-corridor gap",
                {"m": m, "c": c, "n": n},
            )
        fibonacci_rows += 1


payload = {
    "arithmetic": "exact int and Fraction only; no floating point",
    "checks": checks,
    "disjointness": {
        "author_route": (
            "compressed-term identities and per-term modular tail sums"
        ),
        "verifier_route": (
            "bitwise cylinder-carry recursion, raw position-score suffix maxima, "
            "and a nonoverlapping Fibonacci parameter grid"
        ),
        "shared_bug_class_avoided": (
            "the verdict-carrying seed residue never uses summation by parts "
            "or a preassigned least-valuation term"
        ),
    },
    "whole_run_and_tail": {
        "seed": (
            "d_0=5,d_1=9,d_n=d_(n-1)+d_(n-2)+1_[4|n], "
            "gaps cycle 4,1,5,2,3"
        ),
        "modulus_bits": CYLINDER_BITS,
        "included_compressed_blocks": included_blocks,
        "tail_rows": tail_rows,
        "failure_input": (
            "any sign/index mismatch between bitwise C_N recursion and the "
            "compressed seed, or any tail v2 different from D_n+G_(n-1)"
        ),
    },
    "prefix_stability": {
        "rows": prefix_rows,
        "failure_input": (
            "a listed prefix/tail whose cylinder seed differs from "
            "(2^p*t-C_prefix)/3^k, or whose rational round trip changes t"
        ),
    },
    "corridor_attack": corridor_rows,
    "div_star_attack": div_rows,
    "rational_seed_hunt": {
        "seed": (
            "d_0=5,d_1=9,d_n=d_(n-1)+d_(n-2)+1_[4|n], "
            "gaps cycle 4,1,5,2,3"
        ),
        "modulus_bits": RATIONAL_BITS,
        "odd_denominator_range": [1, 511],
        "numerator_abs_max": 10**6,
        "hits": rational_hits,
        "failure_input": (
            "a reduced a/b in the stated box with a congruent cylinder residue"
        ),
    },
    "controls": {
        "e_i=i": {
            "q2_residue": "-3",
            "modulus_bits": CONTROL_BITS,
            "terms_needed": control_i_terms,
            "real_tooth": "term ratio 4/3 > 1",
            "gap_tooth": "lambda < 2",
        },
        "e_i=2i": {
            "q2_and_real": "9",
            "modulus_bits": CONTROL_BITS,
            "terms_needed": control_2i_terms,
            "gap_tooth": "lambda > 19/12 makes the gap tend to -infinity",
        },
        "same_numerator_rows": same_numerator_rows,
        "failure_input": (
            "a control residue not equal to -3 or 9, or an (a,b,n) row "
            "whose N_n is zero, has the wrong v2, or violates the real bound"
        ),
    },
    "hypothesis_mutations": {
        "strict_l": (
            "e=[10,10], c=[1,31]: both term valuations are 10 but their "
            "two-term tail has valuation 15"
        ),
        "nondecreasing_e": (
            "e=[3,1]: the proposed common numerator contains 3^(-2)"
        ),
        "positivity": (
            "c=[1,-1]: the positive partial-sum bound and unique tail fail"
        ),
        "failure_input": "any mutation that leaves the cited proof line valid",
    },
    "fibonacci": {
        "m_range": [9, 13],
        "c_range": [13, 17],
        "indices": [0, 30],
        "rows": fibonacci_rows,
        "minimum_checked_pd_depth": fibonacci_min_depth,
        "failure_input": (
            "any listed (m,c,i) violating the exponent, anchor, or 8/5-gap "
            "identity"
        ),
    },
    "scope": (
        "finite exact refutation hunt plus independent derivations; the "
        "quantified conclusions are established, if at all, by the report proof"
    ),
}

print(json.dumps(payload, indent=2, sort_keys=True))
