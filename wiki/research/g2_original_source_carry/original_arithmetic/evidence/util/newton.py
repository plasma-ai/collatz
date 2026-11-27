"""Exact signed Newton carries of the same ordinary restricted path.

Tests the source-dependent replacement instrument after local CRT pruning.
It proves no all-time escape. The q=2 control has a legal digit forever.
"""
from pathlib import Path
from math import comb
import json

from common import ROOT, need


def word(h,q,cap=400):
    out=[]
    while len(out)<cap and h%q in (0,q-1):
        s=int(h%q==q-1)
        out.append(s)
        h=((q+1)*h+s)//q
    return out,h


def newton(h,q,cap=400):
    bits,exit_h=word(h,q,cap)
    C=h
    difference=bits[:]
    delta=[]
    while difference:
        delta.append(difference[0])
        difference=[b-a for a,b in zip(difference,difference[1:])]
    Cs=[C]
    for n,d in enumerate(delta):
        need((C+d)%q==0,'whole original Newton divisibility')
        C=(C+d)//q
        Cs.append(C)
        N=n+1
        # Exact bound using |Delta^m s| <= 2^(m-1), m>=1.
        upper=h+1+q*((2*q)**(N-1)-1)//(2*q-1)
        need(abs(C)*q**N<=upper,'signed Newton height bound')
    L=len(bits)
    if L<cap:
        base=sum((-1)**(L-j)*comb(L,j)*s for j,s in enumerate(bits))
        need(all((C+base+s)%q for s in (0,1)), 'same first exit in the Newton coordinates')
    else:
        base=None
    negative=[i for i,v in enumerate(Cs) if v<0]
    return dict(q=q,h0=str(h),length=L,exit_h=str(exit_h),bits=''.join(map(str,bits)),
                first_negative=negative[0] if negative else None,
                negative_count=len(negative),
                first_negative_carry=str(Cs[negative[0]]) if negative else None,
                carries=list(map(str,Cs)),next_base=str(base) if base is not None else None)


def check_newton():
    fixture=json.loads((ROOT/'wiki/research/g2_original_source_carry/run_clearing/evidence/assets/original_bank.json').read_text())
    retained=newton((int(fixture['input_z'])+4)//2,8)
    small=newton(9664,8)
    control=newton(1,2,300)
    need(control['length']==300,'q=2 native integer control')
    survivor=newton(20591462165567,8)
    for r in range(2,10):
        N=2**r
        expected={0:1,N//4:4,N//2:6,3*N//4:4,N:1}
        for j in range(N+1):
            need((-1)**(N-j)*comb(N,j)%8==expected.get(j,0),'all coefficients of sparse Newton row modulo eight')
    sparse=[]
    for label,row in (('retained',retained),('survivor',survivor)):
        bits=list(map(int,row['bits']))
        for r in range(2,10):
            N=2**r
            if N>=len(bits):
                continue
            value=bits[0]+4*bits[N//4]+6*bits[N//2]+4*bits[3*N//4]+bits[N]
            carry=int(row['carries'][N])
            need((carry+value)%8==0,'same original sparse Newton guard')
            sparse.append(dict(label=label,N=N,carry=str(carry),carry_mod8=carry%8,sparse_sum=value))
    out=dict(retained=retained,small_negative=small,q2_control=control,
             survivor=survivor,sparse_dyadic_rows=sparse,
             scope='Exact finite coordinate change on unchanged integers; the signed carry bound does not force escape.')
    need(retained['length'] == 247 and retained['first_negative'] == 187 and retained['negative_count'] == 31,
         'same retained integer signed carries')
    need(small['bits'] == '0010010' and list(map(int,small['carries'])) == [9664,1208,151,19,2,1,-1,1],
         'explicit positive-origin negative carry counterexample')
    need(survivor['length'] == 23 and control['first_negative'] == 4,
         'finite survivor and q=2 positive control')
    return out
