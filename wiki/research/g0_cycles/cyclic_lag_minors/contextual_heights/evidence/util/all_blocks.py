"""One/two expanding runs and arbitrary actual 12-row, 7-odd blocks.

All 462 positive exponent words with those totals are allowed. Heights use
only their sharp numerator envelope. Each ordinary candidate determines
its actual block uniquely, so the finite remainder is checked by native
trajectories, not by enumerating 462^N words.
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
from one_run_blocks import ordinary_trajectory
from two_run_blocks import do_run

U,B,D=2187,4096,1909
SMIN,SMAX=2059,43289
FBAR=SMAX+D
MINIMUM=33
ALPHA=F(U,B)


def core(n,N):
    letters=[]; x=n
    for _ in range(N):
        if not x%2:
            return None
        w=[]; elapsed=0
        while elapsed<12:
            y=3*x+1; e=ag.valuation(y,2)
            elapsed+=e; w.append(e); x=y//(1<<e)
        if elapsed!=12 or len(w)!=7:
            return None
        letters.append(w)
    return x,letters


def total_filters(r):
    LMAX=18547 if r==1 else 55664
    Nmin=r; power=U**r; threeN=U**r; threeL=1
    pairs=[]; exact=0
    for L in range(1,LMAX+1):
        power*=3; threeL*=3
        while power>=1 << (L+12*Nmin):
            Nmin+=1; power*=U; threeN*=U
        if L<r:
            continue
        A=L+12*Nmin; den=1<<A; delta=den-power
        if r==1:
            v=threeN<<L
            num=D*(power-v)+SMAX*(den-v)
            low=max(MINIMUM,(1<<(L+1))-1)
            passes=num>=low*D*delta
        else:
            lowbits=2*(delta.bit_length()-1)+2*(D.bit_length()-1)+2*L
            highbits=(FBAR*FBAR*threeL).bit_length()+2*A
            passes=False
            if lowbits<highbits:
                exact+=1
                passes=D*D*delta*delta*(1<<(2*L))<=FBAR*FBAR*threeL*(1<<(2*A))
        if passes:
            # The looser N<=L+3r-1 is already enough for both bounds.
            for N in range(Nmin,L+3*r):
                AA=L+12*N; vv=3**(L+7*N); dd=1<<AA
                if vv>=dd:
                    continue
                if r==1:
                    tt=(3**(7*N))<<L
                    good=D*(vv-tt)+SMAX*(dd-tt)>=low*D*(dd-vv)
                else:
                    good=D*D*(dd-vv)**2*(1<<(2*L))<=FBAR*FBAR*threeL*(1<<(2*AA))
                if good:
                    pairs.append((L,N))
    ag.require(max(L for L,N in pairs)<100,'small necessary total remainder')
    return LMAX,pairs,exact


def verify_r(r):
    LMAX,pairs,exact=total_filters(r)
    cases=[]; traces=0; end=[]; closed=[]; complete_parameters=0
    for L,N in pairs:
        splits=[(L,N,0,0)] if r==1 else [(L1,N1,L-L1,N-N1) for L1 in range(1,L) for N1 in range(1,N)]
        for L1,N1,L2,N2 in splits:
            t1=ALPHA**N1; l1=t1*F(3,2)**L1
            if r==1:
                # n = [t(rho-1)+(1-t)F]/(1-lambda).
                high=math.floor((l1-t1+(1-t1)*F(SMAX,D))/(1-l1))
                z2=None
            else:
                t2=ALPHA**N2; l2=t2*F(3,2)**L2; lam=l1*l2
                z1=F(FBAR,D)*((1-t2)+l2*(1-t1))/(1-lam)
                z2=F(FBAR,D)*((1-t1)+l1*(1-t2))/(1-lam)
                if z1<2**(L1+1) or z2<2**(L2+1):
                    continue
                high=math.floor(z1-1)
            low=max(MINIMUM,(1<<(L1+1))-1)
            modulus=1<<(L1+1); first=low+(-1-low)%modulus
            count=max(0,(high-first)//modulus+1)
            if not count:
                continue
            complete_parameters+=1; rejected={}; complete=[]
            for n in range(first,high+1,modulus):
                traces+=1; x=do_run(n,L1)
                ag.require(x is not None,'paid first expanding run')
                after=core(x,N1)
                if after is None:
                    rejected['first_core']=rejected.get('first_core',0)+1; continue
                n2,words1=after
                if r==1:
                    out=n2; words2=[]
                else:
                    if n2<n:
                        rejected['root_order']=rejected.get('root_order',0)+1; continue
                    x=do_run(n2,L2)
                    if x is None:
                        rejected['second_run']=rejected.get('second_run',0)+1; continue
                    after=core(x,N2)
                    if after is None:
                        rejected['second_core']=rejected.get('second_core',0)+1; continue
                    out,words2=after
                row={'n1':n,'n2':n2,'end':out,'words1':words1,'words2':words2}
                complete.append(row); end.append(row)
                if out==n:
                    closed.append({'L1':L1,'N1':N1,'L2':L2,'N2':N2,**row})
            cases.append({'L1':L1,'N1':N1,'L2':L2,'N2':N2,'low':low,'high':high,
                          'count':count,'reject':rejected,'complete':complete})
    ag.require(not closed,'full alphabet has no surviving ordinary cycle')
    return {'runs':r,'total_L_bound':LMAX,'surviving_totals':[list(p) for p in pairs],
            'exact_large_comparisons':exact,'cases':cases,'ordinary_traces':traces,
            'traces_reaching_the_end':len(end),'closed_sources':closed}


def main():
    started=time.monotonic()
    # Sharp digit range follows from moving each excess exponent to the
    # first or last position; verify the endpoints by the actual recursion.
    def numerator(w):
        S=B0=0
        for e in w:
            S=3*S+(1<<B0); B0+=e
        return S
    ag.require(numerator([1]*6+[6])==SMIN and numerator([6]+[1]*6)==SMAX,'exact sharp alphabet envelope')
    paths={str(n):ordinary_trajectory(n) for n in range(1,MINIMUM,2)}
    ag.require(all(x[-1]==1 for x in paths.values()),'all smaller ordinary minima accounted for')
    lam0=F(MINIMUM*D-SMAX,(MINIMUM+1)*D)
    ag.require(ALPHA**3<lam0 and F(3,2)*ALPHA<1,'paid block-count reductions')
    result={'alphabet':'all positive odd-exponent words of length seven and sum twelve',
            'alphabet_size':math.comb(11,6),'S_range':[SMIN,SMAX],
            'conditional_minimum_hypothesis':'m < (2^18433/3) K^(17/3)',
            'ordinary_small_paths':paths,'checks':[]}
    for r in [1,2]:
        rec=verify_r(r); result['checks'].append(rec)
        print('runs',r,'total pairs',len(rec['surviving_totals']),
              'max L',max(x[0] for x in rec['surviving_totals']),
              'split cases',len(rec['cases']),'ordinary traces',rec['ordinary_traces'],
              'reached end',rec['traces_reaching_the_end'],flush=True)
    result['wall_seconds']=time.monotonic()-started
    (HERE/'all_blocks.json').write_text(json.dumps(result,indent=2))
    print('PASS full actual alphabet, seconds',time.monotonic()-started,flush=True)


if __name__=='__main__':
    main()
