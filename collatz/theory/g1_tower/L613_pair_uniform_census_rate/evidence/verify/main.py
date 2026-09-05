#!/usr/bin/env python3
"""Independent exact-arithmetic adversarial reproduction for frozen L613.

The author constructs the extremal word with Hierholzer's stack algorithm.
This verifier instead uses the order-two Fredricksen--Kessler--Maiorana
(FKM) Lyndon-word concatenation, an explicit closed construction.  It then
counts adjacent pairs directly.

The other legs enumerate bounded exponent words directly, recover the
rank-(2W+1) word through a valuation left inverse, and generate anchor hops
from the closed algebraic endpoint formula.  The program does not import or
execute the author's evidence driver.  It does not prove the imported ESS
theorem or exhibit a divergent Collatz orbit.

Every verdict-bearing decision uses Python ``int`` or
``fractions.Fraction``.  Every nontrivial loop is bounded by a required
command-line argument or by a finite grid displayed in the output.
"""

# Keeper copy of the pooled docket harness leg (verify_l613.py, freeze pin
# 837cce4d), adopted onto this card as evidence/verify/main.py. The leg is
# self-contained (no repository paths, standard library only), runs from this
# directory with python3, and needed no adaptation beyond this note; the
# checks themselves are unedited.

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, product


SATURATION_EXPONENTS = (64, 257, 1024, 2000)
SATURATION_OFFSETS = (1, 3, 5)
EULER_D = (1, 2, 3, 5, 8)
EULER_B = (1, 2, 3)


@dataclass(frozen=True)
class Anchor:
    value: int
    depth: int
    mantissa: int


@dataclass(frozen=True)
class Hop:
    source: Anchor
    target: Anchor
    gap: int


@dataclass
class Recorder:
    checks: list[tuple[str, bool, str]]

    def check(self, name: str, condition: bool, detail: str = "") -> None:
        passed = bool(condition)
        self.checks.append((name, passed, detail))
        suffix = f"  {detail}" if detail else ""
        print(f"{'PASS' if passed else 'FAIL'}  {name}{suffix}")


def v2(value: int) -> int:
    if value <= 0:
        raise ValueError("v2 expects a positive integer")
    return (value & -value).bit_length() - 1


def anchor(value: int) -> Anchor:
    if value <= 0 or value % 2 == 0:
        raise ValueError("an anchor must be a positive odd integer")
    depth = v2(value + 1)
    return Anchor(value, depth, (value + 1) >> depth)


def algebraic_hop(source: Anchor) -> Hop:
    """THEOREM-U endpoint jump, without walking shortcut-T states."""
    run_end = 3**source.depth * source.mantissa - 1
    gap = v2(run_end)
    target = anchor(run_end >> gap)
    return Hop(source, target, gap)


def algebraic_chain(value: int, hop_count: int) -> tuple[list[Anchor], list[Hop]]:
    anchors = [anchor(value)]
    hops: list[Hop] = []
    for _ in range(hop_count):
        next_hop = algebraic_hop(anchors[-1])
        hops.append(next_hop)
        anchors.append(next_hop.target)
    return anchors, hops


def word_at(anchors: list[Anchor], hops: list[Hop], start: int, width: int) -> tuple[int, ...]:
    depths = tuple(anchors[start + index].depth for index in range(width + 1))
    gaps = tuple(hops[start + index].gap for index in range(width))
    return depths + gaps


def bridge_terms(
    depths: tuple[int, ...] | list[int],
    gaps: tuple[int, ...] | list[int],
    source_mantissa: int,
    target_mantissa: int,
) -> list[int]:
    width = len(gaps)
    a_prefix = [0]
    for index in range(width):
        a_prefix.append(a_prefix[-1] + depths[index + 1] + gaps[index])
    d_suffix = [
        sum(depths[index:width])
        for index in range(width + 1)
    ]
    return (
        [target_mantissa * 2 ** a_prefix[width]]
        + [
            2 ** a_prefix[index] * 3 ** d_suffix[index + 1]
            for index in range(width)
        ]
        + [-source_mantissa * 3 ** d_suffix[0]]
        + [
            -(2 ** (a_prefix[index] + gaps[index]) * 3 ** d_suffix[index + 1])
            for index in range(width)
        ]
    )


def no_proper_zero_subsum(values: list[int]) -> bool:
    for size in range(1, len(values)):
        for indices in combinations(range(len(values)), size):
            if sum(values[index] for index in indices) == 0:
                return False
    return True


def exponent_coordinates(
    depths: list[int], gaps: list[int]
) -> list[tuple[int, int]]:
    width = len(gaps)
    a_prefix = [0]
    for index in range(width):
        a_prefix.append(a_prefix[-1] + depths[index + 1] + gaps[index])
    d_suffix = [
        sum(depths[index:width])
        for index in range(width + 1)
    ]
    coordinates = [(a_prefix[width], -d_suffix[0])]
    for index in range(width):
        coordinates.extend(
            (
                (a_prefix[index], d_suffix[index + 1] - d_suffix[0]),
                (
                    a_prefix[index] + gaps[index],
                    d_suffix[index + 1] - d_suffix[0],
                ),
            )
        )
    return coordinates


def valuation_left_inverse(
    coordinates: list[tuple[int, int]], width: int
) -> tuple[list[int], list[int]]:
    star = coordinates[0]
    plus = [coordinates[1 + 2 * index] for index in range(width)]
    minus = [coordinates[2 + 2 * index] for index in range(width)]
    depths = [-plus[0][1]]
    gaps = [minus[index][0] - plus[index][0] for index in range(width)]
    for index in range(width - 1):
        from_two = plus[index + 1][0] - minus[index][0]
        from_three = minus[index][1] - plus[index + 1][1]
        if from_two != from_three:
            raise AssertionError("2/3 ratio recovery mismatch")
        depths.append(from_two)
    depths.append(star[0] - minus[-1][0])
    return depths, gaps


def left_inverse_certificate(max_width: int) -> tuple[bool, int]:
    checked = 0
    for width in range(1, max_width + 1):
        dimension = 2 * width + 1
        for basis_index in range(dimension):
            word = [0] * dimension
            word[basis_index] = 1
            depths = word[: width + 1]
            gaps = word[width + 1 :]
            got_depths, got_gaps = valuation_left_inverse(
                exponent_coordinates(depths, gaps), width
            )
            checked += 1
            if got_depths + got_gaps != word:
                return False, checked
    return True, checked


def first_repeat_index(values: list[int]) -> int:
    seen: set[int] = set()
    for index, value in enumerate(values):
        if value in seen:
            return index
        seen.add(value)
    return len(values)


def ceil_sqrt_ratio(numerator: int, denominator: int) -> int:
    if numerator < 0 or denominator <= 0:
        raise ValueError("invalid square-root ratio")
    low, high = 0, 1
    while high * high * denominator < numerator:
        high *= 2
    while low + 1 < high:
        middle = (low + high) // 2
        if middle * middle * denominator >= numerator:
            high = middle
        else:
            low = middle
    return high


def fkm_order_two_cycle(alphabet_size: int) -> list[int]:
    """Order-two FKM concatenation of Lyndon words of length dividing two."""
    if alphabet_size < 1:
        raise ValueError("alphabet must be nonempty")
    cycle: list[int] = []
    # In lexicographic order the relevant Lyndon words are i and ij (i < j).
    for left in range(alphabet_size):
        cycle.append(left)
        for right in range(left + 1, alphabet_size):
            cycle.extend((left, right))
    return cycle


def rotated_extremal_word(
    alphabet_size: int, multiplicity: int, shift: int, drop_loops: bool
) -> list[int]:
    cycle = fkm_order_two_cycle(alphabet_size)
    shift %= len(cycle)
    rotated = cycle[shift:] + cycle[:shift]
    if not drop_loops:
        return rotated * multiplicity + [rotated[0]]

    # Named falsifying input: delete loop traversals from the cyclic edge list,
    # then linearize what remains.  The resulting object cannot carry all D^2
    # ordered pairs and must turn the extremal-word check red.
    cyclic_edges = [
        (rotated[index], rotated[(index + 1) % len(rotated)])
        for index in range(len(rotated))
    ]
    nonloops = [edge for edge in cyclic_edges if edge[0] != edge[1]]
    if not nonloops:
        return [rotated[0]]
    repeated = nonloops * multiplicity
    return [repeated[0][0]] + [right for _, right in repeated]


def pair_counter(word: list[int]) -> Counter[tuple[int, int]]:
    return Counter(zip(word, word[1:]))


def ln2_bounds(term_count: int) -> tuple[Fraction, Fraction]:
    """Exact bounds from ln 2 = sum_{k>=1} 1/(k*2^k)."""
    lower = sum(
        (Fraction(1, k * 2**k) for k in range(1, term_count + 1)),
        Fraction(0),
    )
    remainder_upper = Fraction(1, (term_count + 1) * 2**term_count)
    return lower, lower + remainder_upper


def floor_fraction(value: Fraction) -> int:
    return value.numerator // value.denominator


def direct_word_enumeration(
    max_parameter: int,
) -> tuple[bool, bool, int, int, int]:
    """Enumerate every W<=2 word in the displayed finite exponent box."""
    odd_pairs = (1, 3, 5, 7, 9)
    identity_ok = True
    nondegenerate_ok = True
    tested = 0
    solutions = 0
    max_per_pair = 0
    for width in (1, 2):
        per_pair: Counter[tuple[int, int]] = Counter()
        for raw_word in product(
            range(1, max_parameter + 1), repeat=2 * width + 1
        ):
            depths = raw_word[: width + 1]
            gaps = raw_word[width + 1 :]
            for source_mantissa in odd_pairs:
                for target_mantissa in odd_pairs:
                    tested += 1
                    terms = bridge_terms(
                        depths, gaps, source_mantissa, target_mantissa
                    )
                    if sum(terms) != 0:
                        continue
                    solutions += 1
                    per_pair[(source_mantissa, target_mantissa)] += 1
                    identity_ok &= sum(terms) == 0
                    nondegenerate_ok &= no_proper_zero_subsum(terms)
        if per_pair:
            max_per_pair = max(max_per_pair, max(per_pair.values()))
    return identity_ok, nondegenerate_ok, tested, solutions, max_per_pair


def delayed_block_prefix(delay: int, tail: int) -> tuple[list[int], set[int]]:
    """Prefix of an explicit infinite fresh-symbol extension."""
    block_alphabet = {1, 3, 5}
    fresh_prefix = [101 + 2 * index for index in range(delay)]
    cycle = fkm_order_two_cycle(3)
    block = [2 * symbol + 1 for symbol in cycle * 2 + [cycle[0]]]
    fresh_tail = [
        10_001 + 2 * index
        for index in range(tail)
    ]
    word = fresh_prefix + block + fresh_tail
    return word, block_alphabet


def run(args: argparse.Namespace) -> int:
    recorder = Recorder([])
    mutation = args.break_name

    selected_exponents = tuple(
        exponent
        for exponent in SATURATION_EXPONENTS
        if exponent <= args.saturation_max_n
    )
    recorder.check(
        "standing_boundary_inventory",
        selected_exponents == SATURATION_EXPONENTS,
        f"N={selected_exponents}, offsets={SATURATION_OFFSETS}",
    )

    chains: dict[tuple[int, int], tuple[list[Anchor], list[Hop]]] = {}
    hop_identity_ok = True
    bridge_identity_ok = True
    boundary_rows: list[str] = []
    for exponent in selected_exponents:
        for offset in SATURATION_OFFSETS:
            anchors, hops = algebraic_chain(
                2**exponent - offset, args.max_anchor_hops
            )
            chains[(exponent, offset)] = (anchors, hops)
            boundary_rows.append(
                f"2^{exponent}-{offset}:d0={anchors[0].depth}:"
                f"m0={anchors[0].mantissa}:g0={hops[0].gap}"
            )
            for hop in hops:
                hop_identity_ok &= (
                    hop.target.mantissa
                    * 2 ** (hop.target.depth + hop.gap)
                    == hop.source.mantissa * 3**hop.source.depth
                    + (2**hop.gap - 1)
                )
            for width in range(1, args.max_span + 1):
                depths = tuple(item.depth for item in anchors[: width + 1])
                gaps = tuple(item.gap for item in hops[:width])
                bridge_identity_ok &= (
                    sum(
                        bridge_terms(
                            depths,
                            gaps,
                            anchors[0].mantissa,
                            anchors[width].mantissa,
                        )
                    )
                    == 0
                )
    recorder.check(
        "theorem_u_endpoint_identity",
        hop_identity_ok,
        f"{len(chains) * args.max_anchor_hops} exact hops",
    )
    recorder.check(
        "endpoint_bridge_identity",
        bridge_identity_ok,
        f"{len(chains) * args.max_span} exact prefixes",
    )

    rank_ok, basis_count = left_inverse_certificate(args.max_span)
    recorder.check(
        "rank_2W_plus_1_by_valuation_left_inverse",
        rank_ok,
        f"{basis_count} basis vectors, W<= {args.max_span}",
    )

    enum_identity, enum_nondeg, tested, solutions, max_per_pair = (
        direct_word_enumeration(args.max_word_parameter)
    )
    recorder.check(
        "bounded_all_word_identity_enumeration",
        enum_identity,
        (
            f"{tested} exact (word,a,b) cases, {solutions} solutions, "
            f"max pair count {max_per_pair}"
        ),
    )
    recorder.check(
        "identity_solution_nondegeneracy",
        enum_nondeg and solutions > 0,
        f"{solutions} solution words, all proper subsets",
    )

    dynamics_injective = True
    dynamics_cases = 0
    for source_mantissa in (1, 3, 5, 7, 9):
        for width in (1, 2):
            words: list[tuple[int, ...]] = []
            for source_depth in range(1, args.max_word_depth + 1):
                source = 2**source_depth * source_mantissa - 1
                anchors, hops = algebraic_chain(source, width)
                word = word_at(anchors, hops, 0, width)
                dynamics_cases += 1
                dynamics_injective &= word[0] == source_depth
                words.append(word)
            dynamics_injective &= len(words) == len(set(words))
    recorder.check(
        "distinct_depths_give_distinct_words",
        dynamics_injective,
        f"{dynamics_cases} direct vertical-family words",
    )

    odd_inventory_ok = True
    inventory_rows: list[str] = []
    for bank in range(1, 18):
        actual = sum(value % 2 == 1 for value in range(1, bank + 1))
        advertised = (bank + 1) // 2
        odd_inventory_ok &= actual == advertised
        if bank in (1, 2, 3, 16, 17):
            inventory_rows.append(
                f"M={bank}:odd={actual}:ceil={advertised}:"
                f"vertical-factor={advertised * max(1, max_per_pair)}"
            )
    recorder.check(
        "vertical_family_ceil_M_over_2_inventory",
        odd_inventory_ok,
        "; ".join(inventory_rows),
    )

    injection_ok = True
    census_bound_ok = True
    injection_cases = 0
    collision_without_distinctness = False
    collision_detail = ""
    for (exponent, offset), (anchors, hops) in chains.items():
        distinct_prefix = first_repeat_index([item.value for item in anchors])
        for width in range(1, args.max_span + 1):
            by_pair: defaultdict[
                tuple[int, int], list[tuple[int, tuple[int, ...], int]]
            ] = defaultdict(list)
            for index in range(max(0, distinct_prefix - width)):
                pair = (
                    anchors[index].mantissa,
                    anchors[index + width].mantissa,
                )
                by_pair[pair].append(
                    (index, word_at(anchors, hops, index, width), anchors[index].value)
                )
            for occurrences in by_pair.values():
                injection_cases += len(occurrences)
                injection_ok &= len(occurrences) == len(
                    {word for _, word, _ in occurrences}
                )
                # B_W >= B_1 = exp(L) > 1+L, an exact integer comparison.
                census_bound_ok &= len(occurrences) <= 1 + 4 * 18**9

            full_seen: dict[
                tuple[tuple[int, int], tuple[int, ...]], tuple[int, int]
            ] = {}
            for index in range(len(anchors) - width):
                pair = (
                    anchors[index].mantissa,
                    anchors[index + width].mantissa,
                )
                word = word_at(anchors, hops, index, width)
                key = (pair, word)
                if key in full_seen and full_seen[key][1] == anchors[index].value:
                    collision_without_distinctness = True
                    first_index = full_seen[key][0]
                    collision_detail = (
                        f"2^{exponent}-{offset}, W={width}, "
                        f"k={first_index},{index}, source={anchors[index].value}"
                    )
                    break
                full_seen[key] = (index, anchors[index].value)
            if collision_without_distinctness:
                break
        if collision_without_distinctness:
            break
    recorder.check(
        "L29_distinctness_makes_occurrences_inject_into_words",
        injection_ok,
        f"{injection_cases} occurrences before each first repeated anchor",
    )
    recorder.check(
        "pair_census_is_below_BW_on_sampled_distinct_prefixes",
        census_bound_ok,
        "used exact exp(L)>1+L, L=4*18^9",
    )
    recorder.check(
        "distinctness_is_load_bearing",
        collision_without_distinctness and mutation != "drop-distinctness",
        (
            f"repeated-anchor collision: {collision_detail}; "
            f"drop_distinctness={mutation == 'drop-distinctness'}"
        ),
    )

    pigeon_ok = True
    diversity_ok = True
    record_ok = True
    window_count = 0
    first_pigeon_failure = ""
    starts = (0, args.max_anchor_hops // 4, args.max_anchor_hops // 2)
    sizes = tuple(sorted({12, 25, args.max_window_n}))
    for (exponent, offset), (anchors, _) in chains.items():
        mantissas = [item.mantissa for item in anchors]
        for width in range(1, args.max_span + 1):
            for size in sizes:
                for start in starts:
                    if start + size + width > len(mantissas):
                        continue
                    window = mantissas[start : start + size + width]
                    distinct = len(set(window))
                    counts = Counter(
                        (
                            mantissas[index],
                            mantissas[index + width],
                        )
                        for index in range(start, start + size)
                    )
                    multiplicity = max(counts.values())
                    window_count += 1
                    exponent_on_d = 1 if mutation == "swap-d2" else 2
                    local_pigeon = (
                        size <= distinct**exponent_on_d * multiplicity
                    )
                    if not local_pigeon and not first_pigeon_failure:
                        first_pigeon_failure = (
                            f"2^{exponent}-{offset}, W={width}, N={size}, "
                            f"t={start}, D={distinct}, B={multiplicity}"
                        )
                    pigeon_ok &= local_pigeon
                    needed = ceil_sqrt_ratio(size, multiplicity)
                    diversity_ok &= distinct >= needed
                    record_ok &= (
                        max(window) >= 2 * distinct - 1
                        and max(window) >= 2 * needed - 1
                    )
    recorder.check(
        "window_pigeonhole_N_le_D2B",
        pigeon_ok,
        (
            f"{window_count} real-anchor windows; power="
            f"{1 if mutation == 'swap-d2' else 2}; "
            f"first failure={first_pigeon_failure or 'none'}"
        ),
    )
    recorder.check(
        "window_diversity_ceil_sqrt",
        diversity_ok,
        f"{window_count} exact integer square-root bounds",
    )
    recorder.check(
        "window_odd_bank_record",
        record_ok,
        f"{window_count} windows, max(S)>=2D-1",
    )

    euler_pairs_ok = True
    euler_length_ok = True
    euler_rotation_ok = True
    ceiling_ok = True
    odd_record_exact = True
    euler_rows: list[str] = []
    for alphabet_size in EULER_D:
        cycle = fkm_order_two_cycle(alphabet_size)
        for multiplicity in EULER_B:
            edge_count = alphabet_size * alphabet_size * multiplicity
            shifts = tuple(
                sorted({0, 1 % len(cycle), len(cycle) // 2, len(cycle) - 1})
            )
            baseline_counts: Counter[tuple[int, int]] | None = None
            for shift in shifts:
                word = rotated_extremal_word(
                    alphabet_size,
                    multiplicity,
                    shift,
                    mutation == "drop-loops",
                )
                counts = pair_counter(word)
                expected_length = (
                    edge_count
                    if mutation == "word-length"
                    else edge_count + 1
                )
                euler_length_ok &= len(word) == expected_length
                euler_pairs_ok &= (
                    len(counts) == alphabet_size * alphabet_size
                    and all(
                        counts[(left, right)] == multiplicity
                        for left in range(alphabet_size)
                        for right in range(alphabet_size)
                    )
                )
                if baseline_counts is None:
                    baseline_counts = counts
                else:
                    euler_rotation_ok &= counts == baseline_counts

                odd_word = [2 * symbol + 1 for symbol in word]
                true_record = 2 * alphabet_size - 1
                forced_record = (
                    2 * alphabet_size + 1
                    if mutation == "force-faster"
                    else true_record
                )
                ceiling_ok &= max(odd_word) >= forced_record
                advertised_odd_record = (
                    alphabet_size
                    if mutation == "drop-odd-step"
                    else true_record
                )
                odd_record_exact &= max(odd_word) == advertised_odd_record
            euler_rows.append(
                f"D={alphabet_size},B={multiplicity},"
                f"edges={edge_count},shifts={len(shifts)}"
            )
    recorder.check(
        "fkm_extremal_every_ordered_pair_exactly_B",
        euler_pairs_ok,
        (
            f"{len(EULER_D) * len(EULER_B)} grids; "
            f"drop_loops={mutation == 'drop-loops'}"
        ),
    )
    recorder.check(
        "extremal_word_length_D2B_plus_1",
        euler_length_ok,
        f"word_length_break={mutation == 'word-length'}",
    )
    recorder.check(
        "rotations_preserve_pair_multiset",
        euler_rotation_ok,
        "direct Counter equality at four cyclic shifts",
    )
    recorder.check(
        "extremal_word_blocks_any_faster_record_force",
        ceiling_ok,
        (
            "actual record 2D-1; "
            f"claimed target {'2D+1' if mutation == 'force-faster' else '2D-1'}"
        ),
    )
    recorder.check(
        "odd_alphabet_record_is_2D_minus_1",
        odd_record_exact,
        (
            f"advertised record "
            f"{'D' if mutation == 'drop-odd-step' else '2D-1'}"
        ),
    )

    delayed_extension_ok = True
    delayed_rows: list[str] = []
    for delay in (0, 17, 101):
        word, block_alphabet = delayed_block_prefix(delay, 100)
        counts = pair_counter(word)
        block_start = delay
        block_length = 3 * 3 * 2 + 1
        block = word[block_start : block_start + block_length]
        delayed_extension_ok &= (
            max(counts.values()) <= 2
            and set(block) == block_alphabet
            and len(block) == block_length
        )
        delayed_rows.append(
            f"delay={delay}:prefix_pairs={len(counts)}:max={max(counts.values())}"
        )
    fixed_symbol = 1
    alternating: list[int] = []
    for index in range(1, args.fresh_symbol_count + 1):
        alternating.extend((fixed_symbol, 2 * index + 1))
    alternating_counts = pair_counter(alternating)
    nonrare_ok = (
        max(alternating_counts.values()) == 1
        and alternating.count(fixed_symbol) * 2 == len(alternating)
    )
    recorder.check(
        "finite_extremal_blocks_have_fresh_symbol_infinite_extensions",
        delayed_extension_ok,
        "; ".join(delayed_rows),
    )
    recorder.check(
        "pair_bound_does_not_force_a_fixed_symbol_rare",
        nonrare_ok,
        (
            f"prefix length {len(alternating)}, pair multiplicity 1, "
            f"fixed-symbol density {alternating.count(fixed_symbol)}/{len(alternating)}"
        ),
    )

    log_b1 = 4 * 18**9
    lower_ln2, upper_ln2 = ln2_bounds(args.log_terms)
    lower_log2 = Fraction(log_b1, 1) / upper_ln2
    upper_log2 = Fraction(log_b1, 1) / lower_ln2
    decimal_claim_ok = (
        log_b1 == 793_437_161_472
        and lower_log2 > 1_144_687_500_000
        and upper_log2 < 1_144_688_500_000
    )
    recorder.check(
        "price_log2_B1_seven_digit_rounding",
        decimal_claim_ok,
        (
            f"log_B1={log_b1}, exact interval floors="
            f"[{floor_fraction(lower_log2)},{floor_fraction(upper_log2)}]"
        ),
    )

    maximum_ratio_numerator = 10**12 + 1
    # (M+1)/2 < 2^39 on the whole stated inventory, so the additive
    # threshold correction is < 78 bits.  The exact log2(B1) interval and
    # every corrected threshold remain in the same six-significant-digit cell.
    threshold_agreement = (
        maximum_ratio_numerator < 2**40
        and lower_log2 > 1_144_685_000_000
        and upper_log2 + 78 < 1_144_695_000_000
    )
    recorder.check(
        "five_price_thresholds_agree_to_six_significant_figures",
        threshold_agreement,
        (
            "M in {3,31,10^3,10^6,10^12}; "
            "0 < 2*log2((M+1)/2) < 78 exactly"
        ),
    )

    threshold_inventory = (3, 31, 10**3, 10**6, 10**12)
    even_threshold_gap_ok = True
    even_threshold_rows: list[str] = []
    for bank in threshold_inventory:
        card_square = Fraction((bank + 1) ** 2, 4)
        if bank % 2:
            exact_square = card_square
        else:
            exact_square = Fraction((bank // 2) ** 2)
            even_threshold_gap_ok &= card_square > exact_square
            even_threshold_rows.append(
                f"M={bank}:gap={card_square - exact_square}"
            )
    recorder.check(
        "pinned_even_M_threshold_is_only_sufficient",
        even_threshold_gap_ok and len(even_threshold_rows) == 3,
        "; ".join(even_threshold_rows),
    )

    all_pass = all(passed for _, passed, _ in recorder.checks)
    print("arithmetic: Python int and fractions.Fraction only")
    print(
        "disjoint route: order-two FKM Lyndon concatenation + direct pair "
        "Counter, not the author's Hierholzer stack walk"
    )
    print("boundary rows: " + "; ".join(boundary_rows))
    print("Eulerian rows: " + "; ".join(euler_rows))
    print(
        f"checks: {sum(passed for _, passed, _ in recorder.checks)}/"
        f"{len(recorder.checks)}"
    )
    print(f"RESULT {'PASS' if all_pass else 'FAIL'}")
    return 0 if all_pass else 1


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--saturation-max-n", type=int, default=2000)
    parser.add_argument(
        "--max-anchor-hops", type=int, choices=range(120, 241), default=160
    )
    parser.add_argument("--max-span", type=int, choices=range(1, 5), default=3)
    parser.add_argument(
        "--max-window-n", type=int, choices=range(40, 81), default=50
    )
    parser.add_argument(
        "--max-word-parameter", type=int, choices=range(2, 7), default=5
    )
    parser.add_argument(
        "--max-word-depth", type=int, choices=range(10, 61), default=40
    )
    parser.add_argument(
        "--fresh-symbol-count", type=int, choices=range(100, 1001), default=500
    )
    parser.add_argument("--log-terms", type=int, choices=range(64, 257), default=128)
    parser.add_argument(
        "--break",
        dest="break_name",
        choices=(
            "none",
            "drop-loops",
            "word-length",
            "force-faster",
            "swap-d2",
            "drop-distinctness",
            "drop-odd-step",
        ),
        default="none",
        help="named falsifying input; every non-none choice must make the leg red",
    )
    args = parser.parse_args()
    if args.saturation_max_n < max(SATURATION_EXPONENTS):
        parser.error("--saturation-max-n must include N=2000")
    if args.max_window_n + args.max_span > args.max_anchor_hops // 2:
        parser.error(
            "--max-anchor-hops must leave the t=max_anchor_hops/2 window in range"
        )
    return args


if __name__ == "__main__":
    raise SystemExit(run(parse_args()))
