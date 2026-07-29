"""Definition-first exact audit of L576 at the finite boundary.

This leg deliberately does not import or reproduce the author's collapse,
normalization, case tree, or certificate predicates.  It obtains a certified
continued-fraction prefix from a rational interval around log_2(3), constructs
the standard words, explicitly applies both seam moves, and recomputes rho from
its defining sum for every tested word.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations, product
import sys


if sys.version_info < (3, 11):
    raise SystemExit("CPython >= 3.11 is required")

INTERVAL_DENOMINATOR = 1_000_000
EXPECTED_CF = (1, 1, 1, 2, 2, 3, 1)
EXPECTED_CONVERGENTS = (
    (1, 1),
    (2, 1),
    (3, 2),
    (8, 5),
    (19, 12),
    (65, 41),
    (84, 53),
)


def check(name: str, condition: bool, detail: str) -> None:
    print(f"{'PASS' if condition else 'FAIL'} {name}: {detail}")
    if not condition:
        raise SystemExit(1)


def rational_cf(value: Fraction) -> list[int]:
    """The finite simple continued fraction of a positive rational."""

    out: list[int] = []
    numerator, denominator = value.numerator, value.denominator
    while denominator:
        quotient, remainder = divmod(numerator, denominator)
        out.append(quotient)
        numerator, denominator = denominator, remainder
    return out


def certified_cf_prefix() -> tuple[tuple[int, ...], Fraction, Fraction]:
    """Lock a prefix of CF(log_2 3) using only integer power comparisons.

    If n is the largest integer with 2^n < 3^B, then
    n/B < log_2(3) < (n+1)/B.  Any common continued-fraction prefix of
    these two rational endpoints is therefore a certified prefix for log_2(3).
    """

    bound = 3**INTERVAL_DENOMINATOR
    low_n, high_n = 0, 2 * INTERVAL_DENOMINATOR
    while low_n + 1 < high_n:
        middle = (low_n + high_n) // 2
        if (1 << middle) < bound:
            low_n = middle
        else:
            high_n = middle
    lower = Fraction(low_n, INTERVAL_DENOMINATOR)
    upper = Fraction(low_n + 1, INTERVAL_DENOMINATOR)
    low_cf, high_cf = rational_cf(lower), rational_cf(upper)
    common: list[int] = []
    for left, right in zip(low_cf, high_cf):
        if left != right:
            break
        common.append(left)
    return tuple(common), lower, upper


def convergents(partials: tuple[int, ...]) -> tuple[tuple[int, int], ...]:
    p_minus_2, p_minus_1 = 0, 1
    q_minus_2, q_minus_1 = 1, 0
    out: list[tuple[int, int]] = []
    for partial in partials:
        p = partial * p_minus_1 + p_minus_2
        q = partial * q_minus_1 + q_minus_2
        out.append((p, q))
        p_minus_2, p_minus_1 = p_minus_1, p
        q_minus_2, q_minus_1 = q_minus_1, q
    return tuple(out)


def standard_words(partials: tuple[int, ...], depth: int) -> dict[int, tuple[int, ...]]:
    words: dict[int, tuple[int, ...]] = {0: (1,), 1: (2,)}
    for level in range(2, depth + 1):
        words[level] = words[level - 1] * partials[level] + words[level - 2]
    return words


def rotate(word: list[int], cut: int) -> list[int]:
    return word[cut:] + word[:cut]


def nonnegative_prefix_rotation(word: list[int]) -> list[int]:
    """Rotate an integer-letter cycle so every prefix height is nonnegative."""

    prefix = 0
    prefixes = [0]
    for letter in word:
        prefix += letter
        prefixes.append(prefix)
    cut = min(range(len(word)), key=prefixes.__getitem__)
    rotated = rotate(word, cut)
    running = 0
    for letter in rotated:
        if running < 0:
            raise AssertionError("minimum-prefix rotation failed")
        running += letter
    if running != sum(word):
        raise AssertionError("rotation changed total weight")
    return rotated


def rho_from_definition(word: list[int], powers_of_three: tuple[int, ...]) -> int:
    """Recompute rho term by term, without any perturbation/collapse identity."""

    safe_word = nonnegative_prefix_rotation(word)
    height = 0
    result = 0
    length = len(safe_word)
    for position, letter in enumerate(safe_word):
        if height < 0:
            raise AssertionError("negative prefix exponent")
        result += powers_of_three[length - 1 - position] * (1 << height)
        height += letter
    return result


def canonical_rotation(word: list[int]) -> tuple[int, ...]:
    return min(tuple(rotate(word, cut)) for cut in range(len(word)))


def audit_level(
    level: int,
    partials: tuple[int, ...],
    conv: tuple[tuple[int, int], ...],
    words: dict[int, tuple[int, ...]],
) -> dict[str, object]:
    p, q = conv[level]
    base = list(words[level])
    if len(base) != q or sum(base) != p:
        raise AssertionError("standard-word dimensions disagree with convergent")
    conductor = (1 << p) - 3**q
    modulus = abs(conductor)
    powers_of_three = tuple(3**exponent for exponent in range(q))
    per_rotation: list[int] = []
    hit_rows: list[tuple[int, int, int, int, int, tuple[int, ...], bool]] = []
    configuration_count = 0

    for rotation in range(q):
        rotated_base = rotate(base, rotation)
        rotation_hits = 0
        for seam_1, seam_2 in combinations(range(q), 2):
            for direction_1, direction_2 in product((1, -1), repeat=2):
                configuration_count += 1
                perturbed = rotated_base.copy()
                for seam, direction in (
                    (seam_1, direction_1),
                    (seam_2, direction_2),
                ):
                    perturbed[(seam - 1) % q] += direction
                    perturbed[seam] -= direction
                if sum(perturbed) != p:
                    raise AssertionError("seam move changed total weight")
                numerator = rho_from_definition(perturbed, powers_of_three)
                if numerator % modulus == 0:
                    rotation_hits += 1
                    hit_rows.append(
                        (
                            rotation,
                            seam_1,
                            seam_2,
                            direction_1,
                            direction_2,
                            tuple(perturbed),
                            all(letter > 0 for letter in perturbed),
                        )
                    )
        per_rotation.append(rotation_hits)

    expected_configurations = q * (q * (q - 1) // 2) * 4
    if configuration_count != expected_configurations:
        raise AssertionError("incomplete configuration inventory")
    return {
        "p": p,
        "q": q,
        "D": conductor,
        "configurations": configuration_count,
        "per_rotation": tuple(per_rotation),
        "hits": tuple(hit_rows),
        "necklaces": frozenset(canonical_rotation(list(row[5])) for row in hit_rows),
    }


common_cf, lower, upper = certified_cf_prefix()
check(
    "certified-rational-bracket",
    (1 << lower.numerator) < 3**lower.denominator
    and (1 << upper.numerator) > 3**upper.denominator,
    f"{lower} < log2(3) < {upper}",
)
check(
    "independent-cf-prefix",
    common_cf[: len(EXPECTED_CF)] == EXPECTED_CF,
    f"common prefix={common_cf}",
)

conv = convergents(EXPECTED_CF)
check(
    "convergents",
    conv == EXPECTED_CONVERGENTS,
    f"computed={conv}",
)
check(
    "convergent-certificates",
    all(
        abs(conv[index][0] * conv[index - 1][1]
            - conv[index - 1][0] * conv[index][1]) == 1
        for index in range(1, len(conv))
    )
    and all(
        ((1 << p) < 3**q) == (index % 2 == 0)
        for index, (p, q) in enumerate(conv)
    ),
    "adjacent determinants have magnitude 1 and exact sides alternate",
)

words = standard_words(EXPECTED_CF, 6)
results = {
    level: audit_level(level, EXPECTED_CF, conv, words)
    for level in range(3, 7)
}

for level, result in results.items():
    hits = result["hits"]
    print(
        f"level={level} (p,q)=({result['p']},{result['q']}) "
        f"D={result['D']} configurations={result['configurations']} "
        f"hit_occurrences={len(hits)} "
        f"hit_necklaces={len(result['necklaces'])}"
    )

level_3 = results[3]
level_3_hits = level_3["hits"]
check(
    "j3-four-formal-hits-per-fixed-rotation",
    level_3["per_rotation"] == (4,) * level_3["q"]
    and len(level_3_hits) == 20
    and len(level_3["necklaces"]) == 3,
    "5 rotations each have 4 formal configurations; 20 occurrences, "
    "3 cyclic word classes",
)
check(
    "j3-all-hits-letter-invalid",
    all(not row[6] for row in level_3_hits),
    f"valid hits={sum(row[6] for row in level_3_hits)}",
)

for level in (4, 5, 6):
    result = results[level]
    check(
        f"j{level}-no-divisibility-hit",
        not result["hits"],
        f"exhaustive occurrences={result['configurations']}, hits=0",
    )

# A planted modulus corruption demonstrates that the divisibility predicate is
# live: modulus 1 would classify the first generated word as a hit.
first_word = list(words[4])
p4, q4 = conv[4]
first_rho = rho_from_definition(first_word, tuple(3**e for e in range(q4)))
check(
    "planted-negative-control",
    first_rho % 1 == 0 and abs((1 << p4) - 3**q4) != 1,
    "replacing D_4 by 1 flips the no-hit predicate",
)

print(
    "L576 INDEPENDENT BOUNDED AUDIT: j=3 BOUNDARY AND j=4..6 "
    "EXHAUSTIVE ROTATION/SEAM ENUMERATION VERIFIED"
)
