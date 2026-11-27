"""Complete-return witnesses, exact family tests and finite H<=10 classifiers.

All arithmetic is integer or Fraction arithmetic. The finite census tests the
short alphabet and D classifier only; it asserts no uniform cycle coverage.
The rational changing-k control is not asserted to be an ordinary cycle.
"""
# evidence: entry

from fractions import Fraction as F

from tools import Checker, evidence_parser


def hole(x, b):
    return b <= x < 2 * b and x % 4 == 3 and 3 * x + 1 >= 4 * b


def trace(h, H):
    b = 1 << H
    states, word, seen = [h], [], {h}
    while True:
        numerator = 3 * states[-1] + 1
        e = (numerator & -numerator).bit_length() - 1
        x = numerator >> e
        states.append(x)
        word.append(e)
        if hole(x, b):
            return 'return', states, tuple(word)
        if x >= 4 * b or x == 1 or x in seen:
            return 'terminal', states, tuple(word)
        seen.add(x)


def affine(word):
    total = carry = 0
    for e in word:
        carry = 3 * carry + 2**total
        total += e
    return 3**len(word), 2**total, carry


def family_parameters(k, rising, H):
    r = 0
    while 2**(k + r + 2) >= 3**(r + 3):
        r += 1
    r += int(rising)
    b = 1 << H
    lo = max(F(12 * b + 2 + 2**(k + 1), 2**(k + r + 3)),
             F(4 * b + 2, 12 * 3**r))
    hi = min(F(18 * b + 2**(k + 1) + 5, 2**(k + r + 3)),
             F(2 * b + 1, 4 * 3**r))
    residue = (2**(k + 1) + 5) * pow(2**(k + r + 3), -1, 9) % 9
    lower = -(-lo.numerator // lo.denominator)
    t = lower + (residue - lower) % 9
    return r, t if t < hi else None


def check_family(checker, k, r, t, H):
    b = 1 << H
    z = 2**(r + 2) * t - 1
    numerator = 2**(k + 1) * z - 5
    checker.check('integer source selection', numerator % 9 == 0)
    h = numerator // 9
    expected = [h, (3 * h + 1) // 2]
    expected += [2**(r + 2 - j) * 3**j * t - 1 for j in range(r + 1)]
    status, states, word = trace(h, H)
    checker.check('source is an old hole', hole(h, b))
    checker.check('literal first return family', status == 'return' and states == expected)
    checker.check('complete family word', word == (1, k) + (1,) * r)
    checker.check('one top state', sum(2 * b <= x < 4 * b for x in states) == 1)
    checker.check('full family carry',
                  affine(word)[2] == (2**(k + 1) + 5) * 3**r - 2**(k + r + 1))
    checker.check('ordinary increasing-suffix size bound',
                  64 * (states[-1] + 1)**5 <= (z + 1)**8)
    return states


def rational_control(checker):
    H, b = 18, 2**18
    blocks = ((1, 12) + (1,) * 17, (1, 14) + (1,) * 20)
    word = blocks[0] + blocks[1]
    p, q, carry = affine(word)
    delta = q - p
    checker.check('declared changing-k conductor', delta == 420491770248316829)
    checker.check('declared changing-k carry', carry == 155847245234497835317303)
    h = F(carry, delta)
    checker.check('nonordinary rational source', h.denominator > 1)
    holes, all_states = [], []
    x = h
    for block in blocks:
        holes.append(x)
        states = [x]
        checker.check('rational old hole interval', b <= x < 2 * b and 3 * x + 1 >= 4 * b)
        checker.check('rational old hole residue',
                      x.numerator * pow(x.denominator, -1, 4) % 4 == 3)
        for e in block:
            numerator = 3 * x + 1
            checker.check('exact rational valuation', numerator.denominator % 2 == 1
                          and numerator.numerator & -numerator.numerator == 2**e)
            x = numerator / 2**e
            checker.check('positive odd rational state',
                          x > 3 and x.numerator % 2 == 1 and x.denominator % 2 == 1)
            states.append(x)
        checker.check('one rational top visit', 2 * b <= states[1] < 4 * b)
        checker.check('old suffix below the top', all(y < 2 * b for y in states[2:]))
        checker.check('no earlier rational hole', all(3 * y + 1 < 4 * b for y in states[2:-1]))
        all_states.extend(states[:-1])
    checker.check('exact rational closure', x == h)
    checker.check('declared second rational hole',
                  holes[1] == F(169109472025724886276151, delta))
    checker.check('strong real width and integer-sized gap',
                  3 * max(holes) < 4 * min(holes) and 4 * min(holes) - 3 * max(holes) > 3)
    checker.check('primitive physical word', all(word != word[:d] * (len(word) // d)
                  for d in range(1, len(word)) if len(word) % d == 0))
    checker.check('every rational state stays below 4b', all(y < 4 * b for y in all_states))
    checker.check('rational control fails ordinary monotone-suffix bound',
                  64 * max(all_states)**5 >= 243 * (min(all_states) + 1)**8)
    return H, len(word), sum(word)


def single_binade_inputs(checker):
    """Complete finite inputs to the auxiliary qualified top-visit bound."""
    longest = []
    for h in range(1, 6):
        b, maximum = 1 << h, 0
        for start in range(b + 1, 2 * b, 2):
            x, seen, edges = start, {start}, 0
            while True:
                numerator = 3 * x + 1
                x = numerator // (numerator & -numerator)
                if not b <= x < 2 * b:
                    break
                if x in seen:
                    checker.check('small binade has no repeat', False)
                    break
                seen.add(x)
                edges += 1
            maximum = max(maximum, edges)
        checker.check('complete small-binade path bound', maximum <= 2 * h)
        longest.append(maximum)
    for h in range(6, 128):
        b = 1 << h
        upper = F(3 * b, 3 * b - h)
        for d in range(1, h + 1):
            three = 3**d
            p = three.bit_length() - 1
            for two in (2**p, 2**(p + 1)):
                checker.check('complete low-height circular separation',
                              F(max(three, two), min(three, two)) > upper)
    checker.check('infinite-height initial separation', 2**128 > 240 * 128**15)
    checker.check('infinite-height monotone separation', 2 * 128**15 > 129**15)
    return longest


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)
    binade_lengths = single_binade_inputs(checker)
    alphabet = {(1, 2), (1, 1, 3), (1, 2, 2), (1, 3, 1)}
    census = 0
    for H in range(11):
        b = 1 << H
        for h in range(b, 2 * b):
            if not hole(h, b):
                continue
            census += 1
            status, states, word = trace(h, H)
            if status == 'return' and len(word) <= 3:
                checker.check('complete finite short alphabet', word in alphabet)
            checker.check('full D classifier',
                          (h % 128 == 107 and 81 * h >= 128 * b - 101)
                          == (status == 'return' and word == (1, 2, 2)))
            if status == 'return':
                top = [i for i, x in enumerate(states) if 2 * b <= x < 4 * b]
                checker.check('single contiguous initial top excursion',
                              top == list(range(1, len(top) + 1)))

    for H, h, expected in ((6, 107, [107, 161, 121, 91]),
                            (7, 235, [235, 353, 265, 199]),
                            (8, 439, [439, 659, 989, 371]),
                            (8, 467, [467, 701, 263, 395])):
        checker.check('displayed short path', trace(h, H)[1] == expected)
    checker.check('Q/R hidden carry difference', 32 * (395 - 371) - 27 * (467 - 439) == 12)

    for k, r, t, H in ((4, 3, 4, 8), (6, 6, 2, 12), (5, 5, 30, 14)):
        check_family(checker, k, r, t, H)
    rising = check_family(checker, 5, 5, 30, 14)
    checker.check('deep rising guarded ordinary return',
                  rising[-1] > rising[0] and 4 * min(rising) < 2**14
                  and 4 * rising[0] - 3 * rising[-1] == 21719)
    family_count = 0
    for k in range(3, 31):
        for rising in (False, True):
            # A finite first test of the proved eventual-existence construction.
            for H in range(1, 161):
                r, t = family_parameters(k, rising, H)
                if t is not None:
                    states = check_family(checker, k, r, t, H)
                    if rising:
                        checker.check('rising selected representative', states[-1] > states[0])
                    family_count += 1
                    break
            else:
                checker.check('bounded parametric first test has a representative', False)

    status, states, word = trace(691, 9)
    checker.check('unrestricted linear length bound fails',
                  status == 'return' and len(word) == 29 > 2 * 9 + 10
                  and sum(word) == 46 and states[-1] == 719
                  and affine(word)[2] == 3171536304606263)
    rational = rational_control(checker)
    for q, c, orbit in ((3, -1, (5, 7)), (3, -1, (17, 25, 37, 55, 41, 61, 91)),
                         (5, 1, (13, 33, 83)), (5, 1, (17, 43, 27))):
        for x, y in zip(orbit, orbit[1:] + orbit[:1]):
            numerator = q * x + c
            checker.check('ordinary affine control cycle', numerator // (numerator & -numerator) == y)
    print(f'{census} old holes; {family_count} constructed family tests; rational (H,K,E)={rational}')
    print(f'Complete h=1,...,5 binade path maxima: {binade_lengths}; separation inputs pass')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
