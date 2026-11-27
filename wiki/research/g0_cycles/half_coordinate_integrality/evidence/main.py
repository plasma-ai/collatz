"""Exact half-conductor and inverse-lift diagnostic, not a cycle exclusion.

Checks every positive word at (K,A)=(10,16), three primitive rational
witnesses, three finite integer shadows and seven signed/multiplier
controls. Uses no search bound as a universal premise. Run from the
repository root with uv run --no-sync python -O followed by this path.
Expected runtime is a few seconds. No files are written.
"""

import json
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb, gcd

from tools import Checker, evidence_parser


CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(str(label), bool(condition)):
        raise ArithmeticError(label)


def numerator(word, multiplier=3, offset=1):
    total, prefix = 0, 0
    for i, e in enumerate(word):
        total += multiplier ** (len(word) - 1 - i) * 2 ** prefix
        prefix += e
    return offset * total


def primitive(word):
    n = len(word)
    return all(word != word[d:] + word[:d] for d in range(1, n))


def residue(x, modulus):
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def bounded_lift(s, u, plus):
    """Exact odd-denominator/height intersection at a specified precision."""
    require(s.denominator == 1 and s > abs(u), 'bounded-lift positive domain')
    bits = (2 * int(s) * plus).bit_length()
    modulus = 2 ** bits
    require(modulus > 2 * s * plus, 'proved lift precision')
    r = residue(u, modulus)
    if r >= modulus // 2:
        r -= modulus
    inside = abs(r) < s
    require(inside == (u.denominator == 1), 'bounded residue iff ordinary integrality')
    return {'S': int(s), 'U': str(u), 'M': plus, 'bits': bits,
            'centered_residue': r, 'inside': inside}


def check_word(word, multiplier=3, offset=1, details=False):
    require(bool(word) and all(isinstance(e, int) and e >= 1 for e in word),
            'positive integer exponent word')
    k, total = len(word), sum(word)
    require(k % 2 == 0 and total % 2 == 0, 'even-even totals')
    t, a = k // 2, total // 2
    minus, plus = 2 ** a - multiplier ** t, 2 ** a + multiplier ** t
    delta = minus * plus
    require(delta != 0 and gcd(minus, plus) == 1, 'coprime half factors')
    rho = numerator(word, multiplier, offset)
    x = Fraction(rho, delta)
    xs = []
    for e in word:
        xs.append(x)
        require(x.numerator % 2 != 0 and x.denominator % 2 != 0,
                'odd 2-adic phase')
        x = (multiplier * x + offset) / 2 ** e
    require(x == xs[0], 'literal full return')
    q = xs[0].denominator
    require(all(y.denominator == q for y in xs), 'one reduced denominator')

    hs, ss, us, alphas, qs, cs = [], [], [], [], [], []
    double_word = word * 2
    for i in range(k):
        h = sum(double_word[i:i+t]) - a
        hs.append(h)
        left, right = max(-h, 0), max(h, 0)
        s = 2 ** left * xs[i] + 2 ** right * xs[(i+t) % k]
        u = 2 ** left * xs[i] - 2 ** right * xs[(i+t) % k]
        ss.append(s)
        us.append(u)
        qs.append(offset * (2 ** left + 2 ** right))
        cs.append(offset * (2 ** left - 2 ** right))
        require(abs(minus) % s.denominator == 0, 'sum denominator half factor')
        require(plus % u.denominator == 0, 'difference denominator half factor')
        require(s.denominator == gcd(q, abs(minus)), 'exact sum factor')
        require(u.denominator == gcd(q, plus), 'exact difference factor')
        require(s.denominator * u.denominator == q, 'exact denominator product')
        require(s + u == 2 ** (left + 1) * xs[i], 'first inverse identity')
        require(s - u == 2 ** (right + 1) * xs[(i+t) % k], 'second inverse identity')
        require(residue(s + u, 2 ** (left + 2)) == 2 ** (left + 1),
                'first dyadic odd-lift congruence')
        require(residue(s - u, 2 ** (right + 2)) == 2 ** (right + 1),
                'second dyadic odd-lift congruence')
        require((s.denominator == u.denominator == 1) == (q == 1),
                'full ordinary integer lift iff both coordinates integral')
        if multiplier == 3 and offset == 1 and delta > 0:
            require(s > abs(u), 'rational positive inverse lift')

    for i in range(k):
        j = (i + 1) % k
        alpha = word[i] + min(hs[j], 0) - min(hs[i], 0)
        alphas.append(alpha)
        require(alpha >= 1, 'positive normalized exponent')
        require(2 ** alpha * ss[j] == multiplier * ss[i] + qs[i], 'sum recurrence')
        require(2 ** alpha * us[j] == multiplier * us[i] + cs[i], 'difference recurrence')
        require(ss[(i+t) % k] == ss[i], 'periodic sum')
        require(us[(i+t) % k] == -us[i], 'antiperiodic difference')
    require(sum(alphas[:t]) == a, 'normalized half total')

    bs = bu = prefix = 0
    for i in range(t):
        weight = multiplier ** (t - 1 - i) * 2 ** prefix
        bs += weight * qs[i]
        bu += weight * cs[i]
        prefix += alphas[i]
    require(ss[0] == Fraction(bs, minus), 'closed sum numerator')
    require(us[0] == Fraction(-bu, plus), 'closed difference numerator')
    require(plus * bs - minus * bu == 2 ** (max(-hs[0], 0) + 1) * rho,
            'full-conductor recombination')
    require(gcd(bs, minus) == gcd(rho, minus), 'sum numerator gcd')
    require(gcd(bu, plus) == gcd(rho, plus), 'difference numerator gcd')

    row = {'q': q, 'qS': ss[0].denominator, 'qU': us[0].denominator,
           'primitive': primitive(word), 'blocks': sum(e > 1 for e in word)}
    if details:
        row.update({'word': word, 'multiplier': multiplier, 'offset': offset,
                    'D': minus, 'M': plus, 'rho': rho, 'B_S': bs, 'B_U': bu,
                    'states': list(map(str, xs)), 'h': hs,
                    'alpha': alphas[:t], 'S': list(map(str, ss[:t])),
                    'U': list(map(str, us[:t])), 'minimum': str(min(xs))})
    return row


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    word = (1, 2, 2, 2, 4, 1, 1, 1, 1, 1)
    counterfeit = check_word(word, details=True)
    require(counterfeit['q'] == 499 and counterfeit['qS'] == 1
            and counterfeit['qU'] == 499, 'retained counterfeit factor split')
    require(counterfeit['S'] == ['163', '249', '189', '143', '108'], 'counterfeit sums')
    require(counterfeit['U'] == ['1257/499', '139/499', '-769/499', '-951/499', '-838/499'],
            'counterfeit differences')
    require((counterfeit['D'], counterfeit['M'], counterfeit['B_S'], counterfeit['B_U'],
             counterfeit['minimum']) == (13, 499, 2119, -1257, '5005/499'),
            'counterfeit exact arithmetic data')
    require(counterfeit['primitive'], 'counterfeit primitive period')
    require(Fraction(counterfeit['minimum']) > 10, 'counterfeit positive height')

    # The two primitive quotient fixtures retain the opposite conductor
    # component. The small-cell repeated words must not be extrapolated
    # to a claim that integral U forces a repeated source.
    w10 = (2, 1, 2, 1, 2, 1, 4, 2, 1, 3, 1, 1, 1, 1, 1, 1, 1, 2, 3, 1)
    base23 = (1, 2, 1, 2, 2, 1, 1, 1, 2, 1, 2, 2, 2, 2, 2, 1, 2, 1, 2, 2, 1, 2, 2)
    d0 = (0, 1, 0, 0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 1, 0, 0)
    d1 = (0, 1, 1, 2, 2, 1, 1, 1, 1, 2, 2, 1, 1, 1, 1, 1, 1, 2, 2, 1, 0, 0, 0, 0)
    w23 = tuple(e + ds[i+1] - ds[i] + (1-2*b if i == 22 else 0)
                for b, ds in enumerate((d0, d1)) for i, e in enumerate(base23))
    opposite = []
    for w, expected_q, expected_m, expected_bs, expected_bu, expected_min in (
        (w10, 6487, 124585, 873447, -124585, '54185/6487'),
        (w23, 43295774645, 231582132299, 3162214784199,
         -1621074926093, '255759507371/43295774645'),
    ):
        row = check_word(w, details=True)
        require(row['primitive'], 'opposite-cancellation source primitive')
        require(row['q'] == row['qS'] == expected_q and row['qU'] == 1,
                'opposite-cancellation factor split')
        require((row['D'], row['M'], row['B_S'], row['B_U'], row['minimum'])
                == (expected_q, expected_m, expected_bs, expected_bu, expected_min),
                'opposite-cancellation exact arithmetic data')
        require(Fraction(row['minimum']) > (5 if len(w) == 46 else 3),
                'opposite-cancellation positive height')
        opposite.append(row)

    # Positive integers can follow arbitrarily many repetitions of the
    # noninteger rational orbit's word. This is only a finite diagnostic
    # of the symbolic 2-adic statement on the owning research page.
    shadows = []
    for bits in (16, 64, 257):
        repeats = (bits + sum(word) - 1) // sum(word)
        itinerary = word * repeats
        cylinder_bits = sum(itinerary) + 1
        modulus = 2 ** cylinder_bits
        start = residue(Fraction(counterfeit['states'][0]), modulus)
        current = start
        require(current > 0 and current % 2 == 1, 'positive integer cylinder start')
        for e in itinerary:
            value = 3 * current + 1
            exact_e = (value & -value).bit_length() - 1
            require(exact_e == e, 'integer shadow exact valuation')
            current = value // 2 ** e
        # A shadowed finite itinerary is not a periodic integer orbit.
        require(current != start, 'integer shadow does not close')
        shadows.append({'requested_bits': bits, 'repetitions': repeats,
                        'cylinder_bits': cylinder_bits,
                        'start': start, 'end': current})

    require([(row['repetitions'], row['cylinder_bits']) for row in shadows]
            == [(1, 17), (4, 65), (17, 273)], 'declared integer shadow domain')
    require((shadows[0]['start'], shadows[0]['end']) == (23723, 21383),
            'displayed one-repetition integer shadow')

    counts, primitive_counts = Counter(), Counter()
    bounded_lifts = []
    small_blocks = Counter()
    for cuts in combinations(range(1, 16), 9):
        points = (0,) + cuts + (16,)
        e = tuple(points[i+1] - points[i] for i in range(10))
        row = check_word(e)
        key = f"{row['qS']},{row['qU']}"
        counts[key] += 1
        if row['primitive']:
            primitive_counts[key] += 1
        if row['qS'] == 1:
            detail = check_word(e, details=True)
            bounded_lifts.append(bounded_lift(Fraction(detail['S'][0]),
                                             Fraction(detail['U'][0]), detail['M']))
        if row['blocks'] <= 2:
            small_blocks[f"m={row['blocks']},q={row['q']}"] += 1
    require(sum(counts.values()) == comb(15, 9) == 5005, 'complete positive cell')
    require(dict(counts) == {'1,499': 410, '13,1': 35, '13,499': 4560},
            'complete denominator split counts')
    require(dict(primitive_counts) == {'1,499': 410, '13,499': 4560},
            'complete primitive word counts')
    require(dict(small_blocks) == {'m=1,q=6487': 10, 'm=2,q=13': 5,
                                  'm=2,q=499': 10, 'm=2,q=6487': 210},
            'complete one-block and two-block presentations')
    require(counts.get('1,1', 0) == 0, 'no integral word in this finite cell')
    require(len(bounded_lifts) == 410 and not any(row['inside'] for row in bounded_lifts),
            'complete integral-sum bounded-lift subdomain')

    controls = []
    bounded_controls = []
    for p, c, e, start in (
        (3, -1, (1, 2), 5),
        (3, -1, (1, 1, 1, 2, 1, 1, 4), 17),
        (3, 1, (1,), -1),
        (3, 1, (1, 2), -5),
        (3, 1, (1, 1, 1, 2, 1, 1, 4), -17),
        (5, 1, (1, 1, 5), 13),
        (5, 1, (1, 3, 3), 17),
    ):
        # Doubling the literal control provides an even-even presentation.
        row = check_word(e * 2, p, c, details=True)
        require(Fraction(row['states'][0]) == start, 'literal control start')
        require(row['q'] == row['qS'] == row['qU'] == 1, 'integer controls accepted')
        if start > 0:
            require(Fraction(row['U'][0]) == 0, 'doubled positive control difference')
            bounded_controls.append(bounded_lift(Fraction(row['S'][0]),
                                                Fraction(row['U'][0]), row['M']))
        controls.append(row)

    bounded_counterfeit = bounded_lift(Fraction(counterfeit['S'][0]),
                                      Fraction(counterfeit['U'][0]), counterfeit['M'])
    require((bounded_counterfeit['bits'], bounded_counterfeit['centered_residue'],
             bounded_counterfeit['inside']) == (18, 47283, False),
            'displayed bounded-lift rejection')
    require(len(controls) == 7 and len(bounded_controls) == 4
            and all(row['inside'] for row in bounded_controls),
            'declared literal controls and their bounded lifts')
    print(json.dumps({'words': 5005, 'denominator_counts': dict(sorted(counts.items())),
                      'primitive_counts': dict(sorted(primitive_counts.items())),
                      'integral_sum_cases': len(bounded_lifts),
                      'opposite_cancellation_fixtures': len(opposite),
                      'integer_shadows': len(shadows), 'controls': len(controls)}, indent=2))
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
