"""Exact original-row replay, independent of the discovery bank.

Inputs are the two retained primitive-original schedules and affine weights.
Integer/Fraction arithmetic checks every body, price, source and deadline
obligation. No search output, success summary or precomputed orbit is read.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json


def need(condition, message):
    if not condition:
        raise ArithmeticError(message)


def core(z):
    z=abs(z)
    need(z>0,'nonzero core input')
    for p in (2,3):
        while z%p==0:
            z//=p
    return z


def replay():
    data=json.loads((Path(__file__).resolve().parents[1]/'assets/affine_blocks.json').read_text())
    n=data['source']
    need(n==59718906902231428199135911,'fixed positive integer source')
    initial=[133734320049626216811,308396621495008988467]
    need(data['initial']==initial and data['initial_payment']==71,'fixed initial payment')
    need(data['basis']==[[56,60],[14,18]],'fixed actual-return basis')
    need(len(data['schedules'])==2,'two exact schedules')
    hs=[]
    x,s,C=n,0,0
    for t in range(150):
        need(2**t*x==3**s*n+C,'ordinary integer prefix identity')
        hs.append((x,s,C))
        if x%2:
            x=(3*x+1)//2
            C=3*C+2**t
            s+=1
        else:
            x//=2
    need(len({z[0] for z in hs})==150,'all source differences are nonzero')
    Ps=[F(3**z[1],2**t) for t,z in enumerate(hs)]
    A,B=initial
    q0=F(A*n+B,A)
    U0=core(q0.numerator)
    need(U0==13529602054643933915219999,'initial numerator core')
    need(core(hs[60][0]-hs[56][0])==U0,'whole initial core has an actual dividend')
    bases=[F(hs[j][0]-hs[i][0])/(Ps[j]-Ps[i]) for i,j in data['basis']]
    for (i,j),q in zip(data['basis'],bases):
        O=hs[j][1]-hs[i][1]
        Delta=3**O-2**(j-i)
        need(O>0 and gcd(Delta,6)==1,'odd-containing return-core hypothesis')
        g=gcd(abs(Delta),core(hs[j][0]-hs[i][0]))
        U,V=core(hs[j][0]-hs[i][0])//g,abs(Delta)//g
        need(q>0 and (core(q.numerator),core(q.denominator))==(U,V),
             'return numerator and denominator cores')
        need((Ps[i]*q).denominator==(Ps[j]*q).denominator==V,
             'both return endpoint leadings')

    # All-even returns have C=0 and integer local values. Delta need not
    # be prime to 6, so the odd-containing formula is not used here.
    even_x=[4]
    for _ in range(2):
        need(even_x[-1]%2==0,'all-even control follows actual shortcut steps')
        even_x.append(even_x[-1]//2)
    even_q=F(even_x[-1]-even_x[0])/(F(1,4)-1)
    even_delta=1-2**2
    unscoped_V=abs(even_delta)//gcd(abs(even_delta),core(even_x[-1]-even_x[0]))
    need(even_x==[4,2,1] and even_q==4 and unscoped_V==3,
         'exact all-even counterexample to the unscoped formula')
    need((core(even_q.numerator),core(even_q.denominator))==(1,1)
         and even_q.denominator==(even_q/4).denominator==1,
         'all-even cores and endpoint leadings')
    G=data['G']
    need(G==70582147481 and bases[0]==q0,'actual initial return center')
    need((bases[1]-q0)/q0==F(-G,2**42*U0),'normalized second return gap')
    for i,j,f in data['support_dividends']:
        need(0<=i<j<=109 and f>1 and (hs[j][0]-hs[i][0])%f==0,'actual source dividend')

    def supported(z,t,allow11=False):
        z=core(z)
        if allow11:
            while z%11==0:
                z//=11
        while (g:=gcd(z,U0))>1:
            z//=g
        for j in range(1,t+1):
            for i in range(j):
                while (g:=gcd(z,hs[j][0]-hs[i][0]))>1:
                    z//=g
        return z==1

    def local(row,t):
        A,B=row
        a,b=2**t*A,3**hs[t][1]*B-A*hs[t][2]
        g=gcd(a,b)
        a,b=a//g,b//g
        N=a*hs[t][0]+b
        return a,N

    def body(row,t):
        a,N=local(row,t)
        X=hs[t][0]
        need(a>0 and a*a<=X**3 and 0<N<=2*a*X,'complete row body')
        return a,N

    results=[]
    for schedule in data['schedules']:
        cuts=schedule['cuts']
        rows=schedule['originals']
        need(cuts==[71,104,109] and schedule['terminal']==112,'fixed cuts and terminal')
        need(len(rows)==4 and rows[0]==initial,'four originals with fixed initial row')
        need(len(schedule['weights'])==3,'three exact affine coefficients')
        qs=[]
        for A,B in rows:
            need(A>0 and gcd(A,B)==1 and A*n+B>0,'primitive positive original')
            qs.append(F(A*n+B,A))
        need(len(set(qs))==4,'globally fresh originals')
        triples=[]
        edges=[]
        for k,t in enumerate(cuts):
            X=hs[t][0]
            a,N=body(rows[k],t)
            c,NN=body(rows[k+1],t)
            need(F(N,a)==Ps[t]*qs[k] and F(NN,c)==Ps[t]*qs[k+1],'original-value transport')
            Y=max(F(N,a),F(NN,c))
            need(2*Y>=X,'lower maximum-value body')
            g=gcd(c*N,a*NN)
            z=(c*N//g,-a*NN//g,(a*NN-c*N)//g)
            need(0 not in z and sum(z)==0,'nondegenerate primitive triple')
            CS=core(z[0])*core(z[1])*core(z[2])
            J=F(CS*g,a*c)
            need(4*J<X and J**16<=X**15,'complete price, with every nonnative factor')
            ratio=qs[k+1]/qs[k]
            R,S=core(ratio.numerator),core(ratio.denominator)
            need(core(qs[k].numerator)%S==0,'same incoming numerator supplies divisor')
            need(core(qs[k].denominator)%core(qs[k+1].denominator)==0,'no new nonnative denominator')
            need(k==0 or S>1,'genuine consumption on both later exchanges')
            need(supported(qs[k+1].numerator,t),'whole outgoing numerator support')
            weight=F(schedule['weights'][k])
            need(qs[k+1]==bases[0]+weight*(bases[1]-bases[0]),'fixed two-return affine formula')
            need(supported(weight.numerator,t) and supported(weight.denominator,t,True),'causal coefficient support')
            triples.append(tuple(sorted(abs(v) for v in z)))
            edges.append(dict(t=t,R0=R,S0=S,J=str(J),leading=[a,c]))
        need(len(set(triples))==3,'globally fresh primitive triples')
        final_leading,_=body(rows[-1],112)
        results.append(dict(edges=edges,terminal_leading=final_leading))
    need(results[0]['edges'][0]['R0']==11507 and results[0]['edges'][1]['S0']==311,
         'resolved first witness')
    need([r['edges'][-1]['S0'] for r in results]==[5,35],'two distinct terminal exchanges')
    return results
