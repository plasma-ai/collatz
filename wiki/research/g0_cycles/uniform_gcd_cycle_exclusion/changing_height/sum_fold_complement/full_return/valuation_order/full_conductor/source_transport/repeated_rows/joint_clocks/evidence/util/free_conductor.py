"""Gap A first test: free conductor lattice versus word-produced numerators.

One ordinary inverse phase with both exact conductor divisibilities and
both nontrivial actual denominators does not supply the prescribed word.
This is an algebraic relaxation countercontrol, never a cycle witness.
"""
from fractions import Fraction
from math import gcd
from pathlib import Path
import json


def need(ok,msg):
    if not ok: raise ArithmeticError(msg)


def main():
    H,t,a=42,819,1617
    B=1 << H;D=(1 << a)-3**t;M=(1 << a)+3**t
    gd,gm=gcd(B+1,D),gcd(B-1,M)
    need(gd>1 and gm>3 and D>0 and t<a<2*t, 'residual numerical guards')
    C=(B+1)//gd;W=(B-1)//gm;mod=4*B
    z0=(W+2*B)*pow(C,-1,mod)%mod
    z0+=mod*((1-z0)*pow(mod,-1,gd)%gd)
    while z0<=gd or D*z0*gm<=M*gd or C*z0<=W+6*B:
        z0+=mod*gd
    S=C*z0
    ell,sig=(S+W)//2,(S-W)//(2*B)
    need(ell%2==sig%2==1 and 1<sig<ell<B*B*sig, 'one actual odd inverse phase')
    Pplus=D*z0//gd;Pminus=M//gm
    E,O=(Pplus+Pminus)//2,(Pplus-Pminus)//2
    need(E>0 and O>0 and E%2==1 and O%2==0, 'parity partition signs and parity')
    need((B+1)*(E+O)%D==0 and (B-1)*(E-O)%M==0, 'both complete free-numerator conductor tests')
    need(Fraction(S,B+1).denominator==gd and Fraction(W,B-1).denominator==gm, 'both actual coordinate denominators')
    word=[1]*800+[43]*19
    need(len(word)==t and sum(word)==a, 'admissible primitive sum-word totals')
    prefix=0;actual=0
    for j,e in enumerate(word):
        actual+=3**(t-1-j)*2**prefix
        prefix+=e
    need(actual!=Pplus, 'free numerator is not the word numerator')
    result=dict(H=H,t=t,a=a,gD=gd,gM=gm,Z=z0,S=S,W=W,
                inverse_pair=[ell,sig],both_free_conductors=True,
                actual_sum_denominator=gd,actual_difference_denominator=gm,
                free_E_bits=E.bit_length(),free_O_bits=O.bit_length(),
                prescribed_word='(1^800,43^19)',word_numerator_equal=False,
                scope='One phase and artificial numerators only; no full source or all inverse phases.')
    return result
