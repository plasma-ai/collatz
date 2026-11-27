"""Cyclic macro forcing height for arbitrary fixed run count.

First test r=3 on the full 12/7 contracting alphabet. No list of code
words is examined. Every eligible total is filtered exactly, and the
smallest run start is bounded by r*(Smax/d+1)/(1-lambda)-1.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys
import time

from paths import OUTPUT, INPUTS, SOURCE_ASSETS
HERE = OUTPUT
import affine_guard as ag
from all_blocks import U,B,D,SMAX,FBAR,MINIMUM,ALPHA


def filter_totals(r,Lmax):
    exponent=2**r-1
    N=r; power=U**N; threeN=U**N
    constant=(r*FBAR)**exponent; d_power=D**exponent
    out=[]; exact=0
    for L in range(1,Lmax+1):
        power*=3
        while power>=1 << (L+12*N):
            N+=1; power*=U; threeN*=U
        if L<r:
            continue
        A=L+12*N; delta=(1<<A)-power
        left_low=exponent*(delta.bit_length()-1)+d_power.bit_length()-1+L+r
        right_high=constant.bit_length()+exponent*A
        passes=False
        if left_low<right_high:
            exact+=1
            passes=d_power*delta**exponent*(1<<(L+r))<=constant*(1<<(exponent*A))
        if passes:
            for nblocks in range(N,L+3*r):
                aa=L+12*nblocks; pp=3**(L+7*nblocks); den=1<<aa
                if pp>=den:
                    continue
                if d_power*(den-pp)**exponent*(1<<(L+r))<=constant*(1<<(exponent*aa)):
                    height=F(r*FBAR*den,D*(den-pp))-1
                    out.append({'L':L,'N':nblocks,'A':aa,'K':L+7*nblocks,
                                'minimum_run_start_upper':str(height),
                                'integer_upper':math.floor(height)})
        if L in [1000,10000,Lmax]:
            print('macro r',r,'checked L',L,'surviving totals',len(out),flush=True)
    return out,exact


def verify_small_ordinary(limit):
    # A complete finite orbit check, with no arbitrary trajectory cutoff.
    # A repeated pending state would be retained as a candidate cycle.
    done={1}; steps=0; maximum=1; longest=0
    for start in range(2,limit+1):
        x=start; path=[]; pending=set()
        while x not in done:
            ag.require(x not in pending,('ordinary closed loop detected',start,x))
            pending.add(x); path.append(x)
            x=(3*x+1)//2 if x%2 else x//2
            steps+=1; maximum=max(maximum,x)
        longest=max(longest,len(path))
        # Keeping only starts below the bound limits memory. Large values
        # in the path still receive exact trajectory verification here.
        done.update(x for x in path if x<=limit)
    ag.require(len(done)==limit,'every ordinary start in the interval checked')
    return {'limit':limit,'new_exact_rows':steps,'largest_value':str(maximum),
            'longest_unmemoized_path':longest,'all_reach_one':True}


def main():
    started=time.monotonic(); r=3; Lmax=129923
    exponent=2**r-1
    # L+r < exponent*(18441+6log2 K), K <= 8L+21r-7.
    # At L=129924 the latter bound is below 2^20.
    ag.require(8*(Lmax+1)+21*r-7 < 2**20,'infinite-reduction endpoint range')
    ag.require(Lmax+1+r==exponent*(18441+6*20),'infinite-reduction endpoint contradiction')
    lam0=F(MINIMUM*D-SMAX,(MINIMUM+1)*D)
    ag.require(ALPHA**3<lam0 and F(3,2)*ALPHA<1,'run-count block budget')
    rows,exact=filter_totals(r,Lmax)
    ag.require(rows,'nonempty finite remainder')
    height=max(row['integer_upper'] for row in rows)
    extremal=max(rows,key=lambda row:row['integer_upper'])
    ag.require(height<2000000,'direct finite ordinary check stays within its declared size')
    ordinary=verify_small_ordinary(height)
    out={'run_count':r,'alphabet':'all positive odd words of length 7 and sum 12',
         'conditional_minimum_hypothesis':'m < (2^18433/3) K^(17/3)',
         'total_L_bound':Lmax,'total_N_bound':'N <= L+3r-1',
         'necessary_height_exponent':exponent,'surviving_totals':rows,
         'exact_comparisons_after_bit_filter':exact,'largest_height_case':extremal,
         'ordinary_verification':ordinary,'wall_seconds':time.monotonic()-started}
    (HERE/'macro_minimum.json').write_text(json.dumps(out,indent=2))
    print('PASS r=3, surviving totals',len(rows),'max L',max(row['L'] for row in rows),
          'ordinary bound',height,'extremal',extremal,'ordinary verification',ordinary,
          'seconds',time.monotonic()-started,flush=True)


if __name__=='__main__':
    main()
