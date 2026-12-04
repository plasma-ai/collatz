"""Exact tests of the rational-region carry and canonical bounds.

The proof is in the owning claim proof. This script checks finite instances only.
It uses exact integers and fractions, including actual ordinary inverse paths.
"""
from fractions import Fraction
from math import gcd
from pathlib import Path
import json
import random
from junctions import odd_image, period, unit

def rational_phases():
    count = 0
    integer_cases = 0
    for q in range(1, 64, 2):
        J = q.bit_length() + 2
        if not (J >= 3 and 2 ** J > 4 * q):
            raise AssertionError('failed predicate: J >= 3 and 2 ** J > 4 * q')
        P = period(q)
        for a in range(1, q + 1):
            if gcd(a, q) != 1:
                continue
            for whole in (0, 1, 3):
                numerator = a + whole * q
                for phase in range(P):
                    ell = 2 * J + 2 * P + phase + 3
                    for h in (-8, -7, -4, -1, 0, 1, 4, 7, 8):
                        z_num = 4 * (numerator << ell) + h * q
                        z_den = 4 * q
                        z_floor = z_num // z_den
                        if not z_floor >= 2 ** (ell - J):
                            raise AssertionError('failed predicate: z_floor >= 2 ** (ell - J)')
                        high = z_num // (z_den << J)
                        mask = (1 << ell - 2 * J) - 1
                        if q > 1:
                            ideal = (numerator << ell - J) // q
                            if not high == ideal:
                                raise AssertionError('failed predicate: high == ideal')
                        else:
                            strip = high & mask
                            if not strip in (0, mask):
                                raise AssertionError('failed predicate: strip in (0, mask)')
                            integer_cases += 1
                        count += 1
    return {'odd_denominators_through': 63, 'all_phases': True, 'comparisons': count, 'integer_denominator_comparisons': integer_cases}

def literal_regions():
    rng = random.Random(1096704)
    count = 0
    q_one = 0
    zero_high = 0
    max_q = 0
    max_J = 0
    depths = set()
    for p in range(1, 13):
        for trial in range(48):
            pattern = (0, (1 << p) - 1, rng.randrange(1 << p))[trial % 3]
            a = rng.randrange(17)
            ell = p * (180 // p + 10 + trial)
            H = 0 if trial % 4 == 0 else rng.randrange(1, 1 << 16)
            low = rng.randrange(1 << a) | 1 if a else 0
            beta = Fraction(pattern, (1 << p) - 1)
            repeated = beta * ((1 << ell) - 1)
            if not repeated.denominator == 1:
                raise AssertionError('failed predicate: repeated.denominator == 1')
            y = low + (repeated.numerator << a) + (H << a + ell)
            if not unit(y) or a + ell > y.bit_length():
                continue
            if not H + beta > 0:
                raise AssertionError('failed predicate: H + beta > 0')
            U = H + beta
            depth = 1 + (trial + p) % 12
            m, A, c = (y, 0, 0)
            for j in range(depth):
                candidates = [e for e in range(1, 5) if ((m << e) - 1) % 3 == 0 and unit(((m << e) - 1) // 3)]
                if not candidates:
                    raise AssertionError('failed predicate: candidates')
                e = rng.choice(candidates)
                ancestor = ((m << e) - 1) // 3
                if not odd_image(ancestor) == m:
                    raise AssertionError('failed predicate: odd_image(ancestor) == m')
                m = ancestor
                c = (c << e) + 3 ** j
                A += e
            if not 3 ** depth * m == (y << A) - c:
                raise AssertionError('failed predicate: 3 ** depth * m == (y << A) - c')
            if not Fraction(c, 3 ** depth * 2 ** A) <= Fraction(1, 2 ** depth) - Fraction(1, 3 ** depth):
                raise AssertionError('failed predicate: Fraction(c, 3 ** depth * 2 ** A) <= Fraction(1, 2 ** depth) - Fraction(1, 3 ** depth)')
            T = A + a
            x = U / 3 ** depth
            eta = Fraction(m, 1 << T) - (1 << ell) * x
            if not abs(eta) <= 2:
                raise AssertionError('failed predicate: abs(eta) <= 2')
            q = x.denominator
            J = q.bit_length() + 2
            if not ell >= 2 * J:
                raise AssertionError('failed predicate: ell >= 2 * J')
            lo, hi = (T + J, T + ell - J)
            if not 0 < lo < hi <= m.bit_length() - 1:
                raise AssertionError('failed predicate: 0 < lo < hi <= m.bit_length() - 1')
            mask = (1 << hi - lo) - 1
            if q > 1:
                ideal = (x.numerator << ell - J) // q
                if not m >> lo == ideal:
                    raise AssertionError('failed predicate: m >> lo == ideal')
                if not m >> lo & mask == ideal & mask:
                    raise AssertionError('failed predicate: m >> lo & mask == ideal & mask')
            else:
                if not m >> lo & mask in (0, mask):
                    raise AssertionError('failed predicate: m >> lo & mask in (0, mask)')
                q_one += 1
            depths.add(depth)
            count += 1
            zero_high += H == 0
            max_q = max(max_q, q)
            max_J = max(max_J, J)
    return {'literal_paths': count, 'pattern_widths': [1, 12], 'depths': sorted(depths), 'zero_high_words': zero_high, 'integer_denominators': q_one, 'maximum_denominator': max_q, 'maximum_strip_width': max_J}

def main():
    result = {'rational_phase_check': rational_phases(), 'literal_region_check': literal_regions(), 'all_checks': 'PASS'}
    (Path(__file__).resolve().parents[1] / 'output' / 'region_bounds.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result))
if __name__ == '__main__':
    main()
