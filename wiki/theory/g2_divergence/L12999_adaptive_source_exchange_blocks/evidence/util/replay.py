"""Replay original-row inputs using independent primitive transport arithmetic."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json

ASSETS=Path(__file__).resolve().parents[1]/'assets'
SOURCE=59718906902231428199135911
INITIAL=[133734320049626216811,308396621495008988467]


def need(ok,message):
    if not ok:
        raise ArithmeticError(message)


def val(p,z):
    z=abs(z)
    need(z>0,'valuation is defined')
    k=0
    while z%p==0:
        z//=p
        k+=1
    return k


def core(z):
    z=abs(z)
    need(z>0,'nonzero core')
    return z//(2**val(2,z)*3**val(3,z))


def orbit(n):
    rows=[]
    x,s,C=n,0,0
    for t in range(100000):
        need(2**t*x==3**s*n+C,'actual positive affine prefix')
        rows.append((x,s,C))
        if x==1:
            return rows
        if x%2:
            x=(3*x+1)//2
            C=3*C+2**t
            s+=1
        else:
            x//=2
    raise ArithmeticError('ordinary control did not reach1 within declared cap')


def q_of(row):
    A,B=row
    need(A>0 and gcd(A,B)==1 and A*SOURCE+B>0,'positive primitive original')
    return F(A*SOURCE+B,A)


def local(original,t,history):
    A,B=original
    X,s,C=history[t]
    aa,bb=2**t*A,3**s*B-A*C
    g=gcd(aa,bb)
    a,b=aa//g,bb//g
    y=F(a*X+b,a)
    need(y==F(3**s,2**t)*q_of(original),'transported value dictionary')
    need(gcd(a,b)==1 and y.denominator==a,'complete leading coefficient')
    return a,b,y


def body(original,t,history):
    a,b,y=local(original,t,history)
    X=history[t][0]
    need(a*a<=X**3 and 0<y<=2*X,'current or terminal complete body')
    return a,b,y


def primitive_price(first,second,t,history):
    a,b,y=local(first,t,history)
    c,e,yp=local(second,t,history)
    X=history[t][0]
    N,NN=a*X+b,c*X+e
    g=gcd(c*N,a*NN)
    tri=(c*N//g,-a*NN//g,(a*NN-c*N)//g)
    need(sum(tri)==0 and all(tri) and gcd(gcd(*tri[:2]),tri[2])==1,
         'nondegenerate primitive comparison')
    CS=core(tri[0])*core(tri[1])*core(tri[2])
    J=F(CS*g,a*c)
    R,S=(yp/y).as_integer_ratio()
    need(J==y/S*core(R)*core(S)*core(R-S),'independent primitive price agrees')
    return J,tuple(sorted(map(abs,tri)))


def supported(z,t,history,U0):
    z=core(z)
    while (g:=gcd(z,U0))>1:
        z//=g
    for j in range(1,t+1):
        for i in range(j):
            difference=history[j][0]-history[i][0]
            need(difference!=0,'available pair difference is nonzero')
            while (g:=gcd(z,difference))>1:
                z//=g
        if z==1:
            return True
    return z==1


def replay(name,history):
    data=json.loads((ASSETS/(name+'.json')).read_text())
    need(data['source']==SOURCE and data['initial']==INITIAL and data['initial_payment']==71,
         'same source, initial original and payment')
    originals=data['originals']
    qs=list(map(q_of,originals))
    q0=F(INITIAL[0]*SOURCE+INITIAL[1],INITIAL[0])
    qA=q0*F(8388603,8388608)
    qB=qA*F(1487503360,1487503359)
    if name=='adaptive_witness':
        z=qB*F(37,32805)
        r=513*z
        w=r*F(33554432,33480783)
        expect=[q0,qA,qB,z,r,w]
        cuts=[71,104,109,143,144]
        terminal=145
        S0s=[1,311,5,1,7]
        shortcut=(3,5,[143,144])
    else:
        h=48 if name.endswith('_48') else 16
        qC=qB*F(3**h-1,3**h)
        qD=qC*F(59090754911338496,59090754911164263)
        expect=[q0,qA,qB,qC,qD]
        cuts=[71,104,107,148]
        terminal=149
        S0s=[1,311,1,287]
        shortcut=(2,4,[107,148])
        need(core(qB.numerator)%41!=0 and core(qC.numerator)%287==0,
             'new41 enters before consumption of287')
        need(val(7,qB.numerator)==1 and val(7,qD.numerator)==(1 if h==48 else 0),
             'factor7 depletion or replenishment')
        mu=qD/qB
        need(abs(mu-1)<F(3,10**8) and ((mu>1) if h==48 else (mu<1)),
             'two signs of controlled real multiplier')
        need([val(2,mu.numerator)-val(2,mu.denominator),
              val(3,mu.numerator)-val(3,mu.denominator)]==[37,-h-30],
             'native reset direction')
    need(qs==expect and len(qs)==len(set(qs)),'exact fresh original list')
    need(len(data['edges'])==len(cuts),'complete edge input domain')
    U0=core(q0.numerator)
    triples=[]
    result=[]
    for k,t in enumerate(cuts):
        end=cuts[k+1] if k+1<len(cuts) else terminal
        record=data['edges'][k]
        need(record['t']==t and record['terminal']==end and t<end,'exact selected cuts')
        a,b,y=body(originals[k],t,history)
        c,e,yp=body(originals[k+1],t,history)
        X=history[t][0]
        need(2*max(y,yp)>=X,'complete large-value condition')
        if name!='adaptive_witness':
            need(2*min(y,yp)>=X,'both provision endpoints are large')
        aux=qs[k]/2
        auxrow=[aux.denominator,aux.numerator-SOURCE*aux.denominator]
        body(auxrow,t,history)
        J,tri=primitive_price(originals[k],originals[k+1],t,history)
        need(4*J<X and J**16<=X**15,'complete primitive prices')
        next_a,_,_=body(originals[k+1],end,history)
        R,S=(qs[k+1]/qs[k]).as_integer_ratio()
        lam=2*(1-F(R,S))
        need(qs[k+1]==qs[k]+lam*(qs[k]/2-qs[k]),'adaptive affine identity')
        need(core(S)==S0s[k] and core(qs[k].numerator)%core(S)==0,'same incoming divisor')
        need(core(qs[k].denominator)%core(qs[k+1].denominator)==0,'no new nonnative denominator')
        need(supported(qs[k+1].numerator,t,history,U0),'whole output support')
        need(supported(lam.numerator,t,history,U0) and supported(lam.denominator,t,history,U0),
             'whole adaptive coefficient support')
        need(F(record['J'])==J and F(record['ratio'])==F(R,S),'retained exact price and ratio')
        leading=record.get('leading',record.get('leadings'))
        need(leading==[a,c] and record['terminal_leading']==next_a,'retained complete leadings')
        need(record['S0']==core(S),'retained divisor label')
        coefficient=record.get('affine_coefficient',record.get('coefficient'))
        need(F(coefficient)==lam,'retained adaptive coefficient')
        if 'primitive_triple' in record:
            need(tuple(record['primitive_triple'])==tri,'retained primitive triple')
        triples.append(tri)
        result.append({'cut':t,'terminal':end,'J':str(J),'leadings':[a,c],'terminal_leading':next_a})
    need(len(set(triples))==len(triples),'fresh unordered primitive triples')
    i,j,ts=shortcut
    for t in ts:
        J,_=primitive_price(originals[i],originals[j],t,history)
        need(J>history[t][0],'composed direct edge fails')
    if name=='adaptive_witness':
        need([list(x) for x in triples]==data['triples'],'retained primitive triples')
    return {'case':name,'edges':result,'fresh_originals':len(qs),'fresh_triples':len(triples)}


def replay_all():
    history=orbit(SOURCE)
    need(len(history)-1==658,'first1 at658')
    need(next(t for t,z in enumerate(history) if z[0]<SOURCE)==149,'first descent at149')
    need(len({z[0] for z in history[:150]})==150,'distinct source prefix')
    return [replay(name,history) for name in
            ('adaptive_witness','unit_provision_witness','unit_provision_witness_48')]
