"""Exact inverse unit-toll families for the finite-return potential test."""
import json
import math
import sys
from pathlib import Path

from paths import HERE, ASSETS
from checks import require as need
from terminating import log2_mod_power3
from chain import lg



def poly(z, a, s):
    p = 1
    for j in range(s):
        p = z*p-a**j
    return p


def inverse_family(h, s):
    a = 3**h
    # f_s(a+1)=a**s, so this one explicit residue ensures all integrality.
    z, mod = a+1, a**s
    K, period = log2_mod_power3(z, h*s+1)
    while K < max(h, 4) or (1 << K) < 4*a:
        K += period
    banks = [1]
    power = 1 << K
    for _ in range(s):
        numerator = power*banks[-1]-1
        need(numerator % a == 0, 'inverse integrality')
        m = numerator//a
        need(m > 0 and math.gcd(m,6) == 1, 'positive prime-to-six bank')
        banks.append(m)
    banks.reverse()
    need(poly(power,a,s) == a**s*banks[0], 'polynomial source')
    for m,n in zip(banks, banks[1:]):
        need((n << K) == a*m+1, 'all unit-toll edges')
    need(banks[-1] == 1, 'return to one')
    return dict(h=h,s=s,K=K,period=period,root=z,root_modulus=3*mod,
                bank_bits=[b.bit_length() for b in banks],
                source_log=lg(banks[0]), full_score=.99*s*K+.01*lg(banks[0])), banks


def one_return_box(m,h,max_D=800):
    """Exhaust all K analytically for each D: nearest higher power is best.

    For fixed y=3**D*m and powers 2**L>y, the return score
    -.01*L-log2(1-y/2**L)+.01*log2(m) decreases with L.
    """
    best = None
    y = m*3**h
    for D in range(h,max_D+1):
        L = max(h,y.bit_length())
        C = (1 << L)-y
        need(C>0 and math.gcd(C,6)==1, 'legal direct closing edge')
        value = .99*L-lg(C)+.01*lg(m)
        if best is None or value > best['score']:
            best = dict(D=D,K=L,C_bits=C.bit_length(),score=value)
        y *= 3
    return best


def access_box(m,h,max_K=800):
    best = None
    p,D = 3**h,h
    for K in range(h,max_K+1):
        y = m << K
        while p*3 < y:
            p *= 3
            D += 1
        if p >= y:
            continue
        C = y-p
        need(C>0 and math.gcd(C,6)==1, 'legal direct source-one access')
        value = .99*K-lg(C)-.01*lg(m)
        if best is None or value > best['score']:
            best = dict(D=D,K=K,C_bits=C.bit_length(),score=value)
    return best


def forward_family(h,s):
    b = 1 << h
    a0 = 1 if h == 1 else 3
    c = b-a0
    period = 1 << (h*s-1)
    D = 0 if h == 1 else 1
    while D < h or 3**D < 4*b:
        D += period
    a = 3**D
    need(pow(3,D,1 << (h*s+1)) == a0, 'fixed dyadic residue')
    banks = [1]
    for j in range(s):
        y = a*banks[-1]+c
        need(y % b == 0, 'forward integrality')
        banks.append(y//b)
        need(math.gcd(banks[-1],6)==1, 'forward bank prime to six')
    need(b**s*banks[-1] == a**s+c*sum(a**(s-1-j)*b**j for j in range(s)),
         'positive polynomial endpoint')
    full_score = .99*s*h-s*lg(c)-.01*lg(banks[-1])
    row = dict(h=h,s=s,D=D,K=h,C=c,period=period,bank_bits=[m.bit_length() for m in banks],
               endpoint_log=lg(banks[-1]),full_access_cost=-full_score,compressed_access=[])
    for r in range(1,s+1):
        merge = s-r+1
        C = c*sum(a**(merge-1-j)*b**j for j in range(merge))
        need((banks[merge] << (h*merge)) == a**merge+C, 'compressed source-one access')
        score = full_score+merge*lg(c)-lg(C)
        row['compressed_access'].append(dict(horizon=r,cost=-score,cost_over_Dlog3=-score/(D*lg(3))))
    if s == 2:
        row['endpoint_best_direct_K_le_800'] = access_box(banks[-1],h)
        row['previous_best_direct_K_le_800'] = access_box(banks[-2],h)
        row['tested_Bellman_defect'] = full_score-row['endpoint_best_direct_K_le_800']['score']
    return row


if __name__ == '__main__':
    records = []
    for h in (1,2):
        for s in (2,3,4,5):
            row,banks = inverse_family(h,s)
            if s == 2:
                row['source_best_one_return_D_le_800'] = one_return_box(banks[0],h)
                row['next_best_one_return_D_le_800'] = one_return_box(banks[1],h)
                row['tested_Bellman_defect'] = row['full_score'] - row['source_best_one_return_D_le_800']['score']
            entryK = (3**h).bit_length()
            entryC = (banks[0] << entryK)-3**h
            need(entryC > 0 and math.gcd(entryC,6)==1, 'legal paid source-one entry')
            row['paid_source_one_cycle_mean'] = (.99*(entryK+s*row['K'])-lg(entryC))/(s+1)
            row['compressed_returns'] = []
            for r in range(1,s+1):
                merge = s-r+1
                a,z = 3**h,1 << row['K']
                C = sum(a**(merge-1-j)*z**j for j in range(merge))
                need((banks[merge] << (merge*row['K'])) == a**merge*banks[0]+C,
                     'compressed edge retains its whole coefficient')
                need(math.gcd(C,6)==1, 'compressed coefficient prime to six')
                score = row['full_score']-lg(C)
                row['compressed_returns'].append(dict(horizon=r,score=score,score_over_K=score/row['K']))
            records.append(row)
            print(json.dumps(row),flush=True)
    (HERE/'finite_horizon.json').write_text(json.dumps(records,indent=2)+'\n')
    forward = []
    for h in (1,2,3):
        for s in (2,3,4):
            row = forward_family(h,s)
            forward.append(row)
            print(json.dumps(dict(direction='access',**row)),flush=True)
    (HERE/'finite_access.json').write_text(json.dumps(forward,indent=2)+'\n')
