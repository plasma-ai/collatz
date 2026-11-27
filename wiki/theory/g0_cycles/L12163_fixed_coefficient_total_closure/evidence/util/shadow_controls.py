"""Exact local counterexamples and an exhaustive small inverse tree."""
from fractions import Fraction as F

from shadow import f,rho,delta
from inverse_type import minus_one

M=3**21
G=1004872583


from support import need


def bounded_tree(cap=5):
    """All odd corrections in 3^-21 Z with first-hit excess <=cap."""
    terminals=[]
    for n in range(-1,-2**cap-1,-2):
        ob=minus_one(n,1,cap)
        if ob:
            terminals.append((n,ob[1]-ob[0]))
    powers=[3**d for d in range(21)]
    numerators=set()
    def visit(depth,remaining,a):
        if depth==21:
            numerators.add(a)
            return
        for e in range(remaining+1):
            visit(depth+1,remaining-e,2**(e+1)*a-powers[depth])
    for n,e in terminals:
        visit(0,cap-e,n)
    pairs=sorted(a for a in numerators if a+6*M in numerators)
    slope_pairs=[]
    for a in pairs:
        H,rem=divmod(27781*M-251*a,16)
        if not rem and H>0 and H%4==2:
            slope_pairs.append((a,H))
    for a in numerators:
        need(minus_one(a,M,cap) is not None,'False inverse-tree state')
    for v in range(1,10):
        ceiling=5 if v<=2 else 6 if v<=4 else 9
        for E in range(ceiling+1,15):
            n=22+E-v
            lower=F(2**(v-1)*(2*3**(n-1)-2**(n+1)),G)
            upper=F(27781,16)+F(251*(2**(E+1)+1),48)
            need(lower>upper,'Slope comparison')
    for v,r in ((1,4),(2,5),(3,7),(4,6)):
        ceiling=5 if v<=2 else 6
        need(1+6*F(3,2)**r>F(2**(ceiling+1)+1,3),'Anchor ones-run obstruction')
    return dict(terminals=terminals,states=len(numerators),pairs=pairs,slope_pairs=slope_pairs)


def high_valuation():
    H=2**40*3**20
    Y=(16*2**40-251*65537)//3
    expected=F(-16077961331,3)
    need(delta(H,Y)==F(-65537,3),'Initial high valuation correction')
    for l in (0,1,5,10,100):
        res=f(H,Y,l)
        need(res is not None,'Missing high valuation block')
        Yp,w=res
        need(w==[16]+[1]*(20+l),'Wrong forced high valuation word')
        need(delta(H,Yp)==expected,'High valuation correction identity')
    return dict(H=H,Y=Y,Yp=Yp,delta=str(delta(H,Y)),next_delta=str(expected))


def negative_valuation():
    n,B,l=26,41,5
    prefix=[14]+[1]*23
    words=[prefix+[1,3],prefix+[2,2]]
    mod=2**(B+1)
    roots=[((2**B-rho(w))*pow(3,-n,mod))%mod for w in words]
    need((roots[0]-roots[1])%2**(B-4)==0,'Common source cylinder')
    d=(roots[0]+2*G*pow(3,-n,2**(B-4)))%2**(B-4)
    inv_res=16*pow(251,-1,M)%M
    xs=[]
    for x,w in zip(roots,words):
        xr=(d+inv_res*pow(16,-1,M))%M
        x+=mod*((xr-x)*pow(mod,-1,M)%M)
        if x<=d:
            x+=mod*M
        N=16*(x-d)
        Np,rem=divmod(3**n*N+2**l*G,2**B)
        need(rem==0 and Np>0,'Ordinary source block')
        need(N%M==inv_res and Np%M==inv_res,'Both inverse residues')
        need((N&-N)==2**l,'Source exact valuation')
        z=x
        for e in w:
            t=3*z+1
            need((t&-t)==2**e,'Target exact exponent')
            z=t//2**e
        dp=F(z)-F(Np,16)
        need(2**B*F(z)==3**n*F(x)+rho(w),'Target block identity')
        xs.append(dict(x=x,N=N,Np=Np,z_next=z,delta_next=str(dp),word=w))
    need(xs[0]['delta_next']!=xs[1]['delta_next'],'Distinct correction images')
    return dict(gamma='1/16',delta=d,label=l,examples=xs)
