"""Integral first-order contact frames and fully paid transition checks.

All algebra uses exact integers and fractions. Each native family fixes its
original before taking any order or shift. Infinite claims have written proofs.
"""
import itertools
import json
import math
import random
from fractions import Fraction as F
from pathlib import Path
from flint import fmpz_mat, fmpq, fmpq_poly as Poly
from .checks import require
from . import contact_lattice as cl
from . import bordered_carries as bc
from . import paid_quotient as pq
from .normal_gaps import solve, hankel

def frac(z):
    return F(str(z))


def mm(A, B):
    return [[sum((A[i][k] * B[k][j] for k in range(2)), Poly())
             for j in range(2)] for i in range(2)]


def adj(A):
    return [[A[1][1], -A[0][1]], [-A[1][0], A[0][0]]]


def determinant(A):
    return A[0][0]*A[1][1]-A[0][1]*A[1][0]


def polys(rows, d):
    return [[Poly(r[:d+1]), Poly(r[d+1:])] for r in rows]


def shiftdiv(P, m):
    require(all(P[i] == 0 for i in range(m)), 'exact X-adic division')
    return Poly([P[i] for i in range(m, len(P))])


def initial(word):
    t=next((j for j in range(1,len(word)) if word[j]),None)
    if t is None or 2*t>len(word):
        return None
    fs=word[t:2*t]
    coeff=[1]
    for j in range(1,t):
        coeff.append(-sum(fs[i]*coeff[j-i] for i in range(1,j+1)))
    B=Poly(coeff)
    xt=Poly([0]*t+[1])
    e0=word[0]
    S=[[B,e0*B+xt],[xt,e0*xt]]
    require(determinant(S)==-xt*xt,'first normal frame determinant')
    E=Poly(word[:2*t])
    require(all(all((A*E-P)[j]==0 for j in range(2*t)) for A,P in S),'initial contacts')
    require(all(abs(coeff[j]) <= (1 if j==0 else 2**(j-1)) for j in range(t)),
         'initial reciprocal bound')
    return t,S,B


def global_transition(word,D,reduced_rows=None):
    t,S,B=initial(word)
    T=polys(reduced_rows if reduced_rows is not None else cl.contact(word[:2*D],D),D)
    U=[]
    for A,P in T:
        v=shiftdiv(P-word[0]*A,t)
        w=shiftdiv(A-B*v,t)
        U.append([v,w])
    require(mm(U,S)==T,'global integral transfer')
    require(all(len(P)<=D-t+1 for row in U for P in row),'global degree')
    require(all(frac(x).denominator==1 for row in U for P in row for x in P),'global integral coefficients')
    kappa=int(determinant(T)[2*D])
    require(determinant(U)==Poly([0]*(2*(D-t))+[-kappa]),'global determinant')
    return t,S,T,U,kappa


def hnorm(P,beta):
    return sum((abs(frac(x))*beta**i for i,x in enumerate(P)),F(0))


def matrix_norm(U,beta):
    return max(sum(hnorm(P,beta) for P in row) for row in U)


def fixed_source(row):
    p,q,s,D=row['p'],row['q'],row['shift'],row['D']
    charts={8:(1,5,2),128:(115,251,36),2048:(139,2363,128),2:(1,0,1)}
    chart=charts[q]
    es=list(map(int,row['word']))
    ys=[int(row['source'])]
    for e in es:
        value=p*ys[-1]+(p-q)*e
        require(value%q==0,'one complete integer path')
        ys.append(value//q)
    word=es[s:]
    rows=cl.contact(word[:2*D],D)
    weights=[p*ys[s]*p**(D-i)*q**i for i in range(D+1)]
    weights += [(p-q)*p**(D-i)*q**i for i in range(D+1)]
    weighted=fmpz_mat([[z*w for z,w in zip(r,weights)] for r in rows])
    L,R=weighted.lll(transform=True)
    require(L==R*weighted and abs(int(R.det()))==1,'integral basis reduction')
    reduced=[cl.combine([int(R[i,j]) for j in range(2)],rows) for i in range(2)]
    t,S,T,U,kappa=global_transition(word,D,reduced)
    h=D-t
    require(h>0,'noninitial order')
    firstrows=[[int(P[i]) for P in pair for i in range(t+1)] for pair in S]
    oldimages=[cl.evaluate(r,p,q,p-q,t) for r in firstrows]
    ks=[(aa*ys[s]+eta)//q**(2*t) for aa,eta in oldimages]
    require(all(aa*ys[s]+eta==q**(2*t)*k for (aa,eta),k in zip(oldimages,ks)),
         'fixed initial quotient vector')
    require(math.gcd(*ks)%2==1,'primitive modulus direction')
    beta=fmpq(q,p)
    A=[[int(p**h*P(beta)) for P in r] for r in U]
    require(all(p**h*P(beta)==A[i][j] for i,r in enumerate(U) for j,P in enumerate(r)),
         'integer transfer evaluation')
    require(int(fmpz_mat(A).det())==-kappa*q**(2*h),'evaluated determinant')
    newimages=[cl.evaluate(r,p,q,p-q,D) for r in reduced]
    newks=[(aa*ys[s]+eta)//q**(2*D) for aa,eta in newimages]
    require(all(sum(A[i][j]*ks[j] for j in range(2))==q**(2*h)*newks[i]
             for i in range(2)),'entire q-adic transition congruence')
    require(any(newks),'nonzero quotient direction')
    g=math.gcd(*ks)
    require(abs(kappa)%2==1,'odd transition subindex')
    # A row lies in the fixed congruence lattice. Its index there is |kappa|.
    require(all(sum(z*k for z,k in zip(r,ks))%q**(2*h)==0 for r in A),'congruence membership')
    require(abs(int(fmpz_mat(A).det()))//q**(2*h)==abs(kappa),'exact odd saturation index')
    M=matrix_norm(U,F(q,p))
    require(p**h*M*sum(map(abs,ks))>=g*q**(2*h),'source-conditioned transition lower bound')
    # Retain full original-price primitive useful row from this integral basis.
    candidates=[reduced[0],reduced[1],cl.combine([1,1],reduced)]
    chosen=[]
    for rr in candidates:
        alpha,eta=cl.evaluate(rr,p,q,p-q,D)
        k=(alpha*ys[s]+eta)//q**(2*D)
        if alpha%2 and k%2:
            a,b,den=chart
            N=(den*ys[0]-b)//a
            bank=q**s*ys[s]-p**s*ys[0]
            ao=alpha*p**s*a
            bo=alpha*(p**s*b+den*bank)+eta*q**s*den
            content=math.gcd(ao,bo)
            K=(s+2*D)*bc.v2(q)+bc.v2(den)
            require(content%2 and bc.v2((ao*N+bo)//content)==K,'full original primitive conductor')
            price=F(den*q**s*cl.bill(rr,p,q,p-q,ys[s],D),content)
            require(price>=2**K,'full original selected-row floor')
            chosen.append((price,content))
    require(len(chosen)==1,'unique elementary useful parity class')
    return dict(name=row['name'],p=p,q=q,shift=s,t=t,D=D,original=row['original'],
                initial_quotients=list(map(str,ks)),kappa=kappa,
                operator_norm=str(M),growth_bits_per_order=(math.log2(M.numerator)-math.log2(M.denominator))/h,
                threshold_bits=math.log2(q*q/p),selected_paid_price=str(chosen[0][0]),
                selected_original_content=str(chosen[0][1]))


def counterexample():
    es=list(map(int, '01001010'))
    ys=bc.lift(es,9,8,0)
    require(ys[0]==3680888, 'fixed small original')
    results=[pq.one(9,8,1,es,ys,d,0,(1,5,2),'unit_transition') for d in [3,4]]
    require([r['original'] for r in results]==['7361771']*2, 'unchanged physical original')
    require([F(r['paid_lift_bill']) for r in results]==[9135964160,778176561152], 'exact full minima')
    require([int(r['complete_affine_content']) for r in results]==[9,1], 'entire odd refunds')
    require(F(results[1]['paid_lift_bill'])/(64*F(results[0]['paid_lift_bill']))==F(742127,557615), 'normalized increase')
    for d,expected in [(3,[(5184,72791),(-1953,-27423)]),(4,[(25848,5671),(-12393,-2719)])]:
        rows=cl.contact(es,d)
        values=[cl.evaluate(r,9,8,1,d) for r in rows]
        images=[(a,(a*ys[0]+eta)//8**(2*d)) for a,eta in values]
        require(images==expected, 'human-checkable quotient images')
        require(int(fmpz_mat(images).det())==-9, 'common denominator nine')
    bills=[cl.bill(r,9,8,1,ys[0],4) for r in cl.contact(es,4)]
    require(bills==[481548500992,389088280576], 'counterexample row bills')
    require(bills[0]-2*8**4>=bills[1], 'coefficient norm lower certificate')
    rows = cl.contact(es, 4)
    coordinates = [
        cl.combine([F(2719, 9), F(5671, 9)], rows),
        cl.combine([F(-12393, 9), F(-25848, 9)], rows),
    ]
    # At fixed original slope, the norm is convex and piecewise linear in v.
    # Odd neighbors of every coefficient zero include a global odd minimizer.
    candidates = set()
    for slope, quotient in zip(*coordinates):
        if quotient:
            root = -217 * slope / quotient
            floor = root.numerator // root.denominator
            candidates.update(v for v in range(floor - 2, floor + 3) if v % 2)
    def price(v):
        return 2 * cl.bill(cl.combine([217, v], coordinates), 9, 8, 1, ys[0], 4)
    best = min((price(v), v) for v in candidates)
    require(best == (2170040827772928, 47), 'exact fixed-slope odd quotient minimum')
    require(price(3047) == 10681152857571459072, 'full old-coordinate transport price')
    for v in (47, 3047):
        row = cl.combine([217, v], coordinates)
        clearing = math.lcm(*(x.denominator for x in row))
        raw = [int(clearing * x) for x in row]
        require(clearing == 9 and math.gcd(*raw) == 1, 'primitive polynomial clearing')
        alpha, eta = cl.evaluate(raw, 9, 8, 1, 4)
        affine = (alpha, 5 * alpha + 2 * eta)
        require(math.gcd(*affine) == clearing, 'complete fixed-slope affine refund')
        require(tuple(z // clearing for z in affine)
                == (217, 2**25 * v - 7361771 * 217), 'unchanged original image')
    require(F(best[0], 778176561152) == F(2069512203, 742127),
            'fixed-slope cost relative to the unrestricted odd-coset minimum')
    results[1]['fixed_slope'] = {
        'slope': 217, 'best_odd_quotient': 47, 'paid_price': str(best[0]),
        'old_quotient': 3047, 'old_coordinate_price': str(price(3047)),
    }
    return results


def main():
    algebra=0
    for tup in itertools.product(range(2),repeat=12):
        word=list(tup)
        init=initial(word)
        if init is None:
            continue
        t,_,_=init
        for D in range(t,7):
            if solve(hankel(word[1:],D)) is not None:
                global_transition(word,D)
                algebra+=1
    rng=random.Random(11293)
    words=[('random',[rng.randrange(2) for _ in range(81)]),
           ('thue',[i.bit_count()%2 for i in range(81)]),
           ('sparse',[int(i>0 and i&(i-1)==0) for i in range(81)])]
    for k in [8,16,32]:
        z=[int(i%3!=0) for i in range(2*k+3)]
        z[k]^=1
        words.append((f'period3_defect{k}',[0]+z))
    families=[]
    for p,q,c0,chart in [(9,8,0,(1,5,2)),(243,128,106,(115,251,36)),(2187,2048,0,(139,2363,128))]:
        for name,es in words:
            families.append((p,q,chart,name,es,bc.lift(es,p,q,c0)))
    for y0 in [1,4097]:
        ys,es=[y0],[]
        for _ in range(141):
            e=ys[-1]%2
            es.append(e)
            ys.append((3*ys[-1]+e)//2)
        families.append((3,2,(1,0,1),f'q2_y{y0}',es,ys))
    records=[]
    for p,q,chart,name,es,ys in families:
        a,b,den=chart
        N=(den*ys[0]-b)//a
        require(a*N+b==den*ys[0] and N>0,'positive native original')
        for s in [0,3]:
            cap=32 if q==2 else min(33,(len(es)-s)//2)
            ds=[d for d in range(1,cap+1) if solve(hankel(es[s+1:],d)) is not None]
            for D in ds[1:]:
                row=dict(p=p,q=q,shift=s,D=D,word=''.join(map(str,es)),source=str(ys[0]),original=str(N),name=name)
                records.append(fixed_source(row))
    counter=counterexample()
    require(algebra==12288,'complete first-frame algebra domain')
    require(len(records)==461,'complete fixed-source transition domain')
    out=dict(exhaustive_integral_frames=algebra,fixed_source_transitions=len(records),records=records,counterexample=counter)
    target=Path(__file__).resolve().parents[1]/'output'/'contact_transitions.json'
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(integral_frames=algebra,fixed_source_transitions=len(records),paid_counterexamples=1)))


if __name__=='__main__':
    main()
