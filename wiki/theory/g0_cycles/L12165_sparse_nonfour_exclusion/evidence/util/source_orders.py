"""Exact arithmetic checks for the ordinary-source sparse-defect exclusion.

Matveev (2000), Corollary 2.3, printed p.1219 is a published input.
The driver checks the substitution constants and algebra, not that theorem.
"""
from fractions import Fraction as F

G=1004872583
M=3**21
C=F(2**40,3**25)


from support import need


def forcing(l):
    return 16*3**l-81*2**l


def data(word):
    P,B,a,t=1,0,0,0
    for l in word:
        n,b=21+l,36+l
        P=3**n*P
        B=3**n*B+2**a*forcing(l)
        a+=b; t+=n
    return t,a,B


def source(word,f=1):
    t,a,B=data(word); D=2**a-3**t
    need(D>0,'Positive closed test word')
    Z=F(f*B,D); N=(M*Z+16*f)/251
    ns=[]; cur=N
    for l in word:
        ns.append(cur)
        cur=(3**(21+l)*cur+2**l*f*G)/2**(36+l)
    need(cur==N,'Exact closed source')
    return D,Z,ns


def longest_four(word):
    need(any(l!=4 for l in word),'Nonconstant test word')
    best=[]
    for start in range(len(word)):
        if word[start]!=4:
            continue
        k=0
        while k<len(word) and word[(start+k)%len(word)]==4:
            k+=1
        if k>len(best):
            best=[(start+i)%len(word) for i in range(k)]
    if not best:
        return list(word),0
    root=(best[-1]+1)%len(word)
    rotated=word[root:]+word[:root]
    L=len(best)
    need(rotated[-L:]==[4]*L,'Trailing zero-forcing run')
    return rotated,L


def small_controls():
    orders=[[4,4,4,4,7],[5,4,5,4,4],[4,0,5,5,5],
            [0,9,0,9,5],[4,5,4,5,5],[0,4,0,9,9]]
    report=[]
    for w in orders:
        word,L=longest_four(w)
        J=len(word); m=sum(l!=4 for l in word)
        qword=word[:-L] if L else word
        tq,aq,Bq=data(qword); t,a,B=data(word)
        D,Z,ns=source(word)
        need(t==tq+25*L and a==aq+40*L,'Removed-run totals')
        need(B==3**(25*L)*Bq,'Exact zero-run numerator factor')
        need(Bq>0 and D*Z==3**(25*L)*Bq,'Positive cyclic conductor equation')
        # General signed-forcing majorant; no hidden l>=4 assumption.
        bound=F(65*m,M)*F(81,16)**m*C**J/F(2**(40*L))
        need(F(Bq,3**t)<bound,'Word-weighted cut majorant')
        need(F(2**a-3**t,3**t)>0,'Positive logarithmic argument')
        need(L>=F(J-m,m),'Cyclic longest-run pigeonhole')
        need(all(x>0 for x in ns),'Positive rational source phases')
        report.append(dict(order=word,J=J,m=m,L=L,t=t,a=a,
                           ordinary_N=all(x.denominator==1 for x in ns),
                           D_divides_segment=Bq%D==0,
                           majorant=str(bound)))
    # The first order is one exceptional label; check its shorter formula.
    J,r=5,3
    A,B=2**(40*J),3**(25*J)
    D=2**r*A-3**r*B
    expected=F(16*2**r*(A-B),251*D)
    _,_,ns=source([4+r]+[4]*(J-1))
    need(ns[0]==expected,'One-exception closed minimum')
    need((A-B)%D!=0,'Unit-conductor admission is absent')
    need((2**r*(A-B)-D)%D==(3**r-2**r)*B%D,'One-exception modular reduction')
    # Changed forcing pays the conductor and invalidates cancellation of f.
    _,_,changed=source([4+r]+[4]*(J-1),D)
    need(all(x.denominator==1 for x in changed),'Changed-forcing ordinary boundary cycle')
    return dict(orders=report,one_exception_N=str(expected),changed_forcing=D,
                changed_boundaries=[int(x) for x in changed])


def constants():
    need(251*G==2**40-3**25,'Template constant')
    need(3**25<2**40 and 2**79<3**50,'One < c < sqrt two')
    need(2**41<3**26,'Positive source has clock a < 41J')
    need(F(65,M)<1 and F(81,16)<8,'Signed-forcing constants')
    # For arbitrary l>=0, F_l/3^l=16-81*(2/3)^l lies in [-65,16).
    for l in (0,1,2,3,4,5,9,100):
        need(abs(F(forcing(l),3**l))<=65,'Signed forcing normalized bound')
    # Matveev: n=2, degree=1, A1=1,A2=2, B*=a, C1<=2^32.
    K=2**33
    threshold=2**43
    # At J=threshold, ln(41J)<49 ln2<49. For J>=threshold,
    # derivative of J/16-119-K*(1+ln(41J)) is positive.
    need(41*threshold<2**49,'Base logarithm bound')
    need(F(threshold,16)-119>50*K,'Strict base Matveev comparison')
    need(threshold>16*K,'Positive derivative thereafter')
    need(47518826196561>threshold,'Ordinary survivor lower bound exceeds threshold')
    # m<=64, L>=(J-m)/m imply B_Q/3^t < 2^(238-J/8).
    need(6+3*64+40==238,'Defect-majorant exponent')
    return dict(matveev_K=K,threshold=threshold,defect_limit=64,
                exponent_constant=238,survivor_J_floor=47518826196561)


def affine_data(word):
    a,c,b=1,0,1
    for l in word:
        a,c,b=3**(21+l)*a,3**(21+l)*c+2**l*G*b,2**(36+l)*b
    return a,c,b


def dense_repair():
    """Whole-conductor commutator for P^h Q, P=(0,9), Q=(5)."""
    P,Q=[0,9],[5]
    a,c,b=affine_data(P); A,CC,B=affine_data(Q)
    need((a,b)==(3**51,2**81) and c==G*(3**30+2**45),'Repeated macro coefficients')
    K=(A-B)*c+(b-a)*CC
    need(K!=0 and b>a,'Noncommuting contracting repeat')
    Ds=[B*b**h-A*a**h for h in range(3)]
    need(Ds[0]<0 and Ds[1]<0 and Ds[2]>abs(K),'Complete positive h threshold')
    rows=[]
    for h in (2,3,7):
        word=P*h+Q
        D,Z,ns=source(word)
        N=ns[0]
        need(D==B*b**h-A*a**h,'Whole macro conductor')
        num=A*c*(b**h-a**h)+CC*(b-a)*b**h
        need(D*(b-a)*N==num,'Cleared source closure')
        need((B*num-A*a**h*K)%D==0,'Commutator conductor reduction')
        need(D>abs(K) and N.denominator!=1,'No ordinary source in tested dense family')
        need(B*b**(h+1)-A*a**(h+1)>b*D,'Monotonic conductor growth')
        rows.append(dict(h=h,D=D,N=str(N)))
    # The zero-commutator case is expressly outside the size argument.
    aa,cc,bb=affine_data([4])
    need((aa-bb)*cc+(bb-aa)*cc==0,'Shared-fixed-point control')
    return dict(P=P,Q=Q,K=K,D_at_2=Ds[2],examples=rows,
                conclusion='no positive ordinary N cycle for any h>=0')
