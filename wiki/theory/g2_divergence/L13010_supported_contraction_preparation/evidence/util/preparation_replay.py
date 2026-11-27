"""Independent ratio-only replay of the supported variable preparation.

No bank, saved price, saved original or success count is consumed. Input is
the fixed ordinary source, root and explicit exchange ratios/cuts below.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json

OUT=Path(__file__).resolve().parents[1]/'output'
N=59718906902231428199135911
A0,B0=133734320049626216811,308396621495008988467
TERMINAL=124
SPEC=[
    (71,8388603,8388608),
    (104,1487503360,1487503359),
    (105,524288,531441),
    (106,32805,32768),
    (107,79766443076872509863360,79766443076872509863361),
    (108,1,1487503360),
    (109,31381059609,25),
    (110,33480783,33554432),
    (111,1,43046721),
    (112,36315136,1),
    *[(t,524288,531441) for t in range(113,120)],
    (120,2541865828329,2542620639232),
    (121,10460594176,10460353203),
    (122,240973,10460594176),
    (123,10460594176,240973),
]


def require(ok,msg):
    if not ok:raise RuntimeError(msg)


def non6(x):
    x=abs(x);require(x>0,'nonzero non6 argument')
    for p in (2,3):
        while x%p==0:x//=p
    return x


def strip(x,b):
    while (g:=gcd(x,b))>1:x//=g
    return x


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    xs,ss,cs=[N],[0],[0]
    for t in range(149):
        x=xs[-1];bit=x%2
        xs.append((3*x+1)//2 if bit else x//2)
        ss.append(ss[-1]+bit)
        cs.append(3*cs[-1]+2**t if bit else cs[-1])
        require(2**(t+1)*xs[-1]==3**ss[-1]*N+cs[-1],'actual prefix identity')
    require(next(t for t,x in enumerate(xs) if x<N)==149,'unchanged first descent')
    q0=F(A0*N+B0,A0);U0=non6(q0.numerator);V0=non6(q0.denominator)
    require(q0==F(xs[60]-xs[56])/(F(3**ss[60],2**60)-F(3**ss[56],2**56)),
            'unchanged root from an actual return difference')

    def cover(value,t,den=False):
        z=non6(value);out=[]
        for label,b in [('initial numerator',U0)]+([('initial denominator',V0)] if den else []):
            before=z;z=strip(z,b)
            if before!=z:out.append(dict(source=label,removed=str(before//z)))
        for j in range(1,t+1):
            for i in range(j):
                if z==1:return out
                d=abs(xs[j]-xs[i])
                if d==0:continue
                before=z;z=strip(z,d)
                if before!=z:out.append(dict(i=i,j=j,removed=str(before//z),difference=str(d)))
        require(z==1,'causal support exhausted')
        return out

    def local(q,t):
        # Derive the transported primitive row from (A,B), not q*P.
        A=q.denominator;B=q.numerator-A*N
        a,b=2**t*A,3**ss[t]*B-A*cs[t]
        g=gcd(a,b);a//=g;b//=g
        numer=a*xs[t]+b
        require(gcd(a,b)==gcd(a,numer)==1,'primitive local row')
        y=F(numer,a)
        require(y==q*F(3**ss[t],2**t),'independent value dictionary')
        require(0<y<=2*xs[t] and a*a<=xs[t]**3,'complete body')
        return a,numer

    q=q0;rows=[]
    for k,(t,top,bottom) in enumerate(SPEC):
        deadline=SPEC[k+1][0] if k+1<len(SPEC) else TERMINAL
        r=q*F(top,bottom);a,numer=local(q,t);ap,numerp=local(r,t)
        local(q/2,t);terminal,_=local(r,deadline)
        g=gcd(ap*numer,a*numerp)
        triple=(ap*numer//g,-a*numerp//g,(a*numerp-ap*numer)//g)
        require(sum(triple)==0 and all(triple),'nondegenerate primitive comparison')
        require(gcd(gcd(abs(triple[0]),abs(triple[1])),abs(triple[2]))==1,'triple primitive')
        J=F(g,a*ap)
        for v in triple:J*=non6(v)
        require(4*J<xs[t] and J**16<=xs[t]**15,'complete price')
        require(2*max(F(numer,a),F(numerp,ap))>=xs[t],'large member')
        R,S=(r/q).as_integer_ratio()
        require(non6(q.numerator)%non6(S)==0,'actual incoming divisor')
        require(non6(q.denominator)%non6(r.denominator)==0,'denominator cancellation')
        lam=2*(1-r/q)
        require(r==q+lam*(q/2-q),'supported affine construction')
        covers=dict(output=cover(r.numerator,t),coefficient_numerator=cover(lam.numerator,t),
                    coefficient_denominator=cover(lam.denominator,t,True))
        rows.append(dict(t=t,deadline=deadline,ratio=str(r/q),q_in=str(q),q_out=str(r),
                         triple=list(map(str,triple)),Jstar=str(J),leadings=[a,ap],
                         terminal_leading=terminal,covers=covers,
                         q_out_over_q0=str(r/q0),output_core=str(non6(r.numerator))))
        q=r
    require(int(rows[-2]['output_core'])%(73*3301)==0,'joint recovery divisor acquired')
    require(int(rows[-3]['output_core'])%43==0,'43 first interface acquired')
    require(rows[-1]['q_out']==rows[-3]['q_out'],'complement and recovery repeat explicit')
    qb=F(rows[1]['q_out']);qf=F(rows[-1]['q_out'])
    R,S=(qf/qb).as_integer_ratio();factor=F(non6(R*S*(R-S)),S)
    direct=[qb*F(3**ss[t],2**t)*factor/xs[t] for t in range(105,149)]
    require(all(r>1 for r in direct),'direct composition fails every declared cut')
    result=dict(source=str(N),initial=[A0,B0],first_payment=71,terminal=TERMINAL,
                edges=len(rows),distinct_originals=len({str(q0)}|{r['q_out'] for r in rows}),
                direct_ratio=str(qf/qb),direct_price_factor=str(factor),
                minimum_direct_J_over_X=str(min(direct)),direct_cuts=[105,148],
                rows=rows,standing='Exact author replay; finite convergent source; not AF.')
    (OUT/'replay_preparation.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='rows'},indent=2))


if __name__=='__main__':main()
