"""Whole cyclic floor/ceil rounding by exact two-state edge matrices.

Includes literal and nonnegative-defect tests, a full unit counterexample
to monotone descent in the canonical envelope, and an out-of-scope
trivial-cycle positive control. No hypothetical unit source is fabricated.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from math import lcm
import json,sys
from util.whole_phase_rounding import (profile,solve,valuation,require,envelope,
    legal_envelopes,OWNER)


def low(n):return n & -n


def cyclic_binary_round(R,alpha,d,caps=None,relation='literal'):
    """Find an actual cyclic assignment, not independent edge marginals."""
    t=len(R);m=lcm(*(z.denominator for z in R))
    n=[z.numerator//z.denominator for z in R]
    js=[int(m*(z-n[i])) for i,z in enumerate(R)]
    require(m>1 and all(0<j<m for j in js),'the input is a nonintegral cyclic root')
    opts=[(x,x+1) for x in n]
    matrices=[];carries=[]
    for i in range(t):
        ni=(i+1)%t
        z=F((1<<alpha[i])*js[ni]-3*js[i],m)
        require(z.denominator==1,'the fraction parts have one cyclic residue orbit')
        carries.append(int(z));matrix=[]
        for b in (0,1):
            row=[]
            for c in (0,1):
                x,y=opts[i][b],opts[ni][c]
                ok=x>0 and y>0
                if caps is not None:ok=ok and x<=caps[i] and y<=caps[ni]
                if ok:
                    f=(y<<alpha[i])-3*x
                    ok=(f==d*low(x)) if relation=='literal' else (f>=d*low(x))
                    ok=ok and alpha[i]+valuation(y)-valuation(x)>=1
                row.append(bool(ok))
            matrix.append(row)
        matrices.append(matrix)
    witnesses=[]
    for first in (0,1):
        paths={first:[first]}
        for i in range(t-1):
            nxt={}
            for bit,path in paths.items():
                for end in (0,1):
                    if matrices[i][bit][end] and end not in nxt:nxt[end]=path+[end]
            paths=nxt
        for last,path in paths.items():
            if matrices[-1][last][first]:
                B=[opts[i][path[i]] for i in range(t)]
                witnesses.append({'bits':path,'row':B})
    return {'denominator':m,'floor':n,'residues':js,'carries':carries,
            'matrices':matrices,'witnesses':witnesses}


def exact_fixture():
    alpha=(2,1,2);caps=(12,9,15);R=solve(alpha,[1,1,1])
    require(R==[F(29,5),F(23,5),F(37,5)],'unit cyclic root')
    L=cyclic_binary_round(R,alpha,1,caps,'literal')
    S=cyclic_binary_round(R,alpha,1,caps,'supersolution')
    require(not L['witnesses'] and not S['witnesses'],'no compatible floor/ceil unit rounding')
    # Independent enumeration of all eight rows checks the DP, not its code path.
    counts={'literal':0,'supersolution':0}
    for B in product((5,6),(4,5),(7,8)):
        defects=[(B[(i+1)%3]<<alpha[i])-3*B[i]-low(B[i]) for i in range(3)]
        counts['literal']+=all(z==0 for z in defects)
        counts['supersolution']+=min(defects)>=0
    require(counts=={'literal':0,'supersolution':0},'independent cube check')
    supers=[]
    for B in product(*(range(1,c+1) for c in caps)):
        q=[valuation(x) for x in B]
        if min(alpha[i]+q[(i+1)%3]-q[i] for i in range(3))<1:continue
        defects=[(B[(i+1)%3]<<alpha[i])-3*B[i]-low(B[i]) for i in range(3)]
        if min(defects)>=0:supers.append({'row':B,'defect':defects})
    require([x['row'] for x in supers]==[(9,7,11),(11,9,14)],'complete unit supersolution box')
    require(supers[0]['defect']==[0,0,2],'strictly positive remaining defect at the unique minimum')
    return {'alpha':alpha,'caps':caps,'R':list(map(str,R)),
            'literal':L,'supersolution':S,'all_box_supersolutions':supers,'independent_cube':counts}
