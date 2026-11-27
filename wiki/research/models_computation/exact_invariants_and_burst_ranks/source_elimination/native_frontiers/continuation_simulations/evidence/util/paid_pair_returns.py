"""Direct paid-companion construction on the same prescribed hard original.

This bypasses the fixed inverse entry. It uses the retained centered
original/paid-companion interface and exact independent native clocks.
Finite nonhits are not an all-clock obstruction.
"""
import json,sys,time
from fractions import Fraction as Q
from pathlib import Path
import gmpy2 as g
from first_tests import N
from simulation_core import need
OUT=Path(__file__).resolve().parents[1]/"output"
OUT.mkdir(exist_ok=True)
K=16384


def base(x,L=3942):
    a,c,p,o=1,0,1,0
    for _ in range(L):
        if x%2:
            x=(3*x+1)//2;a*=3;c=3*c+p;o+=1
        else:x//=2
        p*=2
    return x,a,c,p,o


def trace(r,K,multiplier):
    # initial ordinary state is 1+multiplier*v. We follow exactly its
    # residue modulo2^K and retain the whole formal affine prefix.
    x=(1+multiplier*r)%(g.mpz(1)<<K)
    a,c,p=g.mpz(1),g.mpz(0),g.mpz(1)
    rows=[];word=[];odd=0
    for L in range(K+1):
        num=p-a-c;den=multiplier*a
        dd=g.gcd(num,den)
        sig=(int(num//dd),int(den//dd))
        rows.append((L,odd,sig,int(a),int(c)))
        if L==K:break
        bit=int(x%2)
        if bit:
            x=(3*x+1)//2;a*=3;c=3*c+p;odd+=1;word.append('O')
        else:x//=2;word.append('E')
        x%=g.mpz(1)<<(K-L-1)
        p*=2
    return rows,''.join(word)


def main():
    started=time.monotonic()
    source=base(3**527-1);head=base(3**526-1)
    need(source[0]==head[0]==1,'both exact finite anchors reach1 at3942')
    need(source[4]==1952 and head[4]==1961,'whole affine anchor counts')
    # Delta=N-527, v=3^2479*(3^Delta-1)/2^3942, with original paid
    # p=2^(N-1)-1. Source n and p clocks are N+3951 and N+3941.
    mod=g.mpz(1)<<(3942+K)
    raw=g.powmod(3,N-527,mod)-1
    need(raw%(g.mpz(1)<<3942)==0,'whole binary entry divisor')
    vv=(g.powmod(3,2479,g.mpz(1)<<K)*(raw>>3942))%(g.mpz(1)<<K)
    need(vv%(g.mpz(1)<<3501)==(-3+(g.mpz(1)<<3500))%(g.mpz(1)<<3501),
         'same fixed hard source, not the paid7429 calibration')
    S,sw=trace(vv,K,1);H,hw=trace(vv,K,6561)
    # Only coefficient-determined signs are used below; N dwarfs every
    # retained finite constant. Lower v >2^(N-5000) is in the proof note.
    need(N>10*K+10000,'ordinary dominance of all finite constants')
    head_by_sig={}
    for h in H:head_by_sig.setdefault(h[2],[]).append(h)
    matches=[];decreasing=[];mergers=[]
    for s in S[1:]:
        L,o,sig,a,c=s
        for h in head_by_sig.get(sig,[]):
            M,oo,_,aa,cc=h
            rec={'source_clock':L,'head_clock':M,'source_odds':o,'head_odds':oo,
                 'signature_num':str(sig[0]),'signature_den':str(sig[1]),
                 'ratio_two_exponent':L-M,'ratio_three_exponent':8+oo-o}
            matches.append(rec)
            if g.mpz(a)<g.mpz(1)<<L:decreasing.append(rec)
            if L==M and o==oo+8:
                need(6561*aa==a,'merger leading coefficient')
                if a+c==aa+cc:mergers.append(rec)
    # A monotone-clock chain of certified source decreases, each from the
    # preceding selected boundary; no total-availability conclusion.
    chain=[];oldL=oldM=oldO=0
    for r in sorted(matches,key=lambda z:(z['source_clock'],z['head_clock'])):
        L,M,o=r['source_clock'],r['head_clock'],r['source_odds']
        if L<=oldL or M<oldM:continue
        if g.mpz(3)**(o-oldO)<g.mpz(1)<<(L-oldL):
            chain.append(r);oldL,oldM,oldO=L,M,o
    # Save exact native words, not just matches or computed scores.
    out={'K':K,'base_source_odds':source[4],'base_head_odds':head[4],
         'matches':matches,'source_decreasing_from_entry':decreasing,
         'chain':chain,'mergers':mergers,'source_word':sw,'head_word':hw,
         'source_count':S[-1][1],'head_count':H[-1][1],
         'first_source_slope_descent':next((s[0] for s in S[1:] if s[3]<(1<<s[0])),None),
         'scope':'Exact native signatures through16384 clocks on the same original and paid companion; no all-clock or total macro-admission inference.',
         'seconds':time.monotonic()-started}
    (OUT/'paid_pair_returns.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ('source_word','head_word','matches','source_decreasing_from_entry','chain','mergers')}),flush=True)
    print(json.dumps({'matches':len(matches),'decreasing':len(decreasing),'chain':chain[:12],
                      'chain_length':len(chain),'mergers':mergers[:3]}),flush=True)


if __name__=='__main__':main()
