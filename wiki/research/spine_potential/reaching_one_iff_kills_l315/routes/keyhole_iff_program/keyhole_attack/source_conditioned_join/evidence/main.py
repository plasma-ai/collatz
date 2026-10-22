"""Exact source-conditioned joining controls, using integers and rationals.

From the repository root run:
  uv run --no-sync python wiki/research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/source_conditioned_join/evidence/main.py
Repeat with python -O. Expected runtime: a few seconds.

Checks the retained 63/27 join and a finite inductive invariant proving an
all-depth greedy failure; eight actual-source phase counterexamples; exhaustive
small finite-horizon transport; and complete inverse closures at specified
height ceilings. Also checks inverse-boundary balances on 432 specified source
cuts, deep pd reduction inputs, exact backward score labels, pd normalization
controls, and 1837 integral resets on the declared finite grid. Complete
first-pd-return trees, ternary phase traps, pruning invariants and 8320 source
score-charge cuts are also checked. Rational retraction, rounding controls,
actual integer edit trees and every edge of the all-time cost certificate
at seed 27 are checked from assets/shadowing.json. Primitive relative-carry
transitions, a nonterminal loop, natural pd controls, and finite score-deficit
windows are checked from assets/relative_carry.json. Universal transport,
boundary, ancestor, retraction, edit-horizon, return-cost and conditional
H1 estimates, including the relative-carry terminal criterion, are proved
in the prose.
No finite run establishes H1,
whole-H1 terminal access, or absence of an unrestricted smaller join.

Inputs resolve beside this file. No output files, network, Lean or private
inputs are used. Every mathematical check survives optimization.
"""

from __future__ import annotations

import json
import sys
from collections import deque
from fractions import Fraction
from itertools import pairwise, product
from math import comb
from pathlib import Path

from util.relative_carry import check_relative_carry
from util.shadowing import check_shadowing

from tools import Checker, evidence_parser


def shortcut(value: int) -> int:
    """Apply the actual integer shortcut map."""
    return (3 * value + 1) // 2 if value % 2 else value // 2


def valuation(value: int, prime: int) -> int:
    """Return the prime valuation of a positive integer."""
    if value <= 0:
        raise ValueError('valuation requires a positive integer')
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def orbit_word(seed: int, length: int) -> tuple[str, list[int]]:
    """Return actual parities and states, including both endpoints."""
    states = [seed]
    letters = []
    for _ in range(length):
        letters.append(str(states[-1] % 2))
        states.append(shortcut(states[-1]))
    return ''.join(letters), states


def word_data(word: str) -> tuple[int, int]:
    """Compute the one-count and literal positive-one carry."""
    carry = 0
    count = 0
    for position, letter in enumerate(word):
        if letter not in '01':
            raise ValueError('nonbinary word')
        bit = int(letter)
        carry = 3**bit * carry + bit * 2**position
        count += bit
    return count, carry


def odd_image(value: int) -> tuple[int, int]:
    """Take the accelerated odd image and its exact halving exponent."""
    if value <= 0 or value % 2 != 1:
        raise ValueError('odd image requires a positive odd integer')
    numerator = 3 * value + 1
    exponent = valuation(numerator, 2)
    return numerator // 2**exponent, exponent


def first_parent(value: int) -> tuple[int, int]:
    """Return the smallest positive odd predecessor of a ternary unit."""
    if value <= 0 or value % 2 != 1 or value % 3 == 0:
        raise ValueError('odd ternary-unit endpoint required')
    exponent = 1 if value % 3 == 2 else 2
    return (2**exponent * value - 1) // 3, exponent


def greedy(value: int) -> tuple[int, int]:
    """Choose the smallest odd predecessor that remains a ternary unit."""
    parent, exponent = first_parent(value)
    if parent % 3 == 0:
        parent = 4 * parent + 1
        exponent += 2
    return parent, exponent


def invariant_errors(vertices: list[int], bound: int, endpoint: int) -> list[str]:
    """Check the full terminal domain and inductive backward exclusion."""
    errors = []
    known = set(vertices)
    if len(known) != len(vertices) or any(y <= 0 or y % 2 != 1 for y in known):
        errors.append('invalid invariant domain or duplicate')
    # Every successful p_0(x)<bound lies in this finite interval.
    maximum = max(bound - 1, (3 * (bound - 1) + 1) // 2)
    for x in range(1, maximum + 1, 2):
        if x % 3 and (x < bound or first_parent(x)[0] < bound) and x not in known:
            errors.append(f'missing terminal state {x}')
    for y in sorted(known):
        x, exponent = odd_image(y)
        if greedy(x) == (y, exponent) and x not in known:
            errors.append(f'closure fails at {y} -> {x}')
    if endpoint in known:
        errors.append('excluded endpoint belongs to invariant')
    return errors


def inverse_closure(endpoint: int, height: int) -> tuple[set[int], dict[int, int]]:
    """Construct every inverse vertex below the ceiling and a path to the root."""
    if not 1 <= endpoint <= height:
        raise ValueError('endpoint outside height interval')
    vertices = {endpoint}
    successor: dict[int, int] = {}
    queue = deque([endpoint])
    while queue:
        value = queue.popleft()
        parents = []
        if 2 * value <= height:
            parents.append(2 * value)
        if value % 3 == 2:
            parents.append((2 * value - 1) // 3)
        for parent in parents:
            if not 1 <= parent <= height:
                raise RuntimeError('inverse transition left its declared domain')
            if parent not in vertices:
                vertices.add(parent)
                successor[parent] = value
                queue.append(parent)
    return vertices, successor


def phase_instance(precision: int, depth: int) -> dict[str, int]:
    """Construct the specified CRT member of the phase counterfamily."""
    j0 = 3 * precision - 1
    j1 = j0 + 3**precision
    a0, a1 = 4**j0, 4**j1
    extra = 1
    while 3**extra < 2 ** (extra + 1) * a1:
        extra += 1
    modulus = 3**extra
    residue = (-((a1 + 2) // 3) * pow(a1, -1, modulus)) % modulus
    binary_modulus = 2 ** (depth + 1)
    lift = (
        (2**depth - 1 - residue) * pow(modulus, -1, binary_modulus)
    ) % binary_modulus
    seed = residue + modulus * lift
    endpoint = (3 * seed + 1) // 2
    lower = a0 * seed + (a0 - 1) // 3
    upper = a1 * seed + (a1 - 1) // 3
    candidate = 2**extra * ((upper + 1) // modulus) - 1
    return {
        'precision': precision,
        'depth': depth,
        'j0': j0,
        'j1': j1,
        'extra_ones': extra,
        'source': seed,
        'endpoint': endpoint,
        'lower': lower,
        'upper': upper,
        'candidate': candidate,
    }


def check_join(checker: Checker, label: str, item: dict) -> list[int]:
    """Check both actual words, carries, and the original-seed inequality."""
    source_word, source_states = orbit_word(item['source'], len(item['source_word']))
    candidate_word, candidate_states = orbit_word(
        item['candidate'], len(item['candidate_word'])
    )
    source_count, source_carry = word_data(item['source_word'])
    candidate_count, candidate_carry = word_data(item['candidate_word'])
    checker.check(
        f'{label}: literal actual words and common endpoint',
        source_word == item['source_word']
        and candidate_word == item['candidate_word']
        and source_states[-1] == candidate_states[-1] == item['endpoint']
        and 0 < item['candidate'] < item['source'],
    )
    checker.check(
        f'{label}: both exact carry equations',
        (source_count, source_carry) == (item['source_count'], item['source_carry'])
        and (candidate_count, candidate_carry)
        == (item['candidate_count'], item['candidate_carry'])
        and 3**source_count * item['source'] + source_carry
        == 2 ** len(source_word) * item['endpoint']
        and 3**candidate_count * item['candidate'] + candidate_carry
        == 2 ** len(candidate_word) * item['endpoint'],
    )
    return source_states


def boundary_data(vertices: set[int], height: int) -> tuple:
    """Compute the exact cut, ternary discrepancy, and reciprocal correction."""
    boundary = {z for z in vertices if 2 * z > height}
    odd_guards = {z for z in vertices if z % 3 == 2}
    mass = sum((Fraction(1, 2 * z + 1) for z in boundary), Fraction())
    ternary = sum(
        (Fraction(3 * int(z % 3 == 2) - 1, 2 * (z + 1)) for z in vertices), Fraction()
    )
    correction = sum(
        (Fraction(1, 2 * (z + 1) * (2 * z + 1)) for z in vertices), Fraction()
    )
    return boundary, odd_guards, mass, ternary, correction


def full_score_to_one(states: list[int]) -> int:
    """The supplied actual path ends at 1; the remaining two-cycle adds no maximum."""
    if not states or states[-1] != 1:
        raise ValueError('a complete actual path to 1 is required')
    if any(shortcut(a) != b for a, b in pairwise(states)):
        raise ValueError('nonactual edge in score input')
    return max(3 * valuation(z + 1, 2) - 2 * j for j, z in enumerate(states))


def known_future(seed: int) -> list[int]:
    """Return an entire terminating control orbit, failing on an unknown tail."""
    states = [seed]
    while states[-1] != 1:
        if len(states) >= 10000:
            raise RuntimeError(
                'control has no certified terminating tail in its input budget'
            )
        states.append(shortcut(states[-1]))
    return states


def bounded_score(seed: int) -> int:
    """Use the proved attained-score cutoff, without assuming convergence."""
    numerator, denominator = (seed + 1) ** 3, 1
    score, time, value = 0, 0, seed
    while numerator >= denominator:
        score = max(score, 3 * valuation(value + 1, 2) - 2 * time)
        time += 1
        value = shortcut(value)
        numerator *= 27
        denominator *= 32
    return score


def return_bound(depth: int) -> int:
    """The proved first-pd-return length bound, including depth zero."""
    return max(1, (3 * depth + 1) // 2)


def return_count_bound(depth: int, rounds: int) -> int:
    """The proved odd-count bound through all specified pd returns."""
    return sum(max(1, return_bound(depth + j) - 1) for j in range(rounds))


def first_pd_returns(root: int) -> tuple[list[tuple], list[tuple]]:
    """Enumerate every first return, conditional on the root being pd.

    Nodes are (value, score, forward word), leaves (value, depth, word).
    Reaching the proved length bound without returning is an error, not a prune.
    """
    depth = valuation(root + 1, 2)
    bound = return_bound(depth)
    nodes, leaves = [], []
    stack = [(root, 3 * depth, '')]
    while stack:
        value, score, word = stack.pop()
        parents = [(2 * value, '0')]
        if value % 3 == 2:
            parents.append(((2 * value - 1) // 3, '1'))
        for parent, letter in parents:
            path = letter + word
            new_depth = valuation(parent + 1, 2)
            new_score = max(3 * new_depth, score - 2)
            if len(path) > bound or shortcut(parent) != value or parent <= 0:
                raise RuntimeError('first-return transition violates its exact domain')
            nodes.append((parent, new_score, path))
            if new_score == 3 * new_depth:
                leaves.append((parent, new_depth, path))
            elif len(path) == bound:
                raise RuntimeError('proved first-return length bound failed')
            else:
                stack.append((parent, new_score, path))
    return nodes, leaves


def compact_return_trap(depth: int, rounds: int, exponent: int) -> tuple[bool, int]:
    """Check entire bounded return trees without materializing enormous roots.

    Keep the actual ternary residue, exact depth and score, and the integer
    inverse image of the comparison endpoint 1. No ternary guard is guessed.
    """
    precision = return_count_bound(depth, rounds)
    modulus = 3 ** (precision + 1)
    numerator = (pow(2, exponent, 3**depth * modulus) + 1) % (3**depth * modulus)
    if numerator % 3**depth:
        return False, 0
    residue = (2**depth * (numerator // 3**depth) - 1) % modulus
    ok = residue % 3**precision == 1
    # residue, modulus, reference inverse at 1, depth, score, forward word,
    # completed returns, current return length, current anchor depth
    stack = [(residue, modulus, 1, depth, 3 * depth, '', 0, 0, depth)]
    count = 0
    while stack:
        z, mod, anchor, d, score, word, done, length, start_depth = stack.pop()
        parents = [(2 * z % mod, mod, 2 * anchor, 0, '0')]
        if z % 3 == 2:
            if mod <= 1 or (2 * anchor - 1) % 3:
                return False, count
            parents.append(
                (
                    (2 * z - 1) // 3 % (mod // 3),
                    mod // 3,
                    (2 * anchor - 1) // 3,
                    d + 1,
                    '1',
                )
            )
        for y, new_mod, comparison, new_depth, letter in parents:
            path = letter + word
            ones, carry = word_data(path)
            new_score = max(3 * new_depth, score - 2)
            new_length = length + 1
            count += 1
            ok &= (
                ones <= precision
                and new_length <= return_bound(start_depth)
                and comparison >= 1
                and 3**ones * comparison + carry == 2 ** len(path)
                and 2 ** len(path) > 3**ones
            )
            if new_score == 3 * new_depth:
                ok &= new_length == 1 or new_depth <= (3 * start_depth + 2) // 5
                if done + 1 < rounds:
                    stack.append(
                        (
                            y,
                            new_mod,
                            comparison,
                            new_depth,
                            new_score,
                            path,
                            done + 1,
                            0,
                            new_depth,
                        )
                    )
            elif new_length >= return_bound(start_depth):
                return False, count
            else:
                stack.append(
                    (
                        y,
                        new_mod,
                        comparison,
                        new_depth,
                        new_score,
                        path,
                        done,
                        new_length,
                        start_depth,
                    )
                )
    return ok, count


def check_pd_returns(checker: Checker, data: dict) -> None:
    """Check finite return operations and the precise scoped pruning failures."""
    roots = node_count = leaf_count = 0
    labels_ok = bounds_ok = words_ok = return_charges_ok = True
    for root in range(1, data['grid_maximum'] + 1):
        depth = valuation(root + 1, 2)
        if full_score_to_one(known_future(root)) != 3 * depth:
            continue
        roots += 1
        nodes, leaves = first_pd_returns(root)
        node_count += len(nodes)
        leaf_count += len(leaves)
        for value, score, word in nodes:
            labels_ok &= (
                score == full_score_to_one(known_future(value)) == bounded_score(value)
            )
            actual_word, states = orbit_word(value, len(word))
            ones, carry = word_data(word)
            words_ok &= (
                actual_word == word
                and states[-1] == root
                and 3**ones * value + carry == 2 ** len(word) * root
            )
            bounds_ok &= len(word) <= return_bound(
                depth
            ) and ones <= return_count_bound(depth, 1)
        for value, new_depth, word in leaves:
            bounds_ok &= len(word) == 1 or new_depth <= (3 * depth + 2) // 5
            charge = 3 * new_depth + 2 * len(word) - 3 * depth
            actual_charge = bounded_score(value) + 2 - bounded_score(shortcut(value))
            return_charges_ok &= (
                charge == actual_charge
                and 0 <= charge <= 5
                and (len(word) == 1 or new_depth == 0 or charge <= 4)
            )
    checker.check(
        'pd returns: complete grid has 298 roots, 1683 path nodes, 720 returns',
        data['grid_maximum'] == 511
        and (roots, node_count, leaf_count) == (298, 1683, 720),
    )
    checker.check(
        'pd returns: independent entire-tail labels and literal endpoint equations',
        labels_ok and words_ok,
    )
    checker.check(
        'pd returns: length, depth and odd-count bounds on every grid path', bounds_ok
    )
    checker.check(
        'pd return costs: each full return has its exact single charge in 0..5',
        return_charges_ok,
    )

    simple_ok = True
    for item in data['simple_trap_parameters']:
        depth, precision, exponent = (
            item['depth'],
            item['precision'],
            item['terminal_exponent'],
        )
        numerator = 2**exponent + 1
        if numerator % 3**depth:
            raise ValueError('nonintegral simple phase-trap root')
        root = 2**depth * (numerator // 3**depth) - 1
        _, states = orbit_word(root, depth)
        nodes, _ = first_pd_returns(root)
        simple_ok &= (
            root > 1
            and exponent >= 2 * depth
            and valuation(root + 1, 2) == depth
            and root % 3**precision == 1
            and precision == return_count_bound(depth, 1)
            and states[-1] == 2**exponent
            and all(valuation(z + 1, 2) == depth - j for j, z in enumerate(states))
            and all(value > root for value, _, _ in nodes)
        )
    checker.check(
        'pd phase traps: six materialized whole-future roots, depths 1 through 6',
        simple_ok
        and [item['depth'] for item in data['simple_trap_parameters']]
        == list(range(1, 7)),
    )

    compact_ok = materialized_ok = True
    compact_nodes = 0
    for item in data['trap_parameters']:
        depth, rounds = item['depth'], item['rounds']
        precision, gap = item['precision'], item['gap']
        ones, exponent = item['candidate_ones'], item['terminal_exponent']
        modulus = 3 ** (depth + ones)
        residue = -pow(2, -gap, 3**ones) % 3**ones
        target = (3**depth * pow(2, -depth, modulus) * (residue + 1) - 1) % modulus
        compact_ok &= (
            precision == return_count_bound(depth, rounds)
            and gap == 3 ** (precision - 1)
            and ones > gap >= precision
            and exponent >= 2 * depth
            and exponent % 2 == 1
            and 3**ones > 2 ** (ones + gap)
            and 3 ** (ones - 1) <= 2 ** (ones - 1 + gap)
            and residue % 3**precision == 1
            and pow(2, exponent, modulus) == target
        )
        tree_ok, size = compact_return_trap(depth, rounds, exponent)
        compact_ok &= tree_ok
        compact_nodes += size
        if exponent <= 2283:
            root = 2**depth * ((2**exponent + 1) // 3**depth) - 1
            numerator = 2**gap * root + 1
            if numerator % 3**ones:
                raise ValueError('nonintegral retained smaller join')
            seed = 2**ones * (numerator // 3**ones) - 1
            word, states = orbit_word(seed, ones + gap)
            materialized_ok &= (
                0 < seed < root
                and states[-1] == root
                and word == '1' * ones + '0' * gap
                and 3**ones * seed + 3**ones - 2**ones == 2 ** (ones + gap) * root
            )
    checker.check(
        'pd phase traps: six compact exact smaller-join constructions and complete residue trees',
        compact_ok and len(data['trap_parameters']) == 6 and compact_nodes > 0,
    )
    checker.check(
        'pd phase traps: first two smaller joins also checked as literal integer paths',
        materialized_ok,
    )
    print(
        f'  compact return traps: {compact_nodes} path nodes; huge roots kept as exact formulas'
    )

    decompositions_ok = source_clock_ok = True
    for name in ('join', 'non_pd_join'):
        item = data[name]
        for side in ('source', 'candidate'):
            path_data = item[side]
            word, states = orbit_word(path_data['seed'], len(path_data['word']))
            pds = [
                j
                for j, z in enumerate(states)
                if full_score_to_one(known_future(z)) == 3 * valuation(z + 1, 2)
            ]
            decompositions_ok &= (
                word == path_data['word']
                and states[-1] == item['endpoint']
                and word_data(word) == (path_data['count'], path_data['carry'])
                and pds == path_data['pd_indices']
                and pds[-1] == len(word)
            )
            # Each interval between consecutive pd positions is a complete return;
            # a non-pd initial seed is an interior state of one further return.
            for left, right in pairwise(pds):
                _, leaves = first_pd_returns(states[right])
                decompositions_ok &= (
                    states[left],
                    valuation(states[left] + 1, 2),
                    word[left:right],
                ) in leaves
            if pds[0] > 0:
                nodes, _ = first_pd_returns(states[pds[0]])
                decompositions_ok &= any(
                    z == states[0] and w == word[: pds[0]] for z, _, w in nodes
                )
        source, candidate = item['source'], item['candidate']
        a, c = len(candidate['pd_indices']) - 1, len(source['pd_indices']) - 1
        tail = known_future(item['endpoint'])
        for last, endpoint in enumerate(tail):
            if full_score_to_one(tail[last:]) != 3 * valuation(endpoint + 1, 2):
                continue
            source_length = len(source['word']) + last
            candidate_length = len(candidate['word']) + last
            _, source_states = orbit_word(source['seed'], source_length)
            _, candidate_states = orbit_word(candidate['seed'], candidate_length)
            source_count = sum(
                bounded_score(z) == 3 * valuation(z + 1, 2) for z in source_states[:-1]
            )
            candidate_count = sum(
                bounded_score(z) == 3 * valuation(z + 1, 2)
                for z in candidate_states[:-1]
            )
            source_clock_ok &= source_states[-1] == candidate_states[-1] == endpoint
            source_clock_ok &= candidate_count == source_count + a - c
    checker.check(
        'pd return joins: entire-future inventories and complete/partial path decompositions',
        decompositions_ok,
    )
    checker.check(
        'pd return source clock: common-tail pd counts retain their exact finite offset',
        source_clock_ok,
    )

    hit_seeds = [seed for seed in range(1, 31) if 31 in known_future(seed)]
    nodes, leaves = first_pd_returns(31)
    checker.check(
        'pd-only terminal failure: exactly 27 below 31 reaches 31, and it is non-pd',
        hit_seeds == [27]
        and full_score_to_one(known_future(27)) == 9
        and valuation(28, 2) == 2
        and any(z == 27 for z, _, _ in nodes)
        and all(z > 31 for z, _, _ in leaves),
    )
    anchors = data['monotone_anchors']
    invariant_ok = anchors == [111, 167, 251, 319]
    expected = {
        319: (17, [251], 251),
        251: (3, [167], 167),
        167: (4, [111], 111),
        111: (1, [], 222),
    }
    for root in anchors:
        nodes, leaves = first_pd_returns(root)
        smaller = sorted({z for z, _, _ in leaves if z < root})
        invariant_ok &= (
            full_score_to_one(known_future(root)) == 3 * valuation(root + 1, 2)
            and (len(leaves), smaller, min(z for z, _, _ in nodes)) == expected[root]
            and all(z >= 63 for z, _, _ in nodes)
            and all(z in anchors for z in smaller)
        )
    checker.check(
        'monotone pd-return failure: closed four-anchor invariant excludes every terminal below 63',
        invariant_ok,
    )
    source = data['join']['source']
    candidate = data['join']['candidate']
    _, source_states = orbit_word(63, len(source['word']))
    _, candidate_states = orbit_word(27, len(candidate['word']))
    checker.check(
        'monotone control retains the original bound, early parity change and growing pd anchor',
        min(source_states) == 63
        and 445 in candidate_states
        and full_score_to_one(known_future(445)) == 3 * valuation(446, 2)
        and next(
            j
            for j, (a, b) in enumerate(
                zip(source['word'], candidate['word'], strict=False)
            )
            if a != b
        )
        == 2,
    )
    _, leaves = first_pd_returns(319)
    checker.check(
        'length-bound negative control: all-even return attains nine at depth six',
        (319 * 2**9, 0, '0' * 9) in leaves and return_bound(6) == 9,
    )

    charges_ok = lower_bounds_ok = boundary_gaps_ok = True
    cuts = boundary_gaps = 0
    for seed in range(1, data['cost_grid_maximum'] + 1):
        _, states = orbit_word(seed, data['cost_grid_time'] + 1)
        scores = [full_score_to_one(known_future(z)) for z in states]
        pds = [
            h == 3 * valuation(z + 1, 2) for z, h in zip(states, scores, strict=True)
        ]
        number = total_charge = 0
        for time in range(data['cost_grid_time'] + 1):
            cuts += 1
            lower_bounds_ok &= (
                2 ** scores[0] * 32**time <= (seed + 1) ** 3 * 27**time * 32**number
                and total_charge == scores[0] + 2 * time - scores[time]
                and total_charge <= 5 * number
            )
            charge = scores[time] + 2 - scores[time + 1]
            charges_ok &= 0 <= charge <= 5 * int(pds[time]) and (
                not pds[time] or states[time] % 2 or charge <= 2
            )
            depth = valuation(states[time] + 1, 2)
            if pds[time] and depth > 0:
                charges_ok &= (charge == 5) == pds[time + 1]
                if not pds[time + 1]:
                    _, gap = orbit_word(states[time], depth)
                    boundary_gaps_ok &= all(
                        bounded_score(z) > 3 * valuation(z + 1, 2) for z in gap[1:]
                    )
                    boundary_gaps += 1
            number += int(pds[time])
            total_charge += charge
    checker.check(
        'source pd cost: exact charges, telescoping and integer density bounds on all 8320 cuts',
        charges_ok and lower_bounds_ok and cuts == 8320,
    )
    checker.check(
        'H1 charge-defect input: every tested odd pd/non-pd boundary has its whole non-pd run gap',
        boundary_gaps_ok and boundary_gaps > 0,
    )
    _, cycle = orbit_word(1, 2)
    appended_pd_count = sum(
        bounded_score(z) == 3 * valuation(z + 1, 2) for z in cycle[:-1]
    )
    checker.check(
        'return-count negative control: a cycle has appended cost one but empty-path minimum zero',
        cycle == [1, 2, 1] and appended_pd_count == 1 and orbit_word(1, 0) == ('', [1]),
    )


def check_boundary_and_pd(
    checker: Checker, data: dict, source_to_one: list[int]
) -> None:
    """Run the finite boundary, whole-future control, and reset checks."""
    boundary_ok = True
    advance_ok = True
    total = acyclic = cyclic = 0
    for seed in range(1, 49):
        _, states = orbit_word(seed, 8)
        height = 0
        previous: set[int] | None = None
        previous_boundary: set[int] | None = None
        previous_guards: set[int] | None = None
        previous_acyclic = False
        old_height = 0
        for endpoint in states:
            height = max(height, endpoint)
            vertices, _ = inverse_closure(endpoint, height)
            boundary, guards, mass, ternary, correction = boundary_data(
                vertices, height
            )
            no_return = shortcut(endpoint) not in vertices
            total += 1
            if no_return:
                acyclic += 1
                boundary_ok &= (
                    len(boundary) == len(guards) + 1
                    and mass == Fraction(1, endpoint + 1) + ternary + correction
                    and 0 < correction < Fraction(1, 4 * min(vertices))
                    and sum(valuation(z + 1, 2) for z in vertices - guards)
                    == len(guards) + valuation(endpoint + 1, 2)
                )
            else:
                cyclic += 1
                boundary_ok &= (
                    len(boundary) == len(guards) and mass == ternary + correction
                )
            if previous is not None:
                if previous_boundary is None or previous_guards is None:
                    raise RuntimeError('missing predecessor cut')
                advance_ok &= (
                    previous <= vertices
                    and boundary - previous_boundary
                    == {z for z in vertices - previous if 2 * z > height}
                    and previous_boundary - boundary
                    == {z for z in previous if old_height < 2 * z <= height}
                )
                if no_return and previous_acyclic:
                    advance_ok &= len(boundary) - len(previous_boundary) == len(
                        guards - previous_guards
                    )
            previous, previous_boundary, previous_guards = vertices, boundary, guards
            previous_acyclic, old_height = no_return, height
    checker.check(
        'boundary: all 432 source cuts, exact balances and return exception',
        boundary_ok and total == 432,
    )
    checker.check(
        'boundary: every specified actual advance includes new and opened doubles',
        advance_ok,
    )
    print(f'  boundary cuts: {total}, acyclic {acyclic}, cycle-rooted {cyclic}')
    vertices, _ = inverse_closure(1, 8)
    boundary, guards, mass, ternary, correction = boundary_data(vertices, 8)
    checker.check(
        'boundary negative control: omitting the no-return premise fails at 1',
        shortcut(1) in vertices
        and len(boundary) != len(guards) + 1
        and mass != Fraction(1, 2) + ternary + correction,
    )

    deep_ok = 32**20 > 27**21
    for depth in data['deep_boundary_depths']:
        seed, endpoint = 2**depth - 1, 3 * 2 ** (depth - 1) - 1
        first, _ = inverse_closure(seed, seed)
        second, _ = inverse_closure(endpoint, endpoint)
        b0, _, mass0, q0, _ = boundary_data(first, seed)
        b1, _, mass1, q1, _ = boundary_data(second, endpoint)
        word, run = orbit_word(endpoint, 20)
        deep_ok &= (
            depth >= 22
            and depth % 2 == 0
            and seed % 3 == 0
            and shortcut(seed) == endpoint
            and seed < endpoint < 2 * seed
            and first == {seed}
            and second == {seed, endpoint}
            and b0 == first
            and b1 == second
            and mass1 - mass0 == Fraction(1, 2 * endpoint + 1)
            and q0 == -Fraction(1, 2 * (seed + 1))
            and q1 == Fraction(1, 6 * (seed + 1))
            and word == '1' * 20
            and all(valuation(z + 1, 2) == depth - 1 - k for k, z in enumerate(run))
        )
    checker.check(
        'deep pd boundary family: exact closures and whole-future reduction inputs',
        deep_ok and data['deep_boundary_depths'] == [22, 24, 40, 64],
    )

    first_run = data['first_run_join']
    source_word, source_path = orbit_word(
        first_run['source'], len(first_run['source_word'])
    )
    candidate_word, candidate_path = orbit_word(
        first_run['candidate'], len(first_run['candidate_word'])
    )
    count, carry = word_data(candidate_word)
    root = first_run['endpoint']
    vertices, _ = inverse_closure(root, root)
    checker.check(
        'whole first odd run can already contain a strict smaller join',
        first_run['source'] == 4863
        and first_run['candidate'] == min(vertices) == 4263
        and first_run['candidate'] < first_run['source']
        and first_run['source'] % 3 == 0
        and valuation(first_run['source'] + 1, 2) == 8
        and source_word == first_run['source_word'] == '1' * 8
        and candidate_word == first_run['candidate_word']
        and max(source_path) == max(candidate_path) == root == 124658
        and source_path[-1] == candidate_path[-1] == root
        and len(vertices) == first_run['closure_size'] == 209
        and len(candidate_word) == 30
        and count == 22
        and carry == 73051183025
        and 3**count * first_run['candidate'] + carry
        == 2 ** len(candidate_word) * root,
    )

    control = data['pd_ancestor']
    time, root = control['source_time'], control['endpoint']
    depth = valuation(root + 1, 2)
    suffix = source_to_one[time:]
    checker.check(
        'pd ancestor: actual source endpoint and entire-future pd premise',
        source_to_one[0] == control['source'] == 63
        and source_to_one[time] == root == 319
        and depth == 6
        and full_score_to_one(suffix) == 3 * depth,
    )
    ceiling = 2 ** control['good_gap'] * root
    vertices, successor = inverse_closure(root, ceiling)
    labels = {root: 3 * depth}
    for parent, child in successor.items():
        labels[parent] = max(3 * valuation(parent + 1, 2), labels[child] - 2)
    checker.check(
        'pd labels: exact recurrence on the complete specified inverse closure',
        set(labels) == vertices
        and shortcut(root) not in vertices
        and all(
            labels[z] == max(3 * valuation(z + 1, 2), labels[shortcut(z)] - 2)
            for z in vertices - {root}
        ),
    )
    print(f'  pd-labelled closure: {len(vertices)} vertices below {ceiling}')
    for gap, expected_seed, expected_score in (
        (control['good_gap'], control['good_seed'], 3),
        (control['bad_gap'], control['bad_seed'], 6),
    ):
        numerator = 2 ** (gap + 1) * root - 1
        candidate = numerator // 3
        word, states = orbit_word(candidate, gap + 1)
        expected_word = '1' + '0' * gap
        full_path = states + suffix[1:]
        checker.check(
            f'pd ancestor gap {gap}: exact quotient, word, score and original height',
            numerator % 3 == 0
            and candidate == expected_seed
            and candidate % 3 == 1
            and valuation(candidate + 1, 2) == 1
            and word == expected_word
            and states[-1] == root
            and max(states) == 2**gap * root
            and full_score_to_one(full_path) == labels[candidate] == expected_score
            and expected_score == max(3, 3 * depth - 2 * (gap + 1))
            and candidate > root > 63,
        )
    checker.check(
        'pd ancestor negative control: an integral shorter gap fails the pd threshold',
        2 * control['bad_gap'] < 3 * depth - 5
        and 2 * control['good_gap'] >= 3 * depth - 5
        and labels[control['bad_seed']] > 3 * valuation(control['bad_seed'] + 1, 2),
    )

    resets = decreases = 0
    reset_ok = True
    # This grid checks the arithmetic classification conditional on pd at the
    # root. It does not assert that every root on the grid is pd.
    for root in range(5, 1001, 4):
        for run in range(8):
            if (root + 1) % 3**run:
                continue
            intermediate = 2**run * ((root + 1) // 3**run) - 1
            for gap in range(1, 16):
                if 2 * gap < 3 * run - 2:
                    continue
                numerator = 2 ** (gap + 1) * intermediate - 1
                if numerator % 3:
                    continue
                candidate = numerator // 3
                word = '1' + '0' * gap + '1' * run
                actual, states = orbit_word(candidate, len(word))
                count, carry = word_data(word)
                resets += 1
                decreases += candidate < root
                reset_ok &= (
                    actual == word
                    and states[-1] == root
                    and valuation(candidate + 1, 2) == 1
                    and 3**count * candidate + carry == 2 ** len(word) * root
                    and (candidate < root) == (run == gap == 1)
                    and candidate != root
                )
    checker.check(
        'pd reset classification: complete finite grid, branches and strict signs',
        reset_ok and resets == 1837 and decreases == 27,
    )
    print(f'  integral pd-reset candidates: {resets}, decreasing {decreases}')

    controls_ok = True
    for exponent in data['missed_reset_exponents']:
        root = (2**exponent - 1) // 3
        candidate = (8 * root - 5) // 9
        word, states = orbit_word(candidate, 3)
        _, tail = orbit_word(root, exponent)
        controls_ok &= (
            exponent >= 8
            and exponent % 18 == 8
            and root % 9 == 4
            and valuation(root + 1, 2) == 1
            and 0 < candidate < root
            and word == '110'
            and states[-1] == root
            and tail[1] == 2 ** (exponent - 1)
            and tail[-1] == 1
            and full_score_to_one(tail) == 3
            and valuation(candidate + 1, 2) == 2
            and full_score_to_one(states + tail[1:]) == 6
            and root % 3 == 1
            and states[1] > root
            and states[2] == 2 * root
        )
    checker.check(
        'monotone reset failure: actual unbounded-family controls and all-future pd',
        controls_ok and data['missed_reset_exponents'] == [8, 26, 44],
    )
    checker.check(
        'reset witness pin: 75 reaches 85 through the larger pd anchor 113',
        orbit_word(75, 3) == ('110', [75, 113, 170, 85]),
    )

    pump_ok = True
    for root in range(5, 1001, 4):
        budget = valuation(root + 7, 3) // 2
        for rounds in range(budget + 2):
            numerator = 8**rounds * (root + 7) - 7 * 9**rounds
            integral = numerator % 9**rounds == 0
            pump_ok &= integral == (rounds <= budget)
            if integral:
                candidate = numerator // 9**rounds
                word, states = orbit_word(candidate, 3 * rounds)
                pump_ok &= (
                    candidate > 0 and word == '101' * rounds and states[-1] == root
                )
    checker.check(
        'decreasing reset budget: all allowed powers and first failed guard on the grid',
        pump_ok,
    )


def main() -> int:
    """Execute every declared check and propagate any failure through the exit code."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    data = json.loads((Path(__file__).parent / 'assets' / 'witnesses.json').read_text())
    join = data['greedy_join']
    source_states = check_join(checker, '63/27', join)
    checker.check(
        '63/27: original-source height and early seed change',
        join['source'] == 63
        and join['candidate'] == 27
        and join['endpoint'] == 911
        and len(join['source_word']) == 39
        and len(join['candidate_word']) == 41
        and min(source_states) == 63
        and valuation(64, 2) == 6
        and join['source_word'][:3] != join['candidate_word'][:3],
    )
    vertices = data['greedy_invariant']
    errors = invariant_errors(vertices, 63, 911)
    checker.check(
        'finite invariant: full terminal coverage, closure, exclusion',
        not errors,
        str(errors),
    )
    # A missing successful state must be detected; the proof is not a set-size pin.
    checker.check(
        'invariant negative control rejects removal of the successful state 1',
        bool(invariant_errors([y for y in vertices if y != 1], 63, 911)),
    )
    cycle_word, cycle_states = orbit_word(63, data['source_to_one_length'])
    checker.check(
        '63 is pd against its entire terminating future, not H1',
        cycle_word == data['source_to_one_word']
        and cycle_states[-1] == 1
        and all(
            3 * valuation(x + 1, 2) - 2 * k <= 18 for k, x in enumerate(cycle_states)
        )
        and shortcut(1) == 2
        and shortcut(2) == 1,
    )

    instances = data['phase_instances']
    checker.check(
        'phase fixtures cover exactly precisions 1..4 and depths 2,7',
        [(item['precision'], item['depth']) for item in instances]
        == list(product(range(1, 5), (2, 7))),
    )
    for item in instances:
        r, d = item['precision'], item['depth']
        seed, endpoint = item['source'], item['endpoint']
        lower, upper = item['lower'], item['upper']
        candidate, extra = item['candidate'], item['extra_ones']
        j0, j1 = item['j0'], item['j1']
        word = '1' * (extra + 1) + '0' * (2 * j1)
        actual_word, states = orbit_word(candidate, len(word))
        lower_word, lower_states = orbit_word(lower, 1 + 2 * j0)
        upper_word, upper_states = orbit_word(upper, 1 + 2 * j1)
        checker.check(
            f'phase r={r}, d={d}: actual same-source paths and original descent',
            item == phase_instance(r, d)
            and seed % 3 == 0
            and valuation(seed + 1, 2) == d
            and shortcut(seed) == endpoint > seed
            and actual_word == word
            and states[-1] == endpoint
            and lower_word == '1' + '0' * (2 * j0)
            and upper_word == '1' + '0' * (2 * j1)
            and lower_states[-1] == upper_states[-1] == endpoint
            and 0 < candidate < seed,
        )
        numer = 2**r * (lower + 1)
        checker.check(
            f'phase r={r}, d={d}: protected horizon and failed next guard',
            0 <= j0 < 3**r
            and j1 == j0 + 3**r
            and valuation(upper - lower, 3) == r
            and valuation(lower + 1, 3) == r
            and valuation(upper + 1, 3) >= extra > r
            and numer % 3**r == 0
            and numer // 3**r - 1 >= seed
            and (2 ** (r + 1) * (lower + 1)) % 3 ** (r + 1) != 0,
        )

    tested = 0
    integral = 0
    transport_ok = True
    for r in range(5):
        for length in range(7):
            for bits in product('01', repeat=length):
                word = ''.join(bits)
                count, carry = word_data(word)
                if count > r:
                    continue
                for lower in range(1, 13):
                    tested += 1
                    upper = lower + 3**r
                    lo_num, hi_num = (
                        2**length * lower - carry,
                        2**length * upper - carry,
                    )
                    divisor = 3**count
                    transport_ok &= (lo_num % divisor == 0) == (hi_num % divisor == 0)
                    if hi_num % divisor:
                        continue
                    integral += 1
                    lo_seed, hi_seed = lo_num // divisor, hi_num // divisor
                    lo_word, lo_states = orbit_word(lo_seed, length)
                    hi_word, hi_states = orbit_word(hi_seed, length)
                    transport_ok &= (
                        0 < lo_seed < hi_seed
                        and hi_seed - lo_seed == 2**length * 3 ** (r - count)
                        and lo_word == hi_word == word
                        and lo_states[-1] == lower
                        and hi_states[-1] == upper
                    )
    expected = 12 * sum(
        sum(comb(length, count) for count in range(min(r, length) + 1))
        for r in range(5)
        for length in range(7)
    )
    checker.check(
        'finite transport: complete specified grid and actual branches',
        transport_ok and tested == expected,
    )
    print(f'  finite transport: {tested} inputs, {integral} integral word pairs')

    source_height = max(source_states)
    closure, _ = inverse_closure(911, source_height)
    checker.check(
        'complete source-height closure recovers 27 at 911',
        27 in closure and source_height == data['greedy_source_height'],
    )
    previous: set[int] = set()
    height = 0
    nested = True
    for endpoint in source_states:
        height = max(height, endpoint)
        current, _ = inverse_closure(endpoint, height)
        nested &= previous <= current and 63 in current
        previous = current
    checker.check('63 source closures are nested at every time through 39', nested)
    height_control = data['height_join']
    check_join(checker, '19875/16543', height_control)
    _, candidate_states = orbit_word(16543, 15)
    first, _ = inverse_closure(29813, 29813)
    second, _ = inverse_closure(44720, 44720)
    larger, _ = inverse_closure(29813, max(candidate_states))
    checker.check(
        'early height ceilings: complete closures and actual overshoot',
        first == {19875, 29813}
        and second == {19875, 29813, 39750, 44720}
        and max(candidate_states) == 477008
        and 16543 in larger,
    )
    new_data = json.loads(
        (Path(__file__).parent / 'assets' / 'boundary_pd.json').read_text()
    )
    check_boundary_and_pd(checker, new_data, cycle_states)
    return_data = json.loads(
        (Path(__file__).parent / 'assets' / 'pd_returns.json').read_text()
    )
    check_pd_returns(checker, return_data)
    shadow_data = json.loads(
        (Path(__file__).parent / 'assets' / 'shadowing.json').read_text()
    )
    check_shadowing(checker, shadow_data, bounded_score)
    relative_data = json.loads(
        (Path(__file__).parent / 'assets' / 'relative_carry.json').read_text()
    )
    check_relative_carry(checker, relative_data, bounded_score)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
