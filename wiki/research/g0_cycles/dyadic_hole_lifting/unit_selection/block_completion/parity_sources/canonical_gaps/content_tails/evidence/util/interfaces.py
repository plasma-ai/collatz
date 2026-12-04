"""First tests: canonical constant pieces, one-tail layouts, and a content control."""
import json
import math
import sys
from pathlib import Path
from collections import Counter
from itertools import combinations
import gmpy2 as g

HERE=Path(__file__).resolve().parent
from inputs import OUTPUT, PS, records, has_records, src, unit
from forms import val, canonical


def need(ok,msg):
    if not ok:
        raise ArithmeticError(msg)


def affine(word, size):
    A=[0]; P=[g.mpq(1)]; C=[g.mpq(0)]
    for a in word[:size]:
        A.append(A[-1]+a)
        P.append(3*P[-1]/(1<<a))
        C.append((3*C[-1]+1)/(1<<a))
    return A,P,C


report=dict(counts=Counter(),constant_examples=[],layout_examples=[],controls=[],
            max_middle_response="0",max_possible_middle_response="0")
# Independent finite arithmetic test of the repunit classification.
rep=[]
for d in range(1,65):
    for n in range(2,65):
        M=((g.mpz(1)<<(d*n))-1)//((g.mpz(1)<<d)-1)
        residual,k=g.remove(M,3)
        if residual==1:
            rep.append([d,n,int(k)])
need(rep==[[1,2,1],[3,2,2]],'repunit classification first test')
report['repunit_test']=dict(d_max=64,n_max=64,solutions=rep)

for K,E,seed in [(15601,24727,1),(15601,24727,5),(15601,24727,29),
                 (190537,301994,1),(190537,301994,5)]:
    s=src(K,E,seed,80)
    D=s['D']; ns=s['n']; A,P,C=affine(s['w'],80)
    rows=records(s, seed)['examples']
    closure_factor=g.mpq(g.mpz(3)**K,D)
    local=Counter()
    for ix,row in enumerate(rows):
        css=[dict(row[x]) for x in ['first','second']]
        us=[]
        for cs in css:
            z=sum((c*ns[t] for t,c in cs.items()),g.mpz(0))
            us.append((1 if z>0 else -1)*unit(-val(z,2),-val(z,3)))
            if len(cs)!=3:
                continue
            tri=canonical(s,sorted(cs))
            need(cs==tri or cs=={t:-c for t,c in tri.items()},'original canonical coefficients')
            for i,j in combinations(sorted(cs),2):
                if cs[i]*P[i]+cs[j]*P[j]:
                    continue
                local['constant_pair_occurrences']+=1
                k=next(t for t in cs if t not in [i,j])
                sign=cs[k]
                need(sign in [-1,1] and cs[i]==-3*sign and cs[j]==2*sign,
                     'constant piece classified as (-3,2)')
                need(j==i+1 and s['w'][i]==1,'constant piece is a literal exponent-one row')
                need(cs[i]*ns[i]+cs[j]*ns[j]==sign*D,'constant piece is signed one')
                need(z==sign*(ns[k]+D),'whole canonical value collapses to signed x+1')
                vv=val(ns[k]+D,2)
                need(vv<=7,'PS x+1 binary valuation bound')
                if len(report['constant_examples'])<5:
                    report['constant_examples'].append(dict(K=K,seed=seed,index=ix,cs=cs,
                        constant_labels=[i,j],remaining=k,v2=vv,v3=val(ns[k]+D,3)))
        gamma={t:us[0]*css[0].get(t,0)-us[1]*css[1].get(t,0)
               for t in set(css[0])|set(css[1])}
        R=sum((c*P[t] for t,c in gamma.items()),g.mpq(0))
        labels=sorted(set(css[0])|set(css[1]))
        smax=max(v[0] for v in row['branches'])
        tmax=max(v[1] for v in row['branches'])
        for cut in range(1,len(labels)):
            local['cuts']+=1
            X=set(labels[:cut]); Y=set(labels[cut:])
            # Windows are entirely in the climb. Whole block j occupies rows [4j,4j+4).
            gap=list(range(max(X)//4+1,min(Y)//4))
            na=math.ceil((smax+1)/6)
            nc=math.ceil((tmax+1)/4)
            middle=gap[na:len(gap)-nc] if len(gap)>na+nc else []
            if not middle:
                continue
            local['nonempty_trimmed_middle']+=1
            tail_candidates=[]
            for k,cs in enumerate(css):
                part={t:c for t,c in cs.items() if t in X}
                if not part:
                    continue
                # Use the common right BLOCK boundary. Transport from a
                # form's own last label contributes to its binary content.
                r=4*(max(X)//4+1)
                rr=sum((c*P[t]/P[r] for t,c in part.items()),g.mpq(0))
                if not rr:
                    continue
                need(rr.denominator%2==1,'right reference has odd denominator')
                kap=val(rr.numerator,2)
                precision=row['branches'][k][0]-kap
                tail_candidates.append((precision,k,kap,r))
            if not tail_candidates:
                continue
            tail=max(tail_candidates)
            local['unit_tail_layout']+=1
            local['positive_tail_precision']+=tail[0]>0
            Q=sum((gamma[t]*P[t] for t in Y),g.mpq(0))+closure_factor*R
            responses=[]
            for j in middle:
                # Minimum of the two possible climb pair responses.
                d=abs(g.mpq(60,64)*Q/P[4*j+4])
                report['max_middle_response']=str(max(g.mpq(report['max_middle_response']),d))
                report['max_possible_middle_response']=str(max(g.mpq(report['max_possible_middle_response']),3*d/2))
                if d>=8:
                    responses.append(j)
            selected=[]
            for j in responses:
                if not selected or j-selected[-1]>=7:
                    selected.append(j)
            local['large_response_layout']+=bool(selected)
            local['large_response_and_positive_tail']+=bool(selected) and tail[0]>0
            if selected and (len(report['layout_examples'])<5 or tail[0]>6):
                report['layout_examples'].append(dict(K=K,seed=seed,index=ix,cut=cut,
                    first=css[0],second=css[1],branches=row['branches'],gap_blocks=gap,
                    tail_blocks=gap[:na],past_blocks=gap[len(gap)-nc:],middle=middle,
                    selected=selected,tail=dict(precision=tail[0],form=tail[1],kappa=tail[2],reference=tail[3]),
                    minimum_response=str(min(abs(g.mpq(60,64)*Q/P[4*j+4]) for j in selected))))
    report['counts'].update(local)
    print(json.dumps(dict(K=K,seed=seed,counts=dict(local))),flush=True)

# A bounded primitive zero-sum vector outside the original canonical family:
# repeated 1113 blocks make both right-reference coefficients highly even.
s=src(15601,24727,1,1)
for m in [8,16,32,64]:
    word=list(s['w'])
    word[:4*(m+1)]=[1,1,1,3]*(m+1)
    D=s['D']; z=g.mpz(0); aa=0
    for a in word:
        z=3*z+(g.mpz(1)<<aa); aa+=a
    ns=[z]
    for a in word[:4*(m+1)]:
        zz=3*ns[-1]+D
        need(zz%(1<<a)==0,'literal modified row')
        ns.append(zz>>a)
    labs=[0,4*m,4*(m+1)]; cs=dict(zip(labs,[17,-81,64]))
    A,P,C=affine(word,4*(m+1))
    R=sum((c*P[t] for t,c in cs.items()),g.mpq(0))
    offset=sum((c*C[t] for t,c in cs.items()),g.mpq(0))
    r2=R*(g.mpz(1)<<A[-1])
    c2=g.mpz(3)**labs[-1]*offset-r2*C[-1]
    need(r2==17*(g.mpz(1)<<(6*(m+1))) and c2==65*(g.mpz(1)<<(6*(m+1))),
         'exact long dynamic-content family')
    need(sum((c*ns[t] for t,c in cs.items()),g.mpz(0))==17*ns[0]+65*D,
         'positive bounded-form value')
    hh=[]
    for t in labs:
        h=ns[t].bit_length()-D.bit_length()
        if ns[t]<(D<<h): h-=1
        hh.append(h)
    report['controls'].append(dict(m=m,labels=labs,coefficients=[17,-81,64],
        heights=hh,width=max(hh)-min(hh),kappa2=6*(m+1),B=81))
report['counts']=dict(report['counts'])
need(g.mpq(report['max_possible_middle_response'])<4,
     'every tested middle bit response is below four, including the larger pair')
(OUTPUT/'interfaces.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(dict(total=report['counts'],control=report['controls'],
                     layout_examples=len(report['layout_examples']),
                     max_response=float(g.mpq(report['max_middle_response'])),
                     max_possible_response=float(g.mpq(report['max_possible_middle_response'])))),flush=True)
