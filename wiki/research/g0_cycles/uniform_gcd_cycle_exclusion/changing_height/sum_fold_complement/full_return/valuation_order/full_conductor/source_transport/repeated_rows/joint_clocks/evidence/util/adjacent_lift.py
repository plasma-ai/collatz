"""Conditional three-group ordinary lift of a large normal mean event.

This constructs finite windows, not a closed source. Both original rows,
their ordinary inverse grids, exact incoming ternary spacing, the next
binary total and the same modular square root of -1 are retained.
The examples use explicit changed forcing; no forcing-one high event is
asserted.  Every check uses explicit exceptions, also under python -O.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
from seed_distance import need,val,logarithm2_3power
from relocation import rotated_build
from paired import numerator


def crt_pair(a,m,b,n):
    need(gcd(m,n)==1,'coprime CRT inputs')
    return a+m*((b-a)*pow(m,-1,n)%n),m*n


def get_seed_path(d,seed,threshold,cap=10000):
    z=seed;letters=[]
    need(0<3*z<d and gcd(z,d)==1,'reduced crossing seed')
    for _ in range(cap):
        q=3*z-d;e=val(q);z=q//(1<<e);letters.append(e)
        if e>=threshold:
            need(z<0,'negative terminal')
            return letters
    raise ArithmeticError('targeted fixture path cap; inconclusive')


def source_fixtures(rows):
    """Extract exact normal mean events from freshly reconstructed controls."""
    out=[]
    for row in rows:
        H=row['H'];B=1<<H;gamma=row['gamma'];n=len(gamma)
        rev=set(row['rev']);f=row['f'];d=row['d'];C=f*(B-1)
        if d<=3 or C%d:continue
        g=C//d
        phases,_=rotated_build(H,gamma*2,rev)
        W=[int(f*(l-B*s)) for l,s in phases]
        for group in row['fields']:
            cut,N=group['cut'],group['N']
            if any((cut+j)%(2*n) in rev for j in range(N-1)):continue
            V=F(W[cut]+W[cut+n],2)
            if V<=0:continue
            seed=None;letters=[];good=True
            for j in range(N):
                a=gamma[(cut+j)%n]
                q=3*V-C
                need(q.denominator==1,'integral original mean numerator')
                e=val(int(q))
                if seed is None and V>0 and q<0:
                    v=V/g
                    need(v.denominator==1,'actual denominator scales seed')
                    seed=int(v)
                if seed is not None:letters.append(e)
                if j<N-1:
                    if e!=a:good=False;break
                    V=q/(1<<a)
                else:V=q/(1<<e)
            if not good or seed is None or V>=0:continue
            if letters[-1]<2*H+2:continue
            root=row['root']
            need((root*root+1)%d==0,'held source root')
            out.append(dict(H=H,f=f,d=d,seed=seed,letters=letters,root=root,
                            origin='complete changed-forcing control',
                            original_n=n,original_b=sum(gamma)))
            break
        if len(out)>=12:break
    return out


def construct(case,J,L=1):
    H,f,d,seed,tail,root=(case[k] for k in ('H','f','d','seed','letters','root'))
    B=1<<H;c=B-1;C=f*c
    need(f>0 and f%2 and C%d==0 and gcd(d,6)==1 and d>3,'forcing and denominator')
    g=C//d
    need((root*root+1)%d==0,'same root of minus one')
    need(gcd(seed,d)==1 and 0<3*seed<d,'reduced seed')
    z=seed
    for e in tail:
        q=3*z-d
        need(val(q)==e,'input path exact valuation')
        z=q//(1<<e)
    s=-z;ell=tail[-1]
    need(s>0 and ell>=2*H+2,'input doubled terminal threshold')

    # An exact incoming ternary preload, with all its possible large exponents.
    if seed%3:
        mod3=3**(J+1)
        a,per=logarithm2_3power(-d*pow(seed,-1,mod3)%mod3,J+1)
        if a==0:a+=per
        while (pow(2,a,3*mod3)*seed+d)%(3*mod3)==0:a+=per
        V=((1<<a)*seed+d)//3
        preload_word=[a]
    else:
        need(J==val(seed,3),'nonunit seed already has the incoming factor')
        a=None;V=seed;preload_word=[]
    need(val(V,3)==J and V%2,'exact incoming ternary height')
    up=V//(3**J)
    alpha=H+1;An=ell-alpha;Aa=H+1
    wp=[1]*(J-1)+[H+1]
    wc=preload_word+tail[:-1]+[alpha]
    wn=[An]
    Ap,A,N=sum(wp),sum(wc),len(wc)
    rp=numerator(wp)

    # u=U_current/g.  The previous group is ordinary, with an exact
    # incoming factor 3^L; the next group has exact binary total Aa after it.
    m3=3**(J+L+1)
    r3=(3**(J+L)-d*rp)*pow(2,-(Ap+A),m3)%m3
    T=An+Aa
    m2=1<<(T+1)
    r2=(d+(1<<T))*pow(3,-(N+1),m2)%m2
    rd=-root*pow(2,-A,d)*V%d
    u,mod=crt_pair(r3,m3,r2,m2)
    u,mod=crt_pair(u,mod,rd,d)
    while u<=d:u+=mod
    need(gcd(u,6*d)==1,'current unit has actual denominator and both prime spacings')
    Vp=((1<<(Ap+A))*u+d*rp)//(3**J)
    need(val(Vp,3)==L,'previous incoming exact ternary factor')
    W=[g*(Vp+(1<<Ap)*up),g*(Vp-(1<<Ap)*up)]
    word=wp+wc+wn
    ends={J-1,J+N-1,len(word)-1}
    cuts=[0,J,J+N,len(word)]
    rows=[tuple(W)]
    roots=[]
    for i,e in enumerate(word):
        roots.append((W[1]//g)*pow(W[0]//g,-1,d)%d)
        Wn=[]
        for row,w in enumerate(W):
            q=3*w-C
            need(val(q)==e,'ordinary row exact original valuation')
            sign=-1 if row==1 and i in ends else 1
            Wn.append(sign*(q//(1<<e)))
        W=Wn;rows.append(tuple(W))
    roots.append((W[1]//g)*pow(W[0]//g,-1,d)%d)
    need(roots[J]==root,'prescribed central same-word root')
    need(all((r*r+1)%d==0 for r in roots),'root retained at every phase')
    need(all(F(w,C).denominator==d for row in rows for w in row),'exact actual W denominator at every phase')
    need(all((w0-w1)%(4*B)==0 for w0,w1 in rows),'common inverse grid for both rows')

    # One positive sum plane, chosen by its full finite ordinary cylinder.
    At=sum(word);Nt=len(word);R=numerator(word);Fs=f*(B+1)
    M=1<<(At+H+2)
    S0=((1<<At)*(rows[-1][0]+2*B)-Fs*R)*pow(3,-Nt,M)%M
    bound=(1<<At)*(B+1)*max(abs(w) for row in rows for w in row)+M
    if S0<=bound:S0+=((bound-S0)//M+1)*M
    S=S0;pairs=[]
    for i,(w0,w1) in enumerate(rows):
        pp=[]
        for w in (w0,w1):
            need((S-w-2*B)%(4*B)==0,'ordinary inverse grid')
            l,small=(S+w)//2,(S-w)//(2*B)
            need(l%2 and small%2 and 0<small<l<B*B*small,'positive odd inverse pair in cone')
            pp.append((l,small))
        pairs.append(pp)
        if i<len(word):
            e=word[i]
            need(val(3*S+Fs)==e,'common sum exact division')
            S=(3*S+Fs)//(1<<e)
    for i,e in enumerate(word):
        for row in range(2):
            l,t=pairs[i][row];ln,tn=pairs[i+1][row]
            if row==1 and i in ends:
                need(val(3*l+f)==e+H and val(3*t+f)==e-H,'reversed original exponents')
                need((3*l+f)//(1<<(e+H))==tn and (3*t+f)//(1<<(e-H))==ln,'reversed positive original steps')
            else:
                need(val(3*l+f)==val(3*t+f)==e,'normal original exponents')
                need((3*l+f)//(1<<e)==ln and (3*t+f)//(1<<e)==tn,'normal positive original steps')
    cutdata=[]
    for k,(cut,AA,NN) in enumerate(zip(cuts,[Ap,A,An,Aa],[L,J,N,1])):
        w0,w1=rows[cut];mean=(w0+w1)//2;unit=(w0-w1)//(1<<(AA+1))
        need(val(w0-w1)==AA+1,'exact cut binary spacing')
        need(val(mean,3)==NN+val(g,3),'exact incoming ternary length')
        need(F(mean,C).denominator==F(unit,C).denominator==d,'both cut means have actual denominator')
        cutdata.append(dict(cut=cut,A=AA,N_previous=NN,U_bits=abs(unit).bit_length(),
                            V_bits=abs(mean).bit_length(),U_sign=1 if unit>0 else -1,
                            V_sign=1 if mean>0 else -1,root=roots[cut]))
    need(cutdata[1]['U_sign']*cutdata[1]['V_sign']>0 and
         cutdata[2]['U_sign']*cutdata[2]['V_sign']<0,'central group is an absolute-order exchange')
    return dict(H=H,f=f,d=d,J=J,L=L,seed=seed,tail=tail,root=root,
                predecessor_exponent=a,word=word,groups=[wp,wc,wn],cutdata=cutdata,
                ordinary_phases=2*len(rows),S0_bits=S0.bit_length(),
                free_unit_bits=u.bit_length(),S_closed=S==S0,
                origin=case.get('origin','explicit changed-forcing fixture'),
                exact_small=dict(S0=S0,rows=rows,pairs=pairs) if S0.bit_length()<300 else None)


def main(rows):
    fixtures=[dict(H=1,f=25,d=25,seed=1,letters=[1,1,4],root=7),
              dict(H=2,f=85,d=85,seed=1,letters=get_seed_path(85,1,6),root=47)]
    inherited=source_fixtures(rows);fixtures+=inherited
    need(inherited,'at least one full source supplies additional exact input')
    results=[]
    for i,case in enumerate(fixtures):
        Js=range(1,9 if i<2 else 4) if case['seed']%3 else [val(case['seed'],3)]
        for J in Js:
            results.append(construct(case,J,1+J%3))
    summary=dict(fixtures=len(fixtures),from_complete_sources=len(inherited),
                 windows=len(results),ordinary_phases=sum(r['ordinary_phases'] for r in results),
                 max_H=max(r['H'] for r in results),max_S_bits=max(r['S0_bits'] for r in results),
                 closed_sum_windows=sum(r['S_closed'] for r in results))
    return dict(summary=summary,fixtures=fixtures,results=results)
