"""Literal unit-rotation filters, valuation budgets and exchange witnesses.

Reconstruct the full specified products. No random samples, external inputs,
floating-point comparisons, cached outcomes, or assertions are used.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb


def _words(length: int, weight: int):
    """Encode the first letter in the low bit."""
    for positions in combinations(range(length), weight):
        yield sum(1 << i for i in positions)


def _carry(word: int, length: int) -> int:
    value = 0
    for i in range(length):
        if word >> i & 1:
            value = 3 * value + (1 << i)
    return value


def _center(value: int, modulus: int) -> int:
    value %= modulus
    return value if 2 * value < modulus else value - modulus


def _valuation(value: int, zero_value: int) -> int:
    return (abs(value) & -abs(value)).bit_length() - 1 if value else zero_value


def _moment(histogram: Counter, q: Fraction) -> Fraction:
    return sum((count * q**(-v) for v, count in histogram.items()), Fraction())


def _exchange_at_one(word: int, value: int, error: int, d: int, h: int):
    """Classify the actual swap, testing its partner's whole two-time history."""
    if (word >> 2 & 1) == (word >> 3 & 1):
        return 'fixed', True
    partner = word ^ (3 << 2)
    other_value = _carry(partner, 24)
    other_zero = _center(other_value * pow(2, -1, d), d)
    # Every word in this original slice starts with zero.
    other_one = _center((other_value // 2) * pow(2, -1, d), d)
    partner_alive = abs(other_zero) <= h and abs(other_one) <= h
    suffix_weight = (word >> 4).bit_count()
    signed_jump = (1 if word >> 2 & 1 else -1) * 3**suffix_weight
    literal = (other_value - value) == 4 * signed_jump
    if partner_alive:
        literal &= other_one - error == signed_jump
        literal &= (other_one - error) % 2 == 1
        return 'paired', literal
    return 'boundary', literal


def _cell(length: int, weight: int) -> dict:
    m, a, j = length // 2, length // 2 - 1, weight // 2 - 1
    k2 = weight - j
    delta = (1 << length) - 3**weight
    d = abs(delta)
    inverse_two = pow(2, -1, d)
    h = (d - 1) // 8
    horizon = h.bit_length()
    q = Fraction(401, 800)
    counts = [0] * (horizon + 1)
    even = [0] * horizon
    odd = [0] * horizon
    escapes = [0] * horizon
    histograms = [Counter() for _ in counts]
    nonzero_histograms = [Counter() for _ in counts]
    exchange_counts, exchange_signs = Counter(), Counter()
    total = closed = 0
    literal_ok = winding_ok = shadow_ok = terminal_ok = exchange_ok = True
    right_words = [(v, _carry(v, m)) for v in _words(m, k2 - 1)]
    for u in _words(m - 2, j):
        su = _carry(u, m - 2)
        for v, sv in right_words:
            word = (u << 1) | (1 << a) | (v << (a + 1))
            raw = 3**k2 * su + (1 << a) * sv + (1 << (a - 1)) * 3**(k2 - 1)
            initial_value = _carry(word, length)
            literal_ok &= initial_value == 2 * raw
            total += 1
            is_closed = initial_value % d == 0
            closed += is_closed
            value = initial_value
            error = _center(value * inverse_two, d)
            alive = abs(error) <= h
            for t in range(horizon + 1):
                if not alive:
                    break
                counts[t] += 1
                val = _valuation(error, horizon - t)
                histograms[t][min(val, horizon - t)] += 1
                if error:
                    nonzero_histograms[t][val] += 1
                shadow, remainder = divmod(value - 2 * error, delta)
                bit = word >> (t % length) & 1
                shadow_ok &= remainder == 0 and shadow % 2 == bit
                shadow_ok &= shadow >= 0 if delta > 0 else shadow <= 0
                if (length, weight, t) == (24, 14, 1):
                    kind, correct = _exchange_at_one(word, initial_value, error, d, h)
                    exchange_counts[kind] += 1
                    exchange_signs[kind] += 1 if error % 2 == 0 else -1
                    exchange_ok &= correct
                if t == horizon:
                    break
                if error % 2:
                    odd[t] += 1
                else:
                    even[t] += 1
                    escapes[t] += bit == 1 and 3 * abs(error) > 2 * h
                numerator = 3**bit * value + bit * delta
                literal_ok &= numerator % 2 == 0
                next_value = numerator // 2
                next_error = _center(next_value * inverse_two, d)
                next_alive = abs(next_error) <= h
                if next_alive:
                    winding_ok &= 2 * next_error == 3**bit * error
                    next_shadow, rem = divmod(next_value - 2 * next_error, delta)
                    shadow_ok &= rem == 0 and 2 * next_shadow == 3**bit * shadow + bit
                value, error, alive = next_value, next_error, next_alive
            terminal_ok &= alive == is_closed

    moments = [_moment(histogram, q) for histogram in histograms]
    nonzero_moments = [_moment(histogram, q) for histogram in nonzero_histograms]
    tails = [sum(count for val, count in histograms[0].items() if val >= r)
             for r in range(1, horizon + 1)]
    tail_moment = counts[0] + (1 / q - 1) * sum(
        (q**(-(r - 1)) * count for r, count in enumerate(tails, 1)), Fraction())
    zero_bill = d * sum((q**(horizon - 1 - t) * (1 - q) * closed
                         for t in range(horizon)), Fraction())
    return {
        'size': total == comb(m - 2, j) * comb(m, k2 - 1),
        'literal': literal_ok,
        'winding': winding_ok,
        'shadow': shadow_ok,
        'terminal': terminal_ok and counts[-1] == closed,
        'balance': all(counts[t] == even[t] + odd[t]
                       and counts[t + 1] == even[t] - escapes[t]
                       for t in range(horizon)),
        'valuation': moments[0] == tail_moment
        and moments[-1] == closed and tails[-1] == closed
        and all(moments[t + 1] <= q * moments[t] for t in range(horizon)),
        'zero_bill': zero_bill == d * closed * (1 - q**horizon)
        and nonzero_moments[-1] == 0
        and all(nonzero_moments[t + 1] <= q * nonzero_moments[t]
                for t in range(horizon)),
        'counts': counts, 'even': even, 'odd': odd, 'escapes': escapes,
        'closed': closed, 'moment': moments[0] / total,
        'valuation_counts': histograms[0],
        'exchange': exchange_ok,
        'exchange_counts': exchange_counts, 'exchange_signs': exchange_signs,
    }


def unit_rotation_checks() -> dict[str, bool]:
    """Check complete products and exact counterexamples at their stated scope."""
    results = {}
    cells = {(n, k): _cell(n, k) for n, k in ((24, 14), (22, 14), (6, 3))}
    for name, explanation in (
        ('size', 'complete original crossing products'),
        ('literal', 'literal offset and signed rotation carries'),
        ('winding', 'no winding on every surviving unit edge'),
        ('shadow', 'integer shadows with the conductor sign retained'),
        ('terminal', 'finite unit horizon equals the actual zero phase'),
        ('balance', 'signed parity-minus-real-escape identity'),
        ('valuation', 'contracting valuation weights and exact initial tail sum'),
        ('zero_bill', 'nonzero weights leave exactly the terminal zero bill'),
    ):
        results[explanation] = all(cell[name] for cell in cells.values())

    positive = cells[24, 14]
    results['positive unit-filter counts and strict failure of uncharged contraction'] = (
        positive['counts'] == [41569, 19464, 10360, 4940, 2142, 1041, 450,
                               183, 77, 1, 1] + [0] * 11
        and positive['even'][1:3] == [10360, 5209]
        and positive['odd'][1:3] == [9104, 5151]
        and positive['escapes'][1:3] == [0, 269]
        and 800 * positive['counts'][2] > 401 * positive['counts'][1])
    results['adjacent exchange cancellation and its actual signed boundary'] = (
        positive['exchange']
        and positive['exchange_counts'] == {'fixed': 9156, 'boundary': 6184, 'paired': 4124}
        and positive['exchange_signs'] == {'fixed': 1172, 'boundary': 84, 'paired': 0})
    results['negative product retains its two terminal closing labels'] = cells[22, 14]['closed'] == 2
    results['valuation tail identity has a nonzero positive finite moment'] = (
        1 < positive['moment'] < 2
        and positive['valuation_counts'] == {
            0: 22105, 1: 9104, 2: 5151, 3: 2920, 4: 1195, 5: 597,
            6: 303, 7: 106, 8: 84, 9: 3, 10: 1})

    word = tuple(map(int, '010010110111111010011010'))
    d = 2**24 - 3**14
    errors = []
    for t in range(3):
        rotated = word[t:] + word[:t]
        encoded = sum(bit << i for i, bit in enumerate(rotated))
        errors.append(_center(_carry(encoded, 24) * pow(2, -1, d), d))
    results['intermediate unit test catches the specified missed excursion'] = (
        errors == [14438, 7219, -5986295]
        and abs(errors[0]) <= (d - 1) // 8
        and abs(errors[1]) <= (d - 1) // 8 < abs(errors[2]))

    point, negative_bits = -17, []
    for _ in range(11):
        bit = point % 2
        negative_bits.append(bit)
        point = (3 * point + 1) // 2 if bit else point // 2
    controls_ok = point == -17 and sum(negative_bits) == 7
    for bits, delta in (((0, 1) * 3, 37), (tuple(negative_bits), -139)):
        for t in range(len(bits)):
            rotated = bits[t:] + bits[:t]
            encoded = sum(bit << i for i, bit in enumerate(rotated))
            value = _carry(encoded, len(bits))
            controls_ok &= value % delta == 0
            controls_ok &= (value // delta > 0) == (delta > 0)
    results['trivial positive and actual negative cycles survive every rotation'] = controls_ok

    # A common additive translation preserves the norm profile but not (48).
    original = [_center(_carry(w, 3) * 3, 5) for w in (1, 4)]
    shifted = [_center(_carry(w, 3) * 3 + 1, 5) for w in (1, 4)]
    results['mutation: a translated residue loses literal homogeneous transport'] = (
        (2 * original[1] - 3 * original[0]) % 5 == 0
        and (2 * shifted[1] - 3 * shifted[0]) % 5 != 0)
    return results


def _balanced_complement(word: int, length: int) -> tuple[int, int]:
    balance = 0
    for i in range(length):
        balance += 2 * (word >> i & 1) - 1
        if balance == 0:
            return word ^ ((1 << (i + 1)) - 1), i + 1
    return word, 0


def longer_exchange_checks() -> dict[str, bool]:
    """Reconstruct all short fibers and the unbounded-history control family."""
    involution = fixed_counts = literal_jump = True
    for length in range(1, 13):
        fixed = Counter()
        for word in range(1 << length):
            other, size = _balanced_complement(word, length)
            restored, other_size = _balanced_complement(other, length)
            involution &= restored == word and other_size == size
            involution &= other.bit_count() == word.bit_count()
            if size:
                mask, r = (1 << size) - 1, size // 2
                jump = _carry(other & mask, size) - _carry(word & mask, size)
                literal_jump &= (word ^ other) & 1 == 1
                literal_jump &= jump % 2 == 1
                literal_jump &= jump * (1 if word & 1 else -1) > 0
                literal_jump &= abs(jump) <= (2**r - 1) * (3**r - 2**r)
                for first_bit in (0, 1):
                    full, partner = (word << 1) | first_bit, (other << 1) | first_bit
                    literal_jump &= (
                        _carry(partner, length + 1) - _carry(full, length + 1)
                        == 2 * 3**((word >> size).bit_count()) * jump)
            else:
                fixed[word.bit_count()] += 1
        fixed_counts &= all(length * fixed[k] == abs(2 * k - length) * comb(length, k)
                            for k in range(length + 1))

    late_boundary = True
    for m in range(6, 21, 2):
        length, d = 2 * m, 4**m - 3**m
        h, inverse_two = (d - 1) // 8, pow(2, -1, d)
        t, a, j = length - 4, m - 1, m // 2 - 1
        word = sum(1 << i for i in range(1, length, 2))
        suffix, size = _balanced_complement(word >> (t + 1), length - t - 1)
        partner = (word & ((1 << (t + 1)) - 1)) | (suffix << (t + 1))
        late_boundary &= size == 2 and partner == word ^ (3 << (t + 1))
        late_boundary &= (word >> a & 1) == 1 and (word & ((1 << a) - 1)).bit_count() == j
        late_boundary &= _carry(word, length) == 2 * d and d >= 2**(length - 1)
        value, errors = _carry(partner, length), []
        for i in range(t + 1):
            errors.append(_center(value * inverse_two, d))
            bit = partner >> i & 1
            value = (3**bit * value + bit * d) // 2
        late_boundary &= errors[0] == 3 * 2**(length - 4) > h
        late_boundary &= errors[t] == 3**(m - 1) <= h
        late_boundary &= t == h.bit_length() - 1 and 11 * 3**(m - 1) + 1 <= 4**m
    return {
        'balanced-prefix exchange is an involution with its exact fixed fractions':
            involution and fixed_counts,
        'balanced-prefix literal jumps are odd with their signed carry bounds': literal_jump,
        'late repeated-trivial control has a close partner lost at time zero': late_boundary,
    }
