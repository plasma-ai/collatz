"""Exercise content exceptions on retained close forms and replay literal controls."""
import json
import sys
from pathlib import Path
from collections import Counter
import gmpy2 as g

HERE=Path(__file__).resolve().parent
from inputs import OUTPUT, PS, records, has_records, src
from forms import val


def need(ok,msg):
    if not ok: raise ArithmeticError(msg)


report=dict(counts=Counter(),exceptions=[],controls=[])
for K,E,seed in [(15601,24727,1),(15601,24727,5),(15601,24727,29),
                 (190537,301994,1),(190537,301994,5)]:
    s=src(K,E,seed,60); ns=s['n']; D=s['D']; A=[0]
    for a in s['w']: A.append(A[-1]+a)
    def cumulative(t): return A[t%K]+(t//K)*E
    rows=records(s, seed)['examples']
    for ix,row in enumerate(rows):
        for which in ['first','second']:
            cs0=dict(row[which]); labels=sorted(cs0)
            gaps=[(labels[(j+1)%len(labels)]-labels[j])%K for j in range(len(labels))]
            largest=max(range(len(gaps)),key=lambda j:gaps[j])
            need(gaps[largest]*3>=K,'individual canonical source gap at least K/3')
            # Every reference is tested, not just the short valley reference.
            for cut in labels:
                cs={t if t>=cut else t+K:c for t,c in cs0.items()}
                labs=sorted(cs); f,l=labs[0],labs[-1]
                b=max(1,(max(abs(c) for c in cs.values())-1).bit_length())
                R=sum((c*(g.mpz(1)<<(cumulative(l)-cumulative(t)))*g.mpz(3)**(t-f)
                       for t,c in cs.items()),g.mpz(0))
                z=sum((c*ns[t%K] for t,c in cs.items()),g.mpz(0))
                report['counts']['form_references']+=1
                if not R:
                    report['counts']['formal_constant']+=1; continue
                violations=[]
                if val(R,2)>6*b+8:
                    violations.append((2,labs[-2:]))
                if g.mpz(3)**val(R,3)>(g.mpz(1)<<(7*b+32)):
                    violations.append((3,labs[:2]))
                if not violations:
                    report['counts']['ordinary_content_bound']+=1
                for p,(i,j) in violations:
                    need(len(labs)==3,'only triangle exceptions')
                    H=cs[i]*(g.mpz(1)<<(cumulative(j)-cumulative(i)))+cs[j]*g.mpz(3)**(j-i)
                    need(H==0,'exception is a formal constant pair')
                    t=next(t for t in labs if t not in [i,j])
                    need(cs[t] in [-1,1] and z==cs[t]*(ns[t%K]+D),'exception is signed x+1')
                    need(val(z,2)<=7 and val(z,3)<=9,'actual valuations bounded in the exception')
                    report['counts'][f'prime_{p}_exception']+=1
                    if len(report['exceptions'])<8:
                        report['exceptions'].append(dict(K=K,seed=seed,index=ix,which=which,
                            cut=cut,prime=p,cs=cs0,kappa=val(R,p),b=b,
                            actual=[val(z,2),val(z,3)]))
for q,c,cycle in [(3,-1,[5,7]),(3,-1,[17,25,37,55,41,61,91]),
                   (5,1,[13,33,83]),(5,1,[17,43,27])]:
    aa=[]
    for x,y in zip(cycle,cycle[1:]+cycle[:1]):
        z=q*x+c; a=val(z,2)
        need(z>>a==y,'literal control cycle')
        aa.append(a)
    report['controls'].append(dict(q=q,c=c,cycle=cycle,exponents=aa))
report['counts']=dict(report['counts'])
(OUTPUT/'references.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report),flush=True)
