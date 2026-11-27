"""One expanding run plus arbitrary contracting P/Q interleavings.

The infinite reduction is conditional on the stated L2921 minimum bound.
The actual finite inequalities and surviving words are exact, with no
search over an unbounded number of block words.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import math
import sys
import time

from paths import OUTPUT, INPUTS, SOURCE_ASSETS
HERE = OUTPUT
import affine_guard as ag

P=[3,3,1,1,1,1,2]
Q=[1,1,1,3,2,1,3]
U,B,D=2187,4096,1909
SMAX=16177
LMAX=18547


def source_upper(L,N):
    power=3**(L+7*N)
    den=1 << (L+12*N)
    if power>=den:
        return None
    v=(3**(7*N)) << L
    return F(D*(power-v)+SMAX*(den-v),D*(den-power))


def ordinary_trajectory(n):
    vals=[n]
    while vals[-1]!=1:
        x=vals[-1]
        vals.append((3*x+1)//2 if x%2 else x//2)
    return vals


def main():
    started=time.monotonic()
    # Native unit minima below eleven cannot lie in a nontrivial cycle.
    small={str(n):ordinary_trajectory(n) for n in [1,3,5,7,9]}
    ag.require(all(v[-1]==1 for v in small.values()),'explicit small ordinary descent')
    # N >= L+3 is impossible when the ordinary run start n >= 11.
    alpha=F(U,B); rho=F(3,2); lam0=F(11)-F(SMAX,D)
    lam0/=12
    ag.require(rho*alpha<1 and alpha**3<lam0,'uniform N <= L+2')
    # Conditional global minimum m < 2^18433 K^(17/3)/3 and n <= 128m:
    # 2^L <= n < 2^18440 K^6, K <= 8L+14.
    # L - 6log2(8L+14) is increasing for L >= 12 (ln2 > 1/2).
    # At L=18548, 8L+14 < 2^18, giving a strict contradiction.
    ag.require(8*(LMAX+1)+14 < 2**18,'exact endpoint of the infinite reduction')
    ag.require(18440+6*18==LMAX+1,'charged dyadic upper bound')
    survivors=[]; smallestN=0; threeN=1; power=1
    max_surviving_L=0; closest=None
    for L in range(1,LMAX+1):
        power*=3
        # power = 3^(L+7N); smallest contracting N changes by at most one
        # here, but no such bound is presumed by the exact while loop.
        while power >= 1 << (L+12*smallestN) or smallestN<1:
            smallestN+=1; power*=U; threeN*=U
        den=1 << (L+12*smallestN); v=threeN<<L
        lower=max(11,(1 << (L+1))-1)
        num=D*(power-v)+SMAX*(den-v)
        denom=D*(den-power)
        if num >= lower*denom:
            max_surviving_L=L
            for N in range(smallestN,L+3):
                upper=source_upper(L,N)
                if upper is not None and upper>=lower:
                    survivors.append({'L':L,'N':N,'n_lower':lower,'n_upper':str(upper)})
        if L in [16,64,256,1024,4096,LMAX]:
            print('checked L',L,'minimal N',smallestN,'surviving pairs',len(survivors),flush=True)
    # Only after the all-length inequality is done, inspect the surviving
    # finite words. Every block choice and both cyclic seams are retained.
    rows=[]; total=0; ordinary=[]
    for rec in survivors:
        L,N=rec['L'],rec['N']
        ag.require(N<=20,'finite exact remainder fits the declared method')
        for choose in product([0,1],repeat=N):
            w=[1]*L+[e for i in choose for e in [P,Q][i]]
            ns,bs,den=ag.source(w)
            x=F(ns[0],den); m=F(min(ns),den)
            ag.require(x<=F(rec['n_upper']),'actual word pays the common closed height')
            q=x.denominator
            row={'L':L,'N':N,'choices':list(choose),'run_start':str(x),'minimum':str(m),
                 'q':str(q),'word':w,'ordinary':q==1}
            rows.append(row); total+=1
            if q==1:
                ordinary.append(row)
    ag.require(not ordinary,'complete finite remainder has no ordinary source')
    out={'conditional_minimum_hypothesis':'m < (2^18433/3) K^(17/3)',
         'alphabet':[P,Q],'maximum_run_L':LMAX,'N_le_L_plus_2':True,
         'small_ordinary_paths':small,'surviving_parameter_pairs':survivors,
         'complete_finite_remainder':rows,'words_checked':total,'ordinary_words':0,
         'wall_seconds':time.monotonic()-started}
    (HERE/'one_run_blocks.json').write_text(json.dumps(out,indent=2))
    print('surviving parameters',survivors,flush=True)
    print('PASS',total,'actual finite words; ordinary',len(ordinary),'seconds',time.monotonic()-started,flush=True)


if __name__=='__main__':
    main()
