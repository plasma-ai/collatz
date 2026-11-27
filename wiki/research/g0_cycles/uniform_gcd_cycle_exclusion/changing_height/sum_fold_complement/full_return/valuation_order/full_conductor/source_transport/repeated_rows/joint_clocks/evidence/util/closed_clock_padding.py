"""First test of closing the lifted window after repairing its global clock.

Append two differing columns and choose complete (n,b) to reproduce the
prescribed modular root exactly.  Then compute both full rational
conductors. This is a test of a proposed repair, not a source search.
"""
from fractions import Fraction as F
from pathlib import Path
from math import gcd
import json
import sys

HERE=Path(__file__).resolve().parent
from seed_distance import need
import relocation  # makes the retained paired reconstruction utilities importable
from paired import numerator,period


def signed_numerator(word,flags):
    r=0;P=0;sgn=1
    for j,a in enumerate(word):
        e=-1 if j in flags else 1
        r=e*(3*r-(1<<P));sgn*=e;P+=a
    return sgn,r


def inspect(row,b0,n0):
    H,f,d,root=row['H'],row['f'],row['d'],row['root']
    initial_root=row['cutdata'][0]['root']
    need(initial_root==(-root)%d,'one differing column before the central cut')
    B=1<<H;C=f*(B-1)
    word=row['word'];N0=len(word);A0=sum(word)
    need(pow(3,n0,d)*pow(2,-b0,d)%d==initial_root,'clock anchor at the actual initial cut')
    need((1<<b0)>3**n0 and b0<2*n0,'anchor in the positive sum cone')
    j=1
    while j*n0-N0<3 or j*b0-A0<j*n0-N0+2*H:j+=4
    n,b=j*n0,j*b0
    Nt,At=n-N0,b-A0
    tail=[1]*(Nt-2)+[H+1,H+1]
    tail[0]+=At-sum(tail)
    gamma=word+tail
    need(len(gamma)==n and sum(gamma)==b,'actual padded totals')
    ends=[];acc=0
    for group in row['groups']:
        acc+=len(group);ends.append(acc-1)
    ends += [n-2,n-1]
    need(all(gamma[i]>H for i in ends),'five actual differing columns')
    need(period(gamma)==n,'actual primitive sum word')
    need(pow(3,n,d)*pow(2,-b,d)%d==initial_root,'exact full-word root at the actual initial cut')
    X,Y=1<<b,3**n
    D,M=X-Y,X*X+Y*Y
    need(M%d==0,'joint clock holds on the chosen actual complete word')
    P=numerator(gamma)
    sign,R1=signed_numerator(gamma,set(ends))
    need(sign==-1,'odd full reversal parity')
    W0=F(C*(X*R1+Y*P),M)
    W1=F(C*(-X*P+Y*R1),M)
    S=F(f*(B+1)*P,D)
    need(W1==F(Y*W0-C*P,X),'normal half return')
    need(W0==F(-Y*W1+C*R1,X),'signed half return')
    l,s=(S+W0)/2,(S-W0)/(2*B)
    need(0<s<l<B*B*s,'positive rational inverse phase')
    out=dict(H=H,f=f,d=d,J=row['J'],root=root,initial_root=initial_root,j=j,n=n,b=b,
             gamma=gamma,differing_columns=ends,
             full_clock_holds=True,primitive_sum=True,
             actual_sum_denominator=F(S,f*(B+1)).denominator,
             actual_difference_denominator=F(W0,C).denominator,
             ordinary_sum_denominator=S.denominator,
             ordinary_W_denominator=W0.denominator,
             inverse_denominators=[l.denominator,s.denominator],
             requested_d_is_actual=F(W0,C).denominator==d,
             exact_initial=dict(S=S,W0=W0,W1=W1,l=l,s=s) if b<150 else None)
    return out


def main(rows):
    targets=[r for r in rows if r['d'] in (25,85) and r['J']<=3]
    out=[inspect(r,23,14) if r['d']==25 else inspect(r,11,6) for r in targets]
    need(all(not r['requested_d_is_actual'] and r['ordinary_W_denominator']>1
             and r['ordinary_sum_denominator']>1 for r in out),
         'padding repairs only the clock, neither full conductor')
    summary=dict(cases=len(out),clocks_passed=len(out),
                 actual_difference_failures=len(out),sum_conductor_failures=len(out),
                 max_n=max(r['n'] for r in out),max_b=max(r['b'] for r in out))
    return dict(summary=summary,results=out)
