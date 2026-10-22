"""Exact finite controls for ternary retraction and integer parity edits.

Called by the owning main.py with assets/shadowing.json. All arithmetic is
integral or Fraction arithmetic; checks cover the declared finite grids and
the complete finite certificate for the all-time edit cost at seed 27.
Universal retraction, edit horizons and sparse-coupling implications are
proved in the neighboring prose, not inferred from these finite samples.
"""

from __future__ import annotations

from collections.abc import Callable
from fractions import Fraction
from itertools import pairwise, product

from tools import Checker


def step(value: int) -> int:
    """Take an actual positive integer shortcut step."""
    return (3 * value + 1) // 2 if value % 2 else value // 2


def binary_order(value: int) -> int:
    """Return v2 of a nonzero integer, with both signs allowed."""
    if value == 0:
        raise ValueError('zero has no finite binary order')
    value = abs(value)
    return (value & -value).bit_length() - 1


def rank(value: Fraction) -> int:
    """Check the positive ternary-denominator domain and return its rank."""
    if value <= 0:
        raise ValueError('positive rational required')
    denominator = value.denominator
    exponent = 0
    while denominator % 3 == 0:
        denominator //= 3
        exponent += 1
    if denominator != 1:
        raise ValueError('denominator is not a power of three')
    return exponent


def rational_step(value: Fraction) -> Fraction:
    """Use parity of the reduced numerator, never a rounded state."""
    return (3 * value + 1) / 2 if value.numerator % 2 else value / 2


def first_integer(value: Fraction) -> tuple[int, list[Fraction], str]:
    """Follow the exact rank-decreasing operation to its first integer."""
    exponent = rank(value)
    states = [value]
    letters = []
    while exponent:
        bit = value.numerator % 2
        successor = rational_step(value)
        next_rank = rank(successor)
        if next_rank != exponent - bit:
            raise RuntimeError('ternary denominator-rank law failed')
        letters.append(str(bit))
        value, exponent = successor, next_rank
        states.append(value)
    return int(value), states, ''.join(letters)


def word(seed: int, length: int) -> tuple[str, list[int]]:
    """Evaluate actual integer parities and both endpoint states."""
    states = [seed]
    letters = []
    for _ in range(length):
        letters.append(str(states[-1] % 2))
        states.append(step(states[-1]))
    return ''.join(letters), states


def horizon(seed_bound: int, edits: int) -> int:
    """Evaluate the exact finite integer horizon on the small tested domain."""
    time = 0
    for _ in range(edits):
        numerator = 3**time * (seed_bound + 1)
        denominator = 2**time
        ceiling = (numerator + denominator - 1) // denominator
        time += (ceiling - 1).bit_length()
    return time


def replay_alignment(source: int, candidate: int, alignment: str) -> dict:
    """Replay every actual move and retain the first equal-state pair."""
    u, v = source, candidate
    source_letters, candidate_letters = [], []
    cost = 0
    meeting = [0, 0, u] if u == v else None
    for operation in alignment:
        a, b = u % 2, v % 2
        error = v - u
        old_u = u
        if operation == 'M' and a != b:
            raise ValueError('a match has unequal actual parities')
        if operation == 'S' and a == b:
            raise ValueError('a substitution has equal actual parities')
        if operation not in 'MSDI':
            raise ValueError('unknown alignment operation')
        if operation in 'MSD':
            source_letters.append(str(a))
            u = step(u)
        if operation in 'MSI':
            candidate_letters.append(str(b))
            v = step(v)
        if operation in 'MS':
            expected = 3**b * error + (3**b - 3**a) * old_u + b - a
        elif operation == 'D':
            expected = 2 * error + (2 - 3**a) * old_u - a
        else:
            expected = 3**b * error + (3**b - 2) * old_u + b
        if 2 * (v - u) != expected:
            raise RuntimeError('literal signed error update failed')
        cost += operation != 'M'
        if meeting is None and u == v:
            meeting = [len(source_letters), len(candidate_letters), u]
    return {
        'source_word': ''.join(source_letters),
        'candidate_word': ''.join(candidate_letters),
        'endpoint_pair': [u, v],
        'edits': cost,
        'first_meeting': meeting,
    }


def edit_tree(source: int, candidate: int, budget: int) -> tuple:
    """Enumerate every allowed match-block length followed by one edit."""
    stack = [(source, candidate, 0, 0, 0)]
    nodes = 0
    terminal_nodes = 0
    terminals = set()
    bounds = [horizon(source, cost) for cost in range(budget + 1)]
    valid = True
    while stack:
        u, v, i, j, cost = stack.pop()
        nodes += 1
        valid &= max(i, j) <= bounds[cost]
        valid &= word(source, i)[1][-1] == u
        valid &= word(candidate, j)[1][-1] == v
        if u == v:
            terminal_nodes += 1
            terminals.add((i, j, cost, u))
            continue
        if cost == budget:
            continue
        matches = binary_order(u - v)
        x, y = u, v
        for length in range(matches + 1):
            valid &= (x % 2 == y % 2) == (length < matches)
            stack.append((step(x), y, i + length + 1, j + length, cost + 1))
            stack.append((x, step(y), i + length, j + length + 1, cost + 1))
            if x % 2 != y % 2:
                stack.append(
                    (step(x), step(y), i + length + 1, j + length + 1, cost + 1)
                )
            x, y = step(x), step(y)
    return valid, nodes, terminal_nodes, terminals


def elementary_tree(source: int, candidate: int, budget: int) -> set:
    """Independent one-step alignment enumeration, with no match-block jumps."""
    stack = [(source, candidate, 0, 0, 0)]
    seen = set()
    terminals = set()
    while stack:
        u, v, i, j, cost = stack.pop()
        if (i, j, cost) in seen:
            continue
        seen.add((i, j, cost))
        if u == v:
            terminals.add((i, j, cost, u))
            continue
        if cost == budget:
            continue
        stack.append((step(u), v, i + 1, j, cost + 1))
        stack.append((u, step(v), i, j + 1, cost + 1))
        stack.append((step(u), step(v), i + 1, j + 1, cost + int(u % 2 != v % 2)))
    return terminals


def potential_errors(
    source_states: list[int], candidate_states: list[int], labels: list
) -> list[str]:
    """Check all three directed edge inequalities and every diagonal label."""
    errors = []
    source_index = {value: i for i, value in enumerate(source_states)}
    candidate_index = {value: i for i, value in enumerate(candidate_states)}
    if len(labels) != len(source_states) or any(
        len(row) != len(candidate_states) for row in labels
    ):
        return ['label rectangle has the wrong shape']
    if any(type(label) is not int or label < 0 for row in labels for label in row):
        return ['labels are not nonnegative integers']
    for i, u in enumerate(source_states):
        for j, v in enumerate(candidate_states):
            label = labels[i][j]
            if u == v and label != 0:
                errors.append(f'diagonal {u}')
            edges = [
                (step(u), v, 1),
                (u, step(v), 1),
                (step(u), step(v), int(u % 2 != v % 2)),
            ]
            for x, y, cost in edges:
                if x not in source_index or y not in candidate_index:
                    errors.append('actual successor absent from product graph')
                    continue
                target = labels[source_index[x]][candidate_index[y]]
                if label > cost + target:
                    errors.append(f'edge ({u},{v})->({x},{y})')
    return errors


def check_shadowing(
    checker: Checker, data: dict, bounded_score: Callable[[int], int]
) -> None:
    """Check the complete declared grids, witnesses and finite graph certificate."""
    domain = data['rational_grid']
    checker.check(
        'rational grid: stated domain',
        domain == {'numerator_max': 64, 'denominator_rank_max': 4},
    )
    rank_ok = retraction_ok = True
    rational_cases = 0
    for exponent in range(5):
        for numerator in range(1, 65):
            if exponent and numerator % 3 == 0:
                continue
            value = Fraction(numerator, 3**exponent)
            endpoint, path, letters = first_integer(value)
            rational_cases += 1
            rank_ok &= letters.count('1') == exponent and endpoint > 0
            rank_ok &= all(u.denominator > 1 for u in path[:-1])
            for u, v in pairwise(path):
                rank_ok &= rational_step(u) == v
                retraction_ok &= first_integer(u)[0] == first_integer(v)[0] == endpoint
    checker.check(
        'rational grid: exact ranks, positivity and first integer',
        rank_ok and rational_cases == 236,
    )
    checker.check('rational grid: retraction on every forward edge', retraction_ok)
    for item in data['rational_words']:
        seed = Fraction(*item['seed'])
        endpoint, states, letters = first_integer(seed)
        checker.check(
            f'rational witness {seed}: literal first-integer path',
            letters == item['word']
            and endpoint == item['first_integer']
            and all(u.denominator > 1 for u in states[:-1]),
        )

    checker.check(
        'rational inverse grid: stated domain',
        data['inverse_grid'] == {'endpoint_max': 16, 'length_max': 6},
    )
    inverse_ok = True
    inverse_cases = 0
    positive_cases = 0
    for endpoint in range(1, 17):
        for length in range(7):
            for bits in product((0, 1), repeat=length):
                inverse_cases += 1
                value = Fraction(endpoint)
                anchor = endpoint
                for bit in bits:
                    parent = (2 * value - 1) / 3 if bit else 2 * value
                    if parent <= 0:
                        break
                    inverse_ok &= parent.numerator % 2 == bit
                    inverse_ok &= rational_step(parent) == value
                    before, after = rank(value), rank(parent)
                    if before:
                        inverse_ok &= after == before + bit
                    else:
                        inverse_ok &= after == int(bit == 1 and int(value) % 3 != 2)
                    if after:
                        inverse_ok &= first_integer(parent)[0] == anchor
                    else:
                        anchor = int(parent)
                    value = parent
                else:
                    positive_cases += 1
    checker.check(
        'rational inverse grid: positive branches and unchanged attachment',
        inverse_ok and inverse_cases == 2032,
    )
    print(
        f'  rational inverse controls: {inverse_cases} words, {positive_cases} positive paths'
    )

    depths = data['rounding_depths']
    checker.check(
        'rounding family: stated depth parameters', depths == [5, 11, 17, 23, 29, 35]
    )
    family_ok = True
    for depth in depths:
        x = 2**depth - 1
        rounded = (2 * x + 1) // 3
        candidate = (8 * x - 5) // 9
        source_word, _ = word(x, depth)
        rounded_word, rounded_states = word(rounded, depth + 2)
        candidate_word, candidate_states = word(candidate, depth)
        family_ok &= (
            x % 9 == 4
            and 0 < rounded < candidate < x
            and step(rounded) == 2**depth
            and rounded_states[-1] == 2
            and x not in rounded_states
            and source_word == '1' * depth
            and rounded_word[:depth] == '1' + '0' * (depth - 1)
            and candidate_word == '110' + '1' * (depth - 3)
            and candidate_states[3] == x
            and 9 * candidate + 5 == 8 * x
            and bounded_score(x) == 3 * depth
            and bounded_score(candidate) == 3 * depth - 6
            and bounded_score(rounded) == 3
        )
    checker.check(
        'rounding family: full-future labels, discarded endpoint and actual alternative',
        family_ok,
    )

    match_ok = True
    match_cases = 0
    checker.check('integer match grid: stated domain', data['match_grid_maximum'] == 64)
    for u in range(2, 65):
        for v in range(1, u):
            matches = binary_order(u - v)
            x, y = u, v
            for position in range(matches + 1):
                match_ok &= x != y and (x % 2 == y % 2) == (position < matches)
                if position < matches:
                    match_ok &= (
                        binary_order(step(x) - step(y)) == matches - position - 1
                    )
                x, y = step(x), step(y)
            match_cases += 1
    checker.check(
        'integer pairs: exact match length and first forced mismatch',
        match_ok and match_cases == 2016,
    )
    for item in data['horizon_controls']:
        computed = [horizon(item['source'], r) for r in range(len(item['values']))]
        checker.check(
            f'integer horizon at {item["source"]}', computed == item['values']
        )
    for item in data['alignment_controls']:
        result = replay_alignment(item['source'], item['candidate'], item['alignment'])
        checker.check(
            f'actual edit alignment {item["source"]}/{item["candidate"]} at {len(item["source_word"])}',
            0 < item['candidate'] < item['source']
            and result['source_word'] == item['source_word']
            and result['candidate_word'] == item['candidate_word']
            and result['endpoint_pair'][0] == result['endpoint_pair'][1]
            and result['first_meeting'] == item['first_meeting'],
        )
    later = data['alignment_controls'][2]
    later_result = replay_alignment(
        later['source'], later['candidate'], later['alignment']
    )
    checker.check(
        'appended common tail: first-meeting horizon is not a bound on later joined words',
        later_result['edits'] == 3
        and len(later_result['candidate_word']) == 33
        and horizon(63, 3) == 32
        and max(later_result['first_meeting'][:2]) < 32,
    )

    grid = data['pair_grid']
    checker.check(
        'complete edit-tree grid: stated domain',
        grid
        == {'maximum_seed': 12, 'edit_budget': 2, 'nodes': 1550, 'terminal_nodes': 134},
    )
    tree_ok = True
    nodes = terminals = 0
    for source in range(2, 13):
        for candidate in range(1, source):
            valid, count, terminal_count, terminal_set = edit_tree(source, candidate, 2)
            tree_ok &= valid and terminal_set == elementary_tree(source, candidate, 2)
            nodes += count
            terminals += terminal_count
    checker.check(
        'complete edit trees: all block choices, actual states and independent one-step coverage',
        tree_ok and nodes == 1550 and terminals == 134,
    )

    certificate = data['all_time_edit_certificate']
    checker.check(
        'all-time edit certificate: original source and complete lower-seed domain',
        certificate['source'] == 27
        and certificate['candidate_seeds'] == list(range(1, 27))
        and set(certificate['words_to_one']) == {str(n) for n in range(1, 28)}
        and certificate['minimum_cost'] == 23,
    )
    source_states = set()
    candidate_states = {1, 2}
    orbit_ok = True
    for seed in range(1, 28):
        literal = certificate['words_to_one'][str(seed)]
        actual, states = word(seed, len(literal))
        orbit_ok &= (
            actual == literal and states[-1] == 1 and step(1) == 2 and step(2) == 1
        )
        if seed == 27:
            source_states.update(states)
        else:
            candidate_states.update(states)
    source_states.add(2)
    a, b = certificate['source_states'], certificate['candidate_states']
    checker.check(
        'all-time edit certificate: literal closed futures cover every positive time',
        orbit_ok
        and a == sorted(source_states)
        and b == sorted(candidate_states)
        and len(a) == 71
        and len(b) == 34,
    )
    labels = certificate['lower_labels']
    errors = potential_errors(a, b, labels)
    checker.check(
        'all-time edit certificate: every diagonal and all 7242 directed inequalities',
        not errors,
        str(errors[:3]),
    )
    ai, bi = {x: i for i, x in enumerate(a)}, {x: i for i, x in enumerate(b)}
    checker.check(
        'all-time edit certificate: every smaller seed has lower bound 23',
        all(labels[ai[27]][bi[m]] >= 23 for m in range(1, 27)),
    )
    witness = certificate['upper_witness']
    result = replay_alignment(27, witness['candidate'], witness['alignment'])
    checker.check(
        'all-time edit certificate: actual 23-edit upper witness with original smaller seed',
        witness['candidate'] == 1
        and result['edits'] == 23
        and result['source_word'] == witness['source_word']
        and result['candidate_word'] == witness['candidate_word']
        and result['endpoint_pair'] == [2, 2]
        and witness['endpoint'] == 2,
    )
    changed = [row[:] for row in labels]
    changed[ai[27]][bi[1]] += 1
    checker.check(
        'all-time edit certificate: raised initial label fails the actual edge guard',
        bool(potential_errors(a, b, changed)),
    )
    print(
        f'  edit controls: {nodes} tree nodes, {terminals} terminal nodes; 2414 certificate vertices'
    )
