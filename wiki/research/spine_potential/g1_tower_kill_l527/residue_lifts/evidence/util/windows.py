"""Exact terminating windows, stabilization, and four-phase theta identities."""
from fractions import Fraction

from .core import formal, require
from .packets import val2


def trajectory(n):
    out=[]
    while n != 1:
        require(len(out)<10000, 'unexpectedly long constructed trajectory')
        out.append(n)
        n=(3*n+1)//2 if n%2 else n//2
    out.extend([1,2,1,2,1,2])
    return out


def carry(word):
    C=O=0
    for t,b in enumerate(word):
        if b:
            C=3*C+(1 << t)
            O+=1
    return O,C


def convergent_lift(word):
    N=len(word)
    O,C=carry(word)
    require(O>0 and word[-1]==1, 'end at a run exit')
    modulus=3**O
    # Small first tests only.  The owning claim proves existence for every O.
    for k in range(1,6*modulus+1):
        num=(1 << (N+k))-C
        if num>0 and num % modulus==0:
            x=num//modulus
            if x%3:
                orbit=trajectory(x)
                require([a%2 for a in orbit[:N]]==word,'parity realization')
                require(orbit[N]==1 << k,'power-of-two exit')
                return x,k,orbit
    raise RuntimeError('no terminating lift found')


def prepend_until(x, d, deficit):
    target=x
    total=0
    count=0
    # Exact modulus test, stronger than a floating logarithmic estimate.
    while True:
        if count:
            M=(x+1)//2
            T=total+d-1
            if T-M.bit_length()>=deficit:
                break
        for g in range(1,7):
            if ((1 << (g+1))*x-1)%3==0:
                xp=(((1 << (g+1))*x)-1)//3
                if xp%3:
                    require(val2(xp+1)==1,'backward depth one')
                    require((3*xp+1)//2 == (1 << g)*x,'backward reset')
                    x=xp
                    total+=g+1
                    count+=1
                    break
        else:
            raise RuntimeError('backward step unavailable')
    orbit=trajectory(x)
    require(orbit[total]==target,'embedded window starts at recorded index')
    require(M < 1 << T,'residue already stabilized')
    return x, total, count, T-M.bit_length(), orbit


def pd_data(orbit):
    depths=[val2(x+1) for x in orbit]
    scores=[3*d-2*t for t,d in enumerate(depths)]
    suffix=[0]*len(orbit)
    best=-(10**9)
    for t in range(len(orbit)-1,-1,-1):
        best=max(best,scores[t])
        suffix[t]=best
    return depths,[v==suffix[t] for t,v in enumerate(scores)],suffix


def windows():
    out=[]
    for depths in ([1,2],[1,2,2],[2,3,3]):
        word=[]
        starts=[]
        for j,d in enumerate(depths):
            starts.append(len(word))
            word += [1]*d
            if j+1<len(depths):
                word.append(0)
        x,k,orbit=convergent_lift(word)
        ds,flags,scores=pd_data(orbit)
        require(all(flags[t] for t in starts),'all prescribed peaks pd')
        newx,offset,count,deficit,orb2=prepend_until(x,depths[0],25)
        ds2,flags2,scores2=pd_data(orb2)
        require(ds2[offset:offset+len(word)]==ds[:len(word)],'depth labels')
        require(flags2[offset:offset+len(word)]==flags[:len(word)],'pd labels')
        require(all(scores2[offset+t]+2*offset==scores[t]
                    for t in range(len(word))), 'exact D3 labels')
        # Verify bank residues at every anchor of the embedded word.
        original_M=(newx+1)//2
        A=B=E=0
        for t in range(offset+len(word)):
            b=orb2[t]%2
            if b:
                E=3*E+(1 << t)
                A+=1
            B+=1
            r=(-E*pow(3**A,-1,1 << B))%(1 << B)
            if B>newx.bit_length():
                require(r==newx, 'stable original seed residue')
        out.append(dict(depths=depths, gap=1, terminating_seed=x,
                        terminal_halvings=k, backward_blocks=count,
                        new_seed_bits=newx.bit_length(),
                        window_time=offset, bank_deficit=deficit,
                        window_pd_depths=[ds[t] for t in range(len(word)) if flags[t]]))
    # Least prefix realizer need not preserve infinite-future pd annotations.
    nine=trajectory(9)
    ds,flags,_=pd_data(nine)
    require(nine[:3]==[9,14,7] and ds[2]==3 and not flags[0], 'least-lift counterexample')
    out.append(dict(least_prefix_counterexample=dict(bank=5,seed=9,
                    prescribed_depths=[1,2],gap=1,actual_next_depth=3,
                    initial_pd=False)))
    return out


def theta(X,Y,n,signed=False):
    return sum(((-1)**(j.bit_count()%2) if signed else 1)*X**(j*j)*Y**j
               for j in range(n))


def mahler_family():
    # These are exact finite versions of the two-map functional equations.
    X,Y=Fraction(2,9),Fraction(3,5)
    for signed in (False,True):
        for n in (1,2,5,12):
            rhs=theta(X**4,Y**2,n,signed)
            rhs+=(-1 if signed else 1)*X*Y*theta(X**4,X**4*Y**2,n,signed)
            require(theta(X,Y,2*n,signed)==rhs, 'theta even/odd equation')
    n=8
    tape=formal('tm_ramp',4*n+1)
    S=[0]
    for d,_ in tape:
        S.append(S[-1]+d)
    for j in range(n):
        tm=j.bit_count()%2
        require(S[4*j]==12*j*j+5*j,'phase zero')
        require(S[4*j+1]==12*j*j+11*j+2,'phase one')
        require(S[4*j+2]==12*j*j+17*j+5+tm,'phase two')
        require(S[4*j+3]==12*j*j+23*j+10+tm,'phase three')
    x=Fraction(2,3)
    K=sum(2**j*x**S[j] for j in range(4*n))
    X=x**12
    def Q(e):
        return theta(X,16*x**e,n)
    def R(e):
        return theta(X,16*x**e,n,True)
    predicted=(Q(5)+2*x*x*Q(11)
               +4*x**5*((1+x)*Q(17)+(1-x)*R(17))/2
               +8*x**10*((1+x)*Q(23)+(1-x)*R(23))/2)
    require(K==predicted,'four-phase theta decomposition')
    # Dyadic original-bank identity, retaining the finite terminal term.
    rho=sum(-Fraction(1 << sum(tape[i][1]+tape[i+1][0] for i in range(j)),
                      3**S[j+1]) for j in range(4*n-1))
    require(rho==(1-K)/8,'strict-TM bank specialization')
    return dict(phase_checks=4*n, rational_theta_checks=8,
                bank_identity_terms=4*n-1,
                no_irrationality_asserted=True)


def run():
    out=dict(windows=windows(),multivariate=mahler_family())
    return out
