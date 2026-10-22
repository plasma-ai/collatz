"""Exact finite controls for nonperiodic affine carry returns.

Run from the repository root with uv run --no-sync python and this path.
Uses exact stdlib integers and fractions plus tools.Checker; writes nothing.
Default and --quick cover the same domain and normally finish in seconds.
Checks the original coded word, degree-one through degree-three monomial
codes, the uniform varying-degree alternative, all ordered quadratic
carry differences on the retained levels,
positive finite completions with whole-future pd certificates, actual
multi-interval identities and nonresonance, and all 40 inherited positive,
signed and halo controls. The written proof supplies the infinite statements.
No divergent orbit, DEEP supplier, bounded Boolean degree of an orbit,
source constant or independent verification is computationally certified.
"""

from __future__ import annotations

import json
from itertools import combinations
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
TILES = ('11101110', '11110110')


def carry(word: str) -> int:
    """Compose literal branches without consulting an orbit endpoint."""
    value = 0
    for i, bit in enumerate(word):
        value = 3 * value + (1 << i) if bit == '1' else value
    return value


def step(value: int) -> int:
    """The actual positive shortcut branch."""
    return (3 * value + 1) // 2 if value % 2 else value // 2


def depth(value: int) -> int:
    """The input successor is positive."""
    successor = value + 1
    return (successor & -successor).bit_length() - 1


def monomials(h: int, degree: int) -> list[tuple[int, ...]]:
    """Degree first, then lexicographic order; coordinates are zero based."""
    return [
        subset
        for d in range(1, min(h, degree) + 1)
        for subset in combinations(range(h), d)
    ]


def code(index: int, degree: int) -> str:
    """Include singleton bits so a complete label determines its index."""
    label = bin(index)[2:]
    return ''.join(
        str(int(all(label[t] == '1' for t in subset)))
        for subset in monomials(len(label), degree)
    )


def parameters(
    h: int, degree: int, original: bool = False
) -> tuple[int, int, int, int]:
    """Return code length, marker increment, physical length and odd count."""
    length = h if original else len(monomials(h, degree))
    increment = 0
    weight = 7 * length + 18
    physical = (3**weight).bit_length() - 1
    if not original and 3 ** (4 * weight) < 1 << (4 * physical + 1):
        increment = 1
        weight += 1
        physical = (3**weight).bit_length() - 1
    return length, increment, physical, weight


def block(index: int, degree: int = 1, original: bool = False) -> str:
    """Reconstruct the full prescribed block from its mathematical inputs."""
    label = bin(index)[2:] if original else code(index, degree)
    length, increment, physical, _ = parameters(index.bit_length(), degree, original)
    marker = length + 6 + increment
    padding = TILES[0] * 2 + ''.join(TILES[int(bit)] for bit in label)
    return padding + '1' * marker + '0' * (physical - len(padding) - marker)


def word_prefix(
    count: int, degree: int, original: bool = False
) -> tuple[str, list[int]]:
    """Retain every complete block boundary, including the final endpoint."""
    words = [block(j, degree, original) for j in range(1, count + 1)]
    starts = [0]
    for word in words:
        starts.append(starts[-1] + len(word))
    return ''.join(words), starts


def finite_pd(word: str, starts: list[int]) -> bool:
    """All suffix scores of a word ending in zero; no finite-tail shortcut."""
    depths = [0] * (len(word) + 1)
    suffix = -2 * len(word)
    selected = set(starts[:-1])
    good = True
    for i in range(len(word) - 1, -1, -1):
        depths[i] = depths[i + 1] + 1 if word[i] == '1' else 0
        suffix = max(suffix, 3 * depths[i] - 2 * i)
        if i in selected:
            good &= depths[i] == 3 and suffix == 9 - 2 * i
    return good


def forbidden_free_maximum(word: str) -> int:
    """Check every factor for the 00/111 obstruction by a sliding endpoint."""
    left = best = 0
    for i in range(len(word)):
        if word[max(0, i - 1) : i + 1] == '00':
            left = max(left, i)
        if word[max(0, i - 2) : i + 1] == '111':
            left = max(left, i - 1)
        best = max(best, i - left + 1)
    return best


def actual_values(
    seed: int, word: str, positions: list[int]
) -> tuple[bool, dict[int, int]]:
    """Run actual branches, retaining only the requested values to bound memory."""
    wanted = set(positions)
    values = {}
    value, good = seed, seed > 0
    for time, bit in enumerate(word):
        if time in wanted:
            values[time] = value
        good &= value % 2 == int(bit) and value > 0
        value = step(value)
    if len(word) in wanted:
        values[len(word)] = value
    return good and value > 0, values


def completion(
    word: str, starts: list[int], extra: list[int] | None = None
) -> tuple[int, dict[int, int], bool]:
    """L829's exact positive completion, with its whole-tail endpoint inequality."""
    length, weight = len(word), word.count('1')
    padding, modulus = 3 * weight, 1 << (length + 3 * weight)
    seed = -carry(word) * pow(3**weight, -1, modulus) % modulus
    good, values = actual_values(
        seed, word + '0' * padding, [*starts, *(extra or []), length + padding]
    )
    terminal = values[length + padding]
    good &= (
        0 < seed < modulus
        and 1 <= terminal <= 3**weight
        and (terminal + 1) ** 3 < 1 << (2 * padding)
        and finite_pd(word, starts)
        and all(depth(values[t]) == 3 for t in starts[:-1])
    )
    return seed, values, good


def cube_data(h: int, degree: int) -> tuple[list[int], list[int], int, int, int, int]:
    """The actual interval indices, signs, common span, A, K and predicted carry."""
    length, _, physical, weight = parameters(h, degree)
    span = 1 << (h - degree - 1)
    indices = [(1 << (h - 1)) + s * span for s in range(1 << degree)]
    signs = [(-1) ** (degree - s.bit_count()) for s in range(1 << degree)]
    selected = tuple(range(1, degree + 1))
    coordinate = monomials(h, degree).index(selected)
    if coordinate >= length:
        raise ValueError('selected monomial is not in the code')
    delta_carry = -(1 << (19 + 8 * coordinate)) * 3 ** (weight - 16 - 6 * coordinate)
    return indices, signs, span, physical, weight, delta_carry


def return_identity(
    tracks: list[list[int]],
    signs: list[int],
    physical: int,
    weight: int,
    delta_carry: int,
) -> tuple[bool, bool, int]:
    """Compare actual values with both the per-block and telescoped equations."""
    span = len(tracks[0]) - 1
    p, q = 3**weight, 1 << physical
    delta = q - p
    combinations_ = [
        sum(a * track[i] for a, track in zip(signs, tracks, strict=True))
        for i in range(span + 1)
    ]
    residues = [delta * value - delta_carry for value in combinations_]
    good = (
        all(
            q * combinations_[i + 1] == p * combinations_[i] + delta_carry
            for i in range(span)
        )
        and all(q * residues[i + 1] == p * residues[i] for i in range(span))
        and q**span * residues[-1] == p**span * residues[0]
        and residues[0] % (q**span) == 0
    )
    if residues[0]:
        ceiling = abs(delta) * sum(abs(a) for a in signs) * max(
            track[0] for track in tracks
        ) + abs(delta_carry)
        good &= q**span <= abs(residues[0]) <= ceiling
    return good, residues[0] != 0, residues[0]


def check_original(checks: Checker, cases: dict) -> None:
    """The unchanged linear code has a constant nonperiodic carry translation."""
    good = nonzero = seeds = actual = True
    pins = []
    for h in cases['original_levels']:
        q = 1 << (h - 2)
        first = 2 * q
        _, _, a, k = parameters(h, 1, True)
        delta, translated = (1 << a) - 3**k, -(1 << 27) * 3 ** (7 * h - 4)
        good &= all(
            carry(block(first + q + i, original=True))
            - carry(block(first + i, original=True))
            == translated
            for i in range(q)
        )
        nonzero &= gcd(delta, translated) == 1 and abs(delta) > 1
        exponent = (q - 1) * a - 3 * q
        pins.append([h, a, k, exponent])
        if h in cases['original_completions']:
            word, starts = word_prefix(4 * q - 1, 1, True)
            seed, values, valid = completion(word, starts)
            tracks = [
                [values[starts[j - 1 + i]] for i in range(q + 1)]
                for j in (first, first + q)
            ]
            identity, nonresonant, residue = return_identity(
                tracks, [-1, 1], a, k, translated
            )
            actual &= (
                valid
                and identity
                and nonresonant
                and (residue - 1) % (1 << (q * a)) != 0
            )
            seeds &= seed + 5 > (1 << exponent) if exponent >= 0 else seed + 5 > 0
    checks.check(
        'all original dyadic levels have the predicted constant carry difference', good
    )
    checks.check(
        'their exact source shifts forbid an integral affine resonance', nonzero
    )
    checks.check(
        'the finite-seed exponent table agrees with the retained formula inputs',
        pins == cases['original_table'],
    )
    checks.check(
        'original positive completions retain actual nonzero returns and all-future pd',
        actual,
    )
    checks.check('every original completion obeys the fixed-seed lower bound', seeds)


def check_codes(checks: Checker, cases: dict) -> None:
    """Check word data, exact degree derivatives and all quadratic difference pairs."""
    profiles = shapes = additions = derivatives = nonzero = True
    count = 0
    for degree in cases['degrees']:
        word, starts = word_prefix(cases['profile_blocks'], degree)
        profiles &= finite_pd(word, starts) and forbidden_free_maximum(word) < 24
        for j in range(1, cases['profile_blocks'] + 1):
            body = block(j, degree)
            length, increment, a, k = parameters(j.bit_length(), degree)
            shapes &= (
                len(body) == a
                and body.count('1') == k
                and len(body) - len(body.rstrip('0')) >= 8
                and 1 << a < 3**k < 1 << (a + 1)
                and 3 ** (4 * k) >= 1 << (4 * a + 1)
                and body[16 : 16 + 8 * length]
                == ''.join(TILES[int(bit)] for bit in code(j, degree))
                and '1' * (length + 6 + increment) + '0' in body
            )
            multiplier = 1
            for i, bit in enumerate(body, 1):
                multiplier *= 3 ** int(bit)
                shapes &= multiplier >= 1 << i
            additions &= 0 < carry(body) < 4 * (1 << a)
        for h in range(degree + 1, cases['cube_max_level'] + 1):
            indices, signs, span, a, k, translated = cube_data(h, degree)
            for i in range(span):
                observed = sum(
                    sign * carry(block(j + i, degree))
                    for sign, j in zip(signs, indices, strict=True)
                )
                derivatives &= observed == translated
                count += 1
            nonzero &= (
                gcd((1 << a) - 3**k, translated) == 1 and abs((1 << a) - 3**k) > 1
            )
    checks.check(
        'all monomial profiles have shallow pd and the complete forbidden-factor fence',
        profiles,
    )
    checks.check(
        'all code blocks retain exact slope, drift, marker and prefix conditions',
        shapes,
    )
    checks.check(
        'every checked code block has positive affine additive term below four',
        additions,
    )
    checks.check(
        'all retained higher-difference arrays have their exact signed unit carry',
        derivatives and count == cases['cube_comparisons'],
    )
    checks.check(
        'every tested higher difference has a certified nonzero integer residual',
        nonzero,
    )

    sidon, pairs = True, 0
    for h in cases['sidon_levels']:
        seen = set()
        carries = [carry(block(j, 2)) for j in range(1 << (h - 1), 1 << h)]
        for a, c_a in enumerate(carries):
            for b, c_b in enumerate(carries):
                if a != b:
                    difference = c_b - c_a
                    sidon &= difference not in seen
                    seen.add(difference)
                    pairs += 1
    checks.check(
        'every ordered quadratic carry difference in the declared levels is unique',
        sidon and pairs == cases['sidon_pairs'],
    )
    old = [carry(block(j, original=True)) for j in range(4, 8)]
    checks.check(
        'dropping the quadratic coordinates breaks the pair-difference guard',
        old[2] - old[0] == old[3] - old[1],
    )


def check_completions(checks: Checker, cases: dict) -> None:
    """Test actual simultaneous intervals and the bound on one fixed initial seed."""
    actual = certificates = seeds = heights = True
    checkpoint_count = 0
    for degree, h in cases['code_completions']:
        word, starts = word_prefix((1 << h) - 1, degree)
        seed, values, valid = completion(word, starts)
        indices, signs, span, a, k, translated = cube_data(h, degree)
        tracks = [[values[starts[j - 1 + i]] for i in range(span + 1)] for j in indices]
        identity, nonresonant, residue = return_identity(
            tracks, signs, a, k, translated
        )
        actual &= valid and identity and nonresonant
        certificates &= (residue - 1) % (1 << (span * a)) != 0
        exponent = (span - 1) * a - indices[-1] - degree
        seeds &= seed + 5 > (1 << exponent) if exponent >= 0 else seed + 5 > 0
        heights &= all(
            values[t] + 4 <= (1 << j) * (seed + 4) for j, t in enumerate(starts[:-1])
        )
        checkpoint_count += len(starts) - 1
    checks.check(
        'all coded completions have actual positive branches, common returns and whole-tail pd',
        actual and checkpoint_count == cases['completion_checkpoints'],
    )
    checks.check(
        'changing the source carry by one destroys each divisibility certificate',
        certificates,
    )
    checks.check(
        'each coded finite completion satisfies its one-seed lower bound', seeds
    )
    checks.check(
        'the independent actual boundary values obey the elementary height envelope',
        heights,
    )


def mechanical(length: int, weight: int) -> str:
    """The canonical physical one-position convention."""
    positions = {i * length // weight for i in range(weight)}
    return ''.join(str(int(i in positions)) for i in range(length))


def check_variable_degree(checks: Checker, cases: dict) -> None:
    """Cover both sides of the uniform degree split, with actual mixed profiles."""
    uniform = source = padding = True
    levels = comparisons = 0
    for h in cases['variable_levels']:
        for degree in range(1, h + 1):
            length, _, a, k = parameters(h, degree)
            if degree <= h - 2:
                indices, signs, span, _, _, translated = cube_data(h, degree)
                exponent = (span - 1) * a - indices[-1] - degree
                uniform &= exponent >= (1 << (h + 1)) + 4 - h
                for i in range(span):
                    source &= (
                        sum(
                            sign * carry(block(j + i, degree))
                            for sign, j in zip(signs, indices, strict=True)
                        )
                        == translated
                    )
                    comparisons += 1
                source &= gcd((1 << a) - 3**k, translated) == 1
            else:
                body = block(1 << (h - 1), degree)
                padding &= body.startswith(
                    TILES[0] * 2 + TILES[1] + TILES[0] * (length - 1)
                )
                exponent = 8 * (length - 1) - (1 << (h - 1)) - 8
                uniform &= exponent >= 15 * (1 << (h - 1)) - 32
            uniform &= exponent >= (1 << (h + 1)) - h
            levels += 1
    checks.check(
        'every retained degree has the uniform seed-floor exponent',
        uniform and levels == cases['variable_degree_pairs'],
    )
    checks.check(
        'all proper-degree arrays retain the nonresonant carry source',
        source and comparisons == cases['variable_derivative_comparisons'],
    )
    checks.check(
        'both top degrees have the exact long literal padding replacement', padding
    )

    actual = lower = True
    checkpoints = 0
    for schedule in cases['variable_completions']:
        h, degree = len(schedule), schedule[-1]
        bodies = [block(j, schedule[j.bit_length() - 1]) for j in range(1, 1 << h)]
        word = ''.join(bodies)
        starts = [0]
        for body in bodies:
            starts.append(starts[-1] + len(body))
        length, _, a, _ = parameters(h, degree)
        j0 = 1 << (h - 1)
        v = starts[j0 - 1] + 24
        stop = v + 8 * (length - 1)
        seed, values, valid = completion(word, starts, [v, stop])
        actual &= valid
        if degree <= h - 2:
            indices, signs, span, a, k, translated = cube_data(h, degree)
            tracks = [
                [values[starts[j - 1 + i]] for i in range(span + 1)] for j in indices
            ]
            identity, nonresonant, _ = return_identity(tracks, signs, a, k, translated)
            actual &= identity and nonresonant
        else:
            copies = 2 * (length - 1)
            residual = -11 * values[v] - 19
            actual &= (
                residual < 0
                and residual % (1 << (4 * copies)) == 0
                and (1 << (4 * copies)) * (-11 * values[stop] - 19)
                == 3 ** (3 * copies) * residual
                and 256**3 * (values[v] + 4) <= 729**3 * (values[starts[j0 - 1]] + 4)
                and 1 << (8 * (length - 1))
                <= 11 * values[v] + 19
                < (1 << (j0 + 8)) * (seed + 4)
            )
        lower &= seed + 5 > 1 << ((1 << (h + 1)) - h)
        checkpoints += len(bodies)
    checks.check(
        'mixed-degree positive completions validate both actual replacement mechanisms',
        actual and checkpoints == cases['variable_checkpoints'],
    )
    checks.check(
        'all mixed profiles satisfy the common uniform lower bound on the seed', lower
    )


def inspect_control(
    seed: int, word: str, r: int, lift: int, offset: int = 0
) -> tuple[bool, bool, int]:
    """A nonzero old lift and a resonant coefficient vector are different facts."""
    a, k, c = len(word), word.count('1'), carry(word)
    p, q, span = 3**k, 1 << a, min(3, r - 1)
    delta = q - p
    positions = [offset + i * a for i in range(r + 1)]
    good, values = actual_values(seed, '0' * offset + word * r, positions)
    good &= delta * values[offset] - c == q**r * lift and lift != 0
    if span == 0:
        return good, True, 0
    tracks = [[values[offset + (j + i) * a] for i in range(span + 1)] for j in (0, 1)]
    identity, nonresonant, _ = return_identity(tracks, [1, -1], a, k, 0)
    resonant_identity, nonzero, residue = return_identity(
        tracks, [p, -q], a, k, (p - q) * c
    )
    good &= (
        identity
        and nonresonant
        and all(tracks[0][i] != tracks[1][i] for i in range(span + 1))
    )
    return good, resonant_identity and not nonzero and residue == 0, 1


def check_controls(checks: Checker, cases: dict) -> None:
    """Keep all inherited signs, lifts and physical positions, including L886."""
    inherited = json.loads((HERE.parent / 'assets/control_cases.json').read_text())
    examples = []
    for r in range(2, 9):
        for lift in range(1, 13):
            numerator = 23 + (1 << (5 * r)) * lift
            if numerator % 5 == 0:
                examples.append((numerator // 5, '11010', r, lift, 0))
    for row in inherited['positive_return_census']:
        r = row['r']
        examples.append(((23 + (1 << (5 * r))) // 5, '11010', r, 1, 0))
    for r in (1, 5):
        for multiple in (1, 17, 10**6):
            lift = 1 + 10 * multiple
            examples.append(((23 + (1 << (5 * r)) * lift) // 5, '11010', r, lift, 0))
    positive_count = len(examples)
    for row in inherited['signed_parents']:
        r, lift = row['r'], row['lift']
        seed, remainder = divmod(1568693 + (1 << (19 * r)) * lift, -7153)
        if remainder or seed <= 0:
            raise ValueError('invalid inherited signed parent')
        examples.append((seed, mechanical(19, 12), r, lift, 0))
    a, k, r, halo = 1054, 665, 3, 131
    body = mechanical(a, k)
    c, delta, modulus = carry(body), (1 << a) - 3**k, 1 << (r * a)
    old = c * pow(delta, -1, modulus) % modulus + modulus
    lift = (delta * old - c) // modulus
    exponent = a // 2 - 9 - 2 * halo
    halo_guard = (
        a >= 36
        and r >= 3
        and exponent >= 0
        and 1 << exponent >= 2160 * 2 * (3 * (a + halo)) ** 15
        and 1 << (a - 2) <= 3**k <= 1 << (a + 2)
        and r * a + 2 * halo == 3424
        and abs(lift) > 1
    )
    examples.append((old << halo, body, r, lift, halo))
    identities = resonances = True
    returns = 0
    for example in examples:
        good, resonant, number = inspect_control(*example)
        identities &= good
        resonances &= resonant
        returns += number
    checks.check(
        'all 33 positive, six signed and one halo event retain their literal old lifts',
        identities and positive_count == 33 and len(examples) == 40,
    )
    checks.check(
        'every multi-copy control has an actual resonant vector despite distinct values',
        resonances and returns == cases['control_returns'],
    )
    checks.check(
        'L886 is used at its exact height range with an oversized old lift', halo_guard
    )


def run_checks(checks: Checker) -> None:
    """The owning aggregate runs exactly the same retained domains."""
    cases = json.loads((HERE / 'assets/cases.json').read_text())
    check_original(checks, cases)
    check_codes(checks, cases)
    check_completions(checks, cases)
    check_variable_degree(checks, cases)
    check_controls(checks, cases)


def main() -> int:
    """Every check affects the exit code, including under Python -O."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    run_checks(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
