"""First test of adjoining the already paid half-source bank, without refresh.

The merger and valuation consumer are already held in L4859 and L4873.
This test applies them to the new excursions, with both clocks retained.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

from mixed import need, v as val, eval_mod, state_step as step


def trace(row, family, idx):
    T = row['entrance_clock']
    L = row['L']
    power = int(row['exponent'])
    A, B, den = (int(row['original_n'][k]) for k in ('A', 'B', 'denominator'))
    wy = row['input_word']+'0'*L
    if family == 'cofactor':
        k = idx
        ma, mb, md = 2**k*A, 2**k*(B+den)-5*den, 5*den
        source = eval_mod(ma, mb, power, md, 2**(T+L+k+512))
        for _ in range(k):
            need(source & 1, 'original cofactor source head')
            source = (3*source+1)//2
        pair_start, source_offset = 0, k
        state = (F(5, 3**k), F(5, 3**k)-1)
        price = F(2**k, 5**9)
    else:
        j = idx
        ma, mb, md = A, B+den-2**j*den, 2**j*den
        source = eval_mod(ma, mb, power, md, 2**(T+L-j+512))
        pair_start, source_offset = j, -j
        state = (F(3**j), F(3**j-1))
        price = F(1, 2**j)
    defect, low, high = 0, 0, 0
    H = 0
    joined = None
    cut = None
    for t in range(pair_start, T+L+1):
        aa, bb = state
        c = aa.denominator*(bb+1-aa)
        need(c.denominator == 1, 'entire primitive shifted carry')
        if c:
            H = max(H, val(c.numerator, 2))
        if state == (F(1), F(0)) and joined is None:
            joined = t
        if t == T:
            cut = dict(input_clock=t, source_clock=t+source_offset,
                       source_depth=val(source+1, 2), a=str(aa), b=str(bb),
                       primitive_shifted_carry=str(c), count_defect=defect)
        if t == T+L:
            break
        i, jbit = source & 1, int(wy[t])
        state = step(state, i, jbit)
        defect += jbit-i
        low, high = min(low, defect), max(high, defect)
        source = (3*source+1)//2 if i else source//2
    need(cut is not None and price < 1, 'fixed paid original reaches the recorded cut')
    return dict(family=family, index=idx, original_price_ratio=str(price),
                relative_source_clock=source_offset, literal_state_join=joined,
                entire_prefix_defect_range=[low, high], span=high-low,
                max_nonzero_shifted_carry_v2=H,
                conditional_full_D_margin=5*((high-low+1)*H+high-low),
                mixed_entrance=cut, final_state=[str(s) for s in state])


data = json.loads(Path(sys.argv[2]).read_text())
out = []
for row in data['rows']:
    tests = [trace(row, 'cofactor', k) for k in range(1, 21)]
    tests += [trace(row, 'dyadic', j) for j in range(1, 20)]
    groups = {}
    for item in tests:
        cut = item['mixed_entrance']
        groups.setdefault((cut['a'], cut['b']), []).append(item)
    classes = []
    for key, members in groups.items():
        cheapest = min(members, key=lambda item: F(item['original_price_ratio']))
        classes.append(dict(state=list(key),
                            members=[[m['family'], m['index'], m['mixed_entrance']['source_clock']]
                                     for m in members],
                            cheapest_original=[cheapest['family'], cheapest['index']],
                            cheapest_original_price_ratio=cheapest['original_price_ratio']))
    out.append(dict(L=row['L'], tests=tests, exact_common_future_classes_at_cut=classes))
    print('L', row['L'], 'cofactor minimum prefix span', min(t['span'] for t in tests[:20]),
          'dyadic minimum prefix span', min(t['span'] for t in tests[20:]),
          'state joins', [(t['family'], t['index'], t['literal_state_join']) for t in tests if t['literal_state_join'] is not None],
          flush=True)


def T(n):
    return (3*n+1)//2 if n & 1 else n//2


mersenne = []
for d in range(2, 129):
    n, m = 2**d-1, 2**(d-1)-1
    x, y = m, T(n)
    a, b = F(3), F(2)
    first_join = None
    for t in range(d+3):
        need(y == a*x+b, 'actual Mersenne original pair')
        if x == y and first_join is None:
            first_join = dict(input_clock=t+1, source_clock=t)
        i, j = x & 1, y & 1
        a, b = step((a, b), i, j)
        x, y = T(x), T(y)
    if d % 2 == 0:
        need(first_join is not None and first_join['input_clock'] <= d+2,
             'even-exponent Mersenne literal paid merger')
    mersenne.append(dict(d=d, original_J_ratio='1/2', first_join=first_join))
Path(sys.argv[1]).write_text(json.dumps(dict(rows=out, mersenne=mersenne,
    scope='Finite original pair tests. A finite valuation range is not a whole-tail supplier.'), indent=1)+'\n')
