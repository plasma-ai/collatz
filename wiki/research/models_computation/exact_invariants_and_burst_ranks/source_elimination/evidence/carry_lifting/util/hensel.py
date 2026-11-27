"""Construct source-dependent complete divisibility; test its price separately."""
from pathlib import Path
import json

f=json.loads((Path(__file__).resolve().parents[2] / 'late_boundary/assets/fixed_source.json').read_text())
N=f['N0']+f['P']*f['j']
D,C0=f['D'],f['C0']

def need(ok, label):
    if not ok:
        raise ValueError(label)

def lift(n_exp,q,r,c,s):
    # q is an actual initial O count; b0 solves the first entire divisor.
    prec=q+r+s+2
    raw=(4*(pow(2,n_exp,3**prec)-1)) % 3**prec
    need(raw%3**q==0,'first O run')
    h1=(2**q*raw//3**q) % 3**(prec-q)
    M=2*3**(r-1)
    roots=[b for b in range(M) if (pow(2,b,3**r)*(h1-1)+1)%3**r==0]
    need(len(roots)==1,'unique first exponent class')
    b0=roots[0]
    def h3(t,k):
        modulus=3**(r+k)
        num=(pow(2,b0+M*t,modulus)*(h1-1)+1)%modulus
        need(num%3**r==0,'retained first full divisor')
        return (2**r*(num//3**r)) % 3**k
    t=0;digits=[]
    for k in range(s):
        mod=3**(k+1)
        target=(1-pow(pow(2,c,mod),-1,mod))%mod
        options=[d for d in range(3) if h3(t+d*3**k,k+1)==target]
        need(len(options)==1,'one native lift digit')
        digits.append(options[0]);t+=options[0]*3**k
    # Select the least representative having exactly s final O steps.
    candidates=[]
    for d in range(3):
        tt=t+d*3**s;b=b0+M*tt
        h4=(2**c*(h3(tt,s+1)-1)+1)%3**(s+1)
        need(h4%3**s==0,'complete second divisor')
        if b>=1 and h4:
            candidates.append((b,tt,h4//3**s))
    need(candidates,'canonical final O endpoint')
    b,t,unit=min(candidates)
    p=q+r+s;E=b+c
    if E>=p:
        # All-O-then-all-E reordering gives Q>2^(N+1+E-alpha*p).
        # This is >2^N>R when E>=p, independently of enormous b.
        need(n_exp>=2*p+10,'half-leading-term lower bound')
        price='fails: all-word lower bound, E>=O'
    else:
        u=2**(p+E);den=3**p
        bias=2**(r+c+s)*(2**b-1)*3**q+2**s*(2**c-1)*3**(q+r)
        L=den*2**36-4*D*u
        K=den*(D-C0)+D*(4*u+bias)
        need(n_exp>abs(K).bit_length()+1,'complete original price sign')
        price='pays' if L>0 or (L==0 and K>0) else 'fails: exact L,K sign'
    return {'q':q,'r':r,'c':c,'s':s,'b0':b0,'period':M,'lift_digits':digits,
            'least_canonical_t':t,'b':b,'O':p,'E':E,'final_ternary_unit':unit,'price':price}

def run_checks():
    out=[lift(N,3,2,1,s) for s in [1,2,4,8,12,20]]
    # A literal ordinary witness independently checks the lift interface.
    # Only admission, not the original-price formula, is used for this N.
    n_exp=54;q=3;r=2;c=1;s=2
    modulus=3**(q+r+s+3)
    raw=(4*(pow(2,n_exp,modulus)-1))%modulus
    h1mod=2**q*raw//3**q
    literal=[]
    for b in range(1,55):
        H0=4*(2**n_exp-1)
        H1=2**q*H0//3**q
        H2=2**b*(H1-1)+1
        if H2%3**r:
            continue
        H3=2**r*H2//3**r
        H4=2**c*(H3-1)+1
        if H4%3**s or H4%3**(s+1)==0:
            continue
        Q=2**s*H4//3**s
        need(Q>0 and Q%2==0 and Q%3!=0,'literal canonical endpoint')
        x=Q-1
        for z in ('O'*q+'E'*b+'O'*r+'E'*c+'O'*s)[::-1]:
            need((x%2==1)==(z=='O'),'literal native chronological replay')
            x=(3*x+1)//2 if z=='O' else x//2
        need(x==H0-1,'literal complete merger')
        literal.append({'N':n_exp,'q':q,'b':b,'r':r,'c':c,'s':s,'Q':Q,'meeting':H0-1})
    need(literal,'inhabited literal guard')
    result={'fixed_source_lifts':out,'literal_lifts':literal,
            'scope':'Exact full divisibility and canonical ordinary donors; all tested fixed-source lifts fail unchanged original price.'}
    return result
