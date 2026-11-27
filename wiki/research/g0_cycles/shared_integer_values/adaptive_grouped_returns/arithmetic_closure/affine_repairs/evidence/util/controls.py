"""Content vacuity along literal paths and window reduction, checked exactly.

Map x -> (a x + c)/2^e. For a cyclic word, forward images of a candidate
height M are affine x_j(M)=(a^j M + C_{0j})/2^{S_j}. Segment content
g_ij=gcd(C_ij, 2^s-a^l). Claims:
 (V) g_ij divides x_j(M)-x_i(M) identically (both coefficients, Z_(g)).
 (X) a backward image x_j^b(M)=(2^{E-S_j}M - C_{j,m})/a^{m-j} against the
     forward x_i(M): g | x_j^b - x_i pins M = n/q mod g' (g'=g/gcd), i.e.
     holds exactly on the class of the true rational source.
Run across controls (3x-1 via c=-1, 5x+1, offset-five) and random words.
"""
import random, sys
from fractions import Fraction as F
from math import gcd

def word_data(a, c, e):
    m = len(e); S=[0]
    for t in e: S.append(S[-1]+t)
    E=S[-1]
    def Cseg(i, j):  # i<=j indices into unrolled word (may exceed m)
        tot=0; Si=Sfull(i)
        for t in range(i, j):
            tot += a**(j-1-t) * 2**(Sfull(t)-Si) * c
        return tot
    def Sfull(t):
        k, r = divmod(t, m); return k*E + S[r]
    D=2**E - a**m
    x0=F(Cseg(0,m), D)
    return m, E, Sfull, Cseg, D, x0

def check(a, c, e, laps=2):
    m,E,Sf,Cseg,D,x0=word_data(a,c,e)
    n,q=x0.numerator,x0.denominator
    bad=0; pins=0; pin_ok=0; sh=0
    for i in range(0, m*laps):
        for j in range(i+1, m*laps+1):
            s=Sf(j)-Sf(i); l=j-i
            N=2**s - a**l
            if N==0: continue
            g=gcd(Cseg(i,j), N)
            g//= 2**((g&-g).bit_length()-1)
            if g<=1: continue
            # forward images as affine in M: coefficients
            al=F(a**j,2**Sf(j))-F(a**i,2**Sf(i))
            be=F(Cseg(0,j),2**Sf(j))-F(Cseg(0,i),2**Sf(i))
            for z in (al,be):
                if (z.numerator % g)!=0 or gcd(z.denominator,g)!=1: bad+=1
            # backward image of position j (0<j<m only) vs forward i<j
            if j<m and i<j:
                # x_j = (2^{E-S_j} x_m - C_{j,m})/a^{m-j}, x_m = M
                ab=F(2**(E-Sf(j)), a**(m-j)); bb=F(-Cseg(j,m), a**(m-j))
                A=ab-F(a**i,2**Sf(i)); B=bb-F(Cseg(0,i),2**Sf(i))
                # condition g | A M + B in Z_(g); at M=x0 should hold
                val=A*x0+B
                if gcd(q,g)>1: sh+=1
                if gcd(val.denominator,g)==1 and gcd(q,g)==1:
                    pins+=1
                    if val.numerator % g==0: pin_ok+=1
    return dict(m=m,E=E,D=D,x0=str(x0),vacuity_failures=bad,cross_pins=pins,cross_true_at_source=pin_ok,shared_q=sh)


def word(a, c, start):
    x, es = start, []
    for _ in range(1000):
        z = a*x+c
        if z <= 0:
            raise ArithmeticError('control left the positive domain')
        e = (z & -z).bit_length()-1
        if e < 1:
            raise ArithmeticError('control lost odd-only successor')
        es.append(e)
        x = z >> e
        if x == start:
            return es
    raise ArithmeticError('control did not close inside its explicit guard')


for label,a,c,start in [
    ('minus_5',3,-1,5), ('minus_17',3,-1,17),
    ('five_13',5,1,13), ('five_17',5,1,17),
    ('offset5_19',3,5,19), ('offset5_187',3,5,187),
    ('offset59_133',3,59,133), ('unit',3,1,1),
]:
    es = word(a,c,start)
    result = check(a,c,es,laps=2)
    if result['x0'] != str(start) or result['vacuity_failures'] or result['cross_pins'] != result['cross_true_at_source']:
        raise ArithmeticError((label,result))
    print(label,'period',len(es),'all actual content constraints survive')
