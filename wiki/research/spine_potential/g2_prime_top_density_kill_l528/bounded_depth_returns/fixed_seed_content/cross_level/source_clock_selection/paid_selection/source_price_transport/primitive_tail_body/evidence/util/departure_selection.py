"""Selected-direction repair at actual departures from periodic growth.

Search a complete finite local box, without treating it as the whole body.
Every fixture is an unchanged positive integer; its entire future is run.
"""
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import json

from body_arithmetic import v, need, orbit


def det(M):
    return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])
            -M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
            +M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))


def paid_embedding(z, e, A, B, anchor=0):
    ys, aa, ee, _ = orbit(z, 3, anchor+1)
    need(ys[anchor] % 2 == 0, 'positive-depth actual bank anchor')
    floor = anchor+v(ys[anchor],2)
    ys, aa, ee, _ = orbit(z, 3, floor+3)
    need(v(A*z+B,2) >= floor, 'new bank precision eligibility')
    inds = (floor-1, floor, floor+1)
    M = [[2**i*ys[i] for i in inds], [aa[i+1] for i in inds],
         [2**(i+1)*ys[i+1] for i in inds]]
    target = (0, A, A*z+B)
    D = det(M)
    need(D != 0, 'actual earliest bank has rank three')
    sol = []
    for j in range(3):
        mm = [row[:] for row in M]
        for i in range(3):
            mm[i][j] = target[i]
        sol.append(F(det(mm), D))
    sigma = lcm(*(x.denominator for x in sol))
    cs = [int(sigma*x) for x in sol]
    out = [sum(c*aa[i+1] for c,i in zip(cs,inds)),
           sum(c*ee[i+1] for c,i in zip(cs,inds))]
    need(out == [sigma*A,sigma*B] and gcd(*out) == sigma and gcd(*cs) == 1,
         'complete paid output and separate row content')
    need(sum(c*2**i*ys[i] for c,i in zip(cs,inds)) == 0 and sigma % 2 == sum(cs) % 2 == 1,
         'literal initial zero and odd scalar')
    U = max(i for c,i in zip(cs,inds) if c)
    Jc = F(sum(abs(c)*(aa[i+1]+ee[i+1]) for c,i in zip(cs,inds)),sigma)
    Je = F((aa[U+1]+ee[U+1])*sum(abs(c) for c in cs),sigma)
    need(A+abs(B) <= Jc <= Je, 'complete paid price comparison')
    return {'anchor':anchor,'floor':floor,'support':inds,'row':cs,'scalar':sigma,'row_content':gcd(*cs),
            'output_content':gcd(*out),'endpoint':U,'J_column':str(Jc),'J_endpoint':str(Je)}


fixtures = json.loads((Path(__file__).resolve().parent.parent/'output'/'periodic_acquisition.json').read_text())
results = []
P = 16
locals_box = [(a,b) for a in range(1,P+1) for b in range(-P,P+1) if gcd(a,b)==1]
for case in (fixtures[0], fixtures[1], fixtures[3], fixtures[4]):
    z, e, q, N = case['source_z'], case['E_run'], case['q'], case['floor_through']
    all_y, _, _, _ = orbit(z, 3, case['cycle_entry']+3)
    need(all_y[-1] in (2,3), 'whole future cycle tail')
    fullpd = [False]*len(all_y)
    maxpd = -10**9
    for t in range(len(all_y)-1,-1,-1):
        score = 3*v(all_y[t],2)-2*t
        maxpd = max(maxpd,score)
        fullpd[t] = score == maxpd
    period = 'E'*e+'C'
    departure = next(t for t in range(N,case['cycle_entry'])
                     if ('E' if all_y[t]%2==0 else 'C') != period[t%(e+1)])
    departure_anchor = next(t for t in range(departure,case['cycle_entry']) if all_y[t]%2 == 0)
    y, a, E, k = z, 1, 0, 0
    first_drop = first_pair = None
    checked = 0
    max_good_before_floor = 0
    period_last_pair_counts = []
    for t in range(case['cycle_entry']+1):
        if y < z and first_drop is None:
            first_drop = t
        if t >= N:
            good = []
            for al, be in locals_box:
                S = al*y+be
                if S <= 0:
                    continue
                rawA, rawB = al*a, al*E+2**t*be
                G = gcd(rawA, rawB)
                A, B = rawA//G, rawB//G
                V = A*z+B
                nu = v(V, 2)
                if A % 2 == 1 and nu >= e:
                    Q = F(2**nu, A+abs(B))
                    if Q >= F(1, q):
                        good.append({'local':[al,be], 'A':A, 'B':B,
                                     'nu':nu, 'Q':str(Q), 'pullback_content':G})
                checked += 1
            if first_drop is None:
                max_good_before_floor = max(max_good_before_floor, len(good))
            if t < N+12:
                period_last_pair_counts.append({'t':t, 'Y':y, 'count':len(good)})
            if len(good) >= 2 and first_pair is None and fullpd[t] and 1 <= v(y,2) <= 3:
                for row in good[:2]:
                    row['paid'] = paid_embedding(z,e,row['A'],row['B'])
                    row['departure_paid'] = paid_embedding(z,e,row['A'],row['B'],departure_anchor)
                    row['column_price_departure_over_initial'] = str(F(row['departure_paid']['J_column'])/F(row['paid']['J_column']))
                    row['endpoint_price_departure_over_initial'] = str(F(row['departure_paid']['J_endpoint'])/F(row['paid']['J_endpoint']))
                first_pair = {'t':t, 'Y':y, 'relative_to_source':str(F(y,z)),
                              'number_good':len(good), 'rows':good[:2],
                              'full_pd':True,'depth':v(y,2),
                              'before_first_drop': first_drop is None}
            if first_pair is not None and first_drop is not None:
                break
        if y % 2 == 0:
            y, a, E, k = 3*y//2, 3*a, 3*E, k+1
        else:
            y, E = (y+1)//2, E+2**t
        need(a*z+E == 2**(t+1)*y, 'whole prefix throughout selected-direction test')
    need(first_pair is not None and first_drop is not None, 'fixture completely resolved')
    results.append({'E_run':e, 'J':case['J'], 'q':q, 'P':P, 'source_z':z,
                    'growth_prefix_end':N, 'first_source_floor_drop':first_drop,
                    'actual_period_departure':departure,
                    'departure_bank_anchor':departure_anchor,
                    'first_box_pair_after_prefix':first_pair,
                    'max_good_before_first_drop':max_good_before_floor,
                    'first_departure_counts':period_last_pair_counts,
                    'local_pairs_checked':checked})
print(json.dumps(results, indent=2))
