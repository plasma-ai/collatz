import math, random
from math import gcd
random.seed(4)

def is_probable_prime(n):
    if n < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % p == 0: return n == p
    d, s = n-1, 0
    while d % 2 == 0: d//=2; s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

def pollard(n):
    if n % 2 == 0: return 2
    while True:
        x = random.randrange(2,n); y=x; c=random.randrange(1,n); d=1
        while d==1:
            x=(x*x+c)%n; y=(y*y+c)%n; y=(y*y+c)%n
            d=gcd(abs(x-y),n)
        if d!=n: return d

def factor(n):
    if n==1: return {}
    if is_probable_prime(n): return {n:1}
    d=pollard(n); f=factor(d)
    for p,e in factor(n//d).items(): f[p]=f.get(p,0)+e
    return f

def ord_mod(a, m, phi_fac, phi):
    o = phi
    for p,e in phi_fac.items():
        for _ in range(e):
            if pow(a, o//p, m) == 1: o//=p
            else: break
    return o

SPINE=[(3,2),(5,3),(8,5),(19,12),(27,17),(46,29),(65,41),(84,53),(149,94)]
FACS={(5,3):{5:1},(8,5):{13:1},(19,12):{23:1,311:1},(27,17):{5:1,71:1,14303:1},
 (46,29):{39409:1,44110909:1},(65,41):{19:1,29:1,17021:1,44835377399:1},
 (84,53):{11:1,467:1,11979433:1,657030219467:1},
 (149,94):{7:3,30809:1,1765553:1,1009273943:1,353617911534038093791:1}}
REC_ORD={(5,3):4,(8,5):12,(19,12):1705,(27,17):1001140,(46,29):36215055468,
 (65,41):3433941554912820,(84,53):1146192361748037144810,
 (149,94):2972579209075347833611109660239857759816}
REC_IDX={(5,3):1,(8,5):1,(19,12):4,(27,17):4,(46,29):48,(65,41):112,(84,53):32,(149,94):1920}

print("=== per-rung orders, ratio law, Minkowski floor ===")
results={}
for (A,K) in SPINE[1:]:
    D=abs(2**A-3**K); fac=FACS[(A,K)]
    prod=1
    for p,e in fac.items(): prod*=p**e; assert is_probable_prime(p),(A,K,p)
    assert prod==D, (A,K,"factorization mismatch")
    P=1; R=1; perprime=[]
    for p,e in fac.items():
        m=p**e; phi=(p-1)*p**(e-1); pf=factor(p-1)
        if e>1: pf[p]=pf.get(p,0)+e-1
        o2=ord_mod(2,m,pf,phi); o3=ord_mod(3,m,pf,phi)
        g=gcd(o2,o3)
        ok2=(A % (o2//g)==0) if o2//g else False
        ok3=(K % (o3//g)==0)
        perprime.append((p,e,o2,o3,o2//g,o3//g,ok2,ok3))
        P=P*o2//gcd(P,o2); R=R*o3//gcd(R,o3)
    assert P==REC_ORD[(A,K)], (A,K,"order mismatch vs recorded",P)
    g=gcd(P,R); pprime=P//g; rprime=R//g
    lawA = (A % pprime == 0); lawK = (K % rprime == 0)
    L=P*R//g
    l2=math.log2(D); l3=math.log(D,3)
    mink=l2*l3/2
    results[(A,K)]=dict(D=D,P=P,R=R,g=g,pp=pprime,rp=rprime,L=L)
    print(f"({A},{K}) bits(D)={D.bit_length()} P={P} R={R}")
    print(f"   P/g={pprime} |A? {lawA}   R/g={rprime} |K? {lawK}   lcm(P,R)={L}")
    print(f"   T|KP,AR? {gcd(K*P,A*R)%1==0} gcd(KP,AR)={gcd(K*P,A*R)}  lcm/gcdKPAR ok? {gcd(K*P,A*R)%L==0}")
    print(f"   Minkowski floor (log2 D)(log3 D)/2 = {mink:.1f}; lcm(P,R)/floor = {L/mink:.3e}")
    print(f"   trivial floor log2 D = {l2:.1f}; coupled floor lcm/K = {L//K}; true P/tf = {P/l2:.2e}")
    for (p,e,o2,o3,pp,rp,ok2,ok3) in perprime:
        print(f"     p^e={p}^{e}: ord2={o2} ord3={o3} p'={pp}|A:{ok2} r'={rp}|K:{ok3}")

print()
print("=== q = ord(3<2>) in quotient; T = P*q ===")
# (19,12): enumerate <2>; q | gcd(12,4)=4
D=7153; H=set(); x=1
for _ in range(1705): H.add(x); x=x*2%D
for j in range(1,13):
    if pow(3,j,D) in H: print(f"(19,12): q={j}, T={1705*j}"); break
# rungs with gcd(K, index)=1 -> q=1
for (A,K) in [(27,17),(46,29),(65,41),(84,53)]:
    print(f"({A},{K}): gcd(K,index)={gcd(K,REC_IDX[(A,K)])} -> q=1, T=P={results[(A,K)]['P']}")
# (149,94): check 3 not in <2> via 7^3 block; 9 in <2>?
m=343; o2=ord_mod(2,m,{2:1,3:1,7:2},294)
print(f"(149,94): ord_343(2)={o2}, 3^{o2} mod 343 = {pow(3,o2,m)} (== -1 -> 3 not in <2>; q=2, T=2P)")

print()
print("=== seam identity + unit membership (Lead C) at all consecutive pairs ===")
for i in range(1,len(SPINE)-1):
    (A0,K0),(A1,K1)=SPINE[i],SPINE[i+1]
    a,c=A1-A0,K1-K0
    e0=2**A0-3**K0; e1=2**A1-3**K1; ep=2**a-3**c
    assert e1==2**a*e0+3**K0*ep, "seam fails"
    D1=abs(e1)
    # membership: D0*inv(e') ≡ ±3^{K0} 2^{-a} (mod D1)
    if gcd(ep%D1,D1)==1:
        lhs=abs(e0)%D1 * pow(ep%D1,-1,D1) % D1
        rhs=pow(3,K0,D1)*pow(pow(2,a,D1),-1,D1)%D1
        ok = lhs in (rhs, (-rhs)%D1)
        print(f"step ({A0},{K0})->({A1},{K1}): e'={ep}; D_(k-1)/e' in ±3^K 2^-a <2>? exact-unit-eq: {ok}")

print()
print("=== Minkowski quadratic floor sanity sweep D<=5000 ===")
worst=(9e9,None)
for D in range(5,5001,2):
    if D%3==0: continue
    # T = |<2,3>| by closure
    H={1}; frontier=[1]
    while frontier:
        nf=[]
        for x in frontier:
            for gph in (2,3):
                y=x*gph%D
                if y not in H: H.add(y); nf.append(y)
        frontier=nf
    T=len(H)
    fl=math.log2(D)*math.log(D,3)/2
    r=T/fl
    if r<worst[0]: worst=(r,D,T,fl)
print(f"min T/floor over sweep: {worst[0]:.3f} at D={worst[1]} (T={worst[2]}, floor={worst[3]:.1f}) -- floor holds iff >1")

print()
print("=== lambda2 box scan at (19,12): relations 2^a 3^b == 1 mod 7153, |a|<=60,|b|<=40 ===")
rel=[]
for aa in range(-60,61):
    for bb in range(-40,41):
        if (aa,bb)==(0,0): continue
        if pow(2,aa%1705,7153)*pow(pow(3,1,7153),bb%R if False else 0,7153)%7153: pass
rel=[]
inv3=pow(3,-1,7153)
for aa in range(-60,61):
    x2=pow(2,aa,7153) if aa>=0 else pow(pow(2,-1,7153),-aa,7153)
    for bb in range(-40,41):
        if (aa,bb)==(0,0): continue
        x3=pow(3,bb,7153) if bb>=0 else pow(inv3,-bb,7153)
        if x2*x3%7153==1: rel.append((aa,bb))
online=[v for v in rel if v[0]*(-12)==v[1]*(-19) or (v[0]*12+v[1]*19==0)]
print(f"relations in box: {rel}; all on line Z(19,-12)? {all(12*a+19*b==0 for a,b in rel)}")
