"""Author checks for the proportional fold and boundary rounding repairs.

All arithmetic predicates are exact and remain active under optimization.
"""
from fractions import Fraction as F
from functools import reduce
from itertools import combinations
from math import gcd, lcm
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / 'source_rules/evidence/util'))
from literal import phases, parity, carry, exponent_word, shortcut_phases, primitive, canon


def check(p, msg):
    if not p:
        raise AssertionError(msg)


def vp2(n):
    return (abs(n) & -abs(n)).bit_length() - 1


def mass_data(w, n):
    K, A = len(w), sum(w)
    check(K % n == A % n == 0, 'proportional counts')
    t, a = K // n, A // n
    s = [0]
    for e in w * 2:
        s.append(s[-1] + e)
    hs = [[s[i+j*t]-s[i]-j*a for j in range(n)] for i in range(t+1)]
    masses = [sum((F(2)**h for h in row), F()) for row in hs]
    vals = [vp2(q.numerator) - vp2(q.denominator) for q in masses]
    odd = [q / F(2)**v for q, v in zip(masses, vals)]
    return t, a, hs, masses, vals, odd


def fold_case(name, w, n, m=3, b=1):
    t,a,hs,masses,vals,odd = mass_data(w, n)
    xs = phases(w,m,b)
    zs = [sum((F(2)**h*xs[(i+j*t)%len(w)] for j,h in enumerate(hs[i])),F())/masses[i]
          for i in range(t+1)]
    for i in range(t):
        check(F(2)**w[i]*masses[i+1]/masses[i]*zs[i+1] == m*zs[i]+b,
              'all unnormalized source-derived rows')
    check(zs[t] == zs[0], 'fold value closure')
    good = len(set(odd)) == 1
    row = dict(name=name, w=w, n=n, m=m, b=b, odd_masses=list(map(str,odd)),
               masses=list(map(str,masses)), literal=good)
    if good:
        v=tuple(w[i]+vals[i+1]-vals[i] for i in range(t))
        check(min(v)>=1 and sum(v)==a, 'positive literal word and original proportional counts')
        check(zs[:-1] == phases(v,m,b), 'every target point and seam')
        d=2**a-m**t
        den=zs[0].denominator
        # General source denominator bound, including dyadic normalization cancellation.
        check((int(odd[0])*xs[0].denominator) % den == 0 and abs(d)%den==0,
              'denominator intersection')
        row.update(target=v, target_D=d, normalizer=int(odd[0]),
                   common_factor=gcd(abs(d),int(odd[0])),
                   source_conductor=xs[0].denominator,target_conductor=den,
                   z=list(map(str,zs)), h=hs)
    return row


def folds(cells):
    rows=[]
    for cell in cells:
        for seq in cell['examples']+cell['changing_examples']:
            cut=seq.index(-1)
            w=tuple(seq[:cut])
            row=fold_case('scan witness',w,3)
            check(row['literal'], 'C++ success independently reconstructed')
            rows.append(row)
    # Exhaustive Python cross-check of the smallest cell.
    from literal import compositions
    total=prim=good=free=0
    for w in compositions(15,9):
        total+=1
        if len(primitive(w))<9:continue
        prim+=1
        t,a,hs,ms,vs,odd=mass_data(w,3)
        if len(set(odd))==1:
            good+=1; free+=gcd(int(odd[0]),5)==1
    check((total,prim,good,free)==(3003,2997,198,162),'independent smallest-cell counts')
    retained=fold_case('retained15',(1,)*12+(2,3,7),3)
    # Actual coprime controls cannot be artificially repeated to create a fold.
    controls=[('minus5',(1,2),3,-1),('minus17',(1,1,1,2,1,1,4),3,-1),
              ('five13',(1,1,5),5,1),('five17',(1,3,3),5,1),
              ('negative5',(1,2),3,1),('negative17',(1,1,1,2,1,1,4),3,1),
              ('offset59raw',(1,1,1,3,1,3),3,59),
              ('offset59least',(1,2,1,2,1,3),3,59),
              ('offset59eleven',(1,3,2,1,1,2,5,1,1,4,7),3,59)]
    ctr=[]
    for name,w,m,b in controls:
        n=gcd(len(w),sum(w))
        xs=phases(w,m,b)
        check(xs[0].denominator==1,'actual ordinary controls')
        ctr.append(dict(name=name, K=len(w), A=sum(w), gcd=n,
                        folds=[fold_case(name,w,r,m,b) for r in range(2,n+1) if n%r==0]))
    return dict(retained=retained, witnesses=rows, controls=ctr)


def mix(w,v,m=3):
    """Exact full-support periodic forcing solution, not a selector."""
    from sympy import Matrix, Rational
    K,A=len(w),sum(w)
    check(K%len(v)==0 and sum(v)*K==A*len(v),'matching slopes')
    vv=v*(K//len(v))
    pref=[0]
    for e in w*2:pref.append(pref[-1]+e)
    V=[0]
    for e in vv:V.append(V[-1]+e)
    M=Matrix([[2**(pref[i+j]-pref[j]) for j in range(K)] for i in range(K)])
    if M.det()==0:return dict(w=w,v=v,singular=True)
    sol=M.inv()*Matrix([2**V[i] for i in range(K)])
    cs=[F(int(x.p),int(x.q)) for x in sol]
    W=lcm(*(x.denominator for x in cs)); d=2**sum(v)-m**len(v)
    xs=phases(w,m);ys=phases(v,m)
    for i in range(K+1):
        coeff=[cs[j]*F(2)**(pref[i+j]-pref[j]-V[i]) for j in range(K)] if i<K else cs
        check(sum(coeff)==1,'every unit forcing')
        check(sum((c*xs[(i+j)%K] for j,c in enumerate(coeff)),F())==ys[i%len(v)],'literal full-support row and seam')
    return dict(w=w,v=v,coefficients=list(map(str,cs)),W=W,d=d,
                gcd_W_d=gcd(W,abs(d)),positive=all(c>=0 for c in cs),
                source_conductor=xs[0].denominator,target_conductor=ys[0].denominator)


def mixed_folds():
    from literal import compositions
    w=(1,)*12+(2,3,7)
    rows=[mix(w,v) for v in compositions(8,5)]
    return dict(rows=rows, counts=dict(targets=len(rows),nonsingular=sum(not r.get('singular') for r in rows),
                 coprime=sum(r.get('gcd_W_d')==1 for r in rows),positive=sum(r.get('positive',False) for r in rows)))


def nearest(x):
    n=x.numerator//x.denominator
    return n if x-n <= F(1,2) else n+1


def round_test(name,w):
    bits=parity(w); A=len(bits);xs=shortcut_phases(bits);Q=xs[0].denominator
    numer=[x.numerator*(Q//x.denominator) for x in xs]
    check(reduce(gcd,numer)==1,'source phase integer span is exactly 1/Q Z')
    n=nonint=wrongthreshold=correctthreshold=admitted=0
    example=None;ratio=None;best=None
    for cuts in combinations(range(A),4):
        for offset in (0,1):
            c=list(cuts[offset:])+[x+A for x in cuts[:offset]];c.append(c[0]+A)
            pieces=[tuple(bits[i%A] for i in range(c[j],c[j+1])) for j in (0,2)]
            v=sum(pieces,()); k=sum(v);a=len(v)
            if not 1<k<len(w) or 2**a<=3**k:continue
            d=2**a-3**k;z=F(carry(v),d);q=z.denominator
            # Literal actual-boundary identity with both arcs retained.
            ap,aq=len(pieces[0]),len(pieces[1]);kp,kq=map(sum,pieces)
            cert=(-3**(kp+kq)*xs[c[0]%A]+3**kq*2**ap*(xs[c[1]%A]-xs[c[2]%A])+2**a*xs[c[3]%A])/d
            check(cert==z,'four actual boundaries and full target determinant')
            n+=1;nonint+=q>1
            L=F(nearest(Q*z),Q);err=abs(z-L)
            wrongthreshold+=err<F(1,q)
            correctthreshold+=err<F(1,q*Q)
            check((err<F(1,q*Q))==(err==0),'correct rational lattice separation')
            # Native scaling produces one actual integer source, so L is integral.
            y=Q*z;qn=y.denominator;ny=nearest(y);ne=abs(y-ny)
            check((ne<F(1,qn))==(qn==1),'integer separation is the exact existing admission predicate')
            admitted+=qn==1
            if q>1 and err>0 and err<F(1,q) and example is None:
                example=dict(cuts=cuts,offset=offset,target_word=exponent_word(v),target_D=d,
                             target_root=str(z),Q=Q,q=q,nearest_source_lattice=str(L),error=str(err),
                             valid_threshold=str(F(1,q*Q)),invalid_threshold=str(F(1,q)))
            if err and (ratio is None or err*q*Q<ratio):
                ratio=err*q*Q;best=dict(cuts=cuts,offset=offset,error=str(err),ratio=str(ratio))
    return dict(name=name,word=w,source_Q=Q,tests=n,noninteger=nonint,
                passes_invalid_threshold=wrongthreshold,passes_correct_threshold=correctthreshold,
                native_admitted=admitted,counterexample=example,closest_nonzero=best)


def main(fold_cells):
    out={'fold':folds(fold_cells),'mixed_fold':mixed_folds(),
         'rounding':[round_test('coprime7',(1,1,1,1,1,6,2)),
                     round_test('coprime17',(1,)*13+(14,1,2,2))]}
    # The unlogged product-minus-one bound fails even on the repeated trivial cycle.
    w=(2,2)
    ratio=F(2**sum(w),3**len(w))-1
    bound=F(len(w),3*min(phases(w)))
    check(ratio>bound,'false product-minus-one bound counterexample')
    out['false_ratio_bound']=dict(word=w,left=str(ratio),right=str(bound))
    return out
