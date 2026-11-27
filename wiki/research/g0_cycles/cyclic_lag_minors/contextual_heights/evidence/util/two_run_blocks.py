"""Two expanding runs: simultaneous closed heights and ordinary traces.

The conditional reduction bounds the total expanding run length; an exact
product of the two paid phase bounds leaves a small finite parameter set.
For each split, integer starting values follow their unique native rows.
No enumeration of exponentially many contracting-block concatenations.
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
from one_run_blocks import P,Q,U,B,D,SMAX

FBAR=SMAX+D
LMAX=55664


def product_test(L,N):
    A=L+12*N
    val=3**(L+7*N)
    den=1<<A
    if val>=den:
        return False
    return D*D*(den-val)**2*(1<<(2*L)) <= FBAR*FBAR*3**L*(1<<(2*A))


def do_run(n,L):
    if (n+1)%(1 << (L+1)):
        return None
    return 3**L*((n+1)//(1 << L))-1


def block(n):
    # Disjoint declared first valuations distinguish P and Q. A successful
    # full test must keep all seven odd exponents, including its last seam.
    if n%2!=1:
        return None
    v=ag.valuation(3*n+1,2)
    if v==3:
        w,letter=P,0
    elif v==1:
        w,letter=Q,1
    else:
        return None
    x=n
    for e in w:
        num=3*x+1
        if ag.valuation(num,2)!=e:
            return None
        x=num//(1<<e)
    return x,letter


def main():
    started=time.monotonic()
    alpha=F(U,B); lam0=F(11*D-SMAX,12*D)
    ag.require(F(3,2)*alpha<1 and alpha**6<lam0**2,'total N <= total L+5')
    ag.require(8*(LMAX+1)+35 < 2**19 and 3*18441+18*19==LMAX+1,
               'charged conditional total-length endpoint')
    # 2 <= L <= LMAX, 2 <= N <= L+5. Only the least contracting N
    # maximizes the permissible product height; larger N decrease it.
    smallestN=2; threeN=U**2; power=threeN; threeL=1
    pairs=[]; exact_large_comparisons=0
    for L in range(1,LMAX+1):
        power*=3; threeL*=3
        while power >= 1 << (L+12*smallestN):
            smallestN+=1; power*=U; threeN*=U
        if L<2:
            continue
        A=L+12*smallestN; delta=(1<<A)-power
        # Outward bit bounds reject almost every large case, without logs
        # or constructing squares. If inconclusive use exact integers.
        left_low=2*(delta.bit_length()-1)+2*(D.bit_length()-1)+2*L
        right_high=(FBAR*FBAR*threeL).bit_length()+2*A
        passes=False
        if left_low<right_high:
            exact_large_comparisons+=1
            passes=D*D*delta*delta*(1<<(2*L)) <= FBAR*FBAR*threeL*(1<<(2*A))
        if passes:
            for N in range(smallestN,L+6):
                if product_test(L,N):
                    pairs.append((L,N))
        if L in [64,1024,8192,LMAX]:
            print('product heights checked',L,'surviving totals',len(pairs),flush=True)
    ag.require(pairs and max(L for L,N in pairs)<100,'small total-length remainder')
    rows=[]; ordinary=[]; traces=0; survivors_to_end=0; max_candidates=0
    # Rotate the two runs so the first run start n1 is no larger than n2.
    # Its actual overall minimum may be inside a contracting block.
    for L,N in pairs:
        for L1 in range(1,L):
            L2=L-L1
            for N1 in range(1,N):
                N2=N-N1
                t1=alpha**N1; t2=alpha**N2
                l1=t1*F(3,2)**L1; l2=t2*F(3,2)**L2
                lam=l1*l2
                ag.require(0<lam<1,'closed positive two-run multiplier')
                # z_i = n_i+1, e_i=(1-t_i)*(F_i+1), F_i<=SMAX/D.
                z1=F(FBAR,D)*((1-t2)+l2*(1-t1))/(1-lam)
                z2=F(FBAR,D)*((1-t1)+l1*(1-t2))/(1-lam)
                if z1 < 2**(L1+1) or z2 < 2**(L2+1):
                    continue
                low=max(11,2**(L1+1)-1)
                high=math.floor(z1-1)
                modulus=1 << (L1+1)
                first=low+(-1-low)%modulus
                count=max(0,(high-first)//modulus+1)
                max_candidates=max(max_candidates,count)
                ag.require(count<1000000,'ordinary finite remainder remains small')
                rejected={}; complete=[]
                for n in range(first,high+1,modulus):
                    traces+=1; x=do_run(n,L1)
                    ag.require(x is not None,'first run residue exact')
                    choices=[]; failed=False
                    for _ in range(N1):
                        nxt=block(x)
                        if nxt is None:
                            rejected['first_core']=rejected.get('first_core',0)+1
                            failed=True; break
                        x,j=nxt; choices.append(j)
                    if failed:
                        continue
                    n2=x
                    if n2<n:
                        rejected['root_order']=rejected.get('root_order',0)+1
                        continue
                    x=do_run(n2,L2)
                    if x is None:
                        rejected['second_run']=rejected.get('second_run',0)+1
                        continue
                    for _ in range(N2):
                        nxt=block(x)
                        if nxt is None:
                            rejected['second_core']=rejected.get('second_core',0)+1
                            failed=True; break
                        x,j=nxt; choices.append(j)
                    if failed:
                        continue
                    survivors_to_end+=1
                    complete.append({'n1':n,'n2':n2,'end':x,'choices':choices})
                    if x==n:
                        ordinary.append({'L1':L1,'L2':L2,'N1':N1,'N2':N2,
                                         'n1':n,'n2':n2,'choices':choices})
                if count:
                    rows.append({'L1':L1,'L2':L2,'N1':N1,'N2':N2,
                                 'n1_lower':low,'n1_upper':high,'candidates':count,
                                 'rejected':rejected,'complete':complete})
    ag.require(not ordinary,'all actual two-run ordinary candidates fail')
    out={'conditional_minimum_hypothesis':'m < (2^18433/3) K^(17/3)',
         'alphabet':[P,Q],'total_run_bound':LMAX,'total_N_le_L_plus_5':True,
         'surviving_totals':[list(p) for p in pairs],
         'exact_comparisons_after_bit_filter':exact_large_comparisons,
         'candidate_splits':rows,'ordinary_traces':traces,
         'traces_reaching_both_cores':survivors_to_end,
         'maximum_candidates_per_split':max_candidates,'ordinary_closed_sources':ordinary,
         'wall_seconds':time.monotonic()-started}
    (HERE/'two_run_blocks.json').write_text(json.dumps(out,indent=2))
    print('surviving total pairs',pairs,flush=True)
    print('PASS splits',len(rows),'ordinary traces',traces,'reached end',survivors_to_end,
          'max candidates',max_candidates,'seconds',time.monotonic()-started,flush=True)


if __name__=='__main__':
    main()
