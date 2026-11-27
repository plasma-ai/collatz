"""Price the direct Hankel source pair, and test the near-repeat supplier."""
import json
import math
from pathlib import Path
from flint import fmpq_mat, fmpz_mat
from bezout_test import OWNER, fam, need, primitive, bezout


def trim(p):
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def mul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def numer(w, e):
    return [sum(w[i] * e[i-k-1] for i in range(k+1, len(w)))
            for k in range(len(w)-1)] or [0]


def pair(e, j):
    n = j+1
    h = fmpq_mat([[e[i+r] for r in range(n)] for i in range(n)])
    inv = h.inv()
    v = primitive([inv[i, n-1] for i in range(n)])
    low = -(inv * fmpq_mat([[e[n+i]] for i in range(n)]))
    u = primitive([low[i, 0] for i in range(n)]+[1])
    # Choose the positive leading coefficient of U and moment of V.
    if u[-1] < 0:
        u = [-x for x in u]
    if sum(v[i]*e[j+i] for i in range(n)) < 0:
        v = [-x for x in v]
    au, av = numer(u,e), numer(v,e)
    uv, vu = mul(au,v), mul(av,u)
    cross = [a-b for a,b in zip(uv+[0]*max(0,len(vu)-len(uv)),
                               vu+[0]*max(0,len(uv)-len(vu)))]
    need(cross[0] and not any(cross[1:]), 'constant Bezout cross determinant')
    bv = bezout(u,v)*h
    need(all(bv[a,b] == (cross[0] if a==b else 0)
             for a in range(n) for b in range(n)), 'same complete scalar')
    for row, contacts in [(u,n),(v,j)]:
        need(all(sum(a*e[i+r] for i,a in enumerate(row)) == 0
                 for r in range(contacts)), 'all literal binary contacts')
    return trim(u), trim(v), int(cross[0])


def price(w, e, source, original, p=243,q=128,contacts=None):
    degree = len(w)-1
    ys = fam.endpoints(e,source,p,q)
    value = sum(a*y for a,y in zip(w,ys))
    need(value % q**contacts == 0, 'direct endpoint conductor')
    ans = dict(degree=degree,norm=sum(map(abs,w)),value=str(value),useful=bool(value))
    if p==243:
        # 36 q^d y_i = (p^i q^(d-i)) (115 n+251)
        #              +36 R sum_(r<i) p^(i-1-r) q^(d-i+r) e_r.
        ca=cb=0
        for i,a in enumerate(w):
            lead=p**i*q**(degree-i)
            ca+=a*115*lead
            cb+=a*(251*lead+36*(p-q)*sum(p**(i-1-r)*q**(degree-i+r)*e[r]
                                        for r in range(i)))
        need(ca*original+cb==36*q**degree*value,'full unchanged original identity')
        g=math.gcd(ca,cb)
        need(g>0,'nonzero affine form, including individually zero values')
        odd=g>>fam.qd.alg.valuation(g)
        precision=7*(contacts+degree)+2-fam.qd.alg.valuation(g)
        pv=(ca*original+cb)//g
        need(precision<=0 or pv%(1<<precision)==0,'full primitive conductor')
        paid=9*(source+1)*p**degree*sum(map(abs,w)) < q**(contacts+degree)*odd
        ans.update(content=str(g),primitive=[str(ca//g),str(cb//g)],
                   precision=precision,strict_payer=paid,primitive_value=str(pv))
    return ans


def near_repeat_check(e, ys, q):
    count=0
    for i in range(min(20,len(e))):
        for j in range(i+1,min(30,len(e))):
            k=0
            while j+k<len(e) and e[i+k]==e[j+k]:
                k+=1
            difference=ys[j]-ys[i]
            need(difference%q**k==0,'equal prefix implies source congruence')
            if j+k<len(e):
                need(difference%q**(k+1)!=0,'source congruence implies equal prefix')
            count+=1
    return count


OUT = Path(__file__).resolve().parents[1] / 'output'

def main():
    OUT.mkdir(exist_ok=True)
    results=[]; total=0
    for group in ['native','control','periodic']:
        cases=json.loads((OWNER/f'evidence/assets/{group}_inverses.json').read_text())
        for case in cases:
            e,j=case['word'],case['J']
            if j>24:continue
            u,v,t=pair(e,j)
            source=int(case['source']); original=int(case.get('original',0))
            p,q=case['p'],case['q']
            a=price(u,e,source,original,p,q,j+1)
            b=price(v,e,source,original,p,q,j)
            need(a['useful'] or b['useful'],'joint actual-source nonvanishing')
            ys=fam.endpoints(e,source,p,q)
            total+=near_repeat_check(e,ys,q)
            row=dict(group=group,J=j,word=e,U=u,V=v,scalar=str(t),prices=[a,b])
            results.append(row)
            print(dict(group=group,J=j,scalar=t,pair_norms=[a['norm'],b['norm']],
                       useful=[a['useful'],b['useful']],
                       paid=[a.get('strict_payer'),b.get('strict_payer')]),flush=True)
    # Every two-slot centered row which kills a nonempty binary window
    # is an exact repeat or an antipodal repeat; coefficients cannot
    # buy a near-repeat correction.
    binary=0
    for a in range(-32,33):
        for b in range(-32,33):
            if not a or not b:continue
            for h in [-1,1]:
                for s in [-1,1]:
                    if a*h+b*s==0:
                        need(abs(a)==abs(b),'two-slot equality is rigid')
                        binary+=1
    output=dict(cases=results,source_pair_comparisons=total,two_slot_checks=binary)
    (OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(output,indent=2)+'\n')
    print(dict(source_pair_comparisons=total,two_slot_checks=binary))


if __name__=='__main__':main()
