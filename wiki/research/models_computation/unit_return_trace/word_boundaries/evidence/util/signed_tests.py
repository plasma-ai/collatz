"""Exact first tests of phase identities and radix-carry repairs; no cycle census.

All arithmetic certificates are Fraction/int. Decimal logarithms are diagnostics.
"""
from checks import require
import json
from fractions import Fraction as F
from itertools import product
from math import gcd, log2
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'output'


def val(n, p):
    n = F(n)
    if not n:
        return None
    a, b, v = abs(n.numerator), n.denominator, 0
    while a % p == 0:
        a //= p
        v += 1
    while b % p == 0:
        b //= p
        v -= 1
    return v


def rational(q, m=3, c=1):
    r, p, C = len(q), 1, 0
    for i, Q in enumerate(q):
        C += c * m ** (r - 1 - i) * p
        p *= Q
    x = [F(C, p - m**r)]
    for Q in q[:-1]:
        x.append((m * x[-1] + c) / Q)
    require((m*x[-1] + c)/q[-1] == x[0], '(m*x[-1] + c)/q[-1] == x[0]')
    return x


def lp(q, x, m=3):
    return tuple(q[i] * x[(i+1) % len(q)] - m*x[i] for i in range(len(q)))


def carry_test(name, q, m=3, c=1, steps=30):
    x = rational(q, m, c)
    k = (c,) * len(q)
    powers, residues, ys, seen = 1, [0]*len(q), x[:], {}
    rows, first_negative, hit = [], None, None
    height = (max(x).numerator + max(x).denominator - 1)//max(x).denominator
    cut, radix_power = 0, 1
    while radix_power <= height*max(m,max(q)):
        cut += 1
        radix_power *= m
    for ell in range(steps+1):
        require(tuple(lp(q, ys, m)) == k, 'tuple(lp(q, ys, m)) == k')
        require(all(ys[i] == (x[i]-residues[i])/powers for i in range(len(q))), 'all(ys[i] == (x[i]-residues[i])/powers for i in range(len(q)))')
        if first_negative is None and min(ys) < 0:
            first_negative = ell
        if hit is None and all(v == 0 for v in k):
            hit = ell
        rows.append({'ell':ell, 'carry':k, 'tail_min':str(min(ys)),
                     'tail_max':str(max(ys)), 'carry_sum':sum(k),
                     'positive_height':str(sum(max(v,0) for v in ys)),
                     'residue_max':max(residues)})
        if k in seen:
            break
        seen[k] = ell
        ds = [0]*len(q)
        for i, Q in enumerate(q):
            ds[(i+1) % len(q)] = (k[i] * pow(Q,-1,m)) % m
        kd = lp(q, ds, m)
        require(all((k[i]-kd[i]) % m == 0 for i in range(len(q))), 'all((k[i]-kd[i]) % m == 0 for i in range(len(q)))')
        k = tuple((k[i]-kd[i])//m for i in range(len(q)))
        ys = [(ys[i]-ds[i])/m for i in range(len(q))]
        residues = [residues[i]+powers*ds[i] for i in range(len(q))]
        powers *= m
    if all(t.denominator==1 and t>=0 for t in x):
        require(hit is not None, 'hit is not None')
    else:
        require(hit is None, 'hit is None')
        require(first_negative is not None and first_negative <= cut, 'first_negative is not None and first_negative <= cut')
    # Positive-part height contracts even for rational counterexamples.
    require(all(F(b['positive_height']) <= F(a['positive_height'])/m
               for a,b in zip(rows, rows[1:])), "all(F(b['positive_height']) <= F(a['positive_height'])/m for a,b in zip(rows, rows[1:]))")
    den = 1
    for t in x:
        den = den*t.denominator//gcd(den,t.denominator)
    return {'name':name,'q':q, 'm':m, 'c':c, 'denominator':str(den),
            'x_min':str(min(x)), 'x_max':str(max(x)), 'length':len(x),
            'zero_hit':hit, 'first_negative_tail':first_negative,
            'height_ceiling':height, 'certified_exit_depth':cut,
            'last_repeat_of':seen.get(k),
            'rows':rows if len(q)<20 else [{key:value for key,value in row.items()
                                           if key!='carry'} for row in rows]}


def pseudo():
    q=[2,2,8]
    y=rational(q)
    # Prescribe both 2- and 3-adic residues of the true rational profile,
    # including every pairwise valuation. Lift only the global rotation identity.
    M=2**8*3**5
    base=[(v.numerator*pow(v.denominator,-1,M))%M for v in y]
    rhs=(-9-4*base[0]-4*base[1]+5*base[2])//M
    require(4*base[0]+4*base[1]-5*base[2]+9 == -M*rhs, '4*base[0]+4*base[1]-5*base[2]+9 == -M*rhs')
    u=1
    for v in range(30,40):
        if (4*u+4*v-rhs)%5==0:
            w=(4*u+4*v-rhs)//5
            break
    x=[base[0]+M*u,base[1]+M*v,base[2]+M*w]
    require(min(x)>=1025 and len(set(x))==3, 'min(x)>=1025 and len(set(x))==3')
    require(sum((F(3,Q)-1)*z for Q,z in zip(q,x)) == -sum(F(1,Q) for Q in q), 'sum((F(3,Q)-1)*z for Q,z in zip(q,x)) == -sum(F(1,Q) for Q in q)')
    require(all(val(x[i]-x[j],p)==val(y[i]-y[j],p)
               for i in range(3) for j in range(i) for p in (2,3)), 'all(val(x[i]-x[j],p)==val(y[i]-y[j],p) for i in range(3) for j in range(i) for p in (2,3))')
    require(all(val(3*x[i]+1,2)==val(q[i],2) for i in range(3)), 'all(val(3*x[i]+1,2)==val(q[i],2) for i in range(3))')
    defects=[q[i]*x[(i+1)%3]-3*x[i]-1 for i in range(3)]
    require(any(defects), 'any(defects)')
    ell=0
    while 2*3**ell<=max(x)-min(x):
        ell+=1
    # Exact strip check without logarithms: slopes 3^t / 2^E are within H/min.
    word=[1,1,3]
    ranges=[]
    for i in range(3):
        walk=[F(1)]
        for j in range(ell):
            walk.append(walk[-1]*3/2**word[(i+j)%3])
        ratio=max(walk)/min(walk)
        require(ratio<=F(max(x),min(x)), 'ratio<=F(max(x),min(x))')
        ranges.append(str(ratio))
    require(len({tuple(word[(i+j)%3] for j in range(ell)) for i in range(3)})==3, 'len({tuple(word[(i+j)%3] for j in range(ell)) for i in range(3)})==3')
    return {'M':M,'phases':x,'word':word,'rational':list(map(str,y)),
            'identity_coefficients':[4,4,-5], 'identity_rhs':-9,
            'defects':defects, 'ell_star':ell,'strip_ratios':ranges,
            'height_ratio':str(F(max(x),min(x))),
            'pair_valuations':[{ 'i':i,'j':j,'v2':val(x[i]-x[j],2),
                                'v3':val(x[i]-x[j],3)}
                               for i in range(3) for j in range(i)]}


def strong_pseudo():
    # Also enforce every affine difference identity in Lemma F, not just valuations.
    q,word=[2,2,4,8],[1,1,2,3]
    y=rational(q)
    M=2**10*3**6
    base=[(v.numerator*pow(v.denominator,-1,M))%M for v in y]
    z0=base[0]+200*M
    z3=base[3]+M
    z1=7*z0-5*z3+11
    z2=(32*z0-25*z3+55)//2
    x=[z0,z1,z2,z3]
    require(2*z2==32*z0-25*z3+55, '2*z2==32*z0-25*z3+55')
    require(min(x)>=1025 and len(set(x))==4, 'min(x)>=1025 and len(set(x))==4')
    require(4*z0+4*z1-2*z2-5*z3==-11, '4*z0+4*z1-2*z2-5*z3==-11')
    require(all(val(3*x[i]+1,2)==word[i] for i in range(4)), 'all(val(3*x[i]+1,2)==word[i] for i in range(4))')
    require(all(val(x[i]-x[j],p)==val(y[i]-y[j],p)
               for i in range(4) for j in range(i) for p in (2,3)), 'all(val(x[i]-x[j],p)==val(y[i]-y[j],p) for i in range(4) for j in range(i) for p in (2,3))')
    common=[]
    for i in range(4):
        for j in range(i):
            ell=E=0
            while word[(i+ell)%4]==word[(j+ell)%4]:
                E+=word[(i+ell)%4]
                ell+=1
            require(2**E*(x[(i+ell)%4]-x[(j+ell)%4]) == 3**ell*(x[i]-x[j]), '2**E*(x[(i+ell)%4]-x[(j+ell)%4]) == 3**ell*(x[i]-x[j])')
            require(abs(x[(i+ell)%4]-x[(j+ell)%4]) >= 2*3**ell, 'abs(x[(i+ell)%4]-x[(j+ell)%4]) >= 2*3**ell')
            common.append({'i':i,'j':j,'length':ell,'E':E})
    ell=0
    while 2*3**ell<=max(x)-min(x):
        ell+=1
    ranges=[]
    for i in range(4):
        walk=[F(1)]
        for j in range(ell):
            walk.append(walk[-1]*3/2**word[(i+j)%4])
        ratio=max(walk)/min(walk)
        require(ratio<=F(max(x),min(x)), 'ratio<=F(max(x),min(x))')
        ranges.append(str(ratio))
    defects=[q[i]*x[(i+1)%4]-3*x[i]-1 for i in range(4)]
    require(any(defects) and defects[0]==defects[1], 'any(defects) and defects[0]==defects[1]')
    require(all(d%3**6==0 for d in defects), 'all(d%3**6==0 for d in defects)')
    require(all(val(F(x[i])-y[i],2)>=9 and val(F(x[i])-y[i],3)>=6 for i in range(4)), 'all(val(F(x[i])-y[i],2)>=9 and val(F(x[i])-y[i],3)>=6 for i in range(4))')
    return {'M':M,'phases':x,'word':word,'rational':list(map(str,y)),
            'identity_coefficients':[4,4,-2,-5], 'identity_rhs':-11,
            'defects':defects, 'ell_star':ell,'strip_ratios':ranges,
            'height_ratio':str(F(max(x),min(x))), 'common_prefixes':common,
            'pair_valuations':[{ 'i':i,'j':j,'v2':val(x[i]-x[j],2),
                                'v3':val(x[i]-x[j],3)}
                               for i in range(4) for j in range(i)]}


def main():
    fixtures=[('terminal',[4],3,1), ('rat_19_5',[2,2,8],3,1),
              ('rat_5_7',[2,8],3,1), ('rat_1_5',[8],3,1),
              ('plus5_13',[2,2,32],5,1),('plus5_17',[2,8,8],5,1),
              ('minus3_1',[2],3,-1), ('minus3_5',[2,4],3,-1),
              ('minus3_17',[2,2,2,4,2,2,16],3,-1),
              ('threshold10',[2,2,2,2,4,4,2,4,10],3,1)]
    word=[(i+1)*485//306-i*485//306 for i in range(306)]
    fixtures.append(('balanced306',[2**a for a in word],3,1))
    data={'pseudo':pseudo(), 'strong_pseudo':strong_pseudo(),
          'carry':[carry_test(*f) for f in fixtures]}
    (OUT/'signed_tests.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps({'pseudo':data['pseudo'],'strong_pseudo':data['strong_pseudo'],
                      'carry':[{k:v for k,v in row.items() if k not in ('rows','q')}
                               for row in data['carry']]},indent=2))


if __name__=='__main__':
    main()
