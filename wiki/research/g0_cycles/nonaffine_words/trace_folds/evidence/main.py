"""Exact half-chain and trace-fold controls.

From the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/trace_folds/evidence/main.py

Full and --quick run the same checks, normally in less than a second.
Integer/Fraction arithmetic, standard library and tools.Checker/evidence_parser
only. Inputs below retain the witnesses and the complete small-cell bounds.
Checks literal phases, inverse and actual-period guards, trace decoding and
all offsets at fixed counts, and complete kernel exchanges in two cells.
The written proof, not these finite checks, gives the arbitrary-prefix result.
No unrestricted ordinary-source selection or Collatz exclusion is checked.
"""

from fractions import Fraction
from itertools import combinations
from math import gcd

from tools import Checker, evidence_parser


def need(condition, message):
    if not condition:
        raise ValueError(message)


def carry(word, multiplier=3):
    result, offset = 0, 0
    for i, exponent in enumerate(word):
        result += multiplier ** (len(word) - 1 - i) * 2**offset
        offset += exponent
    return result


def determinant(word, multiplier=3):
    return 2**sum(word) - multiplier**len(word)


def valuation(value):
    need(value > 0, 'positive valuation input')
    return (value & -value).bit_length() - 1


def words(length, total):
    for cuts in combinations(range(1, total), length - 1):
        offsets = (0,) + cuts + (total,)
        yield tuple(offsets[i + 1] - offsets[i] for i in range(length))


def phases(word, forcing, multiplier=3):
    result = [Fraction(forcing * carry(word, multiplier), determinant(word, multiplier))]
    for exponent in word:
        result.append((multiplier * result[-1] + forcing) / 2**exponent)
    need(result[-1] == result[0], 'literal closure')
    return result[:-1]


def integer_phases(word, forcing, multiplier=3):
    result = phases(word, forcing, multiplier)
    need(all(x.denominator == 1 and x.numerator % 2 for x in result), 'all integer odd phases')
    for i, exponent in enumerate(word):
        numerator = multiplier * int(result[i]) + forcing
        need(valuation(abs(numerator)) == exponent, 'exact literal exponent')
        need(Fraction(numerator, 2**exponent) == result[(i + 1) % len(word)], 'literal edge')
    return result


def offsets(word):
    length, total = len(word), sum(word)
    need(length % 2 == total % 2 == 0, 'half counts')
    doubled = word + word
    return [i for i in range(length) if sum(doubled[i:i + length // 2]) == total // 2]


def decode(value, length, total):
    if value <= 0 or value % 2 == 0:
        return None
    remaining, prefix = value, []
    for i in range(length):
        if remaining <= 0:
            return None
        offset = valuation(remaining)
        if (i == 0 and offset != 0) or (prefix and offset <= prefix[-1]) or offset >= total:
            return None
        prefix.append(offset)
        remaining -= 3 ** (length - 1 - i) * 2**offset
    if remaining:
        return None
    return tuple(prefix[i + 1] - prefix[i] for i in range(length - 1)) + (total - prefix[-1],)


def actual(seed, forcing, limit=400):
    orbit, seen = [], {}
    value = seed
    for _ in range(limit):
        if value in seen:
            start = seen[value]
            return orbit[:start], orbit[start:]
        seen[value] = len(orbit)
        orbit.append(value)
        numerator = 3 * value + forcing
        value = numerator // 2**valuation(numerator)
    raise ValueError('actual return exceeded explicit limit')


def trace_controls():
    controls = [
        ((1, 1, 2, 2, 1, 1, 3, 3), 11, 20, 0),
        ((1, 1, 3, 1, 3, 1), 59, 6, 0),
        ((1, 1, 1, 1, 3, 2, 1, 3, 3, 1, 3, 1, 1, 1, 1, 2), 1631, 792, 792),
        ((1, 1, 1, 2, 3) * 2, 13 * 186793, 35, 35),
    ]
    for word, forcing, expected_count, expected_admitted in controls:
        length, total = len(word) // 2, sum(word) // 2
        minus, plus = 2**total - 3**length, 2**total + 3**length
        orbit = integer_phases(word, forcing)
        table = {carry(w): w for w in words(length, total)}
        need(len(table) == expected_count, 'complete distinct carry cell')
        for value, w in table.items():
            need(decode(value, length, total) == w, 'decoder round trip')
        admitted = {w for c, w in table.items() if forcing * c % minus == 0}
        need(len(admitted) == expected_admitted, 'complete admission cell')
        for i in offsets(word):
            rotated = word[i:] + word[:i]
            left, right = carry(rotated[:length]), carry(rotated[length:])
            x, y = orbit[i], orbit[(i + length) % len(word)]
            need(x + y == Fraction(forcing * (left + right), minus), 'half sum')
            need(y - x == Fraction(forcing * (left - right), plus), 'half difference')
            binary = valuation(left + right)
            normalized = (left + right) // 2**binary
            seed = (x + y) / 2**binary
            need(seed == Fraction(forcing * normalized, minus), 'trace anchor')
            need(seed.denominator == 1 and seed.numerator % 2, 'trace integer odd')
            repaired = {w for c, w in table.items()
                        if Fraction(forcing * (c - normalized), minus).denominator == 1}
            need(repaired == admitted, 'all integer offsets equal admitted cell')
            target = decode(normalized, length, total)
            if forcing in (11, 59):
                need(target is None, 'small trace membership failure')
                _, cycle = actual(int(seed), forcing)
                need(cycle == [forcing], 'trace fixed-point collapse')
            if forcing == 1631 and i == 0:
                need(normalized == 12081 and target is None, 'large trace rejection')
                transient, cycle = actual(int(seed), forcing)
                need(transient == [12081, 18937, 29221, 44647, 33893], 'actual transient')
                need(len(cycle) == 16 and set(cycle) == set(orbit), 'returns to source period')
            if forcing == 13 * 186793:
                need(target is not None, 'repeated-word decoder calibration')
                need(len(set(orbit)) == len(set(integer_phases(target, forcing))) == 5,
                     'repeated presentation gives no actual rank payment')


def factor_witness():
    left = (1, 1, 1, 1, 3, 2, 1, 3)
    right = (3, 1, 3, 1, 1, 1, 1, 2)
    word = left + right
    need((carry(left), carry(right)) == (9409, 38915), 'retained half carries')
    need((determinant(word), carry(word)) == (24062143, 380524129), 'full source')
    need(gcd(determinant(word), carry(word)) == 14753, 'exact cancelled factor')
    orbit = integer_phases(word, 1631)
    expected = [25793, 39505, 60073, 90925, 137203, 51655, 39149, 59539,
                22531, 8653, 13795, 5377, 8881, 14137, 22021, 33847]
    need(orbit == expected and len(set(orbit)) == 16, 'literal primitive native cycle')
    need(min(phases(word, 1)) == Fraction(5377, 1631) > 3, 'all normalized phases above three')
    need((carry(left) + carry(right)) % 1631 == 1025, 'missing minus-factor admission')
    no_chain = (1,) * 9 + (7,)
    need(not offsets(no_chain), 'divisible counts without a chain')
    need(min(phases(no_chain, 1)) == Fraction(58025, 6487) > 3, 'no-chain normalized minimum')


def kernel(word, modulus):
    offset, result = 0, []
    for i, exponent in enumerate(word):
        result.append(pow(2, offset, modulus) * pow(3, -i, modulus) % modulus)
        offset += exponent
    return tuple(sorted(result))


def kernel_cells():
    for word, forcing, modulus, expected_hits, expected_extra in (
        ((1, 1, 2, 2, 1, 1, 3, 3), 11, 9823, 8, 0),
        ((1, 1, 2, 2, 1, 1, 3, 3), 11, 893, 8, 0),
        ((1, 1, 1, 1, 1, 5), 59, 295, 6, 0),
        ((1, 1, 1, 1, 1, 5), 59, 5, 12, 6),
    ):
        rotations = {word[i:] + word[:i] for i in range(len(word))}
        keys = {kernel(w, modulus) for w in rotations}
        hits = {w for w in words(len(word), sum(word)) if kernel(w, modulus) in keys}
        need((len(hits), len(hits - rotations)) == (expected_hits, expected_extra), 'all-anchor kernel cell')
        for w in hits:
            integer_phases(w, forcing)
            length, total = len(w) // 2, sum(w) // 2
            minus = 2**total - 3**length
            for i in offsets(w):
                arc = (w + w)[i:i + length]
                need(forcing * carry(arc) % minus != 0, 'no admitted half-piece')
        if expected_extra:
            target = (1, 1, 3, 1, 3, 1)
            need(hits - rotations == {target[i:] + target[:i] for i in range(6)}, 'exact nonrotation repair')
            need(integer_phases(target, 59) == [301, 481, 751, 289, 463, 181], 'exchanged native phases')
    need(sorted(carry(w) for w in words(3, 5)) == [19, 23, 29, 31, 37, 49], 'complete small carries')


def prefix_family():
    u, v, f = (2, 1, 2, 1, 1, 3), (2, 2, 2, 1, 2, 1), (3, 1, 1, 1, 1, 3)
    need((carry(u), carry(v), carry(f)) == (1391, 2471, 1931), 'tail carry identity')
    prefixes = [(), (2,), (1, 2, 2), (3, 1, 1, 2), (1, 3, 2, 1, 2), (2,) * 20,
                (1, 2, 2, 1, 2, 1, 3, 2, 1, 2, 2, 1, 2, 2, 1, 3, 1, 2, 2, 1)]
    for prefix in prefixes:
        left, right, target = prefix + u, prefix + v, prefix + f
        source = left + right
        length, total = len(left), sum(left)
        need(carry(left) + carry(right) == 2 * carry(target), 'prefixed carry identity')
        forcing = determinant(source) // gcd(determinant(source), carry(source))
        need(forcing > 1 and forcing % 2, 'native forcing and ordinary-source obstruction')
        source_phases = integer_phases(source, forcing)
        target_phases = integer_phases(target, forcing)
        need(min(source_phases + target_phases) > 0, 'positive cycles')
        need(len(set(source_phases)) == 2 * length, 'actual primitive source period')
        need(1 < len(set(target_phases)) <= length, 'actual strict target period decrease')
        x, y, z = source_phases[0], source_phases[length], target_phases[0]
        plus = 2**total + 3**length
        need(z == (x + y) / 2, 'literal mean anchor')
        need(z - Fraction(forcing * (carry(left) - carry(right)), 2 * plus) == x,
             'guarded source inverse')
        unit_difference = abs(Fraction(carry(left) - carry(right), plus))
        need(0 < unit_difference < Fraction(1080, 1024) < 2, 'ordinary spacing obstruction')
    need(carry(u, 5) + carry(v, 5) - 2 * carry(f, 5) == -4496, 'multiplier-five defect')


def quarter_sum():
    left, right, target = (1, 2, 1, 1, 3), (2, 2, 1, 2, 1), (1, 1, 1, 1, 4)
    need((carry(left), carry(right), carry(target)) == (287, 557, 211), 'quarter carries')
    source_phases, target_phases = integer_phases(left + right, 6487), integer_phases(target, 6487)
    need(source_phases == [212333, 321743, 242929, 367637, 554699,
                           208823, 158239, 120301, 183695, 139393], 'quarter source')
    need(target_phases == [105289, 161177, 245009, 370757, 559379], 'quarter target')
    need(target_phases[0] == (source_phases[0] + source_phases[5]) / 4, 'quarter anchor')
    need((len(set(source_phases)), len(set(target_phases))) == (10, 5), 'quarter actual periods')
    need(max(source_phases) == 554699 < 559379 == max(target_phases), 'maximum rise is allowed')
    need((target_phases[0] / 6487).denominator == 13, 'remaining ordinary denominator')


def map_controls():
    controls = [
        (3, -1, (1, 2), 5), (3, -1, (1, 1, 1, 2, 1, 1, 4), 17),
        (5, 1, (1, 1, 5), 13), (5, 1, (3, 1, 3), 27),
        (3, 1, (1,), -1), (3, 1, (1, 2), -5),
        (3, 1, (1, 1, 1, 2, 1, 1, 4), -17),
        (3, 5, (1, 1, 3), 19), (3, 5, (1, 2, 2), 23),
    ]
    for multiplier, forcing, word, anchor in controls:
        orbit = integer_phases(word, forcing, multiplier)
        need(orbit[0] == anchor and len(set(orbit)) == len(word), 'named primitive control')
        need(gcd(len(word), sum(word)) == 1, 'outside divisible-count domain')
    repeated = (1, 1, 1, 2, 3) * 2
    need((determinant(repeated), carry(repeated)) == (13 * 499, 227 * 499),
         'full repeated target conductor cancellation')
    prime_source = (1,) * 12 + (2, 3, 7)
    need(len(set(integer_phases(prime_source, 13 * 186793))) == 15, 'original prime primitive source')


def main():
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    for test in (factor_witness, trace_controls, kernel_cells, prefix_family, quarter_sum, map_controls):
        try:
            test()
        except (ArithmeticError, ValueError, KeyError) as error:
            checks.check(test.__name__, False, str(error))
        else:
            checks.check(test.__name__, True)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
