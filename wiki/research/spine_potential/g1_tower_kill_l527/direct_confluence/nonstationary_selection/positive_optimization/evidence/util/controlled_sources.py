"""Same support/depth/binary orders; exact odd forcing is the changed input.

The controller is NOT a Collatz orbit. It keeps one positive integer
C=16 and the literal O^D E word with D=i+3, but replaces the even
branch (y+1)/2 by (y+h_i)/2, h_i positive odd. This tests estimates
that omit the exact odd part of a literal coefficient.
"""
import positive_minimum as X
import tail_image as P
from pathlib import Path
import json

def source(limit,controlled,C=16):
    P.check(C>0 and P.valuation(C)==4,'fixed positive initial depth four')
    cs=[0]*(limit+1);u=C>>4;k=0;i=1;stages=[]
    while k<=limit:
        d=i+3;dn=d+1;k+=d
        if controlled:
            a=3**d*u
            h=((1<<(dn+1))-a)%(1<<(dn+2))
            P.check(h>0 and h%2==1 and h<(1<<(dn+2)), 'bounded positive odd controller')
            y=(a+h)//2
            P.check(y%(1<<dn)==0 and (y>>dn)%2==1,'one fixed integer has the exact next depth')
            u=y>>dn
        else:
            h=1
        if k<=limit:
            cs[k]=(1<<(i-1))*h
            stages.append(dict(stage=i,k=k,depth=d,next_depth=dn,h=h,even_order=i-1))
        i+=1
    return cs,stages
