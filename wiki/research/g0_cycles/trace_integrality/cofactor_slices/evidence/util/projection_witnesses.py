"""Exact witnesses for cyclic projection and arithmetic splicing."""

from fractions import Fraction as Q
from pathlib import Path
from math import gcd
import json

from cut_amplitudes import check,data,period
from cofactor_envelopes import forcing,valuation
from cofactor_projection import positive_envelopes,rotated_cofactors,full_return,oddpart

HERE=Path(__file__).resolve().parents[1]
OUTPUT=HERE/"output"
OUTPUT.mkdir(parents=True,exist_ok=True)


def literal_projection(m,b,A,H):
    v=[valuation(h) for h in H]
    e=[v[i+1]-v[i] for i in range(len(v)-1)]+[A+v[0]-v[-1]]
    check(min(e)>0,'positive word for projection')
    _,_,ys=data(m,b,e)
    J=tuple(y*Q(2)**p for y,p in zip(ys,v))
    check(forcing(J,m,b,A)==[Q(2)**p for p in v],'projected forcing')
    check([valuation(j) for j in J]==v,'idempotence of rational projection')
    return e,ys,J


def unit_majorization_checks():
    srcs=[(5,1,[1,1,5]),(5,1,[1,3,3]),(5,1,[1,4]),(3,1,[2])]
    count=strict=0
    for m,b,e in srcs:
        D,_,xs=data(m,b,e)
        for H in positive_envelopes(m,b,e,xs):
            v=[valuation(h) for h in H]
            letters=[v[i+1]-v[i] for i in range(len(v)-1)]+[sum(e)+v[0]-v[-1]]
            if min(letters)<1:
                continue
            P=[Q(2)**p for p in v]
            F=forcing(H,m,b,sum(e))
            odd_weights=[f/p for f,p in zip(F,P)]
            check(all(q.denominator==1 and q.numerator>0 and q.numerator%2 for q in odd_weights),
                  'positive unit forcing gives positive odd defect coefficients')
            _,_,J=literal_projection(m,b,sum(e),H)
            check(all(j<=h for j,h in zip(J,H)), 'positive inverse majorization')
            if F!=P:
                check(all(j<h for j,h in zip(J,H)), 'strict positivity of cyclic inverse')
                strict+=1
            count+=1
    return dict(valid_cofactors=count,strict_majorizations=strict)


def ordinary_parameter_hole():
    H=(Q(7),Q(22),Q(68))
    F=forcing(H,3,1,5)
    e,ys,J=literal_projection(3,1,5,H)
    check(F==[1,2,20] and e==[1,1,3], 'ordinary-parameter cofactor witness')
    check(ys==[Q(19,5),Q(31,5),Q(49,5)], 'rational fixed point')
    check(all(j<h for j,h in zip(J,H)), 'strict projection without integrality')
    # There are exactly six positive three-letter words of total five.
    words=[]
    for a in range(1,4):
        for b in range(1,5-a):
            c=5-a-b
            if c<1:
                continue
            _,ws,_=data(3,1,[a,b,c])
            check(sum(ws)%5!=0, 'no integral target anywhere in this cell')
            words.append(dict(e=[a,b,c],residue=sum(ws)%5))
    check(len(words)==6,'complete six-word microcheck')
    return dict(H=list(map(str,H)),forcing=list(map(str,F)),
                projection=list(map(str,J)),values=list(map(str,ys)),words=words,
                scope='ordinary operator parameters, not an actual ordinary source cycle')


def ordinary_segment_minimum():
    # 161 and 5 belong to the one ordinary trajectory beginning at 27.
    x=27
    orbit=[]
    while x!=1:
        orbit.append(x)
        q=3*x+1
        x=q//(q & -q)
    orbit.append(1)
    check(5 in orbit and 161 in orbit,'one actual ordinary trajectory')
    C=(5*512,1*8192)
    V=(161*16,121*64)
    check(C[1]-3*C[0]==512 and V[1]-3*V[0]==16,'two true cofactor edges')
    H=tuple(map(min,zip(C,V)))
    check(H==(2560,7744),'minimum switch')
    check(H[1]-3*H[0]==64 and valuation(H[1])-valuation(H[0])==-3,
          'positive forcing with a downward valuation jump')
    return dict(C=C,V=V,H=H,forcing=64,valuation_jump=-3,
                scope='actual ordinary orbit segment, not a periodic counterexample')


def ternary_splice():
    e=[1,3,3]
    _,_,xs=data(5,1,e)
    C=rotated_cofactors(xs,e)
    U=tuple(C[2][i]-C[0][i] for i in range(3))
    V=tuple(2*C[0][i]-C[2][i] for i in range(3))
    H=tuple(u-v for u,v in zip(U,V))
    check(U==(10,50,256) and V==(7,36,176) and H==(3,14,80),
          'two-stage source arithmetic')
    check(oddpart(U[2])==1 and oddpart(H[0])==3,'target states from full cofactor arithmetic')
    target=full_return(5,1,[1,4])
    check(target['rank']==[2,3] and target['D']==7,'cross-density full target modulus')
    check((2,3)<(period(e),max(xs)), 'primitive rank decreases')
    return dict(source_values=list(map(int,xs)),U=list(map(str,U)),V=list(map(str,V)),
                H=list(map(str,H)),target=target,
                source_D=3,target_D=7)


def control_repair():
    source=[1,1,1,1,2,3,1,2,3]
    m,b=3,2617
    D,_,xs=data(m,b,source)
    H=tuple(map(Q,['100577/4','78183','253988','804616','2501856',
                    '8127616','25747712','80059392','260083712']))
    candidates=positive_envelopes(m,b,source,xs)
    check(H in candidates,'best repair is generated from the actual source')
    e,ys,J=literal_projection(m,b,15,H)
    h=[0,2,4,5,7,9,10,12,14]
    check(e==[2,2,1,2,2,1,2,2,1],'initial repeated rational profile')
    r=sum(3**(8-i)*(1 << h[i]) for i in range(9))
    check(r==96829,'uncorrected carry')
    E=abs(D)//gcd(D,b)
    c=3**5*(1 << h[3])
    rhs=(1-r*pow(c,-1,E))%E
    check((D,E,r%E,c%E,rhs)==(13085,5,4,1,2),'whole residual equation')
    h[3]+=1
    target_e=[h[i+1]-h[i] for i in range(8)]+[15-h[-1]]
    target=full_return(m,b,target_e)
    check(target['rank']==[9,21209],'exact best primitive rank')
    rho=sum(3**(8-i)*(1 << h[i]) for i in range(9))
    check(rho==104605 and b*rho%D==0,'full determinant admission, not only reduced shortcut')
    check(rho%D==13010,'same word is not ordinary-admitted')
    check(positive_envelopes(m,b,source,xs)[H]['family']=='difference','signed-envelope origin')
    profiles=[]
    for s in range(9):
        for t in range(9):
            delta=0
            values=[]
            for i in range(9):
                values.append(delta)
                delta+=target_e[(i+t)%9]-source[(i+s)%9]
            profiles.append(dict(source_phase=s,target_phase=t,levels=len(set(values)),values=values))
    check(min(p['levels'] for p in profiles)==3,'best target is outside all complete cuts at every alignment')
    return dict(H=list(map(str,H)),origin=candidates[H],initial_word=e,
                initial_values=list(map(str,ys)),initial_carry=r,
                E=E,weight=c,rhs=rhs,index=3,z=1,target_carry=rho,target=target,
                ordinary_carry_residue=rho%D,relative_profiles=profiles)


def main():
    out=dict(unit_majorization=unit_majorization_checks(),
             ordinary_hole=ordinary_parameter_hole(),
             minimum_failure=ordinary_segment_minimum(),
             ternary_splice=ternary_splice(),
             control_repair=control_repair())
    (OUTPUT/'projection_witnesses.json').write_text(json.dumps(out,indent=2)+'\n')
    rec=json.loads((OUTPUT/'cofactor_projection.json').read_text())
    totals=dict(sources=len(rec),graph_candidates=sum(x['graph']['candidates'] for x in rec),
                graph_traces=sum(x['graph']['traces'] for x in rec),
                cofactors=sum(x['repair']['cofactors'] for x in rec),
                valid_cofactors=sum(x['repair']['valid_cofactors'] for x in rec),
                profiles=sum(x['repair']['profiles'] for x in rec),
                repair_tests=sum(x['repair']['repair_tests'] for x in rec),
                descending_source_target_pairs=sum(len(x['repair']['descents']) for x in rec))
    check(totals==dict(sources=14,graph_candidates=2711,graph_traces=6313,
                       cofactors=2593,valid_cofactors=1056,profiles=211,
                       repair_tests=2026,descending_source_target_pairs=17),
          'complete finite construction coverage')
    print(json.dumps(dict(totals=totals,majorization=out['unit_majorization'],
                         best_control_rank=out['control_repair']['target']['rank'],
                         ternary_rank=out['ternary_splice']['target']['rank']),indent=2))


if __name__ == "__main__":
    main()
