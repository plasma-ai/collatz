"""Independent small literal kernel for the new first-entry lower bound."""
import json
import sys
from collections import deque
from fractions import Fraction as F
from pathlib import Path

HERE=Path(__file__).resolve().parent.parent/'output'
HERE.mkdir(parents=True,exist_ok=True)
from guard_code import P, need
from util.fixed_input import target_parameter

N = 527+P*target_parameter()
X0 = 2894
bound = 10834


def T(x, a=3, b=1):
    return (a*x+b)//2 if x & 1 else x//2


maximum = 0
steps = 0
for h in range(1, bound+1):
    x = h
    seen = set()
    while x not in seen:
        seen.add(x)
        maximum = max(maximum, x)
        steps += 1
        x = T(x)
    need(x in (1, 2), 'every literal small head terminates at the standard cycle')

pcap = 0
while 3**pcap*X0-2**pcap <= maximum:
    pcap += 1
states = {(1, 0)}
queue = deque(states)
while queue:
    c, p = queue.popleft()
    nexts = []
    if p+1 < pcap:
        nexts.append((2*c, p+1))
    if (2*c+1) % 3 == 0:
        nexts.append(((2*c+1)//3, p))
    for value in nexts:
        if value not in states:
            need(1 <= value[0] <= 2**value[1], 'independent shadow bound')
            states.add(value)
            queue.append(value)
targets = {}
for c, p in sorted(states):
    s = 0
    while 3**p*2**s*X0-c <= maximum:
        z = 3**p*2**s*X0-c
        targets.setdefault(z, []).append((p, s, c))
        s += 1

Xmod = pow(2, N, 3**9)
need((Xmod-X0) % 3**7 == 0 and (Xmod-X0) % 3**8 != 0, 'same actual mismatch K7')
hits = []
for h in range(1, bound+1):
    if h % 3 == 2:
        continue
    x = h
    l = o = 0
    w = ''
    while x not in (1, 2):
        for p, s, c in targets.get(x, []):
            if o-p == 7:
                A = 2**(s+l)
                B = h*3**7-A*X0
                actual_mod9 = ((A*Xmod+B) % 3**9)//3**7
                hits.append({'h': h, 'p': p, 's': s, 'c': c, 'l': l, 'o': o,
                             'word': w, 'actual_mod9': actual_mod9,
                             'admits_first_fraction': actual_mod9 % 3 == 2})
        bit = x & 1
        w += 'O' if bit else 'E'
        o += bit
        l += 1
        x = T(x)
need([h['h'] for h in hits] == [10833, 10834], 'complete independent least-head kernel')
need([h['admits_first_fraction'] for h in hits] == [False, True], 'unique least admitted head')
need(hits[-1]['word'] == 'EOEOOOOOEEOOE', 'concrete least-head word')
need(hits[-1]['actual_mod9'] == 2, 'actual H+1 has exact valuation1')
need(3**22 < 10835*2**22 and 10835*2**23 < 3**23, 'exact negative-reference depth threshold')
# Positive formal candidate: compare the entire affine price, not just slopes.
need(F(512,729)-F(262144,531441) == F(111104,531441), 'formal price slope')
need(F(-1129,729)+F(899537,531441) == F(76496,531441), 'formal price constant')
raw = (2**18*pow(2, N, 3**13)-899537) % 3**13
valuation = 0
while raw % 3 == 0:
    raw //= 3
    valuation += 1
need(valuation == 8, 'actual q5 has a residual denominator3**4')

controls = [(3,-1,[5,7,10]), (3,-1,[17,25,37,55,82,41,61,91,136,68,34]),
            (5,1,[13,33,83,208,104,52,26]), (5,1,[17,43,108,54,27,68,34])]
for a,b,cycle in controls:
    need(all(T(x,a,b) == cycle[(i+1) % len(cycle)] for i,x in enumerate(cycle)), 'stipulated positive cycle')
for a,b in ((3,-1),(5,1)):
    x = T(T(10834,a,b),a,b)
    need(x % 2 == 1, 'least-head plus-one suffix EOE fails at its third control letter')

# Recheck every larger-panel row, including the maximal O valuation and
# first guard; the complete small kernel above did not read that panel.
from fractional_entry import check_row
larger = json.loads((HERE/'integer_heads.json').read_text())
for row in larger['rows']:
    check_row(row)
result = {'ordinary_heads': bound, 'literal_steps': steps, 'maximum': maximum,
          'shadow_states': len(states), 'target_count': len(targets), 'hits': hits,
          'negative_reference_minimum_denominator_power': 23,
          'q5_numerator_valuation': valuation, 'larger_panel_rows_replayed': len(larger['rows']),
          'positive_control_cycles': 4}
(HERE/'press_checks.json').write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result), flush=True)
