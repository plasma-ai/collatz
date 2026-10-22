"""Exact finite controls for global drift records and fixed-seed power height.

Run from the repository root with uv run --no-sync python and this path.
Stdlib and tools only; writes nothing. Full and --quick have the same scope.
Normally finishes in seconds to tens of seconds. Checks two explicit word
families, 13 positive completions with whole-future pd certificates, the
finite-seed lower bound, all repeated powers in a 64-block coded prefix,
33 positive 11010 controls, six signed parents, and the exact L886 halo.
Suffix records on those convergent controls have a finite horizon; they
are not the global-NT selector. No fixed divergent orbit, infinite integer
realization, source constant, or DEEP exclusion is computationally certified.
The infinite arguments are on the owning drift_records.md page.
"""

from __future__ import annotations

import json
from bisect import bisect_right
from collections.abc import Callable
from fractions import Fraction
from itertools import pairwise
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
TILES = ('11101110', '11110110')


def bits(word: str) -> tuple[int, ...]:
    """Read the explicit binary input without a numeric coding convention."""
    return tuple(int(letter) for letter in word)


def carry(word: str) -> int:
    """Compose the word independently of an actual endpoint."""
    result = 0
    for i, letter in enumerate(word):
        bit = int(letter)
        result = 3**bit * result + bit * (1 << i)
    return result


def step(value: int) -> int:
    """Use the actual positive shortcut map."""
    return (3 * value + 1) // 2 if value % 2 else value // 2


def orbit(seed: int, length: int) -> list[int]:
    """Retain an actual finite orbit, including its endpoint."""
    values = [seed]
    for _ in range(length):
        values.append(step(values[-1]))
    return values


def depth(value: int) -> int:
    """The input is a positive integer, so its successor is nonzero."""
    successor = value + 1
    return (successor & -successor).bit_length() - 1


def fast_block(index: int) -> str:
    """The unmodified periodic-padding family of equation (4)."""
    weight = 7 * index + 3
    length = (3**weight).bit_length() - 1
    zeros = length - (9 * index + 3)
    return '1110' * (2 * index) + '1' * (index + 3) + '0' * zeros


def coded_length(index: int) -> int:
    """Use exact integer powers for floor(log_2(3) * weight)."""
    return (3 ** (7 * index.bit_length() + 18)).bit_length() - 1


def coded_block(index: int) -> str:
    """Encode the positive index itself; do not reuse a previous label."""
    code = bin(index)[2:]
    padding = TILES[0] * 2 + ''.join(TILES[int(letter)] for letter in code)
    return (
        padding
        + '1' * (len(code) + 6)
        + '0' * (coded_length(index) - (9 * len(code) + 22))
    )


def concatenate(factory: Callable[[int], str], count: int) -> tuple[str, list[int]]:
    """Return the literal prefix and every block start, plus the endpoint."""
    words = [factory(j) for j in range(1, count + 1)]
    starts = [0]
    for word in words:
        starts.append(starts[-1] + len(word))
    return ''.join(words), starts


def word_depths(word: str) -> list[int]:
    """The supplied words end in zero, so there is no truncated odd run."""
    result = [0] * (len(word) + 1)
    for i in range(len(word) - 1, -1, -1):
        result[i] = result[i + 1] + 1 if word[i] == '1' else 0
    return result


def forbidden_free_maximum(word: str) -> int:
    """Longest factor containing neither 00 nor 111, over all starts."""
    left = best = 0
    for i in range(len(word)):
        if word[max(0, i - 1) : i + 1] == '00':
            left = max(left, i)
        if word[max(0, i - 2) : i + 1] == '111':
            left = max(left, i - 1)
        best = max(best, i - left + 1)
    return best


def prefix_drift_nonnegative(word: str) -> bool:
    """Compare every prefix multiplier with one by integer arithmetic."""
    numerator = 1
    for i, letter in enumerate(word, 1):
        numerator *= 3 ** int(letter)
        if numerator < 1 << i:
            return False
    return True


def pd_profile(word: str, starts: list[int]) -> bool:
    """Check every finite suffix score at every selected checkpoint."""
    depths = word_depths(word)
    suffix = [0] * len(depths)
    suffix[-1] = -2 * len(word)
    for i in range(len(word) - 1, -1, -1):
        suffix[i] = max(3 * depths[i] - 2 * i, suffix[i + 1])
    return all(depths[p] == 3 and suffix[p] == 9 - 2 * p for p in starts[:-1])


def completion(word: str) -> list[int]:
    """Construct an actual positive orbit segment from the exact completion."""
    total = len(word) + 3 * word.count('1')
    seed = -carry(word) * pow(3 ** word.count('1'), -1, 1 << total) % (1 << total)
    return orbit(seed, total)


def completion_guard(word: str, starts: list[int], values: list[int]) -> bool:
    """Include branch guards and the universal bound on every later state."""
    length, weight, total = len(word), word.count('1'), len(values) - 1
    return (
        0 < values[0] < 1 << total
        and min(values) > 0
        and ''.join(str(x % 2) for x in values[:-1]) == word + '0' * (3 * weight)
        and 1 <= values[-1] <= 3**weight
        and pd_profile(word, starts)
        and all(depth(values[p]) == 3 for p in starts[:-1])
        and (values[-1] + 1) ** 3 < 1 << (2 * (total - length))
        and 27 < 32
    )


def check_word_data(checks: Checker, cases: dict) -> None:
    """Test both exact infinite specifications through the retained cutoffs."""
    fast, fast_starts = concatenate(fast_block, cases['word_blocks'])
    coded, coded_starts = concatenate(coded_block, cases['word_blocks'])
    checks.check(
        'the two 64-block word prefixes have their pinned sizes and full pd scores',
        [len(fast), len(coded)] == cases['word_lengths']
        and pd_profile(fast, fast_starts)
        and pd_profile(coded, coded_starts),
    )
    checks.check(
        'all-factor forbidden-word fences are five and eight respectively',
        [forbidden_free_maximum(fast), forbidden_free_maximum(coded)]
        == cases['forbidden_free_maxima'],
    )
    guards = drift = carries = True
    for j in range(1, cases['word_blocks'] + 1):
        for word, weight, zeros_min in (
            (fast_block(j), 7 * j + 3, 3),
            (coded_block(j), 7 * j.bit_length() + 18, 8),
        ):
            length = len(word)
            guards &= (
                word.count('1') == weight
                and len(word) - len(word.rstrip('0')) >= zeros_min
                and 1 << length < 3**weight < 1 << (length + 1)
            )
            drift &= prefix_drift_nonnegative(word)
        word = fast_block(j)
        length, weight = len(word), word.count('1')
        zeros = length - (9 * j + 3)
        lam = Fraction(3**weight, 1 << length)
        additive = Fraction(carry(word), 1 << length)
        carries &= additive == (
            lam * Fraction(19, 11)
            - Fraction(8 * 3 ** (j + 3), 11 * (1 << (zeros + j + 3)))
            - Fraction(1, 1 << zeros)
        )
        carries &= 0 < additive < 4
    checks.check(
        'all 128 blocks have the exact near-critical counts and zero tails', guards
    )
    checks.check('every prefix of each of those blocks has nonnegative drift', drift)
    checks.check(
        'all 64 fast blocks obey the independently composed additive bound', carries
    )
    checks.check(
        'integer comparisons certify 1/16 < beta < 1/2',
        3**112 > 2**177 and 3**14 < 2**23,
    )

    lower = True
    for j in cases['drift_lower_indices']:
        p = coded_starts[j - 1]
        odd = coded[:p].count('1')
        lower &= 3 ** (128 * odd) > 1 << (128 * p + j)
    checks.check(
        'selected coded block starts satisfy the exact drift lower bound', lower
    )

    # Decode from the marker and padding, rather than trusting the generator's index.
    decoded = []
    for j in range(1, cases['word_blocks'] + 1):
        word = coded_block(j)
        depths = word_depths(word)
        markers = [
            i for i, d in enumerate(depths) if d >= 7 and (i == 0 or word[i - 1] == '0')
        ]
        if len(markers) != 1:
            decoded.append(-1)
            continue
        marker = markers[0]
        h = depths[marker] - 6
        pad = word[marker - 8 * (h + 2) : marker]
        chunks = [pad[i : i + 8] for i in range(0, len(pad), 8)]
        if chunks[:2] != [TILES[0], TILES[0]] or any(
            chunk not in TILES for chunk in chunks[2:]
        ):
            decoded.append(-1)
            continue
        encoded = ''.join(str(TILES.index(chunk)) for chunk in chunks[2:])
        decoded.append(int(encoded, 2))
    checks.check(
        'all 64 deep markers and their preceding padding decode unique indices',
        decoded == list(range(1, 65)),
    )


def check_completions(checks: Checker, cases: dict) -> None:
    """These varying positive seeds test finite claims, not a limiting orbit."""
    guarded = lower = padded_powers = True
    count = checkpoints = 0
    seed_bits = []
    for label, factory in (('fast', fast_block), ('coded', coded_block)):
        for number in cases[f'{label}_completions']:
            word, starts = concatenate(factory, number)
            values = completion(word)
            guarded &= completion_guard(word, starts, values)
            if label == 'fast':
                for j, start in enumerate(starts[:-1], 1):
                    x = values[start]
                    padded_powers &= (11 * x + 19) % (1 << (8 * j)) == 0
                    padded_powers &= 11 * x + 19 >= 1 << (8 * j)
                    lower &= (
                        11 * (1 << (j - 1)) * (values[0] + 4) >= (1 << (8 * j)) + 25
                    )
                    lower &= x + 4 <= (1 << (j - 1)) * (values[0] + 4)
            seed_bits.append(values[0].bit_length())
            checkpoints += number
            count += 1
    checks.check(
        '13 positive completions retain every branch and whole-future pd certificate',
        guarded and count == 13 and checkpoints == cases['pd_checkpoints'],
    )
    checks.check(
        'every fast completed prefix obeys the fixed-seed lower bound',
        lower and padded_powers,
    )
    checks.check(
        'the retained completion seeds have their pinned binary lengths',
        seed_bits == cases['completion_seed_bits'],
        str(seed_bits),
    )


def power_census(word: str, starts: list[int]) -> tuple[bool, int, int]:
    """All starts, periods and repetitions in this finite word; no hash matches."""
    owner = [bisect_right(starts, t) for t in range(len(word))]
    valid = True
    pairs = powers = 0
    for period in range(1, len(word) // 2 + 1):
        match = 0
        for t in range(len(word) - period - 1, -1, -1):
            match = match + 1 if word[t] == word[t + period] else 0
            if match >= period:
                repetitions = 1 + match // period
                valid &= match < 3 * coded_length(owner[t] + 2)
                valid &= repetitions * period < 6 * coded_length(owner[t] + 2)
                pairs += 1
                powers += repetitions - 1
    return valid, pairs, powers


def check_powers(checks: Checker, cases: dict) -> None:
    """The default census is finite-complete on its explicitly retained prefix."""
    word, starts = concatenate(coded_block, cases['power_blocks'])
    good, pairs, powers = power_census(word, starts)
    checks.check(
        'all repeated powers in the 64-block coded prefix satisfy the marker bound',
        good and [pairs, powers] == cases['power_counts'],
        str([good, pairs, powers]),
    )
    bad_word = coded_block(1) * 32
    bad_starts = [len(coded_block(1)) * i for i in range(33)]
    bad, _, _ = power_census(bad_word, bad_starts)
    checks.check(
        'reusing one code breaks the power bound, as the uniqueness premise requires',
        not bad,
    )

    # All pairs, including displacements greater than the matching length.
    owner = [bisect_right(starts, t) for t in range(len(word))]
    bounds = [3 * coded_length(j + 2) for j in owner]
    match_bound = True
    longest = [0, 0, 0]
    for displacement in range(1, len(word)):
        match = 0
        for t in range(len(word) - displacement - 1, -1, -1):
            match = match + 1 if word[t] == word[t + displacement] else 0
            match_bound &= match < bounds[t]
            if match > longest[2]:
                longest = [t, t + displacement, match]
    checks.check(
        'all nonlocal factor matches obey the same marker bound with a pinned maximum',
        match_bound and longest == cases['longest_factor_match'],
        str(longest),
    )


def mechanical(length: int, weight: int) -> str:
    """The consumer's canonical one-position convention."""
    positions = {i * length // weight for i in range(weight)}
    return ''.join(str(int(i in positions)) for i in range(length))


def finite_records(
    values: list[int], start: int, stop: int
) -> tuple[list[int], list[Fraction]]:
    """Suffix minima only on the stated finite interval, never on its whole future."""
    ratios = [Fraction(1)]
    for x in values[start:stop]:
        ratios.append(ratios[-1] * Fraction(3 ** (x % 2), 2))
    selected = [stop]
    for i in range(stop - start - 1, -1, -1):
        if ratios[i] < ratios[selected[-1] - start]:
            selected.append(start + i)
    return list(reversed(selected)), ratios


def inspect_control(
    seed: int,
    word: str,
    repetitions: int,
    lift: int,
    record_start: int,
    prefix_start: int = 0,
) -> tuple[bool, int, int]:
    """Retain literal events, finite record identities and the periodic height test."""
    stop = record_start + 256
    values = orbit(seed, stop + 256)
    actual = ''.join(str(x % 2) for x in values[:-1])
    length, weight, cp = len(word), word.count('1'), carry(word)
    delta = (1 << length) - 3**weight
    x = values[prefix_start]
    valid = (
        actual[prefix_start : prefix_start + repetitions * length] == word * repetitions
        and delta * x - cp == (1 << (repetitions * length)) * lift
        and lift != 0
        and (1 << (repetitions * length)) <= abs(delta) * x + cp
    )
    selected, ratios = finite_records(values, record_start, stop)
    pairs = squares = 0
    for u, v in pairwise(selected):
        b = v - u
        body = actual[u:v]
        relative = ratios[v - record_start] / ratios[u - record_start]
        valid &= 1 < relative <= Fraction(3, 2)
        valid &= all(body != body[:p] * (b // p) for p in range(1, b) if b % p == 0)
        valid &= all(
            ratios[t - record_start] > ratios[v - record_start] for t in range(u + 1, v)
        )
        valid &= (1 << b) * values[v] == 3 ** body.count('1') * values[u] + carry(body)
        if actual[v : v + b] == body:
            squares += 1
            valid &= (values[u] - values[v]) % (1 << b) == 0
        pairs += 1
    # Independent multiplication on a short actual segment checks the shadow identity.
    correction = Fraction(1)
    odd = 0
    for offset, x in enumerate(values[record_start : record_start + 32], 1):
        if x % 2:
            correction *= Fraction(3 * x + 1, 3 * x)
            odd += 1
        valid &= (
            Fraction(values[record_start + offset], values[record_start])
            == Fraction(3**odd, 1 << offset) * correction
        )
    return valid, pairs, squares


def check_inherited_controls(checks: Checker, inherited: dict, cases: dict) -> None:
    """Every required family enters; none is relabeled as a divergent example."""
    examples = []
    for r in range(2, 9):
        for lift in range(1, 13):
            numerator = 23 + (1 << (5 * r)) * lift
            if numerator % 5 == 0:
                examples.append((numerator // 5, '11010', r, lift, 5 * r))
    small_count = len(examples)
    for row in inherited['positive_return_census']:
        r = row['r']
        examples.append(((23 + (1 << (5 * r))) // 5, '11010', r, 1, 5 * r))
    for r in (1, 5):
        for multiple in (1, 17, 10**6):
            lift = 1 + 10 * multiple
            examples.append(
                ((23 + (1 << (5 * r)) * lift) // 5, '11010', r, lift, 5 * r)
            )
    valid = True
    pairs = squares = 0
    for example in examples:
        good, number, sq = inspect_control(*example)
        valid &= good
        pairs += number
        squares += sq
    checks.check(
        'all 33 positive controls retain their original lifts and finite record identities',
        valid and small_count == 17 and len(examples) == 33,
    )
    checks.check(
        'positive finite-horizon record counts retain their exact pins',
        [pairs, squares] == cases['positive_record_counts'],
        str([pairs, squares]),
    )

    valid = True
    pairs = squares = 0
    for row in inherited['signed_parents']:
        r, lift = row['r'], row['lift']
        seed, remainder = divmod(1568693 + (1 << (19 * r)) * lift, -7153)
        valid &= remainder == 0 and seed > 0
        good, number, sq = inspect_control(seed, mechanical(19, 12), r, lift, 19 * r)
        valid &= good
        pairs += number
        squares += sq
    checks.check(
        'all six signed parents retain their literal power, sign and finite records',
        valid,
    )
    checks.check(
        'signed finite-horizon record counts retain their exact pins',
        [pairs, squares] == cases['signed_record_counts'],
        str([pairs, squares]),
    )

    a, k, r, halo = 1054, 665, 3, 131
    word = mechanical(a, k)
    cp, delta, modulus = carry(word), (1 << a) - 3**k, 1 << (r * a)
    old = cp * pow(delta, -1, modulus) % modulus + modulus
    lift = (delta * old - cp) // modulus
    exponent, right = a // 2 - 9 - 2 * halo, r * a + 2 * halo
    certificate = (
        exponent >= 0
        and 1 << exponent >= 2160 * 2 * (3 * (a + halo)) ** 15
        and (1 << (a - 2)) <= 3**k <= (1 << (a + 2))
        and abs(lift) > 1
        and right == 3424
    )
    good, number, sq = inspect_control(old << halo, word, r, lift, right + 1, halo)
    checks.check(
        'L886 keeps its exact halo and old lift; finite records start beyond 3424',
        certificate and good and [number, sq] == cases['halo_record_counts'],
        str([certificate, good, number, sq]),
    )


def run_checks(checks: Checker) -> None:
    """The aggregate driver uses precisely the same full domain."""
    cases = json.loads((HERE / 'assets/cases.json').read_text())
    inherited = json.loads((HERE.parent / 'assets/control_cases.json').read_text())
    check_word_data(checks, cases)
    check_completions(checks, cases)
    check_powers(checks, cases)
    check_inherited_controls(checks, inherited, cases)


def main() -> int:
    """Checks remain exit-determining under Python -O."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    run_checks(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
