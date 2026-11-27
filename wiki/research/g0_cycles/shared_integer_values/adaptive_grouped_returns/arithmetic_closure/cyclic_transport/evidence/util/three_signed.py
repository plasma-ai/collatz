"""Signed three-path repair on actual minimum-five complete source words.

Triples are block starts with cyclic spacings 1, floor(N/3), floor(N/2).
All slope adjustments 3^x*2^y, |x|<=2, |y|<=4, are checked at steps1,2.
This is a bounded first test; singular systems and other cuts remain outside it.
"""
from shared import ROOT, OUT
from collections import Counter
from fractions import Fraction as F
from math import gcd,lcm
from pathlib import Path
import json
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from shared import solve3
from mixing_test_lib import rho,mono,decode
from shared import lam_seq
from coupled_exact import segment_bits,bit_rho,odd_word


def scan(w,general_phases=False):
    h=[];starts=[]
    for a in w:
        starts.append(len(h));h += [1]*(a+3)+[5]
    N=len(w);m=len(h);E=sum(h);D=2**E-3**m;lam=lam_seq(h,43)
    triples=set()
    for gap in (1,N//3,N//2):
        for i in range(N):
            triples.add(tuple(sorted((starts[i],starts[(i+gap)%N],starts[(i+2*gap)%N]))))
    mons=[F(3)**x*F(2)**y for x in range(-2,3) for y in range(-4,5)]
    counts=Counter();hits=[]
    for cut in sorted(triples):
        i,j,k=cut
        arcs=[h[i:j],h[j:k],h[k:]+h[:i]]
        u=[F(3**len(a),2**sum(a)) for a in arcs]
        b=[F(rho(a),2**sum(a)) for a in arcs]
        matrix=[[F(1)]*3,[1/x for x in u],
                [1/(u[t]*u[(t+1)%3]) for t in range(3)]]
        inverse=[solve3(matrix,[F(t==q) for t in range(3)]) for q in range(3)]
        if inverse[0] is None:
            counts['singular_triples']+=1
            continue
        counts['nonsingular_triples']+=1
        for a in mons:
            p1=u[0]*a
            c1=mono(p1)
            if c1 is None or c1[1]<c1[0]:
                continue
            for z in mons:
                p2=u[1]*z;p3=u[2]/(a*z)
                c2,c3=mono(p2),mono(p3)
                if c2 is None or c3 is None or c2[1]<c2[0] or c3[1]<c3[0]:
                    continue
                counts['slope_pairs']+=1
                r=[inverse[0][t]+inverse[1][t]/p1+inverse[2][t]/(p1*p2) for t in range(3)]
                if any(x.denominator%43==0 for x in r):
                    counts['denominator43']+=1
                    continue
                coupling=sum(x.numerator*pow(x.denominator,-1,43)*lam[t] for x,t in zip(r,cut))%43
                if coupling:
                    continue
                counts['coupled_weights']+=1
                M=lcm(*(x.denominator for x in r))
                adm=(gcd(M,D)==1 or 15%M==0)
                counts['admitted_weights']+=adm
                rs=[r]
                cs=[]
                for step,p in enumerate((p1,p2,p3)):
                    new=[rs[-1][t]*p/u[(t+step)%3] for t in range(3)]
                    cs.append(sum(new[t]*b[(t+step)%3] for t in range(3)))
                    rs.append(new)
                if rs[-1]!=r or any(sum(q)!=1 for q in rs):
                    raise ArithmeticError('cyclic normalization')
                words=[]
                for c,clock in zip(cs,(c1,c2,c3)):
                    rr=c*2**clock[1]
                    if rr.denominator!=1:
                        counts['noninteger_arc_numerator']+=1
                        break
                    word=segment_bits(int(rr),*clock) if general_phases else decode(int(rr),*clock)
                    if word is None:
                        counts['nonliteral_arc']+=1
                        break
                    words.append(word)
                if len(words)<3:
                    continue
                f=sum(words,[])
                if ((sum(f),len(f)) if general_phases else (len(f),sum(f)))!=(m,E):
                    raise ArithmeticError('literal target counts')
                expected=sum(x*rho(h[t:]+h[:t]) for x,t in zip(r,cut))
                actual=bit_rho(f) if general_phases else rho(f)
                if expected!=actual or actual%43:
                    raise ArithmeticError('three-path coupled identity')
                counts['literal_targets']+=1
                counts['admitted_literal_targets']+=adm
                hits.append(dict(cuts=cut,weights=list(map(str,r)),M=str(M),admitted=adm,target=f))
    return dict(N=N,m=m,E=E,general_phases=general_phases,triples=len(triples),counts=dict(counts),hits=hits,
                admission_meaning='denominator filter conditional on all arcs decoding')


if __name__=='__main__':
    base=ROOT/'wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure'
    words=json.loads((base/'matched_paths/evidence/assets/words.json').read_text())
    other=json.loads((base/'evidence/assets/fixtures.json').read_text())
    result={}
    for name,w in [('run_zeros_39',words['run_zeros_39']),
                   ('coprime_contents_61',words['coprime_contents_61']),
                   ('square_free_179',list(map(int,other['anchor_counterexample'])))]:
        result[name]=scan(w)
        print(name,result[name]['counts'],flush=True)
        (OUT/'three_signed.json').write_text(json.dumps(result,indent=2))
