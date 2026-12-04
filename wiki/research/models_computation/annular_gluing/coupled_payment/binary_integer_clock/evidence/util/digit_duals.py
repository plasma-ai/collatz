"""Recompute the exact dual inequalities from their positive integer atoms."""
import json
from fractions import Fraction as F
from pathlib import Path

P,Q,R=243,128,115


def need(ok,msg):
    if not ok:
        raise AssertionError(msg)


def edge(k,e):
    need(k>0 and e in (0,1),'positive integral phase source')
    rem=k%128
    ep=e if rem==0 else 1-e
    need((243*k+ep-e)%128==0,'exact signed step')
    kp=(243*k+ep-e)//128
    y,yp=128*k-e,128*kp-ep
    need(y>0 and y%115==yp%115==106,'positive native coset')
    need(128*yp==243*y+115*e,'same source y step')
    n=(36*y-251)//115
    np=(36*yp-251)//115
    vals=(1,2,1,1,2) if e else (1,1,2,1,2)
    for a in vals:
        u=3*n+1
        need((u&-u).bit_length()-1==a,'literal native valuation')
        n=u>>a
    need(n==np,'native block endpoint')
    return kp,ep


def feature(k,e,width):
    if width is None:
        out=[0]*258
        while k:
            out[128*e+k%128]+=1
            k//=128
        out[256+e]=1
        return out
    size=1<<width
    out=[0]*(2*size+2)
    bits='0'*(width-1)+bin(k)[2:]+'0'*(width-1)
    for i in range(len(bits)-width+1):
        out[e*size+int(bits[i:i+width],2)]+=1
    out[2*size+e]=1
    return out


def verify(raw,width):
    totals=None
    mass=F(0)
    for atom in raw['atoms']:
        k,e=atom['k'],atom['phase']
        w=F(atom['lambda'])
        need(w>0,'positive dual atom')
        kp,ep=edge(k,e)
        a,b=feature(k,e,width),feature(kp,ep,width)
        if totals is None:
            totals=[F(0)]*len(a)
        totals=[t+w*(x-y) for t,x,y in zip(totals,a,b)]
        mass+=w
    need(mass==1,'positive total clock cost')
    need(all(t<=0 for t in totals[:-2]),'digit coordinate drops nonpositive')
    need(totals[-2:]==[0,0],'unrestricted phase constants cancel')
    need(totals==list(map(F,raw['column_totals'])),'retained totals match recomputation')
    return {'width':width,'atoms':len(raw['atoms']),'coordinates':len(totals),
            'clock_sum':str(mass),'negative_columns':sum(t<0 for t in totals)}
