"""Exact normal-index and source-paid integer Hankel certificate tests.

All witnesses are generated locally. Finite costs imply no asymptotic rate.
"""

from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm, log

from flint import fmpz_mat


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


def hankel(word, rows, cols=None):
    if cols is None:
        cols = rows
    return fmpz_mat([[word[i+j+1] for j in range(cols)]
                     for i in range(rows)])


def as_fraction(x):
    return F(str(x))


def nearest(x):
    return (2*x.numerator+x.denominator)//(2*x.denominator)


def reduce_columns(B, kernel):
    """Exact Babai reduction; preserve the right-inverse equation, no optimum claim."""
    if not kernel:
        return B
    K = fmpz_mat(kernel).lll()
    basis = [[int(K[i,j]) for j in range(K.ncols())]
             for i in range(K.nrows())]
    orthogonal = []
    norms = []
    for row in basis:
        v = list(map(F, row))
        for u,norm in zip(orthogonal, norms):
            coeff = sum(a*b for a,b in zip(v,u))/norm
            v = [a-coeff*b for a,b in zip(v,u)]
        norm = sum(a*a for a in v)
        need(norm > 0, "dependent kernel row")
        orthogonal.append(v)
        norms.append(norm)
    for j in range(len(B[0])):
        v = [row[j] for row in B]
        for b,u,norm in reversed(list(zip(basis,orthogonal,norms))):
            coeff = nearest(sum(a*t for a,t in zip(v,u))/norm)
            v = [a-coeff*t for a,t in zip(v,b)]
        for i,x in enumerate(v):
            B[i][j] = x
    return B


def right_inverse(A):
    """Return C>0, integer B with AB=C I, or None at deficient rational rank."""
    m, k = A.nrows(), A.ncols()
    H,U = A.transpose().hnf(transform=True)
    if H.rank() != m:
        return None
    R = fmpz_mat([[H[i,j] for j in range(m)] for i in range(m)])
    inv = R.transpose().inv()
    C = lcm(*(as_fraction(inv[i,j]).denominator for i in range(m)
              for j in range(m)))
    B = [[sum(int(U[h,i])*int(C*as_fraction(inv[h,j]))
              for h in range(m)) for j in range(m)] for i in range(k)]
    kernel = [[int(U[h,i]) for i in range(k)] for h in range(m,k)]
    B = reduce_columns(B,kernel)
    common = gcd(C,*(x for row in B for x in row))
    C //= common
    B = [[x//common for x in row] for row in B]
    need(A*fmpz_mat(B) == C*fmpz_mat([[int(i==j) for j in range(m)]
                                    for i in range(m)]), "AB=C I")
    G = C+sum(abs(x) for row in B for x in row)
    return C,B,G


def original(word,p,q,r):
    modulus = q**len(word)
    v = -sum((r+e)*q**j*pow(p,-j-1,modulus)
             for j,e in enumerate(word)) % modulus
    return v or modulus


def replay(v,word,p,q,r):
    states = [v]
    for e in word:
        need((p*v+r+e)%q == 0, "ordinary admission")
        v = (p*v+r+e)//q
        states.append(v)
    return states


def native(v,word,p,q,r):
    if (p,q,r)==(9,8,0):
        x,scale,offset,blocks,a = 2*v-5,2,-5,("110","101"),3
    elif (p,q,r)==(2187,2048,0):
        x,scale,offset,blocks,a = 128*v-17,128,-17,("11110111000","11110110100"),3
    elif (p,q,r)==(243,128,106):
        x,scale,offset,blocks,a = 36*v+31,36,31,("1110110","1101110"),3
    elif (p,q,r)==(25,8,12):
        x,scale,offset,blocks,a = 2*v+1,2,1,("110","101"),5
    else:
        return None
    start = x
    need(x>0, "positive literal original")
    for e in word:
        for bit in map(int,blocks[e]):
            need(x%2==bit, "literal guard")
            x=(a*x+1)//2 if bit else x//2
    end = replay(v,word,p,q,r)[-1]
    need(x==scale*end+offset, "literal endpoint")
    if p==243 and word:
        first_B = 251 if word[0]==0 else 287
        first_v = (p*v+r+word[0])//q
        need(F(243*start+first_B+640,4608)==first_v+1,
             "GE actual first block payment")
    return {"original":start,"terminal":x,"multiplier":a}


def certificate(word,source,params,m,k,C,B,G):
    p,q,r=params
    beta=F(q,p)
    tau=0
    power=F(1)
    while 4*G*power>C:
        tau+=1
        power*=beta
    D=tau+k-1
    N=tau+k+m
    if N>len(word):
        return {"m":m,"k":k,"C":C,"G":G,"tau":tau,"N":N,
                "covered":False}
    target=word[tau+k:tau+k+m]
    b=[-sum(x*y for x,y in zip(row,target)) for row in B]
    Q=[C]+[0]*D
    for h,x in enumerate(b):
        Q[tau+k-1-h]+=x
    P=[sum(Q[j]*word[i-j] for j in range(min(i,D)+1)) for i in range(N)]
    need(all(x==0 for x in P[D+1:]), "formal order at complete target")
    P=P[:D+1]
    H=max(map(abs,Q+P))
    need(H<=G, "full polynomial height")
    Qhat=sum(x*q**j*p**(D-j) for j,x in enumerate(Q))
    Phat=sum(x*q**j*p**(D-j) for j,x in enumerate(P))
    Z=(p-q)*source+r
    A=p*Z*Qhat+(p-q)*Phat
    endpoint=replay(source,word[:N],p,q,r)[-1]
    need(A%q**N==0, "paid source divisibility")
    SD=sum(q**j*p**(D-j) for j in range(D+1))
    need(abs(A)<=H*(p*abs(Z)+(p-q))*SD, "paid height and unchanged original")
    need(4*Qhat>=3*C*p**D, "delayed Q sign")
    j0=next((j for j,e in enumerate(word) if e),None)
    sign_guard=(j0 is not None and beta**(k+m)/(1-beta)<beta**j0)
    if sign_guard:
        need(Phat>0, "delayed P sign")
        need(A>0, "positive source evaluation")
        cost=F(G*G,C)
        lower=F(p-q,4)*F(q,p)*q**m*F(q,p)**k/(p*Z+(p-q))
        need(cost>lower, "fully paid cost lower bound")
    return {"m":m,"k":k,"C":C,"G":G,"tau":tau,"D":D,"N":N,
            "covered":True,"H":H,"Qhat":Qhat,"Phat":Phat,"A":A,
            "source":source,"endpoint":endpoint,"Q":Q,"P":P,
            "sign_guard":sign_guard,
            "log_cost_per_m":log(F(G*G,C))/m,
            "unpaid_slack_per_m":log(q)-(k/m)*log(F(p,q))-log(F(G*G,C))/m}


def normal_index_checks():
    checked=0
    for length in range(2,11):
        for a in product((0,1),repeat=length):
            # Here a_i is e_(i+1); the extra e_0 is irrelevant.
            word=[0]+list(a)
            for r in range(1,min(4,length//2)+1):
                H=hankel(word,r)
                det=int(H.det())
                if not det:
                    continue
                rhs=fmpz_mat([[a[r+i]] for i in range(r)])
                cc=H.inv()*rhs
                c=[as_fraction(cc[j,0]) for j in range(r)]
                s=next((n for n in range(r,length-r)
                        if F(a[n+r])!=sum(c[j]*a[n+j] for j in range(r))),None)
                if s is None or 2*s+1>length:
                    continue
                delta=F(a[s+r])-sum(c[j]*a[s+j] for j in range(r))
                k=s+1-r
                rhsdet=(-1)**(k*(k-1)//2)*det*delta**k
                got=int(hankel(word,s+1).det())
                need(got==rhsdet, "normal-index jump determinant")
                checked+=1
    return checked


def words(length):
    fb=[1,0,0,0,0,1]
    while len(fb)<length:
        fb.append(fb[-6]^fb[-1])
    pseudo=[]
    state=123456789
    for _ in range(length):
        state=(1664525*state+1013904223)%(2**32)
        pseudo.append((state>>31)&1)
    sqrt_bits=isqrt(2 << (2*length))-(1 << length)
    sqrt_two=[(sqrt_bits >> (length-1-j)) & 1 for j in range(length)]
    return {"thue_morse":[j.bit_count()%2 for j in range(length)],
            "sqrt_two_fractional_bits":sqrt_two,
            "feedback6":fb[:length],"lcg_high_bit":pseudo,
            "late_one":[0]*(length-1)+[1]}


def run():
    data={"normal_index_checks":normal_index_checks(),"banks":[],"certificates":[]}
    length=320
    tapes=words(length)
    v=1
    control=[]
    for _ in range(length):
        e=(-3*v)%2
        control.append(e)
        v=(3*v+e)//2
    tapes["positive_three_halves"]=control
    for name,word in tapes.items():
        params_list=[(9,8,0),(2187,2048,0),(243,128,106),(25,8,12)]
        if name=="positive_three_halves":
            params_list=[(3,2,0)]
        sources={param: (1 if name=="positive_three_halves" else original(word,*param))
                 for param in params_list}
        for params,source in sources.items():
            replay(source,word,*params)
            native(source,word,*params)
        for m in (1,2,3,4,6,8,12,16,24):
            for k in sorted({m,2*m}):
                A=hankel(word,m,k)
                inv=right_inverse(A)
                if inv is None:
                    data["banks"].append({"tape":name,"m":m,"k":k,"rank":int(A.rank())})
                    continue
                C,B,G=inv
                data["banks"].append({"tape":name,"m":m,"k":k,"rank":m,
                                      "C":C,"G":G,"B":B})
                for params,source in sources.items():
                    record=certificate(word,source,params,m,k,C,B,G)
                    record.update(tape=name,params=params)
                    data["certificates"].append(record)
    return data
