"""Finite adversarial diagnostics for the frozen L824 formulas.

Python 3.10+, standard library only. Run with -I -S -B, also under -O.
No file inputs, repository imports, floats, network, or cached output.
The code does not prove an infinite irrationality or membership assertion.

Domain:
* all 729 three-block words with each depth/gap in {1,2,3};
* both depth families, all 256 length-eight epsilon strings, followed by
  two epsilon=1 guard blocks (512 family prefixes);
* the author's four specified linear schedules through 128 blocks.

Routes: literal bit carries, inverse affine branches, exhaustive signed
deletions, and literal suffix maxima. These differ from the author program's
compressed block-carry and symbolic score-identity checks.
Each --inject choice supplies a concrete bad input to an unchanged predicate;
the corresponding run must fail with exit 1, including under optimization.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
import argparse
import json
import sys


class Failed(Exception):
    pass


COUNTS = Counter()
INJECT = None
INJECTED = False


def require(test, leg, witness):
    COUNTS[leg] += 1
    if not test:
        raise Failed(f"{leg}: {witness}")


def mutate(name):
    global INJECTED
    if INJECT == name and not INJECTED:
        INJECTED = True
        return True
    return False


def floor_power3(depth):
    """Integer bracketing by doubling, independent of bit_length."""
    value = 3**depth
    power, exponent = 1, 0
    while power * 2 <= value:
        power *= 2
        exponent += 1
    require(power <= value < power * 2, "gap_floor", depth)
    return exponent


def make_family(family, choices):
    blocks = []
    for j, epsilon in enumerate(choices):
        depth = j + 6 if family == "linear" else (j + 1).bit_length() + 5
        gap = floor_power3(depth) - depth - epsilon
        if mutate("gap"):
            gap += 1
        low_exponent = depth + gap + epsilon
        require(1 << low_exponent < 3**depth < 1 << (low_exponent + 1),
                "gap_floor", (family, j, depth, gap, epsilon))
        gap_candidate = 0 if mutate("gap_zero") else gap
        require(gap_candidate >= 1, "gap_positive", (family, j))
        blocks.append((depth, gap))
    return blocks


def bit_data(blocks):
    word, starts = [], []
    for depth, gap in blocks:
        starts.append(len(word))
        word.extend([1] * depth)
        word.extend([0] * gap)
    starts.append(len(word))
    ones = [0]
    powers = [1]
    carries = [0]
    for t, bit in enumerate(word):
        ones.append(ones[-1] + bit)
        powers.append(powers[-1] * (3 if bit else 1))
        carry = (3 if bit else 1) * carries[-1] + bit * (1 << t)
        if mutate("carry"):
            carry += 1
        carries.append(carry)
    return word, starts, ones, powers, carries


def inverse_seed(word):
    """Inverse affine composition from terminal value zero."""
    value = Fraction(0)
    for bit in reversed(word):
        value = (2 * value - 1) / 3 if bit else 2 * value
    return value


def v2(value):
    if value == 0:
        raise Failed("valuation requested for zero")
    a, b = abs(value.numerator), value.denominator
    result = 0
    while a % 2 == 0:
        a //= 2
        result += 1
    while b % 2 == 0:
        b //= 2
        result -= 1
    return result


def telescope_checks(blocks, maximal_j=2):
    word, starts, ones, powers, carries = bit_data(blocks)
    inverse = inverse_seed(word)
    require(inverse == -Fraction(carries[-1], powers[-1]),
            "inverse_carry", blocks)
    modulus = 1 << len(word)
    residue = inverse.numerator * pow(inverse.denominator, -1, modulus) % modulus
    for denominator in (1, 5, 7):
        for multiple in (1, -denominator - 1):
            seed = Fraction(residue) + Fraction(multiple * modulus, denominator)
            seed_candidate = Fraction(1, 2) if mutate("seed_denominator") else seed
            require(seed_candidate.denominator == denominator, "seed_denominator",
                    (blocks, denominator, multiple))
            # Directly walk the actual rational seed and check literal parity.
            orbit = [seed]
            for bit in word:
                value = orbit[-1]
                parity_candidate = value + 1 if mutate("parity") else value
                require(parity_candidate.denominator % 2 == 1
                        and parity_candidate.numerator % 2 == bit,
                        "literal_parity", (bit, str(value)))
                orbit.append((3 * value + 1) / 2 if bit else value / 2)
            for k in range(min(6, len(blocks) - 1)):
                start = starts[k]
                normalized = orbit[start] + 1
                expected = Fraction(powers[start] * seed + carries[start],
                                    1 << start) + 1
                normalized_candidate = normalized + 1 if mutate("normalized_identity") else normalized
                require(normalized_candidate == expected, "normalized_identity", (k, blocks))
                den_candidate = normalized + Fraction(1, 2) if mutate("denominator") else normalized
                require(denominator % den_candidate.denominator == 0,
                        "normalized_denominator", (k, denominator, str(den_candidate)))
                max_num = max(abs(seed.numerator), denominator)
                xhat = Fraction(powers[start] + carries[start], 1 << start)
                height_candidate = normalized + 1 if mutate("height") else normalized
                height = max(abs(height_candidate.numerator), height_candidate.denominator)
                require(height <= max_num * xhat + denominator,
                        "normalized_height", (k, denominator))
                for width in range(1, min(maximal_j, len(blocks) - k - 1) + 1):
                    end = starts[k + width]
                    # Increasing valuation order: negative Y then positive X.
                    terms = []
                    for j in range(k, k + width):
                        d, _ = blocks[j]
                        q = powers[starts[j + 1]] // powers[start]
                        terms.append(-Fraction(1 << (starts[j] + d - start), q))
                        terms.append(Fraction(1 << (starts[j + 1] - start), q))
                    error = normalized + sum(terms, Fraction(0))
                    local_target = (orbit[end] + 1) * Fraction(
                        1 << (end - start), powers[end] // powers[start]
                    )
                    signed_candidate = error - 2 * terms[0] if mutate("sign") else error
                    require(signed_candidate == local_target, "signed_telescope",
                            (blocks, k, width))
                    boundary_candidate = error - 1 if mutate("endpoint") else error
                    require(boundary_candidate == local_target, "endpoint_constant",
                            (blocks, k, width))
                    exponent = end - start + blocks[k + width][0]
                    expected_exponent = exponent + int(mutate("error_index"))
                    require(v2(error) == expected_exponent, "error_valuation",
                            (blocks, k, width, exponent, v2(error)))
                    for mask in range(1 << len(terms)):
                        selected = [term for i, term in enumerate(terms)
                                    if mask & (1 << i)]
                        remaining_values = [v2(term) for i, term in enumerate(terms)
                                            if not mask & (1 << i)]
                        expected_v = min(remaining_values + [exponent])
                        subsum = normalized + sum(selected, Fraction(0))
                        if mutate("subsum"):
                            subsum = Fraction(0)
                        require(subsum != 0 and v2(subsum) == expected_v,
                                "all_signed_subsums", (blocks, k, width, mask))


def family_checks(family, choices):
    blocks = make_family(family, choices)
    word, starts, ones, powers, carries = bit_data(blocks)
    # An independent inverse check on a short complete prefix.
    stop = starts[min(10, len(blocks))]
    require(inverse_seed(word[:stop]) == -Fraction(carries[stop], powers[stop]),
            "inverse_carry", (family, choices[:10]))
    depth = [0] * (len(word) + 1)
    for t in range(len(word) - 1, -1, -1):
        depth[t] = depth[t + 1] + 1 if word[t] else 0
    scores = [3 * depth[t] - 2 * t for t in range(len(word))]
    suffix_max = [0] * len(word)
    best = None
    for t in range(len(word) - 1, -1, -1):
        best = scores[t] if best is None else max(best, scores[t])
        suffix_max[t] = best
    for j, (d, gap) in enumerate(blocks):
        r = starts[j]
        lower_candidate = (1 << (r + j)) - 1 if mutate("drift_lower") else powers[r]
        require(lower_candidate >= 1 << (r + j), "drift_lower", (family, j))
        upper_candidate = powers[r]
        if j >= 1 and mutate("drift_upper"):
            upper_candidate = 1 << (r + 3 * j)
        require(j == 0 or upper_candidate < 1 << (r + 3 * j),
                "drift_upper", (family, j))
        if family == "linear":
            paired_candidate = 0 if mutate("paired_drift") else powers[r]
            require(4 * paired_candidate**5 >= 1 << (5 * r + 6 * j),
                    "paired_drift", j)
        for t in range(r, starts[j + 1]):
            carry_candidate = 2 * powers[t] + 1 if mutate("real_sum") else carries[t]
            require(carry_candidate <= 2 * powers[t], "real_sum", (family, j, t))
            product_candidate = (1 << (t + j)) - 1 if mutate("product") else powers[t]
            require(product_candidate >= 1 << (t + j), "all_position_product",
                    (family, j, t))
            if word[t]:
                floor_n = (powers[t] + carries[t]).bit_length() - 1
                if mutate("floor"):
                    floor_n += 1
                require(1 << floor_n <= powers[t] + carries[t] < 1 << (floor_n + 1),
                        "window_floor", (family, j, t))
                dhat = powers[t].bit_length() - 1 - t - depth[t]
                delta = floor_n - t - depth[t]
                carry_delta = dhat - 1 if mutate("carry_deficit") else delta
                require(0 <= carry_delta - dhat <= 2, "carry_deficit", (family, j, t))
                window_candidate = powers[r].bit_length() - 2 - r - d if mutate("window_minimum") else dhat
                require(window_candidate >= powers[r].bit_length() - 1 - r - d,
                        "all_window_minimum", (family, j, t))
                if family == "logarithmic":
                    residual_candidate = j - d - 2 if mutate("residual_deficit") else dhat
                    require(residual_candidate >= j - d - 1, "residual_deficit", (j, t))
            if j + 1 < len(blocks):
                clearance = 3 * blocks[j + 1][0] - 2 * gap
                anchor_candidate = 5 * d if mutate("anchor") else clearance
                require(0 < anchor_candidate < 5 * d, "anchor_descent", (family, j))
                literal = scores[t] == suffix_max[t]
                predicted = bool(word[t]) and 5 * depth[t] >= clearance
                if INJECT == "suffix" and not INJECTED and word[t] and 5 * depth[t] == clearance:
                    mutate("suffix")
                    predicted = False
                require(literal == predicted, "literal_suffix", (family, j, t, depth[t], clearance))
        if j + 2 < len(blocks) and family == "linear":
            error_distance = starts[j + 2] - r + blocks[j + 2][0]
            distance_candidate = 4 * j + 21 if mutate("distance") else error_distance
            require(distance_candidate > 4 * j + 21, "two_run_distance", j)
            # Exact comparison e/B > 4/3, without numerical logarithms.
            b_numerator = (1 << r) + powers[r] + carries[r]
            exponent = 3 * error_distance + 4 * r
            if INJECT == "ratio" and not INJECTED and j >= 4:
                mutate("ratio")
                exponent = 3 * error_distance
            require(1 << exponent > b_numerator**4, "cluster_ratio", (j, error_distance))
        if family == "logarithmic":
            for width in (1, 2, 3):
                if j + width < len(blocks):
                    end_d = blocks[j + width][0]
                    e = starts[j + width] - r + end_d
                    numerator_candidate = (2 * width + 1) * end_d if mutate("residual_ratio") else e
                    require(numerator_candidate < (2 * width + 1) * end_d,
                            "residual_numerator", (j, width, e))


def main():
    global INJECT
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inject", choices=(
        "gap", "carry", "denominator", "height", "sign", "endpoint",
        "error_index", "floor", "suffix", "ratio", "gap_zero",
        "seed_denominator", "parity", "normalized_identity", "subsum",
        "drift_lower", "drift_upper", "paired_drift", "real_sum", "product",
        "carry_deficit", "window_minimum", "residual_deficit", "anchor",
        "distance", "residual_ratio",
    ))
    INJECT = parser.parse_args().inject
    try:
        for entries in product((1, 2, 3), repeat=6):
            telescope_checks(list(zip(entries[::2], entries[1::2])))
        for family in ("linear", "logarithmic"):
            for choices in product((1, 2), repeat=8):
                family_checks(family, choices + (1, 1))
        canonical = [
            (1,) * 128,
            (2,) * 128,
            tuple(1 + j.bit_count() % 2 for j in range(128)),
            tuple(1 + int(j in {k * k for k in range(12)}) for j in range(128)),
        ]
        for choices in canonical:
            family_checks("linear", choices)
            telescope_checks(make_family("linear", choices[:10]), maximal_j=3)
    except Failed as error:
        print(json.dumps({"result": "failed", "injection": INJECT,
                          "witness": str(error), "checks_before_failure": dict(COUNTS)}))
        return 1
    if INJECT is not None:
        print(json.dumps({"result": "control_not_rejected", "injection": INJECT}))
        return 2
    print(json.dumps({"result": "passed", "arithmetic": "exact integers and rationals",
                      "generic_prefixes": 729, "family_prefixes": 512,
                      "canonical_128_block_prefixes": 4, "checks": dict(COUNTS)},
                     sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
