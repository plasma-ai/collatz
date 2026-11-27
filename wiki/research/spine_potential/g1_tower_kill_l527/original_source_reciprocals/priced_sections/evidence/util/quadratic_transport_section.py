"""Exact reset transport and original-source norm-two closure tests."""
from fractions import Fraction as F
from math import gcd,lcm
from pathlib import Path

OUTPUT=Path(__file__).resolve().parents[1]/'output'
OUTPUT.mkdir(exist_ok=True)
import json
import sys

ROOT=next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
sys.path.insert(0,str(ROOT/'wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/full_word_contact/evidence'))
from util.contact import word,data

checks=0


def require(ok,why):
    global checks
    checks+=1
    if not ok:raise AssertionError(why)


def mul(x,y):return (x[0]*y[0]-2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def conjugate(x):return (x[0],-x[1])
def field_norm(x):return x[0]*x[0]+2*x[1]*x[1]


def polynomial(a,b,Q,u,v,w):
    A=u*u+2*w*w
    return (A*b*b+2*u*v*b*Q+v*v*Q*Q,
            2*a*(A*b+u*v*Q),A*a*a)


def primitive(poly):
    c=gcd(*poly)
    return tuple(x//c for x in poly),c


def normalize(alpha,beta):
    # Multiplication by conjugate(beta) makes the Q coefficient real.
    u,w=mul(alpha,conjugate(beta));v=field_norm(beta)
    require(v>0,'nonzero constant-coordinate coefficient')
    L=lcm(u.denominator,v.denominator,w.denominator)
    return tuple(int(x*L) for x in (u,v,w)),F(L*L)*v


def control_transport():
    a,b,Q,M=3,1,4,1
    R,lam=3,4
    original=polynomial(a,b,Q,1,1,1)
    alpha=(F(1,R),F(1,R))
    beta=((F(1)-alpha[0])/lam,-alpha[1]/lam)
    weights,scale=normalize(alpha,beta)
    new=polynomial(R*a,R*b+Q,lam*Q,*weights)
    require(weights==(0,1,2) and scale==24,'transport leaves the two-weight subfamily')
    require(tuple(F(x)/scale for x in new)==original,'full reset polynomial identity')
    require(primitive(original)[0]==primitive(new)[0]==(9,14,9),'complete contents preserve original polynomial')
    require(sum(primitive(new)[0])==32,'inhabited cycle keeps gain zero')
    return dict(weights=weights,scale=str(scale),primitive=primitive(new)[0])


def source_section(a,b,Q,M,T):
    modulus=2**T;p,r=divmod(modulus,M)
    # G=(pX+r)^2+2(X-M)^2, strictly positive and G(M)=2^(2T).
    G=(r*r+2*M*M,2*p*r-4*M,p*p+2)
    require(sum(c*M**j for j,c in enumerate(G))==modulus*modulus,'exact original power-of-two value')
    g,c=primitive(G)
    require(c & (c-1)==0,'entire content is binary')
    H=sum(map(abs,G));E=F(modulus*modulus,H)
    require(E<=M*M,'degree-two integer ceiling')
    upper=(F(modulus,M)+M)**2+2*(M+1)**2
    require(H<=upper and E>=F(modulus*modulus)/upper,'quantitative approach to the same ceiling')
    alpha=(F(p,a),F(1,a))
    beta=(F(r*a-p*b,a*Q),F(-b-a*M,a*Q))
    weights,scale=normalize(alpha,beta)
    lifted=polynomial(a,b,Q,*weights)
    require(tuple(F(x)/scale for x in lifted)==G,'full original-prefix norm-two representation')
    require(primitive(lifted)[0]==g,'all rational clearing and full primitive content cancel exactly')
    require(lifted[0]>0 and lifted[2]>0 and 4*lifted[0]*lifted[2]-lifted[1]**2>0,
            'strict real positivity after full clearing')
    return dict(M=str(M),T=T,ratio=str(E),relative_ratio=str(E/(M*M)),
                raw_norm_bits=H.bit_length(),weights_bits=max(abs(x).bit_length() for x in weights),
                content_bits=c.bit_length())


def main():
    transport=control_transport();rows=[]
    for M in (1,7,27,101):
        for extra in (4,12,40):
            rows.append(source_section(27,23,16,M,2*M.bit_length()+extra))
    for name in ('ramp','thue','irregular'):
        ds,gaps=word(name,20);f=data(ds,gaps);i=8
        a=3**f['S'][i];b=f['B'][i];Q=2**f['N'][i]*f['C'][i]
        row=source_section(a,b,Q,f['M'],2*f['M'].bit_length()+12)
        row['name']=name;rows.append(row)
    out=dict(checks=checks,transport=transport,rows=rows)
    (OUTPUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
    print('PASS',checks,'exact reset and full-source section checks',flush=True)
    print('The unrestricted norm-two closure has source-only supremum M^2; no H1 supplier.',flush=True)


if __name__=='__main__':main()
