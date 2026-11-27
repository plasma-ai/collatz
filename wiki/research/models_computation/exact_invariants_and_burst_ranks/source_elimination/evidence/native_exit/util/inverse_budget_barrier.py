"""Uniform inverse-E budget bound at every retained actual source cut.

Mathematical input: the complete actual two-clock no-power-merger proof and
query in all_offset_window.py, including its carry-bound argument. This
script recomputes constants and verifies the resulting symbolic inequalities.
"""
from pathlib import Path
from math import isqrt
import json,sys
from core import need,T,val
from runtime import RETURN_WORD
from runtime import OUT
row=next(r for r in json.loads((OUT/'exit_panel.json').read_text()) if r['exit']=='010')
bits=RETURN_WORD+row['bits'];L=len(bits);N,A=row['N'],row['A']
need(2**36<3**23 and 17*2**30<4*3**23,'original canonical rank R is below 2^N')
window=json.loads((OUT/'all_offset_window.json').read_text())
need(window['j']==row['j'] and window['L']==L and not window['hits'],
     'same-source complete power query is required; its producer must be rerun')
h=2*L+4
E=isqrt(N//100)-h
need(E>=0 and E+h<=N,'large-source uniform bit-height budget')
J=(E+1)*(E+h)
need(J<=N//100 and A>J,'odd-inverse count remains below the leading 3 reserve')
need(19*((A-J)//12)>=N+L+2,'exact 3^12>2^19 price comparison')
need(3**12>2**19,'small exact exponential inequality')
# Reconstruct every actual affine carry and the uniform binary-height bound.
C=o=0
for t in range(L+1):
    D=C-10*3**o+2**t
    need(abs(D)+2**t < 2**h,'uniform bound on initial shifted shadow height')
    need(D!=0,'no zero shadow at a retained cut')
    need(D&1==1,'exact dyadic denominator of every shifted shadow')
    if t<L:
        if bits[t]=='1':C=3*C+2**t;o+=1
# Independent literal finite forest: N=3000, A=2002, source OO cut,
# threshold 2^N, inverse E budget5. This is a lemma calibration, not a
# replacement of the prescribed original. Its shifted shadow is -81/4.
NN=3000;AA=2*NN//3+2;t=2;e_limit=5
xx=3**AA-10
for _ in range(t):need(xx&1==1,'native OO calibration');xx=T(xx)
HH=xx+1;D=-81;hh=(abs(D)+2**t).bit_length()
JJ=(e_limit+1)*(e_limit+hh)
need(19*((AA+2-JJ)//12)>=NN+t+2,'calibration price bound')
stack=[(HH,e_limit,0,0,0,D)];count=0;minH=HH;maxO=0
while stack:
    H,remaining,j,ell,used,B=stack.pop();count+=1;minH=min(minH,H);maxO=max(maxO,j)
    need(H>2**NN and B<0 and j<=JJ,'all literal inverse prefixes remain unpriced')
    need(2**t*H==2**ell*3**(AA+2-j)+B,'literal-symbolic agreement')
    if remaining:
        stack.append((2*H-1,remaining-1,j,ell+1,used+1,2*B-2**t))
    if H%3==0:
        need(B%3==0,'whole native 3 divisor agrees with nonzero shadow')
        stack.append((2*H//3,remaining,j+1,ell+1,used,2*B//3))
out=dict(j=row['j'],N=N,A=A,L=L,h=h,E=E,J=J,
         claimed_scope='every cut t in [0,L], every native inverse word with at most E even inverses',
         conclusion='H_out>2^N>R, so no such incoming word pays the unchanged original',
         calibration=dict(N=NN,A=AA,cut=t,E=e_limit,J=JJ,prefixes=count,max_O=maxO,
                          minimum_bits=minH.bit_length(),threshold_bits=NN+1))
(OUT/'inverse_budget_barrier.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(L=L,h=h,E_digits=len(str(E)),E_first30=str(E)[:30],
                     J_less_than_N_over100=J<=N//100,calibration=out['calibration']),indent=2))
