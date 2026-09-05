#!/usr/bin/env python3
"""Independent exact-arithmetic audit of the ratio-corridor candidate.

This is deliberately not a transcription of the author's checker.  Its main
route expands parity words one bit at a time through the cylinder recurrence;
the compressed block formula is computed separately and compared only at the
end.  It uses Python integers and ``fractions.Fraction`` exclusively.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import cycle
from typing import Callable, Iterator, Sequence


@dataclass
class Audit:
    checks: int = 0

    def require(self, condition: bool, message: str) -> None:
        self.checks += 1
        if not condition:
            raise AssertionError(message)


def ceil_div(a: int, b: int) -> int:
    return -((-a) // b)


def v2_int(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0) is not finite")
    n = abs(n)
    return (n & -n).bit_length() - 1


def v2_fraction(x: Fraction) -> int:
    if x == 0:
        raise ValueError("v2(0) is not finite")
    return v2_int(x.numerator) - v2_int(x.denominator)


def fraction_mod_power_of_two(x: Fraction, bits: int) -> int:
    modulus = 1 << bits
    if x.denominator % 2 == 0:
        raise ValueError("fraction is not 2-adically integral")
    return (x.numerator * pow(x.denominator, -1, modulus)) % modulus


def term_mod(c: int, e: int, bits: int) -> int:
    """Return c(2/3)^e modulo 2^bits, using integers only."""
    modulus = 1 << bits
    return (c * (1 << e) * pow(pow(3, e, modulus), -1, modulus)) % modulus


def cumulative(values: Sequence[int]) -> list[int]:
    out: list[int] = []
    total = 0
    for value in values:
        total += value
        out.append(total)
    return out


def word_from_blocks(d: Sequence[int], g: Sequence[int], length: int) -> list[int]:
    if len(d) != len(g):
        raise ValueError("d and g lengths differ")
    word: list[int] = []
    for di, gi in zip(d, g):
        word.extend([1] * di)
        word.extend([0] * gi)
        if len(word) >= length:
            return word[:length]
    raise ValueError("not enough blocks for requested prefix")


def cylinder_seed_residue(word: Sequence[int]) -> int:
    """Compute the seed residue by the bitwise affine recurrence."""
    bits = len(word)
    modulus = 1 << bits
    carry = 0
    ones = 0
    for position, bit in enumerate(word):
        carry = (3 if bit else 1) * carry + (bit << position)
        ones += bit
    return (-carry * pow(pow(3, ones, modulus), -1, modulus)) % modulus


def compressed_seed_residue(
    d: Sequence[int], g: Sequence[int], bits: int
) -> int:
    """Compute -1 minus the compressed infinite series modulo 2^bits.

    The supplied block list must extend through the first term whose valuation
    is at least ``bits``; strict valuation growth then makes every omitted term
    zero modulo the modulus.
    """
    modulus = 1 << bits
    D = 0
    G_previous = 0
    value = -1
    reached_cutoff = False
    for di, gi in zip(d, g):
        D += di
        ell = D + G_previous
        if ell >= bits:
            reached_cutoff = True
            break
        coefficient = (1 << G_previous) * ((1 << gi) - 1)
        value -= term_mod(coefficient, D, bits)
        G_previous += gi
    if not reached_cutoff:
        raise ValueError("block list does not reach the modular cutoff")
    return value % modulus


def extend_ratio(
    prefix: Sequence[int], count: int, p: int, q: int, errors: Sequence[int]
) -> list[int]:
    out = list(prefix)
    error_stream = cycle(errors)
    while len(out) < count:
        nxt = ceil_div(p * out[-1], q) + next(error_stream)
        if nxt <= out[-1]:
            nxt = out[-1] + 1
        out.append(nxt)
    return out


def fibonacci_depths(a: int, b: int, count: int) -> list[int]:
    out = [a, b]
    while len(out) < count:
        out.append(out[-1] + out[-2])
    return out[:count]


def finite_block_sides(d: Sequence[int], g: Sequence[int], N: int) -> tuple[Fraction, Fraction]:
    D = cumulative(d)
    G = cumulative(g)
    lhs = Fraction(0)
    for i in range(N + 1):
        D_previous = D[i - 1] if i else 0
        G_previous = G[i - 1] if i else 0
        lhs += (1 << G_previous) * (
            Fraction(2, 3) ** D_previous - Fraction(2, 3) ** D[i]
        )
    rhs = Fraction(1)
    for i in range(N):
        G_previous = G[i - 1] if i else 0
        rhs += (
            (1 << G_previous)
            * ((1 << g[i]) - 1)
            * Fraction(2, 3) ** D[i]
        )
    rhs -= (1 << (G[N - 1] if N else 0)) * Fraction(2, 3) ** D[N]
    return lhs, rhs


def leg_controls(audit: Audit) -> str:
    """Reproduce both rational controls.

    Failing input: either e_i=i does not sum 2-adically to -3, its real
    terms do not grow, e_i=2i does not sum at both places to 9, or its gap
    coefficient is not negative by the exact comparison 2^3<3^2.
    """
    bits = 768
    modulus = 1 << bits

    total_i = 0
    i = 0
    while 2 * i < bits:
        total_i = (total_i + term_mod(1 << i, i, bits)) % modulus
        i += 1
    audit.require(total_i == (-3) % modulus, "e_i=i Q2 control is not -3")
    audit.require(Fraction(4, 3) > 1, "e_i=i real terms fail to grow")
    audit.require((1 << 2) > 3, "e_i=i gap coefficient is not positive")

    total_2i = 0
    i = 0
    while 3 * i < bits:
        total_2i = (total_2i + term_mod(1 << i, 2 * i, bits)) % modulus
        i += 1
    audit.require(total_2i == 9 % modulus, "e_i=2i Q2 control is not 9")
    audit.require(Fraction(8, 9) < 1, "e_i=2i real series does not converge")
    audit.require((1 << 3) < 3**2, "e_i=2i gap coefficient is not negative")
    audit.require(sum(Fraction(8, 9) ** j for j in range(40)) ==
                  9 * (1 - Fraction(8, 9) ** 40),
                  "finite real geometric identity for e_i=2i failed")
    return (
        "controls: e_i=i gives Q2=-3, real ratio=4/3>1, gap sign "
        "2^2>3; e_i=2i gives Q2=real=9, ratio=8/9<1, gap sign 2^3<3^2"
    )


def leg_whole_run_and_prefix(audit: Audit) -> str:
    """Compare whole-run summation with a bit-by-bit cylinder expansion.

    Failing input: a finite block prefix for which (5) has unequal exact
    Fraction sides, a bitwise cylinder residue differing from (6), or two
    completions sharing N parity bits but producing different residues mod 2^N.
    """
    d0 = [2, 3, 5, 8, 13, 21, 34]
    g0 = [1, 4, 2, 3, 1, 2, 4]
    for N in range(len(d0)):
        lhs, rhs = finite_block_sides(d0, g0, N)
        audit.require(lhs == rhs, f"finite summation-by-parts failed at N={N}")

    common_d = [2, 3, 5, 8, 13, 21]
    common_g = [1, 2, 4, 1, 3, 2]
    shared_bits = sum(common_d) + sum(common_g)
    completion_a_d = fibonacci_depths(common_d[-2], common_d[-1], 20)[2:]
    completion_b_d = extend_ratio([common_d[-1]], 20, 13, 8, [0, 1, 0, -1])[1:]
    d_a = common_d + completion_a_d
    d_b = common_d + completion_b_d
    g_a = common_g + [1, 4, 2, 3] * 5
    g_b = common_g + [4, 1, 3, 2] * 5
    g_a = g_a[: len(d_a)]
    g_b = g_b[: len(d_b)]

    word = word_from_blocks(common_d, common_g, shared_bits)
    direct = cylinder_seed_residue(word)
    compressed_a = compressed_seed_residue(d_a, g_a, shared_bits)
    compressed_b = compressed_seed_residue(d_b, g_b, shared_bits)
    audit.require(direct == compressed_a, "bitwise and compressed residues differ (A)")
    audit.require(direct == compressed_b, "bitwise and compressed residues differ (B)")
    audit.require(compressed_a == compressed_b, "prefix stability failed")

    for bits in (31, 47, 63, shared_bits):
        prefix_word = word[:bits]
        direct_bits = cylinder_seed_residue(prefix_word)
        audit.require(
            direct_bits == compressed_a % (1 << bits),
            f"prefix residue mismatch at {bits} bits",
        )
    return (
        f"whole-run: 7 exact Fraction identities; bitwise/compressed agreement "
        f"and two-completion prefix stability through N={shared_bits} bits"
    )


def compressed_data(d: Sequence[int], g: Sequence[int]) -> tuple[list[int], list[int], list[int]]:
    D = cumulative(d)
    G = cumulative(g)
    coefficients: list[int] = []
    ells: list[int] = []
    for i, (Di, gi) in enumerate(zip(D, g)):
        G_previous = G[i - 1] if i else 0
        coefficients.append((1 << G_previous) * ((1 << gi) - 1))
        ells.append(Di + G_previous)
    return D, coefficients, ells


def modular_tail(
    D: Sequence[int], coefficients: Sequence[int], start: int, bits: int
) -> int:
    modulus = 1 << bits
    value = 0
    reached = False
    for Di, ci in zip(D[start:], coefficients[start:]):
        if Di + v2_int(ci) >= bits:
            reached = True
            break
        value = (value + term_mod(ci, Di, bits)) % modulus
    if not reached:
        raise ValueError("tail data did not reach modulus")
    return value


def leg_tail_valuation(audit: Audit) -> str:
    """Reproduce first-tail valuation by two disjoint exact routes.

    Failing input: a strictly increasing symbolic valuation list for which the
    direct 2048-bit tail expansion or an exact finite Fraction tail has a
    valuation other than its unique first value.
    """
    bits = 2048
    d = extend_ratio([4], 30, 13, 8, [0, 1, 0, -1, 2])
    g = ([1, 4, 2, 3, 1] * 6)[: len(d)]
    D, coefficients, ells = compressed_data(d, g)
    audit.require(all(a < b for a, b in zip(ells, ells[1:])), "ell is not strict")

    tested = 0
    for start in range(len(d)):
        if ells[start] >= bits - 16:
            break
        residue = modular_tail(D, coefficients, start, bits)
        audit.require(residue != 0, f"tail vanished modulo 2^{bits} at {start}")
        audit.require(v2_int(residue) == ells[start], f"modular v2 mismatch at {start}")
        audit.require(min(ells[start:]) == ells[start], f"symbolic minimum mismatch at {start}")

        cutoff = start
        while cutoff + 1 < len(d) and ells[cutoff + 1] < bits:
            cutoff += 1
        exact_tail = sum(
            Fraction(coefficients[i] * (1 << D[i]), 3 ** D[i])
            for i in range(start, cutoff + 1)
        )
        audit.require(v2_fraction(exact_tail) == ells[start], f"Fraction v2 mismatch at {start}")
        tested += 1
    audit.require(tested >= 10, "too few valuation tails exercised")
    return f"tail valuation: {tested} tails, direct 2048-bit expansion = symbolic unique minimum = Fraction v2"


def positional_scores(d: Sequence[int], g: Sequence[int]) -> tuple[list[int], list[int], list[int]]:
    scores: list[int] = []
    depths: list[int] = []
    starts: list[int] = []
    position = 0
    for di, gi in zip(d, g):
        starts.append(position)
        for j in range(di):
            depth = di - j
            depths.append(depth)
            scores.append(3 * depth - 2 * position)
            position += 1
        for _ in range(gi):
            depths.append(0)
            scores.append(-2 * position)
            position += 1
    return scores, depths, starts


def h1_formula_check(
    audit: Audit, d: Sequence[int], g: Sequence[int], label: str
) -> tuple[int, int]:
    scores, depths, starts = positional_scores(d, g)
    suffix_max = [0] * len(scores)
    running = scores[-1]
    for position in range(len(scores) - 1, -1, -1):
        running = max(running, scores[position])
        suffix_max[position] = running

    deltas = [5 * d[i] + 2 * g[i] - 3 * d[i + 1] for i in range(len(d) - 1)]
    start_block = next(
        i for i in range(len(d) - 3) if all(delta > 0 for delta in deltas[i:])
    )
    direct_positions = 0
    for i in range(start_block, len(d) - 2):
        begin = starts[i]
        delta = deltas[i]
        predicted_max_j = delta // 5
        audit.require(predicted_max_j < d[i], f"{label}: predicted j exits block {i}")
        pd_depths: list[int] = []
        for j in range(d[i]):
            position = begin + j
            direct = scores[position] == suffix_max[position]
            predicted = 5 * j <= delta
            audit.require(direct == predicted, f"{label}: pd formula failed at block {i}, j={j}")
            if direct:
                pd_depths.append(depths[position])
            direct_positions += 1
        for z in range(g[i]):
            position = begin + d[i] + z
            audit.require(scores[position] < suffix_max[position], f"{label}: gap position is pd")
            direct_positions += 1
        expected_minimum = d[i] - predicted_max_j
        audit.require(min(pd_depths) == expected_minimum, f"{label}: minimum pd depth mismatch")
    return start_block, direct_positions


def leg_corridor_and_h1(audit: Audit) -> str:
    """Check DIV* and WordH1 by direct suffix maxima on two corridor families.

    Failing input: an exact corridor certificate that fails, an eventual block
    factor at most one, or a directly computed present-dominated position that
    disagrees with 5j<=5d_i+2g_i-3d_(i+1).
    """
    audit.require(2**13 > 3**8, "13/8 is not above log2(3)")
    audit.require(3 * 13 < 5 * 8, "13/8 is not below 5/3")
    audit.require(3**5 < 2**8, "8/5 does not certify log2(3)<phi")
    audit.require(8 * 8 < 5 * 13, "8/5 comparison typo")
    audit.require(25 - 15 - 9 > 0, "phi is not below 5/3")

    families = [
        (
            "perturbed-13/8",
            extend_ratio([3], 18, 13, 8, [0, 1, 0, -1, 2]),
            ([1, 4, 2, 3, 1] * 4)[:18],
        ),
        (
            "fibonacci-irregular-gaps",
            fibonacci_depths(3, 5, 18),
            ([4, 1, 3, 2] * 5)[:18],
        ),
    ]
    summaries: list[str] = []
    for label, d, g in families:
        start, positions = h1_formula_check(audit, d, g, label)
        block_factor_from = None
        for i in range(len(d)):
            if all(3 ** d[j] > 2 ** (d[j] + g[j]) for j in range(i, len(d))):
                block_factor_from = i
                break
        audit.require(block_factor_from is not None, f"{label}: DIV block factors never turn positive")
        D = cumulative(d)
        G = cumulative(g)
        p_above_from = next(
            i
            for i in range(len(d))
            if all(3 ** D[j] > 2 ** (D[j] + G[j]) for j in range(i, len(d)))
        )
        start_growth = max(start, block_factor_from or 0, p_above_from)
        for i in range(start_growth, len(d)):
            audit.require(3 ** D[i] > 2 ** (D[i] + G[i]), f"{label}: block-start P not above 1")
        summaries.append(f"{label}: H1 formula from block {start}, {positions} direct positions")
    return "corridor: " + "; ".join(summaries) + "; DIV* factors exact"


def lower_endpoint_schedule(count: int) -> list[int]:
    d = [200]
    D = 200
    for n in range(1, count):
        floor_log = (3 ** D).bit_length() - 1 - D
        nxt = floor_log - 2 * n
        if nxt <= 0:
            raise AssertionError("lower-endpoint construction lost positivity")
        d.append(nxt)
        D += nxt
    return d


def upper_endpoint_schedule(count: int) -> list[int]:
    d = [30]
    for n in range(count - 1):
        d.append(ceil_div(5 * d[-1] + n, 3))
    return d


def leg_endpoint_mutations(audit: Audit) -> str:
    """Attack the two open ratio endpoints and the two outside mutations.

    Failing input: the exact lower-endpoint construction does not have negative
    W-gap, the exact upper-endpoint construction does not lose anchor descent,
    or 3/2 and 17/10 do not fire the lower/upper mutation teeth respectively.
    """
    lower = lower_endpoint_schedule(16)
    D = cumulative(lower)
    for n in range(1, len(lower)):
        ell = n + D[n]
        audit.require(2 ** (ell + n) < 3 ** D[n - 1], f"lower endpoint W-gap not below -n at {n}")
        if n >= 2:
            audit.require(lower[n] > lower[n - 1], f"lower endpoint depths not eventually increasing at {n}")

    upper = upper_endpoint_schedule(24)
    upper_deltas = [5 * upper[i] + 2 - 3 * upper[i + 1] for i in range(len(upper) - 1)]
    upper_failure = next(i for i, delta in enumerate(upper_deltas) if delta < 0)
    audit.require(all(delta < 0 for delta in upper_deltas[upper_failure:]), "upper endpoint anchor loss is not sustained")

    below = extend_ratio([30], 24, 3, 2, [0])
    Db = cumulative(below)
    below_signs = [2 ** (n + Db[n]) < 3 ** Db[n - 1] for n in range(1, len(below))]
    below_failure = next(i + 1 for i, failed in enumerate(below_signs) if failed)
    audit.require(all(below_signs[below_failure - 1 :]), "3/2 lower mutation does not stay fired")
    audit.require(2**3 < 3**2, "3/2 is not below log2(3)")

    above = extend_ratio([30], 24, 17, 10, [0])
    above_deltas = [5 * above[i] + 2 - 3 * above[i + 1] for i in range(len(above) - 1)]
    above_failure = next(i for i, delta in enumerate(above_deltas) if delta < 0)
    audit.require(all(delta < 0 for delta in above_deltas[above_failure:]), "17/10 upper mutation does not stay fired")
    audit.require(3 * 17 > 5 * 10, "17/10 is not above 5/3")
    return (
        f"edges: lower endpoint exact W-gap in (-n-1,-n), n=1..15; "
        f"upper endpoint anchor descent fails from block {upper_failure}; "
        f"3/2 lower tooth from block {below_failure}; 17/10 upper tooth from block {above_failure}"
    )


def backward_corridor_sequences(length: int, last_min: int, last_max: int) -> Iterator[tuple[int, ...]]:
    """Enumerate local 8/5 < d_(i+1)/d_i < 5/3 schedules backwards."""

    def rec(reverse_values: list[int]) -> Iterator[tuple[int, ...]]:
        if len(reverse_values) == length:
            yield tuple(reversed(reverse_values))
            return
        y = reverse_values[-1]
        lower = (3 * y) // 5 + 1  # 3y < 5x
        upper = (5 * y - 1) // 8  # 8x < 5y
        for x in range(lower, upper + 1):
            yield from rec(reverse_values + [x])

    for last in range(last_min, last_max + 1):
        yield from rec([last])


def first_real_upper_bound(d: Sequence[int]) -> Fraction:
    """Upper-bound sum_i 2^i(2/3)^D_i for an increasing continuation."""
    D = cumulative(d)
    for J in range(len(d) - 1):
        if min(d[J + 1 :]) >= 4:
            q = 2 * Fraction(2, 3) ** min(d[J + 1 :])
            if q < 1:
                prefix = sum((1 << i) * Fraction(2, 3) ** D[i] for i in range(J))
                term = (1 << J) * Fraction(2, 3) ** D[J]
                return prefix + term / (1 - q)
    raise ValueError("no geometric real tail bound")


def signed_residue(value: int, bits: int) -> int:
    modulus = 1 << bits
    value %= modulus
    return value - modulus if value >= (modulus >> 1) else value


def leg_counterexample_hunt(audit: Audit) -> str:
    """Bounded exact hunt over backward-generated interior schedules.

    Failing input: a generated open-corridor continuation whose proof margin
    never separates every rational with |a|<=4096 and odd b<=31 within the
    stated horizon, or whose exact 192-bit seed residue matches such a rational.
    Such an input is printed and raises rather than being silently discarded.
    """
    bits = 192
    numerator_cap = 4096
    denominator_cap = 31
    schedules = list(backward_corridor_sequences(6, 90, 180))
    audit.require(len(schedules) > 0, "backward enumeration is empty")
    rational_hits: list[tuple[tuple[int, ...], int, int]] = []
    separation_indices: list[int] = []

    for prefix in schedules:
        d = extend_ratio(prefix, 24, 13, 8, [0, 1, 0, -1, 2])
        audit.require(all(x < y for x, y in zip(d, d[1:])), f"non-increasing schedule {prefix}")
        g = [1] * len(d)
        word = word_from_blocks(d, g, bits)
        residue = cylinder_seed_residue(word)
        compressed = compressed_seed_residue(d, g, bits)
        audit.require(residue == compressed, f"bit/block mismatch for {prefix}")

        for b in range(1, denominator_cap + 1, 2):
            a = signed_residue(b * residue, bits)
            if abs(a) <= numerator_cap:
                rational_hits.append((prefix, a, b))

        C_upper = first_real_upper_bound(d)
        K = numerator_cap + denominator_cap * C_upper
        D = cumulative(d)
        separated_at = None
        for n in range(1, len(d)):
            ell = n + D[n]
            left = (1 << ell) * K.denominator
            right = K.numerator * 3 ** D[n - 1]
            if left > right:
                separated_at = n
                break
        audit.require(separated_at is not None, f"Arch/valuation bounds did not separate {prefix}")
        separation_indices.append(separated_at or 0)

    audit.require(not rational_hits, f"bounded-height rational residue candidates: {rational_hits[:3]}")

    # A deliberately hostile finite prefix follows the bad lower-endpoint
    # construction, then switches permanently to 13/8.  It is an interior
    # limiting schedule, so finite delay must not defeat the limsup argument.
    hostile_prefix = lower_endpoint_schedule(6)
    hostile = extend_ratio(hostile_prefix, 18, 13, 8, [0, 1, -1, 2])
    D = cumulative(hostile)
    signs = [2 ** (n + D[n]) > 3 ** D[n - 1] for n in range(1, len(hostile))]
    audit.require(any(not sign for sign in signs[:5]), "hostile prefix did not delay separation")
    audit.require(all(signs[-5:]), "interior continuation did not recover positive W-gap")

    return (
        f"hunt: {len(schedules)} backward-generated interior schedules; "
        f"0 rational matches for |a|<={numerator_cap}, odd b<={denominator_cap} at {bits} bits; "
        f"all Arch/valuation bounds separated by block {max(separation_indices)}; "
        "hostile lower-endpoint prefix recovered after permanent 13/8 switch"
    )


def main() -> None:
    audit = Audit()
    legs: list[Callable[[Audit], str]] = [
        leg_controls,
        leg_whole_run_and_prefix,
        leg_tail_valuation,
        leg_corridor_and_h1,
        leg_endpoint_mutations,
        leg_counterexample_hunt,
    ]
    print("ratio-corridor independent audit: exact integers/Fraction only")
    for leg in legs:
        doc = leg.__doc__ or ""
        audit.require("Failing input:" in doc, f"{leg.__name__} has no failing-input contract")
        before = audit.checks
        result = leg(audit)
        print(f"PASS {leg.__name__} [{audit.checks - before} checks]: {result}")
    print(f"PASS total_checks={audit.checks}")


if __name__ == "__main__":
    main()
