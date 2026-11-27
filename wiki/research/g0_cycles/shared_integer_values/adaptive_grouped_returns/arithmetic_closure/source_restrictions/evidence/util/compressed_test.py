"""A large complete R_B word tested through exact compressed affine rows.

Its padding word is (3,5,4,0), then s threes, then r zeroes. No long
physical value array or full rectangle census is constructed.
"""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path
REPO = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').exists())
BASE = Path(__file__).resolve().parents[1]
OUT = BASE/'output'
OUT.mkdir(exist_ok=True)
MATCHED = REPO/'wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/evidence'
import gmpy2 as gp

parser=argparse.ArgumentParser()
parser.add_argument('--r',type=int,default=1093595)
parser.add_argument('--s',type=int,default=19163808)
parser.add_argument('--stem',default='compressed_test')
args=parser.parse_args()
r,s=args.r,args.s
head=(3,5,4,0)
M=6718442632655
N=4+r+s
k=28+4*r+7*s
e=44+8*r+11*s


def need(ok,label):
    if not ok:
        raise ArithmeticError(label)


def compose(f,g,mod):
    # f after g
    return ((f[0]*g[0])%mod,(f[0]*g[1]+f[1])%mod)


def power(f,n,mod):
    z=(1,0)
    while n:
        if n&1:z=compose(f,z,mod)
        f=compose(f,f,mod)
        n//=2
    return z


def full_mod(mod):
    def p(a):
        inv=pow(2**(a+8),-1,mod)
        return (3**(a+4)*inv%mod,(3**(a+4)+2**(a+1))*inv%mod)
    z=(1,0)
    for a in head:z=compose(p(a),z,mod)
    z=compose(power(p(3),s,mod),z,mod)
    z=compose(power(p(0),r,mod),z,mod)
    two=pow(2,e,mod)
    return two*(1-z[0])%mod,two*z[1]%mod


need(N%2==1,'odd number of returns')
dd,cc=full_mod(43**2)
need(dd%43==0 and dd!=0,'exact v43(D)=1')
need((cc+dd)%43==0 and (cc+dd)%(43**2)!=0,'exact v43(G)=0')
print('counts',N,k,e,'missing43 passed',flush=True)

# The full first four returns on both sheets are short and exact.
es=[];matches=[]
for block,a in enumerate(head):
    es += [1]*a+([3,1,2,1] if block%2==0 else [1,2,1,5])
    maps=[(F(2),F(1))]*(a+1)+[(F(8),F(1)),(F(4),F(-1)),(F(8),F(-3))]
    if block%2:maps=[(1/u,-v/u) for u,v in maps]
    matches+=maps
matches.append((F(2),F(1)))
xs=[M];prefix=[(1,1,0)]
for f in es:
    p,t,c=prefix[-1]
    prefix.append((3*p,t*2**f,3*c+t))
    num=3*xs[-1]+1
    need(num%2**(f+1)==2**f,'exact forward physical prefix')
    xs.append(num>>f)
need(min(xs)==M,'forward physical minimum')
opposite=[u*x+v for x,(u,v) in zip(xs,matches)]
need(all(y.denominator==1 and y%2==1 for y in opposite),'matched endpoints all ordinary odd')
need(M%3==2 and opposite[0]%3==2,'both incoming mod-three rows')
opp_es=[]
for block,a in enumerate(head):
    opp_es += [1]*a+([1,2,1,5] if block%2==0 else [3,1,2,1])
for i,f in enumerate(opp_es):
    need(3*opposite[i]+1==2**f*opposite[i+1],'actual opposite physical prefix')
need(M%243==131 and xs[-1]==8736629850311,'canonical minimum input and fourth return')
need(3**4*((21233596468637+1)//2)+1==128*M,'specified ordinary preceding padding zero')
xnext=xs[-1]
deviation=None
for j,f in enumerate((1,1,1,3,1,2,1),len(es)+1):
    numerator=3*xnext+1
    actual=(numerator&-numerator).bit_length()-1
    if actual!=f:
        deviation=dict(step=j,input=xnext,expected=f,actual=actual)
        break
    xnext=numerator>>f
need(deviation is not None and deviation['step']==31,'ordinary prefix comparison is bounded')

# Exact big integers are used only once for closure and real-height guards.
# The two prescribed inputs use at most 501 million bits per power.
lo3=gp.mpz(3)**(4*r)
hi3=gp.mpz(3)**(7*s)
lo2=gp.mpz(1)<<(8*r)
hi2=gp.mpz(1)<<(11*s)
clo=83*(lo2-lo3)//175
chi=2203*(hi3-hi2)//139
CF=0;EF=0
for a in head:
    CF=3**(a+4)*CF+(3**(a+4)+2**(a+1))*2**EF
    EF+=a+8
P=lo3*hi3*3**28
T=gp.mpz(1)<<e
D=T-P
C=lo3*(hi3*CF+(chi<<44))+(clo<<(44+11*s))
need(D>0 and C>5*D,'positive source with canonical minimum above five')
need(3*D*M<k*T<3*D*2**44,'candidate below U and U below 2^44')
need(int(D%(43**2))==dd and int(C%(43**2))==cc,'compressed row agrees with modular composition')
floor_min=int(C//D)
need(C!=D*floor_min,'source is nonintegral')
need((C-D*M)%(1<<45)==0,'full-forcing clearing retains the same short prefix')
Ufloor=int((k*T)//(3*D))
jstar=next(j for j,(p,t,c) in enumerate(prefix) if 2*t*3*D>k*T)
mod=2*prefix[jstar][1]
rr=((prefix[jstar][1]-prefix[jstar][2])*pow(prefix[jstar][0],-1,mod))%mod
need(rr==M,'ordinary prefix collapse candidate is the supplied integer')
print('exact closure guards','jstar',jstar,'min floor',floor_min,'U floor',Ufloor,flush=True)

# Small-prime tests are exact divisibility tests on the full long cross paths.
primes=[]
for p in range(5,5000,2):
    if all(p%d for d in range(3,int(p**0.5)+1,2)):
        primes.append(p)
hits=[];q_factors=[]
for ell in primes:
    dm,cm=full_mod(ell)
    if dm==0 and cm!=0:q_factors.append(ell)
    Pm=pow(3,k,ell)
    Cfirst=(cm+pow(2,e-1,ell))%ell
    Csecond=(2*cm-Pm)%ell
    for j in range(1,jstar+1):
        p,t,c=prefix[j]
        S=t.bit_length()-1
        u,v=matches[j]
        tau=u.numerator.bit_length()-u.denominator.bit_length()
        Sp=S+1-tau
        cp=2*c+int((2**Sp)*v)-p
        power_rest=pow(3,k-j,ell)
        cross_rows=((e-1-S,(Cfirst-power_rest*c)*pow(t,-1,ell),
                     2*xs[0]+1-xs[j]),
                    (e+1-Sp,(Csecond-power_rest*cp)*pow(2**Sp,-1,ell),
                     xs[0]-int(opposite[j])))
        for edge,(se,con,diff) in zip((2,4),cross_rows):
            if (pow(2,se,ell)-power_rest)%ell==0 and con%ell==0 and diff%ell:
                # Clearing by D retains all forcing terms and must survive.
                xi=cm
                xj=(p*cm+c*dm)*pow(t,-1,ell)%ell
                o0=(2*xi+dm)%ell
                oj=(u.numerator*xj*pow(u.denominator,-1,ell)+
                    v.numerator*dm*pow(v.denominator,-1,ell))%ell
                cleared_diff=(o0-xj) if edge==2 else (xi-oj)
                need(cleared_diff%ell==0,'full-forcing D-clearing survives each actual cross divisor')
                hits.append(dict(j=j,edge=edge,prime=ell,difference=diff,
                                 candidate_remainder=diff%ell,D_mod_p=dm,C_mod_p=cm,
                                 cleared_survives=True))
out=dict(word=dict(head=list(head),threes=s,zeroes=r),N=N,k=k,e=e,
         candidate=M,jstar=jstar,U_floor=Ufloor,minimum_floor=floor_min,
         D_bits=D.bit_length(),C_bits=C.bit_length(),v43D=1,v43G=0,q_gt_one=True,
         first_four_both_sheets_ordinary=True,prime_bound=5000,
         first_forward_deviation=deviation,
         q_prime_factors=q_factors,cross_divisor_hits=hits,
         primitive_marker='unique physical one-run of length seven')
(OUT/(args.stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2),flush=True)
