"""Exact first-entry witnesses and complete one-E-block fractional repair.

For every admissible head in the stated finite panel, the fractional prefix
must begin with O. All initial O interruptions are finite and explicit. From
each, head_terminal closes every E^a O^v continuation, without an a/v cap.
"""
import json
import time
from fractions import Fraction as F
from pathlib import Path
from head_terminal import terminal, power2, sign, THETA, need, N

HERE=Path(__file__).resolve().parent.parent/'output'
HERE.mkdir(parents=True,exist_ok=True)


def val3(n):
    need(n != 0, 'nonzero exact valuation')
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k


def check_row(row):
    x = row['h']
    odds = 0
    need(len(row['forward_word']) == row['l'], 'full reference suffix length')
    for letter in row['forward_word']:
        need((x & 1) == (letter == 'O'), 'entire reference suffix native')
        odds += x & 1
        x = (3*x+1)//2 if x & 1 else x//2
    need(x == row['target'] and odds == row['o'], 'reference suffix ends at stated target')
    need(row['o']-row['p'] == 7 and row['h'] % 3 != 2, 'first ordinary entry has exact depth')
    c = 1
    for letter in row['shadow_word']:
        if letter == 'E':
            c *= 2
        else:
            need((2*c+1) % 3 == 0, 'native complete-cut shadow')
            c = (2*c+1)//3
    need(c == row['c'] and row['shadow_word'].count('E') == row['p'], 'shadow witness')
    need(len(row['shadow_word']) <= N+row['s'], 'shadow embeds in the full first cut')
    need(x == 3**row['p']*2**row['s']*2894-c, 'full target formula')
    need(row['A'] == 2**(row['s']+row['l']) and row['D'] == 3**7 and
         row['A']*2894+row['B'] == row['h']*row['D'], 'actual lifted head formula')
    need((row['A']*power2(7)+row['B']) % 3**7 == 0, 'actual head integer')
    actual_mod3 = ((row['A']*power2(8)+row['B']) % 3**8)//3**7
    need(row['admits_first_fraction'] == (actual_mod3 == 2), 'actual first fractional guard replay')
    wide = (row['A']*power2(135)+row['B']+3**7) % 3**135
    need(val3(wide)-7 == row['odd_tail'], 'maximal actual initial O run replay')


if __name__ == '__main__':
    start = time.monotonic()
    source = json.loads((HERE/'integer_heads.json').read_text())
    for row in source['rows']:
        check_row(row)
    admitted = [row for row in source['rows'] if row['admits_first_fraction']]
    need(len(admitted) == 10 and min(row['h'] for row in admitted) == 10834,
         'ten entries, correct least native first-entry head')
    # Any negative reference must enter h<(3/2)^e-1. Therefore e>=23
    # once the complete h<10834 panel and actual first O guard are used.
    need(3**22 < 10835*2**22 and 3**23 > 10835*2**23, 'exact negative-depth threshold')
    examples = []
    for e in (5, 23):
        qref = F(10835*2**e-3**e, 3**e)
        x = qref
        for _ in range(e):
            need(x.denominator > 1 and x.numerator % 2 == 1, 'literal fractional O prefix')
            x = (3*x+1)/2
        need(x == 10834, 'first integer is the prescribed head')
        A = 2**(13+e)
        B = -11503*2**e-3**(7+e)
        k = 7+e
        relation = sign(F(A,3**k)-THETA, F(B,3**k)+F(1129,729))
        residue = (A*power2(k+1)+B) % 3**(k+1)
        need(val3(residue) == 8 and relation < 0, 'priced formal candidate fails whole native divisor')
        need((qref > 0) == (e == 5), 'positive and negative reference boundaries')
        examples.append({'e': e, 'reference': str(qref), 'A': A, 'B': B, 'denominator_power': k,
                         'actual_numerator_valuation': 8, 'actual_native': False,
                         'formal_price_relation': relation, 'mismatch_depth': 7})
    rows = []
    dead_heads = []
    for row in admitted:
        A, B, k = row['A'], row['B'], 7
        first_mod3 = None
        for e in range(1, row['odd_tail']+1):
            A, B, k = 2*A, 2*B-3**k, k+1
            need((A*power2(k)+B) % 3**k == 0, 'initial fractional O run actually native')
            need(sign(F(A,3**k)-THETA, F(B,3**k)+F(400,729)) >= 0,
                 'initial O-only interruption is not already paid')
            r = ((A*power2(k+1)+B) % 3**(k+1))//3**k
            if e == 1:
                first_mod3 = r
                if r == 0:
                    dead_heads.append(row['h'])
            result = terminal(A, B, k, 'h'+str(row['h'])+'_O'+str(e))
            result['reference_head'] = row['h']
            result['initial_O'] = e
            rows.append(result)
            print(json.dumps({'label': result['label'], 'closed': result['closed'].get('reason'),
                              'v': result['closed'].get('v'), 'tests': result['price_tests'],
                              'payers': result['payers'], 'seconds': time.monotonic()-start}), flush=True)
    need(dead_heads == [21669, 43333, 86679], 'three first-fraction branches end in multiples of3')
    need(len(rows) == 14, 'all initial O interruptions in the finite entry panel')
    result = {'examples': examples, 'negative_reference_denominator_minimum': 23,
              'admitted_entries': 10, 'dead_first_fraction_heads': dead_heads,
              'rows': rows, 'seconds': time.monotonic()-start,
              'scope': 'all fractional inverse prefixes with at most one E block after first noninteger reference step, at all first heads h<=100000'}
    (HERE/'fractional_entry.json').write_text(json.dumps(result, indent=2)+'\n')
