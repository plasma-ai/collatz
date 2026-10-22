#!/usr/bin/env python3
"""Exact finite controls for quotient returns and the greedy radix budget.

See the owning pages for the infinite local proofs and the unproved
reachable finite-tail barrier. All witnesses are reconstructed here from
their exact seeds and words. Default runtime is under a minute; --quick
omits the long L868 example and reduces finite algebra grids. No finite
screen is used as a universal termination theorem.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import pairwise

from tools import Checker, evidence_parser

Ordinal = tuple[int, ...]
Record = tuple[int, int, Ordinal, int]


def digits(x: int, base: int) -> Ordinal:
    """Return ordinary digits, in ordinal comparison order."""
    if not isinstance(x, int) or x < 1 or base < 2:
        raise ValueError('positive integer and base at least two required')
    result = []
    while x:
        x, digit = divmod(x, base)
        result.append(digit)
    return tuple(reversed(result))


def order(alpha: Ordinal) -> tuple[int, Ordinal]:
    """Compare polynomial ordinals by degree, then coefficients."""
    return len(alpha), alpha


def greedy(
    x: int, alpha: Ordinal, upper: int | None = None
) -> tuple[int, Ordinal] | None:
    """Find the greatest available ordinal strictly below alpha."""
    if order((x,)) >= order(alpha):
        return None
    low, high = 2, x + 1 if upper is None else min(x + 1, upper)
    if order(digits(x, high)) >= order(alpha):
        raise ArithmeticError('invalid upper bracket for greedy base')
    while low < high:
        middle = (low + high) // 2
        if order(digits(x, middle)) < order(alpha):
            high = middle
        else:
            low = middle + 1
    return low, digits(x, low)


def step(n: int, offset: int = 1) -> int:
    """Shortcut step; offset -1 is only a stated twin control."""
    return (3 * n + offset) // 2 if n % 2 else n // 2


def v2(n: int) -> int:
    """Exact valuation, including signed nonzero inputs."""
    if n == 0:
        raise ValueError('zero valuation')
    return (abs(n) & -abs(n)).bit_length() - 1


def affine(word: str, offset: int = 1) -> tuple[int, int, int]:
    """Compose formal branches independently of literal trajectory checks."""
    p, q, c = 1, 1, 0
    for bit in word:
        if bit == '1':
            p, c = 3 * p, 3 * c + offset * q
        elif bit != '0':
            raise ValueError('nonbinary word')
        q *= 2
    return p, q, c


def literal(start: int, word: str, offset: int = 1) -> list[int]:
    """Check every parity and return all actual values."""
    path = [start]
    for bit in word:
        if path[-1] % 2 != int(bit):
            raise ArithmeticError('incorrect prescribed parity')
        path.append(step(path[-1], offset))
    return path


def selected(start: int, compressed: bool, offset: int = 1) -> tuple[str, int, int]:
    """Construct the two previously defined selectors without rank assumptions."""
    word = ''
    n = start
    while len(word) < start.bit_length():
        for parity in (1, 0):
            while n % 2 == parity:
                word += str(parity)
                n = step(n, offset)
                if len(word) > 100_000:
                    raise RuntimeError('selection guard exhausted')
        p, q, c = affine(word, offset)
        coordinate = (p - q) * start + c
        copies = (v2(coordinate) - 1) // len(word)
        if compressed and p > q and copies * len(word) >= start.bit_length():
            break
    path = literal(start, word * copies, offset)
    if path[-1] % 2 != 1:
        raise ArithmeticError('selected endpoint is even')
    return word, copies, path[-1]


def trace(
    seed: int, cap: int, offset: int = 1, limit: int = 100_000
) -> tuple[str, int, list[Record]]:
    """Apply canonical greedy choices with only new-climb-record resets."""
    n, base = seed, 2
    maximum = v2(n + offset)
    if maximum > cap:
        return 'cap', n, []
    alpha = digits(n + offset, base)
    records = [(n, base, alpha, maximum)]
    for _ in range(limit):
        y = step(n, offset)
        if y < seed:
            return 'descent', y, records
        climb = v2(y + offset) if y % 2 else 0
        if climb > cap:
            return 'cap', y, records
        if climb > maximum:
            maximum = climb
            base, alpha = 2, digits(y + offset, 2)
        else:
            candidate = greedy(y + offset, alpha, 2 * base if n % 2 else base)
            if candidate is None:
                return 'exhaustion', y, records
            base, alpha = candidate
        records.append((y, base, alpha, maximum))
        n = y
    raise RuntimeError('trajectory guard exhausted')


def epoch(seed: int, minimal_increase: bool) -> tuple[int, int, list[int]]:
    """Reconstruct the failed increasing-base choices, with no record reset."""
    n, base = seed, 2
    path = [seed]
    for _ in range(10_000):
        if n % 2 and n + 1 < base:
            return n, base, path
        old = digits(n + 1, base)
        y = step(n)
        if n % 2:
            if minimal_increase:
                candidate = greedy(y + 1, old, 2 * base)
                if candidate is None:
                    raise ArithmeticError('unexpected active-epoch failure')
                base = candidate[0]
            else:
                base *= 2
        if order(digits(y + 1, base)) >= order(old):
            raise ArithmeticError('epoch failed to decrease its ordinal')
        n = y
        path.append(n)
    raise RuntimeError('epoch guard exhausted')


def exit_trace(
    seed: int, cap: int, limit: int = 10_000, *, offset: int = 1
) -> tuple[str, int, list[Record]]:
    """Charge once per exact maximal height-selected block."""
    n, base, maximum = seed, 2, v2(seed + offset)
    if maximum > cap:
        return 'cap', n, []
    alpha = digits(n + offset, base)
    records = [(n, base, alpha, maximum)]
    for _ in range(limit):
        word, copies, endpoint = selected(n, False, offset)
        path = literal(n, word * copies, offset)
        new_maximum = maximum
        for value in path[1:]:
            if value < seed:
                return 'descent', value, records
            if value % 2:
                climb = v2(value + offset)
                if climb > cap:
                    return 'cap', value, records
                new_maximum = max(new_maximum, climb)
        if new_maximum > maximum:
            base, alpha = 2, digits(endpoint + offset, 2)
        else:
            candidate = greedy(endpoint + offset, alpha)
            if candidate is None:
                return 'exhaustion', endpoint, records
            base, alpha = candidate
        n, maximum = endpoint, new_maximum
        records.append((n, base, alpha, maximum))
    raise RuntimeError('selected-exit guard exhausted')


def canonical_tail_controls(checker: Checker, quick: bool) -> None:
    """Check the first-entry constraint, exact deadline and initialized twin."""
    for x in range(4, 65 if quick else 257):
        for prior in ((2, 0), (2, 5), (3, 0), (1, 0, 0)):
            candidate = greedy(x, prior)
            if candidate is None:
                raise ArithmeticError('infinite budget unexpectedly unavailable')
            base, alpha = candidate
            if len(alpha) == 2 and alpha[0] == 1:
                checker.check(
                    f'maximal first entry {x} {prior}',
                    alpha == (1, (x - 1) // 2) and base == x // 2 + 1,
                )
    for values in ([40, 16] * 8, list(range(40, 3, -2)), [18] * 12):
        alpha = (1, (values[0] - 1) // 2)
        deadline = alpha[1]
        for j, x in enumerate(values[1:], 1):
            candidate = greedy(x, alpha)
            if candidate is None:
                raise ArithmeticError('last-layer budget unexpectedly unavailable')
            _, next_alpha = candidate
            if alpha == (1, 0):
                checker.check('transition from omega is finite', next_alpha == (x,))
                break
            deadline = min(deadline, j + (x - 1) // 2)
            checker.check('exact layer deadline', next_alpha == (1, deadline - j))
            alpha = next_alpha
    expected = [
        (17, 2, (1, 0, 0, 0, 0), 4),
        (41, 3, (1, 1, 1, 1), 4),
        (17, 3, (1, 2, 1), 4),
        (41, 6, (1, 0, 4), 4),
        (17, 4, (1, 0, 0), 4),
        (41, 7, (5, 5), 4),
        (17, 5, (3, 1), 4),
        (41, 14, (2, 12), 4),
        (17, 6, (2, 4), 4),
        (41, 19, (2, 2), 4),
        (17, 8, (2, 0), 4),
        (41, 21, (1, 19), 4),
        (17, 9, (1, 7), 4),
        (41, 34, (1, 6), 4),
        (17, 11, (1, 5), 4),
        (41, 36, (1, 4), 4),
        (17, 13, (1, 3), 4),
        (41, 38, (1, 2), 4),
        (17, 15, (1, 1), 4),
        (41, 40, (1, 0), 4),
        (17, 17, (16,), 4),
    ]
    status, endpoint, records = exit_trace(17, 4, offset=-1)
    checker.check(
        'fully initialized nonzero twin exhaustion',
        (status, endpoint, records) == ('exhaustion', 41, expected),
    )
    for seed, word, end, constants, coordinate in (
        (17, '11110', 41, (81, 32, -65), 768),
        (41, '111000', 17, (27, 64, -19), -1536),
    ):
        checker.check(
            'twin exact selection', selected(seed, False, -1) == (word, 1, end)
        )
        p, q, c = affine(word, -1)
        path = literal(seed, word, -1)
        checker.check(
            'twin nonzero maximality and original floor',
            (p, q, c) == constants
            and (p - q) * seed + c == coordinate
            and (v2(coordinate) - 1) // len(word) == 1
            and min(path) >= 17
            and max(v2(n - 1) for n in path if n % 2) <= 4,
        )


def radix_word(n: int) -> str:
    """Encode a nonnegative integer in the fixed base three halves."""
    result = []
    while n:
        n, digit = divmod(2 * n, 3)
        result.append(str(digit))
    return ''.join(reversed(result))


def radix_value(word: str) -> Fraction:
    """Evaluate words independently of the integer encoding recurrence."""
    return sum(
        (
            Fraction(int(digit), 2) * Fraction(3, 2) ** i
            for i, digit in enumerate(reversed(word))
        ),
        Fraction(0),
    )


def halve_word(word: str) -> tuple[str, tuple[int, ...]]:
    """Keep every output digit and carry, including the terminal carry."""
    carry = 0
    output = []
    carries = [carry]
    for digit in reversed(word):
        source = int(digit)
        target = (2 * source - carry) % 3
        carry = (2 * carry + 2 * target - source) // 3
        output.append(str(target))
        carries.append(carry)
    return ''.join(reversed(output)), tuple(carries)


@dataclass(frozen=True)
class Cut:
    """Retain one whole-word ancestor and the exact cost of its moving cut."""

    root: int
    prefix: int
    length: int = 0
    evens: int = 0
    paid: int = 0
    steps: int = 0
    absorption: int | None = None

    def advance(self, n: int) -> Cut:
        """Follow one actual positive step, checking the integer carry budget."""
        if n < 1 or self.root < 1 or self.prefix < 0:
            raise ValueError('positive actual path and nonnegative prefix required')
        word = radix_word(n).zfill(self.length)
        prefix_word = word[: -self.length] if self.length else word
        if radix_value(prefix_word) != self.prefix:
            raise ArithmeticError('cut does not represent this actual word')
        if n % 2:
            return Cut(
                self.root,
                self.prefix,
                self.length + 1,
                self.evens,
                self.paid,
                self.steps + 1,
                self.absorption,
            )
        output, carries = halve_word(word)
        carry = carries[self.length]
        if carries[-1] or output.lstrip('0') != radix_word(n // 2):
            raise ArithmeticError('actual halving failed its full-word check')
        if self.prefix < carry or (self.prefix - carry) % 2:
            raise ArithmeticError('cut prefix is not a nonnegative integer')
        prefix = (self.prefix - carry) // 2
        paid = self.paid + (1 << self.evens) * carry
        evens = self.evens + 1
        if self.root != (1 << evens) * prefix + paid:
            raise ArithmeticError('moving-cut carry ledger failed')
        absorption = self.absorption
        if prefix == 0 and absorption is None:
            absorption = self.steps + 1
        return Cut(
            self.root, prefix, self.length, evens, paid, self.steps + 1, absorption
        )


@dataclass(frozen=True)
class AncestryRecord:
    """Record selected endpoints, including the cut before a possible reset."""

    value: int
    base: int
    alpha: Ordinal
    maximum: int
    cut: Cut
    action: str
    completed: Cut | None = None
    word: str = ''
    copies: int = 0


def ancestry_trace(
    seed: int, cap: int, limit: int = 10_000
) -> tuple[str, int, list[AncestryRecord]]:
    """Charge the greedy ordinal only at an absorbed selected endpoint."""
    if seed < 3 or seed % 2 == 0:
        raise ValueError('an odd original floor at least three is required')
    n, base, maximum = seed, 2, v2(seed + 1)
    if maximum > cap:
        return 'cap', n, []
    alpha, cut = digits(n + 1, 2), Cut(n, n)
    records = [AncestryRecord(n, base, alpha, maximum, cut, 'initial')]
    for _ in range(limit):
        word, copies, endpoint = selected(n, False)
        path = literal(n, word * copies)
        new_maximum = maximum
        for before, value in pairwise(path):
            cut = cut.advance(before)
            if value < seed:
                return 'descent', value, records
            if value % 2:
                climb = v2(value + 1)
                if climb > cap:
                    return 'cap', value, records
                new_maximum = max(new_maximum, climb)
        completed = cut
        if new_maximum > maximum:
            base, alpha = 2, digits(endpoint + 1, 2)
            cut, action = Cut(endpoint, endpoint), 'record'
        elif cut.prefix:
            action = 'hold'
        else:
            candidate = greedy(endpoint + 1, alpha)
            if candidate is None:
                return 'exhaustion', endpoint, records
            base, alpha = candidate
            cut, action = Cut(endpoint, endpoint), 'charge'
        n, maximum = endpoint, new_maximum
        records.append(
            AncestryRecord(
                n, base, alpha, maximum, cut, action, completed, word, copies
            )
        )
    raise RuntimeError('absorption-packet guard exhausted')


def ancestry_controls(checker: Checker, quick: bool) -> None:
    """Check carry ancestry, actual renewal failures and initialized coarsening."""
    seen_carries: set[int] = set()
    seen_absorption_lengths: set[int] = set()
    for seed in range(1, 129 if quick else 513):
        n, cut = seed, Cut(seed, seed)
        states = [(n, cut)]
        for _ in range(10_000):
            old = cut
            cut = cut.advance(n)
            if n % 2 == 0:
                seen_carries.add(old.prefix - 2 * cut.prefix)
            n = step(n)
            word = radix_word(n).zfill(cut.length)
            suffix = word[-cut.length :] if cut.length else ''
            checker.check(
                'exact moving-cut decomposition',
                n == Fraction(3, 2) ** cut.length * cut.prefix + radix_value(suffix)
                and seed == (1 << cut.evens) * cut.prefix + cut.paid,
            )
            states.append((n, cut))
            if cut.prefix == 0:
                break
        else:
            raise RuntimeError('single-cut absorption guard exhausted')
        checker.check(
            'first absorption count and paid budget',
            (seed + 1).bit_length() - 1 <= cut.evens <= seed.bit_length()
            and cut.paid == seed
            and cut.absorption == cut.steps,
        )
        seen_absorption_lengths.add(seed.bit_length() - cut.evens)
        cap = max((v2(value + 1) for value, _ in states if value % 2), default=0)
        used, rank = 0, (cap + 1) * seed.bit_length()
        for (before, _), (_, after) in pairwise(states):
            used = used + 1 if before % 2 else 0
            next_rank = (cap + 1) * after.prefix.bit_length() - used
            checker.check(
                'literal ancestry rank', 0 <= next_rank < rank and used <= cap
            )
            rank = next_rank
        checker.check(
            'literal absorption horizon', cut.steps <= (cap + 1) * seed.bit_length()
        )
    checker.check('all cut carries represented', seen_carries == {0, 1, 2})
    checker.check(
        'both absorption lengths represented', seen_absorption_lengths == {0, 1}
    )

    word = '11111010110111011110'
    expected_path = [
        31,
        47,
        71,
        107,
        161,
        242,
        121,
        182,
        91,
        137,
        206,
        103,
        155,
        233,
        350,
        175,
        263,
        395,
        593,
        890,
        445,
    ]
    path, cut, halvings = literal(31, word), Cut(31, 31), []
    for time, (before, after) in enumerate(pairwise(path), 1):
        old = cut
        cut = cut.advance(before)
        if before % 2 == 0:
            halvings.append(
                (time, after, cut.prefix, old.prefix - 2 * cut.prefix, cut.paid)
            )
    checker.check(
        'initialized absorption is neither descent nor a record',
        path == expected_path
        and min(path) == 31
        and max(v2(n + 1) for n in path if n % 2) == 5
        and halvings
        == [
            (6, 121, 15, 1, 1),
            (8, 91, 7, 1, 3),
            (11, 103, 3, 1, 7),
            (15, 175, 1, 1, 15),
            (20, 445, 0, 1, 31),
        ]
        and cut == Cut(31, 0, 15, 5, 31, 20, 20)
        and radix_word(445).zfill(15) == '021202221201112'
        and radix_value('021202221201112') == 445,
    )

    actual = literal(27, '11011111010110')
    shadow = radix_word(25)
    crossings = []
    for time, (before, after) in enumerate(pairwise(actual), 1):
        prior = shadow
        value = radix_value(prior)
        if before % 2:
            shadow, terminal = shadow + '1', 0
            expected = (3 * value + 1) / 2
        else:
            shadow, carries = halve_word(shadow)
            terminal = carries[-1]
            expected = value / 2 + terminal * Fraction(3, 2) ** len(prior) / 2
            shadow = shadow.lstrip('0')
        checker.check(
            'shadow keeps its terminal correction', radix_value(shadow) == expected
        )
        if radix_value(shadow) >= after:
            crossings.append((time, before, after, prior, shadow, value, terminal))
    checker.check(
        'smaller normalized shadow crosses before floor stop',
        min(actual) == 27
        and crossings
        == [(14, 206, 103, '122211120211', '211011210012', Fraction(784727, 4096), 1)]
        and radix_value(shadow) == Fraction(164521, 1024),
    )
    trivial = Cut(1, 1).advance(1).advance(2)
    checker.check(
        'trivial absorption requires the minimum hypothesis',
        trivial.prefix == 0 and trivial.paid == 1 and literal(1, '10') == [1, 2, 1],
    )

    seeds = (
        *range(3, 129 if quick else 513, 2),
        1519,
        7163,
        187503,
        827503,
        63728127,
        95592191,
    )
    actions: set[str] = set()
    for seed in seeds:
        for cap in (v2(seed + 1), 64):
            old_status, old_end, old_records = exit_trace(seed, cap)
            status, end, records = ancestry_trace(seed, cap)
            checker.check(
                'finite initialized comparison reaches the same stop',
                old_status in {'cap', 'descent'}
                and (status, end, len(records))
                == (old_status, old_end, len(old_records)),
            )
            for old_record, record in zip(old_records, records, strict=True):
                checker.check(
                    'packet ordinal dominates per-exit ordinal',
                    (record.value, record.maximum) == (old_record[0], old_record[3])
                    and order(record.alpha) >= order(old_record[2]),
                )
            for before, after in pairwise(records):
                actions.add(after.action)
                checker.check(
                    'packet rank decreases at selected endpoints',
                    (
                        cap - after.maximum,
                        order(after.alpha),
                        after.cut.prefix.bit_length(),
                    )
                    < (
                        cap - before.maximum,
                        order(before.alpha),
                        before.cut.prefix.bit_length(),
                    ),
                )
                if after.completed is None:
                    raise ArithmeticError('missing completed cut')
                if after.action == 'hold':
                    checker.check(
                        'held budget is paid by the prefix',
                        after.alpha == before.alpha
                        and after.cut.prefix.bit_length()
                        < before.cut.prefix.bit_length(),
                    )
                if after.action == 'charge':
                    checker.check(
                        'charge occurs after full absorption',
                        after.completed.prefix == 0
                        and after.completed.paid == after.completed.root
                        and order(after.alpha) < order(before.alpha),
                    )
                    checker.check(
                        'packet work respects the original floor',
                        after.completed.evens >= (seed + 1).bit_length() - 1
                        and after.completed.length >= len(radix_word(seed)),
                    )
    checker.check(
        'each packet action represented', actions == {'record', 'hold', 'charge'}
    )
    _, _, records = ancestry_trace(31, 64)
    checker.check(
        'actual strict coarsening at first packet',
        [r.value for r in records[:4]] == [31, 121, 175, 167]
        and [r.action for r in records[:4]] == ['initial', 'hold', 'hold', 'charge']
        and [r.alpha for r in records[:3]] == [digits(32, 2)] * 3
        and (records[3].base, records[3].alpha) == (3, (2, 0, 0, 2, 0))
        and records[3].completed == Cut(31, 0, 16, 7, 31, 23, 20)
        and exit_trace(31, 64)[2][3][2] == (2, 2, 2, 0),
    )


def suffix_rank(n: int) -> Ordinal:
    """Count fractional suffix positions by their denominator-length credit."""
    word = radix_word(n)
    credits = []
    for cut in range(1, len(word)):
        suffix = word[cut:].lstrip('0')
        if suffix and (denominator := radix_value(suffix).denominator) > 1:
            credits.append(len(suffix) - (denominator.bit_length() - 1))
    return tuple(credits.count(i) for i in range(max(credits, default=0), -1, -1))


def integer_suffix_seeds(n: int, minimum: int = 1) -> tuple[int, ...]:
    """List integer proper suffix values, retaining positions and duplicates."""
    word = radix_word(n)
    values = [radix_value(word[cut:]) for cut in range(1, len(word))]
    return tuple(
        sorted(
            (int(s) for s in values if s.denominator == 1 and s >= minimum),
            reverse=True,
        )
    )


def padded_suffix_credits(n: int) -> tuple[int, ...]:
    """Retain zero and integer suffix precision via canonical prefix values."""
    word = radix_word(n)
    return tuple(
        min(v2(int(radix_value(word[:cut]))), len(word) - cut)
        for cut in range(1, len(word))
    )


def radix_normalization_controls(checker: Checker, quick: bool) -> None:
    """Replay actual rank failures and check the integer-suffix scale bounds."""
    seed, end, word = 187503, 190063, '1111011011011001010'
    path = literal(seed, word)
    source, target = radix_word(seed), radix_word(end)
    checker.check(
        'exact normalized count-return words',
        source == '21202202100012112022211211020'
        and target == '21202202121002120021111102202'
        and source != target
        and radix_value(source) == seed
        and radix_value(target) == end,
    )
    checker.check(
        'same digit counts at actual selected return',
        tuple(source.count(d) for d in '012')
        == tuple(target.count(d) for d in '012')
        == (8, 9, 12)
        and selected(seed, False) == (word, 1, end)
        and path[-1] == end
        and min(path) == seed
        and max(v2(n + 1) for n in path if n % 2) == 4,
    )
    for n in (seed, end):
        k = v2(n + 1)
        after_climb = 3**k * ((n + 1) // 2**k) - 1
        checker.check(
            'preserved raw type and binary height',
            (k, v2(after_climb), n.bit_length()) == (4, 1, 18),
        )
    path = literal(31, '111110')
    checker.check(
        'unbanked suffix rank fails at selected exit',
        selected(31, False) == ('111110', 1, 121)
        and min(path) == 31
        and max(v2(n + 1) for n in path if n % 2) == 5
        and suffix_rank(31) == (5,)
        and suffix_rank(121) == (3, 6)
        and order(suffix_rank(121)) > order(suffix_rank(31)),
    )
    checker.check(
        'integer suffix creates unpaid fractional credit',
        radix_value('212') == 4
        and radix_value('2121') == Fraction(13, 2)
        and suffix_rank(47) == (1, 0, 0, 6),
    )
    for start, end, word, cap, minimum, old_seeds, new_seeds in (
        (63, 91, '111111000', 6, 1, (), (1, 1)),
        (1519, 2435, '111101110100', 4, 3, (), (5, 5)),
    ):
        path = literal(start, word)
        checker.check(
            'absolute integer-bank priority fails',
            selected(start, False) == (word, 1, end)
            and min(path) == start
            and max(v2(n + 1) for n in path if n % 2) == cap
            and integer_suffix_seeds(start, minimum) == old_seeds
            and integer_suffix_seeds(end, minimum) == new_seeds,
        )
    checker.check(
        'padded suffix rank fails at actual cap-three exit',
        selected(7, False) == ('1110', 1, 13)
        and literal(7, '1110') == [7, 11, 17, 26, 13]
        and padded_suffix_credits(7) == (0, 1, 1)
        and padded_suffix_credits(13) == (0, 1, 0, 0, 1)
        and max(v2(n + 1) for n in literal(7, '1110') if n % 2) == 3,
    )
    for start, end in ((31, 121), (63, 91)):
        old_credit, new_credit = (
            padded_suffix_credits(start),
            padded_suffix_credits(end),
        )
        old_rank = tuple(old_credit.count(i) for i in range(max(old_credit), -1, -1))
        new_rank = tuple(new_credit.count(i) for i in range(max(new_credit), -1, -1))
        checker.check(
            'padded repair pays its earlier control', order(new_rank) < order(old_rank)
        )
    for n in range(1, 129 if quick else 513):
        digits_n = radix_word(n)
        padded_credits = padded_suffix_credits(n)
        for cut in range(1, len(digits_n)):
            prefix, suffix = digits_n[:cut], digits_n[cut:]
            p, s = radix_value(prefix), radix_value(suffix)
            length = len(suffix)
            numerator = int(2**length * s)
            clipped = length if numerator == 0 else min(v2(numerator), length)
            checker.check(
                'padded prefix valuation identity', clipped == padded_credits[cut - 1]
            )
            if s.denominator != 1 or s <= 0:
                continue
            checker.check(
                'integer suffix scale bound',
                p.denominator == 1
                and p.numerator % 2**length == 0
                and n == Fraction(3, 2) ** length * p + s
                and n >= 3**length + s
                and s <= 2 * (Fraction(3, 2) ** length - 1)
                and 4 * s <= n
                and n >= 3 ** len(radix_word(int(s))) + s,
            )
    checker.check(
        'both peeling signs lie on one actual path',
        literal(7, '1110100') == [7, 11, 17, 26, 13, 20, 10, 5],
    )
    for n, drop, factor in ((26, 1, Fraction(1, 4)), (20, 2, Fraction(-1, 8))):
        old_length, new_length = len(radix_word(n)), len(radix_word(n // 2))
        old_top = Fraction(3, 2) ** (old_length - 1)
        new_top = Fraction(3, 2) ** (new_length - 1)
        defect = (n - old_top) / 2 - (n // 2 - new_top)
        checker.check(
            'exact signed leading-digit defect',
            old_length - new_length == drop and defect == new_top * factor,
        )


def quotient_controls(checker: Checker) -> None:
    """Replay exact residue returns, including the extra endpoint precision."""
    path = literal(7163, '110' * 3 + '10')
    checker.check(
        'mandatory repeated expanding-run exits',
        [path[index] for index in (0, 3, 6, 9, 11)] == [7163, 8059, 9067, 10201, 7651]
        and min(path) == 7163
        and max(v2(x + 1) for x in path if x % 2) == 2,
    )
    for compressed in (False, True):
        checker.check(
            f'47 selector {compressed}', selected(47, compressed) == ('1111010', 1, 91)
        )
        checker.check(
            f'91 selector {compressed}', selected(91, compressed) == ('1101110', 1, 175)
        )
    word = '11110101101110'
    path = literal(47, word)
    checker.check('47 full survivor word', min(path) == 47 and path[-1] == 175)
    checker.check('47 climb cap', max(map(len, word.split('0'))) == 4)
    checker.check(
        'frozen quotient rise',
        divmod(47, 128) == (0, 47) and divmod(175, 128) == (1, 47),
    )
    p, q, c = affine(word)
    checker.check('full return constants', (p, q, c) == (59049, 16384, 91897))
    checker.check('translated carry', ((p - q) * 47 + c) == 128 * q)
    checker.check('next quotient guard fails', (p + q) % q != 0)
    path = literal(1019, '110' * 3)
    checker.check('residue versus odd endpoints', path[3::3] == [1147, 1291, 1453])
    checker.check(
        'exact residue repetition', [(x - 3) % 4 for x in path[3::3]] == [0, 0, 2]
    )
    checker.check(
        'two distinct copy counts',
        (v2(1019 + 5) - 1) // 3 == 3 and (v2(1019 + 5) - 2) // 3 == 2,
    )
    anchors = (27, 121, 175, 167, 911)
    maximum = 0
    for start, endpoint in pairwise(anchors):
        word, copies, actual_endpoint = selected(start, False)
        path = literal(start, word * copies)
        maximum = max(maximum, max(v2(x + 1) for x in path if x % 2))
        checker.check(
            f'floor 27 selected witness {start}',
            actual_endpoint == endpoint and min(path) >= 27,
        )
    checker.check('floor 27 cap and residue', maximum == 6 and (911 - 175) % 32 == 0)
    p, q, c = affine('110')
    for quotient in range(512):
        eta = ((p - q) * 3 + c) // 4
        guarded = (p * quotient + eta) % q == 0
        n = 3 + 4 * quotient
        try:
            endpoint = literal(n, '110')[-1]
            actual = endpoint % 4 == 3
        except ArithmeticError:
            actual = False
        checker.check(f'full residue guard {quotient}', guarded == actual)


def ordinal_controls(checker: Checker, quick: bool) -> None:
    """Compare the canonical search with finite exhaustive base choices."""
    bound = 32 if quick else 128
    for x in range(4, bound + 1):
        choices = [digits(x, base) for base in range(2, x + 2)]
        checker.check(
            f'radix monotonicity {x}',
            all(order(a) > order(b) for a, b in pairwise(choices)),
        )
        for alpha in ((1, 0), (1, 1), (1, 7), (2, 0), (1, 0, 0), (x,)):
            admissible = [
                (base, digits(x, base))
                for base in range(2, x + 2)
                if order(digits(x, base)) < order(alpha)
            ]
            checker.check(
                f'greedy exhaustive {x} {alpha}',
                greedy(x, alpha) == (admissible[0] if admissible else None),
            )
        for remainder in range(1, 17):
            found = greedy(x, (1, remainder))
            expected = (1, min(remainder - 1, (x - 1) // 2))
            checker.check(
                f'finite tail {x} {remainder}',
                found is not None and found[1] == expected,
            )
    for minimal, expected in ((False, (121, 256)), (True, (175, 309))):
        endpoint, base, path = epoch(27, minimal)
        checker.check(
            f'epoch witness {minimal}', (endpoint, base) == expected and min(path) == 27
        )
        checker.check(
            f'epoch unpaid restart {minimal}',
            order(digits(endpoint + 1, 2)) > order(digits(28, 2)),
        )
    alpha = digits(48, 47)
    first = greedy(72, alpha)
    second = greedy(108, (1, 0))
    checker.check(
        'depleted-state literal word', literal(47, '111') == [47, 71, 107, 161]
    )
    checker.check(
        'depleted-state tail', first == (72, (1, 0)) and second == (109, (108,))
    )
    checker.check('depleted-state failure', greedy(162, (108,)) is None)
    status, _, records = trace(27, 6)
    state47 = next(record for record in records if record[0] == 47)
    checker.check(
        'relaxation is not canonical history',
        status == 'descent' and order(state47[2]) > order(alpha),
    )
    anchors = (9554395, 6128635, 3931193, 1120735, 1278031)
    alpha = digits(anchors[0] + 1, anchors[0])
    budgets = [alpha]
    for start, endpoint in pairwise(anchors):
        word, copies, actual_endpoint = selected(start, False)
        path = literal(start, word * copies)
        checker.check(
            f'depleted exit survivor {start}',
            actual_endpoint == endpoint
            and min(path) > 827503
            and max(v2(x + 1) for x in path if x % 2) <= 5,
        )
        candidate = greedy(endpoint + 1, alpha)
        if candidate is None:
            checker.check('depleted selected failure endpoint', endpoint == 1278031)
            break
        _, alpha = candidate
        budgets.append(alpha)
    else:
        checker.check('depleted selected failure occurs', False)
    checker.check(
        'depleted selected exact budgets',
        budgets == [(1, 1), (1, 0), (3931194,), (1120736,)],
    )
    _, _, records = exit_trace(827503, 5)
    supplied = next(record for record in records if record[0] == 9554395)
    checker.check(
        'depleted selected state is not canonical',
        supplied[3] == 5 and order(supplied[2]) > order((1, 1)),
    )


def trajectory_controls(checker: Checker, quick: bool) -> None:
    """Use actual floors throughout; stop rather than prove a missing tail bound."""
    seeds = (3, 7, 27, 31, 47, 7163, 187387, 827503, 19553275, 193616891)
    for seed in seeds:
        for cap in (5, 32):
            status, endpoint, records = trace(seed, cap)
            checker.check(
                f'greedy survivor control {seed} {cap}', status in ('descent', 'cap')
            )
            checker.check(
                f'original floor {seed} {cap}',
                all(record[0] >= seed for record in records),
            )
            keys = [(cap - record[3], order(record[2])) for record in records]
            checker.check(
                f'paid rank transitions {seed} {cap}',
                all(a > b for a, b in pairwise(keys)),
            )
            if status == 'descent':
                checker.check(f'actual stop {seed} {cap}', endpoint < seed)
            else:
                checker.check(
                    f'actual cap {seed} {cap}',
                    endpoint % 2 == 1 and v2(endpoint + 1) > cap,
                )
            coarse_status, coarse_endpoint, coarse = exit_trace(seed, cap)
            checker.check(
                f'selected-exit control {seed} {cap}',
                (coarse_status, coarse_endpoint) == (status, endpoint),
            )
            coarse_keys = [(cap - row[3], order(row[2])) for row in coarse]
            checker.check(
                f'selected paid rank {seed} {cap}',
                all(a > b for a, b in pairwise(coarse_keys)),
            )
            position = 0
            for index, row in enumerate(coarse):
                if index:
                    word, copies, _ = selected(coarse[index - 1][0], False)
                    position += len(word) * copies
                fine = records[position]
                checker.check(
                    f'coarse dominates finer {seed} {cap} {index}',
                    row[0] == fine[0]
                    and row[3] == fine[3]
                    and order(row[2]) >= order(fine[2]),
                )
    checker.check('trivial positive boundary', trace(1, 1)[0] == 'exhaustion')
    checker.check(
        'mandatory cap-two budget controls',
        trace(7163, 2)[0] == exit_trace(7163, 2)[0] == 'descent',
    )
    checker.check('positive twin boundary', trace(5, 2, offset=-1)[0] == 'exhaustion')
    for seed, word, offset in ((1, '10', 1), (5, '110', -1)):
        p, q, c = affine(word, offset)
        path = literal(seed, word, offset)
        checker.check(
            f'cyclic zero boundary {seed} {offset}',
            path[-1] == seed and (p - q) * seed + c == 0,
        )
    checker.check('negative cycle outside digit domain', literal(-5, '110')[-1] == -5)
    for bad in (-4, Fraction(332, 13)):
        try:
            digits(bad, 2)  # type: ignore[arg-type]
        except ValueError:
            rejected = True
        else:
            rejected = False
        checker.check(f'positive integer domain {bad}', rejected)
    n, evens, lifted = 1, 0, 1
    for index in range(24):
        digit = 3**evens if n % 2 else 0
        next_n = step(n)
        next_evens = evens + int(n % 2 == 0)
        next_lift = 3**next_evens * next_n
        checker.check(f'fixed-radix lift {index}', 2 * next_lift == 3 * lifted + digit)
        if n % 2:
            checker.check(
                f'unbounded digit formula {index}', digit == 3 ** (index // 2)
            )
        n, evens, lifted = next_n, next_evens, next_lift
    if not quick:
        r = 74
        start = (81 * 2 ** (14 * r + 9) - 91897) // 42665
        word = '11110101101110' * r
        path = literal(start, word)
        base, alpha, odd = 2, digits(start + 1, 2), 0
        all_infinite = True
        for old, new in pairwise(path):
            odd += old % 2
            candidate = greedy(new + 1, alpha, 2 * base if old % 2 else base)
            if candidate is None:
                raise ArithmeticError('L868 greedy prefix exhausted')
            base, alpha = candidate
            all_infinite = all_infinite and len(alpha) > 1 and base <= 2 ** (odd + 1)
        checker.check(
            'L868 first complete word paid',
            odd == 10 * r and all_infinite and min(path) == start,
        )
        checker.check(
            'L868 symbolic margin',
            10 * r + 1 <= 14 * r - 1 and start.bit_length() == 14 * r,
        )
        coarse = greedy(path[-1] + 1, digits(start + 1, 2))
        checker.check(
            'L868 coarse dominance',
            coarse is not None
            and order(coarse[1]) >= order(alpha)
            and coarse[0] <= base,
        )


def main() -> int:
    """Run the declared finite controls and propagate every failure."""
    arguments = evidence_parser(__doc__).parse_args()
    checker = Checker()
    quotient_controls(checker)
    ordinal_controls(checker, arguments.quick)
    trajectory_controls(checker, arguments.quick)
    canonical_tail_controls(checker, arguments.quick)
    radix_normalization_controls(checker, arguments.quick)
    ancestry_controls(checker, arguments.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
