"""Author evidence for L12435's conditional ordinary-donor extraction.

Run from the repository root:
  uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12435_negative_exponent_ordinary_extraction/evidence/main.py

Runtime below one second, exact integers and fractions, no external inputs.
Checks the full m=42 source/donor witness and original price; tests the
prelude bounds and terminal charges only for 1<=m<=512; replays all four
control cycles. This does not supply a matched word for the packet family
or a universal merger. The all-m conditional theorem is proved in prose.
"""

from fractions import Fraction

from tools import Checker, evidence_parser


def extract(m):
    n, d = 1-3**m, m
    word = []
    while d:
        if len(word) >= 2*m*m:
            raise RuntimeError('prelude clock bound exhausted')
        if n & 1:
            n = (n+3**(d-1))//2
            d -= 1
            word.append('O')
        else:
            n //= 2
            word.append('E')
    return n, ''.join(word)


def literal(x, word, multiplier=3, constant=1):
    for ch in word:
        value = Fraction(x)
        if value.denominator % 2 == 0 or (value.numerator & 1) != (ch == 'O'):
            raise ValueError('wrong actual parity')
        x = (multiplier*x+constant)/2 if ch == 'O' else x/2
    return x


def shifted_numerator(word, initial=0):
    result = initial
    for i, ch in enumerate(word):
        result = 3*result if ch == 'O' else result+(1 << i)
    return result


def stopping_data(x):
    s = odd = 0
    while x != 1:
        if s >= 20000:
            raise RuntimeError('finite diagnostic stopping cap exhausted')
        odd += x & 1
        x = (3*x+1)//2 if x & 1 else x//2
        s += 1
    return s, odd


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    p, prelude = extract(42)
    checker.check('actual_rational_prelude', p == 412 and len(prelude) == 73
                  and prelude.count('O') == 42
                  and literal(Fraction(1, 3**42)-1, prelude) == 412)
    source_y = 350*2**78
    center = 27-source_y
    donor_word = prelude+'EEOOO'
    source_word = 'E'*78
    checker.check('negative_exponent_matching_certificate', len(donor_word) == 78
                  and donor_word.count('O') == 45 and 3-45 == -42
                  and shifted_numerator(donor_word)
                  == shifted_numerator(source_word, 1-center) == 351*2**78-27
                  and literal(Fraction(source_y), source_word) == 350
                  and literal(Fraction(1, 3**42)-1, donor_word) == 350)
    original = 47013781873902245683017956
    donor = 104
    checker.check('ordinary_source_and_donor_clocks', original % 2 == donor % 2 == 0
                  and original % 3 != 0 and donor % 3 != 0
                  and literal(Fraction(original-1), 'OO') == source_y
                  and literal(Fraction(original-1), 'OO'+source_word) == 350
                  and literal(Fraction(donor-1), 'OOO') == 350)
    checker.check('full_original_price', 3**42 < 2**42*original
                  and donor < Fraction(3, 2)**42 < original
                  and donor < original)
    checker.check('canonical_extraction_and_clock_formula', p == 4*103
                  and (103+1) % 3 != 0 and 0+78-73-2 == 3)
    small_p, small_word = extract(6)
    checker.check('extension_before_canonical_donor_clock', small_p == 4
                  and len(small_word) == 13 and small_word.count('O') == 6
                  and literal(Fraction(14563), 'OO') == 4*2**13
                  and 14564 % 2 == 0 and 14564 % 3 != 0
                  and shifted_numerator(small_word)
                  == shifted_numerator('E'*13, 4*2**13)
                  and literal(Fraction(14563), 'OO'+'E'*15) == 1
                  and 3**6 < 2**6*14564 and max(13, 13+2)-13-2 == 0)
    checker.check('zero_entrance_cannot_pay', extract(1)[0] == 0)
    bounds = True
    charges = []
    for m in range(1, 513):
        value, word = extract(m)
        bounds = bounds and len(word) <= 2*m*m and word.count('O') == m
        bounds = bounds and value >= 0 and value+1 < Fraction(3, 2)**m
        if value:
            s, odd = stopping_data(value)
            charges.append(-len(word)-s+2*odd)
    checker.check('finite_prelude_bound_tests', bounds)
    checker.check('negative_exponent_repair_first_test', max(charges) == -5 and 9 not in charges,
                  'only m<=512; does not exclude larger negative exponents')
    checker.check('negative_control_prelude', literal(Fraction(-2, 3), 'EO', 3, -1) == -1)
    for m, kappa, seed, length in ((3, -1, 5, 3), (3, -1, 17, 11),
                                   (5, 1, 13, 7), (5, 1, 17, 7)):
        x, seen = seed, []
        for _ in range(length):
            seen.append(x)
            x = (m*x+kappa)//2 if x & 1 else x//2
        checker.check(f'control_{m}_{kappa}_{seed}', x == seed
                      and len(set(seen)) == length and 1 not in seen)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
