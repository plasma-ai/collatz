"""Literal repair of 04/14, followed by an exact short reset test.

A failed G-chart join has an exact literal output C=(G+5)/9. This changes
the odd clock by -2. A return from C to a normal chart must restore it.
"""
from shared import ROOT, OUT
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from borrowed_cuts import P,comp,need,valuation,serialize
from coupled_exact import segment_bits,bit_rho,odd_word

G=(F(3230,2187),F(419,2187))
A=(2*G[0],F(-377,2187))
B=(2*G[0],F(109,2187))
C=(G[0]/9,(G[1]+5)/9)


def edge(h,hh,pads):
    k,E,c=comp(map(P,pads))
    slope=hh[0]/h[0]*F(3**k,2**E)
    n2,nn=valuation(slope.numerator,2);n3,nn=valuation(nn,3)
    d2,dd=valuation(slope.denominator,2);d3,dd=valuation(dd,3)
    l,s=n3-d3,d2-n2
    if nn!=1 or dd!=1 or not 0<=l<=s:
        return None
    rho=(hh[0]*F(c,2**E)+hh[1])*2**s-3**l*h[1]
    if rho.denominator!=1:
        return None
    bits=segment_bits(int(rho),l,s)
    if bits is not None:
        need(bit_rho(bits)==rho,'literal affine forcing')
        need(F(3**sum(bits),2**len(bits))*h[0]==hh[0]*F(3**k,2**E),'literal affine slope')
    return bits


def main():
    repairs=[]
    for name,h in [('A',A),('B',B)]:
        w=edge(h,C,[4]);need(w is not None,'exact defect repair')
        repairs.append(dict(current=name,input=[4],next='C',bits=w,word=odd_word(w)))
    resets=[];counts=Counter()
    for length in range(1,5):
        for pads in product(range(7),repeat=length):
            counts[length]+=1
            for name,hh in [('G',G),('A',A),('B',B)]:
                w=edge(C,hh,pads)
                if w is not None:
                    resets.append(dict(padding=list(pads),next=name,bits=w,word=odd_word(w)))
        print('reset length',length,'tested',counts[length],'hits',len(resets),flush=True)
    raw=json.loads((OUT/'adaptive_transport.json').read_text())
    actual=[]
    for source in raw['sources']:
        pads=source['padding'];N=len(pads)
        for phase,a in enumerate(pads):
            if a!=4 or pads[phase-1] not in (0,1):
                continue
            # Start immediately after the literal defect output C.
            rest=(pads[phase+1:]+pads[:phase+1])
            first=None
            for length in range(1,N+1):
                pref=rest[:length]
                target=A if pref[-1]==0 else B if pref[-1]==1 else G
                w=edge(C,target,pref)
                if w is not None:
                    first=dict(length=length,padding=pref,bits=w,word=odd_word(w));break
            actual.append(dict(source=source['name'],defect_phase=phase,reset=first))
    # A complete source with the sole defect at the end of an otherwise
    # literal traversal refutes the one-circuit supplier, even at its minimum.
    from adaptive_transport import source_values
    from height_certificate import certify
    evidence=ROOT/'wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/evidence'
    sys.path.insert(0,str(evidence))
    from util.sources import physical,domain
    late=[4]+[3]*51+[2]*8+[0]
    src=physical(late);k,E,cc,dd,values=source_values(late)
    need(domain(src) and values[0]==min(values),'complete missing-43 minimum-source counterexample')
    one=certify(late,G,E);two=certify(late,G,2*E)
    need(one['outcome']=='undecided_at_bound' and two['outcome']=='subunit',
         'late defect defeats one circuit, then has an exact later certificate')
    # Cut immediately after the 4, so the literal repaired defect is last.
    rotated=late[1:]+late[:1];words=[];h=G
    for i,a in enumerate(rotated):
        hh=C if i==len(rotated)-1 else A if a==0 else B if a==1 else G
        w=edge(h,hh,[a]);need(w is not None,'complete repaired traversal is literal')
        words+=w;h=hh
    kk,EE,cc2,dd2,_=source_values(rotated)
    need((kk,EE,dd2)==(k,E,dd),'same complete source under rotation')
    need(sum(words)==k-2 and len(words)==E,'defect loses exactly two odd steps')
    need(edge(G,C,rotated)==words,'exact joined map is C P_total = T_word G')
    Dt=2**E-3**(k-2);rt=bit_rho(words);fixed=F(rt,Dt)
    need(gcd(dd,Dt)==1,'new determinant is coprime to original D')
    need(fixed>0 and fixed.denominator>1,'unpaid literal target has a positive noninteger fixed point')
    X=F(cc2,dd);z=G[0]*X+G[1]
    need(F(3**(k-2)*z+rt,2**E)==(z+5)/9!=z,'source value does not close the target')
    need(gcd(fixed.denominator,X.denominator)==1 and fixed.denominator>1,
         'a new coprime denominator prevents localized source admission')
    late_result=dict(padding=late,physical_min_floor=int(min(src['nums'])//src['q']),
                     canonical_minimum_phase=0,k=k,E=E,one_circuit=one,two_circuits=two,
                     repaired_rotated_word=odd_word(words),unpaid_fixed_point=str(fixed),
                     unpaid_fixed_point_floor=int(fixed),
                     original_D=str(dd),target_D=str(Dt),determinants_coprime=True,
                     target_fixed_point_is_source_localized=False)
    out=dict(charts={n:serialize(h) for n,h in [('G',G),('A',A),('B',B),('C',C)]},
             repairs=repairs,short_scope=dict(alphabet=list(range(7)),max_blocks=4,counts=dict(counts)),
             short_resets=resets,actual_prefix_resets=actual,late_defect=late_result)
    (OUT/'defect_reset.json').write_text(json.dumps(out,indent=2))
    print('actual complete-source defect resets',[(r['source'],r['defect_phase'],None if r['reset'] is None else r['reset']['length']) for r in actual],flush=True)
    print('late defect:',one['outcome'],one['shortcut_steps'],'then',two['outcome'],two['shortcut_steps'],
          'unpaid fixed-point floor',int(fixed),'and new determinant coprime',flush=True)


if __name__=='__main__':
    main()
