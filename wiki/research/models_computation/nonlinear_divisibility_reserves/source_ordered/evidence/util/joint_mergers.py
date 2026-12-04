"""Exact first tests of compatible two-sided source certificates.

Each reported merge is one literal forward word and one literal inverse
word on the same endpoint. The finite search does not prove coverage.
"""
from __future__ import annotations

import json
from collections import deque
from fractions import Fraction as F
from pathlib import Path

from .attack_checks import require, step

HERE = Path(__file__).resolve().parent


def affine(word):
    A, C, Q = 1, 0, 1
    for bit in word:
        if bit == '1':
            A, C = 3*A, 3*C+Q
        Q *= 2
    return A, C, Q


def replay(n, word):
    for bit in word:
        require(n > 1 and n % 2 == int(bit), ('literal word guard', n, word))
        n = step(n)
    return n


def lower_unit_merge(n, forward_bound, reverse_bound):
    """First bounded lower-unit merger; no stopping-time oracle."""
    x, forward = n, ''
    checked = 0
    for j in range(forward_bound + 1):
        if j:
            if x == 1:
                break
            forward += str(x % 2)
            x = step(x)
        queue = deque([(x, '')])
        while queue:
            a, word = queue.popleft()
            checked += 1
            if 1 <= a < n and a % 3:
                require(replay(n, forward) == replay(a, word), 'shared actual endpoint')
                A, C, Q = affine(forward)
                P, D, V = affine(word)
                u, v = F(V*A, Q*P), F(V*C-Q*D, Q*P)
                require(u*n+v == a, 'affine merge identity')
                return {'n':n, 'j':j, 'k':len(word), 'a':a,
                        'forward':forward, 'backward':word,
                        'slope':str(u), 'intercept':str(v), 'checked':checked}
            if len(word) == reverse_bound or a % 3 == 0:
                continue
            if a != 1:
                queue.append((2*a, '0'+word))
            if a % 3 == 2:
                b = (2*a-1)//3
                if b > 1:
                    queue.append((b, '1'+word))
    return {'n':n, 'none_within':[forward_bound,reverse_bound], 'checked':checked}


def symbolic_odd_prefix(j, reverse_bound):
    """Native representative with n=1 mod a large 3-power, n=-1 mod 2^j.

    The output identity is exact. To claim it over an infinite class one
    must retain both word guards, integrality, positivity and a<n.
    """
    modulus = 3**(reverse_bound+2)
    binary = 2**j
    t = (-2*pow(modulus,-1,binary)) % binary if j else 0
    n = 1+modulus*(t+binary)
    require(n % modulus == 1 and (n+1) % binary == 0, 'native CRT source')
    result = lower_unit_merge(n,j,reverse_bound)
    result.update({'odd_prefix_length':j,'ternary_depth':reverse_bound+2})
    return result


def exact_odd_cap_search(n, j, cap, units_only=True):
    """Exhaust *all lengths* with at most cap odd letters.

    For any head with p<=cap, its carry obeys
      C <= 2^(k-p) (3^p-2^p).
    If its positive source a<n and endpoint is y, therefore
      2^k <= 3^cap (n-1) / (y+1-(3/2)^cap).
    A positive denominator gives the finite depth bound used here.
    """
    y = replay(n, '1'*j)
    den=(y+1)*2**cap-3**cap
    require(den>0,'exact all-length cutoff denominator')
    ratio_floor=(3**cap*2**cap*(n-1))//den
    max_length=ratio_floor.bit_length()-1
    require(max_length>=0,'nonempty exact head cutoff')
    queue=deque([(y,'',0)])
    checked=0
    while queue:
        a, word, odd=queue.popleft()
        checked+=1
        if 1<a<n and (a%3 or not units_only):
            require(replay(a,word)==y,'exact odd-cap literal endpoint')
            return {'j':j,'cap':cap,'max_length':max_length,
                    'a':a,'word':word,'odd':odd,'checked':checked}
        if len(word)>=max_length or (units_only and a%3==0):
            continue
        if a!=1:
            queue.append((2*a,'0'+word,odd))
        if odd<cap and a%3==2:
            b=(2*a-1)//3
            if b>1:
                queue.append((b,'1'+word,odd+1))
    return {'j':j,'cap':cap,'max_length':max_length,
            'none_at_any_length':True,'checked':checked}


def odd_cap_tests():
    rows=[]
    for D in (1,3,5,7,9,11,13,15,17):
        n=2*3**D+1
        checks=[exact_odd_cap_search(n,j,D+1) for j in range(4)]
        rows.append({'D':D,'n':n,'checks':checks})
    return rows


def joint_obstruction_tests():
    rows=[]
    for D in (1,3,5,7,9,11,13,15,17):
        n=2*3**D+1
        for j in range(4):
            row=exact_odd_cap_search(n,j,D+j,units_only=False)
            require(row.get('none_at_any_length'), 'joint shadow obstruction')
            row.update({'D':D,'n':n})
            rows.append(row)
    return rows


def all_height_guard_tests():
    rows=[]
    guards=(
        (487,512,'111011100',463,486,695,729),
        (10151,16384,'11101101011100',8131,13122,12197,19683),
        (1703,2048,'11101101100',1213,1458,1820,2187),
    )
    for r,mod,word,a0,a1,y0,y1 in guards:
        A,C,Q=affine(word)
        require(mod==Q and A==y1 and A*r+C==Q*y0, 'symbolic forward affine guard')
        require(3*a0+1==2*y0 and 3*a1==2*y1, 'symbolic shared endpoint')
        require(a0%3==1 and a1%3==0 and a0%2 and a1%2==0,
                'symbolic unit odd predecessor')
        require(1<a0<r and a1<mod,'symbolic strict earlier source')
        for ell in range(1,len(word)+1):
            P,D,V=affine(word[:ell])
            require(P>V and D>0,'every forward prefix exceeds source')
        for q in (0,1,2,3,17,3**31,2**127):
            n=r+mod*q
            a=a0+a1*q
            y=replay(n,word)
            require(y==y0+y1*q and replay(a,'1')==y,'literal guard first test')
            rows.append({'guard_residue':r,'n':n,'a':a,'target':y})
    lifts=[]
    for k in (41,527,1013,1499,1985,2471):
        n=2**k-1
        a=(512*n-617)//729
        require(729*a==512*n-617 and 1<a<n,'Mersenne affine head')
        require(replay(n,'1')==replay(a,'1111011100'),'Mersenne joint head')
        lifts.append({'k':k,'ancestor_mod3':a%3,'height':n.bit_length()})
    return {'merger_guards':rows,'mersenne_lifts':lifts}


def run():
    families = []
    for D in (1,5,9,13,17,21,33,65):
        row=lower_unit_merge(2*3**D+1,12,14)
        row['D']=D
        families.append(row)
    mersenne=[]
    for k in (5,11,17,23,29,35,41,59,95):
        row=lower_unit_merge(2**k-1,12,14)
        row['k_exponent']=k
        mersenne.append(row)
    shadows=[symbolic_odd_prefix(j,16) for j in range(1,11)]
    output={'families':families,'mersenne':mersenne,'near_one_odd_prefix':shadows,
            'exact_odd_cap':odd_cap_tests(),'joint_obstruction':joint_obstruction_tests(),
            'all_height_guards':all_height_guard_tests()}
    return output
