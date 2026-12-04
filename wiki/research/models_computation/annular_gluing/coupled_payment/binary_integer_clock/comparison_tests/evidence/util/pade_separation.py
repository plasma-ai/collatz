"""First test of sign-coherent short polynomial comparisons, exact arithmetic.

The selection search is exploratory. Every returned dividend and sign is checked.
No existence claim at untested lengths follows from the sample.
"""
import json
import sys
import math
import random
from fractions import Fraction
from pathlib import Path

from sympy import Matrix, eye

P, Q, R = 243, 128, 115
FIXTURE = Path(__file__).resolve().parents[3] / 'evidence/assets/height_minima.json'


def need(test, label):
    if not test:
        raise AssertionError(label)


def source(word):
    n = len(word)
    modulus = Q**n
    carry = sum(int(e)*Q**i*P**(n-1-i) for i,e in enumerate(word))
    r = -R*carry*pow(P,-n,modulus) % modulus
    return r+modulus*((106-r)*pow(modulus,-1,R) % R)


def test(y, word):
    n = len(word)
    d = (3*n)//4
    eps = [int(e) for e in word]
    need(y > 0 and y % R == 106, 'native guard')
    state = y
    for e in eps:
        need((state+e) % Q == 0, 'literal phase')
        state = (P*state+R*e)//Q
    matrix = Matrix([[eps[k-j] if 0 <= k-j < n else 0 for j in range(d+1)]
                     for k in range(d+1,n)])
    if n <= d+1:
        basis = eye(d+1)
    else:
        rational = matrix.nullspace()
        rows = []
        for vector in rational:
            multiple = math.lcm(*(int(a.q) for a in vector))
            rows.append([int(a*multiple) for a in vector])
        basis = Matrix(rows).lll()
    rows = [list(map(int, basis.row(i))) for i in range(basis.rows)]
    candidates = rows[:]
    for i, a in enumerate(rows):
        for b in rows[i+1:]:
            candidates.append([x+y for x,y in zip(a,b)])
            candidates.append([x-y for x,y in zip(a,b)])
    best = None
    smallest_bad = None
    for b in candidates:
        height = sum(abs(v) for v in b)
        if height == 0:
            continue
        a = [sum(b[j]*eps[k-j] for j in range(k+1)) for k in range(d+1)]
        U = sum(b[j]*Q**j*P**(d-j) for j in range(d+1))
        V = sum(a[j]*Q**j*P**(d-j) for j in range(d+1))
        if U < 0:
            b, a, U, V = [-x for x in b], [-x for x in a], -U, -V
        if U <= 0 or V < 0:
            smallest_bad = height if smallest_bad is None else min(smallest_bad,height)
            continue
        for k in range(d+1,n):
            need(sum(b[j]*eps[k-j] for j in range(d+1)) == 0, 'Padé cancellation')
        D = P*y*U+R*V
        need(D > 0 and D % Q**n == 0, 'positive integral dividend')
        ell = (-2*U*pow(Q,-n,R)) % R or R
        need(D//Q**n % R == ell % R, 'native dividend class')
        need(D >= ell*Q**n, 'native dividend minimum')
        need(D <= P*height*P**d*(y+1), 'coefficient height upper bound')
        simple = Fraction(Q**n, P*height*P**d)
        native = ell*simple
        exact = Fraction(ell*Q**n-R*V, P*U)
        item = {'degree':d, 'height_l1':height, 'b':b, 'a':a, 'U':U, 'V':V,
                'dividend':D, 'native_dividend_minimum':ell,
                'simple_lower_for_y_plus_one':[simple.numerator,simple.denominator],
                'native_lower_for_y_plus_one':[native.numerator,native.denominator],
                'exact_lower_for_y':[exact.numerator,exact.denominator]}
        if best is None or height < best['height_l1'] or (height == best['height_l1'] and native > Fraction(*best['native_lower_for_y_plus_one'])):
            best = item
    return {'N':n, 'y':y, 'word':word, 'rank':matrix.rank() if matrix.rows else 0,
            'basis_count':len(rows), 'smallest_bad_height':smallest_bad,
            'found':best is not None, 'comparison':best,
            'within_N_squared':best is not None and best['height_l1'] <= (n+1)**2}


fixtures = json.loads(FIXTURE.read_text())
result = [test(r['least_y'],r['delta_word']) for r in fixtures]
rng = random.Random(7119)
samples = []
for _ in range(64):
    n = rng.randrange(8,65)
    word = ''.join(str(rng.randrange(2)) for _ in range(n))
    samples.append(test(source(word),word))
out = {'minimizers':result, 'random_survivors':samples,
       'tested':len(result)+len(samples), 'found':sum(r['found'] for r in result+samples),
       'within_N_squared':sum(r['within_N_squared'] for r in result+samples),
       'worst_height':max(r['comparison']['height_l1'] for r in result+samples if r['found'])}
need(Q**4 > 16*P**3, 'exponential source separation constant')
for row in result+samples:
    n, y = row['N'], row['y']
    need(n <= max(16,2*(P*(y+1)).bit_length()-1), 'conditional finite source cap')
    if n >= 17:
        need((n+1)**4 <= 2**n, 'elementary polynomial absorption')
# A nonzero short kernel vector need not have nonzero evaluation.
n, d = 243, 182
bad_b = [-Q,P]+[0]*(d-1)
bad_y = source('0'*n)
need(sum(abs(b) for b in bad_b) <= n*(d+1), 'short zero-evaluation witness')
need(max(abs(b) for b in bad_b) <= n, 'pigeonhole coordinate box respected')
need(sum(b*Q**j*P**(d-j) for j,b in enumerate(bad_b)) == 0, 'zero evaluation')
out['zero_evaluation_witness'] = {'N':n,'degree':d,'y':bad_y,'word':'0'*n,
                                  'b':bad_b,'height_l1':sum(abs(b) for b in bad_b)}
need(sum(abs(b) for b in bad_b) >= R, 'root division decreases coefficient norm')
need(bad_y == 63*Q**n, 'compact native zero-evaluation witness')
need((P*bad_y) % Q**n == 0, 'divided comparison has a positive dividend')
out['root_removal_test'] = {'B':'243 X - 128','A':'0','divided_B':'1',
                           'divided_A':'0','old_height':371,'new_height':1,
                           'native_y_multiplier':63,'N':n}
cycles = []
for multiplier,offset,start in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17)]:
    state, A, C, count = start,0,0,0
    while True:
        value = multiplier*state+offset
        a = (value & -value).bit_length()-1
        C = multiplier*C+2**A
        A += a
        state = value//2**a
        count += 1
        if state == start:
            break
        need(count<20,'control cycle bounded replay')
    D = 2**A-offset*C-multiplier**count
    cycles.append({'multiplier':multiplier,'offset':offset,'start':start,
                   'odd_lap_time':count,'A':A,'D':D,'repeated_endpoint_difference':state-start})
need([r['D'] for r in cycles] == [4,2224,-36,-48], 'native cycle diagnostics')
out['controls'] = cycles
(Path(sys.argv[1]) / 'pade_separation.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('minimizers','random_survivors')}))
for row in result:
    if row['N'] in (10,18,30,42):
        print(json.dumps(row))
