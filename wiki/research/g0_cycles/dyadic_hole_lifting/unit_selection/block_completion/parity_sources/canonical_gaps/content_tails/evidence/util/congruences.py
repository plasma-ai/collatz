"""Independent affine check and exact exceptional-cluster witnesses."""
import json
import sys
from pathlib import Path
from collections import Counter
import gmpy2 as g

HERE = Path(__file__).resolve().parent
from inputs import OUTPUT, PS, records, has_records, src, extend_back, certify_minimum, unit
from forms import val, strip, canonical


def need(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def decompose(s, cs):
    f, l = min(cs), max(cs)
    p, c, A = g.mpq(1), g.mpq(0), 0
    R, C = g.mpq(0), g.mpq(0)
    for t in range(f, l+1):
        R += cs.get(t,0)*p
        C += cs.get(t,0)*c
        if t < l:
            a = s['w'][t%s['K']]
            p, c, A = 3*p/(1<<a), (3*c+1)/(1<<a), A+a
    r2 = R*(g.mpz(1)<<A)
    c3 = C*(g.mpz(1)<<A)
    c2 = g.mpz(3)**(l-f)*C-r2*c
    need(all(z.denominator == 1 for z in [r2,c2,c3]), 'integer affine contents')
    r2,c2,c3 = [z.numerator for z in [r2,c2,c3]]
    z = sum((v*s['n'][t%s['K']] for t,v in cs.items()),g.mpz(0))
    need(g.mpz(3)**(l-f)*z == r2*s['n'][l%s['K']]+c2*s['D'], 'right identity')
    need((g.mpz(1)<<A)*z == r2*s['n'][f%s['K']]+c3*s['D'], 'left identity')
    if r2:
        k = val(r2,2)
        if c2 and val(c2,2)<k:
            need(val(z,2)==val(c2,2), 'deterministic branch')
        else:
            for j in range(1,17):
                m = 1<<j
                target = (-c2//(1<<k)*g.invert(r2//(1<<k),m))%m
                xres = (s['n'][l%s['K']]*g.invert(s['D'],m))%m
                need((val(z,2)>=k+j)==(xres==target), 'correct reduced cylinder modulus')
    return r2,c2,c3,R,C


report = dict(named_checks=0, counts=Counter(),both_constant_examples=[],content_examples=[])
sources = {}
for K,E,seed in [(15601,24727,1),(15601,24727,5),(15601,24727,29),
                 (15601,24727,30),(190537,301994,1),(190537,301994,5)]:
    s=src(K,E,seed,60)
    extend_back(s,8)
    certify_minimum(s)
    sources[K,seed]=s
cases=json.loads((PS/'evidence/assets/gap_witnesses.json').read_text())
for case in cases:
    s=sources[case['K'],case['seed']]
    for name in ['first','second']:
        cs=canonical(s,case[name])
        # Unroll the short valley arc for the wrap witness.
        cs={t if t<100 else t-s['K']:int(c) for t,c in cs.items() if c}
        decompose(s,cs)
        report['named_checks']+=1
for (K,seed),s in sources.items():
    if not has_records(K, seed):
        continue
    data=records(s, seed)
    for ix,row in enumerate(data['examples']):
        css=[dict(v) for v in [row['first'],row['second']]]
        us=[]
        for cs in css:
            r2,c2,c3,R,C=decompose(s,cs)
            z=sum((v*s['n'][t] for t,v in cs.items()),g.mpz(0))
            us.append((1 if z>0 else -1)*unit(-val(z,2),-val(z,3)))
            k=val(r2,2)
            dynamic=not c2 or val(c2,2)>=k
            width=max(s['h'][t] for t in cs)-min(s['h'][t] for t in cs)
            report['counts']['forms']+=1
            report['counts']['dynamic']+=dynamic
            report['counts']['dynamic_kappa_gt_width_plus4']+=dynamic and k>width+4
            if dynamic and k>width+4 and len(report['content_examples'])<3:
                report['content_examples'].append(dict(K=K,seed=seed,cs=cs,kappa=k,width=width,C2=str(c2)))
        labs=sorted(set(css[0])|set(css[1]))
        for cut in range(1,len(labs)):
            Y=set(labs[cut:])
            parts=[{t:c for t,c in cs.items() if t in Y} for cs in css]
            rr=[];cc=[]
            for part in parts:
                if part:
                    d=decompose(s,part); rr.append(d[3]); cc.append(d[4])
                else:
                    rr.append(0); cc.append(0)
            if not any(rr):
                need(row['Rr'] != '0', 'whole gap still nonalias')
                report['both_constant_examples'].append(dict(K=K,seed=seed,index=ix,
                    first=css[0],second=css[1],Y=sorted(Y),Yconstants=list(map(str,cc)),
                    branches=row['branches'],Rr=row['Rr'],gap=row['gap']))
report['counts']=dict(report['counts'])
(OUTPUT/'congruences.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report),flush=True)
