"""Exact terminal E^a O^v tests on first-integer heads of the fixed input.

This is an all-a/all-v test at a finite stated list of intermediates, not an
all-word or all-head result. A precision ceiling without a mathematical exit
raises an error. The input is regenerated from fixed_input.py, never from the
old t-star terminal fixture.
"""
import json
import sys
import time
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

HERE=Path(__file__).resolve().parent.parent/'output'
HERE.mkdir(parents=True,exist_ok=True)
from guard_code import P, need
from util.fixed_input import target_parameter

N = 527 + P * target_parameter()
THETA = F(512, 729)


def sign(a, b):
    """Exact sign of a*2**N+b, failing rather than guessing dominance."""
    if not a:
        return (b > 0) - (b < 0)
    if a < 0:
        return -sign(-a, -b)
    if b >= 0:
        return 1
    ratio = -b / a
    need(N >= max(0, ratio.numerator.bit_length() - ratio.denominator.bit_length() + 2),
         'actual exponent certifies coefficient dominance')
    return 1


@lru_cache(None)
def power2(k):
    modulus = 3**k
    return pow(2, N % (2 * 3**(k-1)), modulus)


def terminal(A, B, k, label, precision=None):
    D = 3**k
    # Actual n+1=(512*2**N-400)/729.
    need(sign(F(A, D)-THETA, F(B, D)+F(400, 729)) >= 0,
         'initial intermediate at least n+1')
    precision = precision or (N.bit_length()*2//3 + 64)
    modulus = 3**precision
    raw = (A*power2(precision+k)+B) % (modulus*D)
    need(raw % D == 0, 'actual head is integral')
    y = (raw//D) % modulus
    price_tests = []
    payers = []
    # a=0: finite maximal native O run, including all interruptions.
    v = 1
    while (y+1) % 3**v == 0:
        qa = F(2**v*A, D*3**v)
        qb = F(2**v*(B+D), D*3**v)
        relation = sign(qa-THETA, qb+F(400, 729))
        row = {'a': 0, 'v': v, 'relation_q_plus_one_to_n_plus_one': relation}
        price_tests.append(row)
        if relation < 0:
            payers.append(row)
        v += 1
        need(v < precision, 'unresolved O-only precision is not a negative verdict')
    if y % 3 == 0:
        return {'label': label, 'A': A, 'B': B, 'k': k, 'complete': True,
                'closed': {'reason': '3 divides y; no E block can admit an O'},
                'price_tests': price_tests, 'payers': payers}
    a = 1 if y % 3 == 1 else 2
    period = 2
    power = 3
    z = pow(2, a, modulus)*y % modulus
    g = 4
    digits = []
    checkpoints = []
    closed = None
    for v in range(1, precision+1):
        need((z+1) % power == 0 and 1 <= a <= period, 'least positive guard exponent')
        if a >= N:
            closed = {'v': v, 'a': str(a), 'a_bits': a.bit_length(),
                      'reason': 'least a reaches N, hence excludes all later v'}
            break
        if v >= N:
            closed = {'v': v, 'a': str(a), 'reason': 'q+1 divisible by 2**v and v>=N'}
            break
        if a < v:
            qa = F(2**(a+v)*A, D*power)
            qb = F(2**v*(2**a*B+D), D*power)
            relation = sign(qa-THETA, qb+F(400, 729))
            row = {'a': a, 'v': v, 'relation_q_plus_one_to_n_plus_one': relation}
            price_tests.append(row)
            if relation < 0:
                payers.append(row)
        if v <= 6 or v % 1000 == 0:
            independent = (A*power2(v+k)+B) % (power*D)
            need(independent % D == 0 and
                 (pow(2, a, power)*(independent//D)+1) % power == 0,
                 'independent modular replay')
            checkpoints.append({'v': v, 'a_bits': a.bit_length()})
        if v == precision:
            break
        nextpower = 3*power
        choices = [digit for digit in range(3)
                   if ((z % nextpower)*pow(g, digit, nextpower)+1) % nextpower == 0]
        need(len(choices) == 1, 'unique next ternary digit')
        digit = choices[0]
        digits.append(digit)
        a += digit*period
        z = z*pow(g, digit, modulus) % modulus
        g = pow(g, 3, modulus)
        period *= 3
        power = nextpower
    need(closed is not None, 'precision ceiling without a closing proof')
    v = closed['v']
    lastpower = 3**v
    independent = (A*power2(v+k)+B) % (lastpower*D)
    need(independent % D == 0 and
         (pow(2, a, lastpower)*(independent//D)+1) % lastpower == 0,
         'final independent residue replay')
    return {'label': label, 'A': A, 'B': B, 'k': k, 'complete': True,
            'closed': closed, 'price_tests': price_tests, 'payers': payers,
            'lift_digits': digits, 'checkpoints': checkpoints}


def run():
    source = json.loads((HERE/'integer_heads.json').read_text())
    bases = {}
    for row in source['rows']:
        A, B = row['A'], row['B']
        shifts = 0
        while A % 2 == 0 and B % 2 == 0:
            A //= 2
            B //= 2
            shifts += 1
        bases.setdefault((A, B), []).append({'h': row['h'], 'removed_E': shifts})
    results = []
    start = time.monotonic()
    for (A, B), heads in bases.items():
        row = terminal(A, B, 7, 'h'+str(heads[0]['h']))
        row['covered_heads'] = heads
        results.append(row)
        print(json.dumps({'label': row['label'], 'closed': row['closed'].get('reason'),
                          'v': row['closed'].get('v'), 'tests': row['price_tests'],
                          'payers': row['payers'], 'seconds': time.monotonic()-start}), flush=True)
    result = {'scope': 'all terminal inverse E^a O^v, a>=0,v>=1, at the finite 21 head paths',
              'N_bits': N.bit_length(), 'head_paths': len(source['rows']),
              'canonical_intermediates': len(bases), 'rows': results,
              'seconds': time.monotonic()-start}
    (HERE/'head_terminal.json').write_text(json.dumps(result, indent=2)+'\n')
    return result


if __name__ == '__main__':
    run()
