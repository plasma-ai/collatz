"""Literal original prefix and shifted/complemented binary face checks."""
from pathlib import Path

OUTPUT=Path(__file__).resolve().parents[1]/'output'
OUTPUT.mkdir(exist_ok=True)
from fractions import Fraction as F
import json
import os

import positive_hankel as h
import positive_hankel_face as face

base_eps=h.eps
def eps(name,k):
    if name=='ones':return 1
    if name=='complement_thue':return 1-base_eps('thue',k)
    return base_eps(name,k)
h.eps=eps

def main():
    prefix_rows=[]
    for name in ('constant','alternating','thue','sturmian','rudin','ones','complement_thue'):
        p,b,length=1,0,0
        def append(word):
            nonlocal p,b,length
            for letter in word:
                if letter=='1':p,b=3*p,3*b+2**length
                length+=1
        append('1110')
        h.require((p,b,length)==(27,19,4),'literal fixed original prefix')
        for k in range(16):
            append('1'*(7+5*k+eps(name,k))+'0'+'11010'*(5+k))
            if k+1 not in (1,2,4,8,16):continue
            xi,terms=h.source(name,length)
            h.require((p*xi+b)%2**length==0,'formal original source realizes every complete prefix')
            value=xi
            whole='1110'+''.join('1'*(7+5*j+eps(name,j))+'0'+'11010'*(5+j) for j in range(k+1))
            for letter in whole:
                h.require(value%2==int(letter),'literal shortcut parity from the same finite source')
                value=(3*value+1)//2 if letter=='1' else value//2
            h.require(value==(p*xi+b)//2**length,'literal affine composition agrees')
            prefix_rows.append(dict(name=name,blocks=k+1,length=length,source_terms=terms))
    shifted=[]
    for name in ('ones','complement_thue'):
        for n in (2,3,4):
            for a in (1,2,3):
                row=h.run(name,n,a,algorithm='bareiss')
                minimum=face.floor(name,n,a)
                h.require(row['precision']>=minimum,'shifted binary valuation floor')
                h.require((row['precision']==minimum)==bool(face.parity_det(name,n,a)),
                          'shifted binary face iff')
                ternary_floor=11*n*(n-1)-sum(eps(name,k) for k in range(a+n-1,a+2*n-1))
                h.require(row['odd_content_v3']>=ternary_floor,'shifted ternary content floor')
                h.require((row['odd_content_v3']==ternary_floor)==bool(face.ternary_det(name,n,a)),
                          'shifted ternary face iff')
                if row['odd_content_v3']==ternary_floor:
                    _,E,_=h.sequence(name,a+2*n)
                    exponent=8*sum(h.choose2(a+2*i) for i in range(n))
                    exponent+=sum(E[a+2*i] for i in range(n))+22*n*(a+n-1)
                    norm=sum(map(int,row['polynomial']))
                    d=int(row['other_odd_content'])
                    h.require(31**n*3**exponent < 50**n*norm*d < 50**n*100**n*3**exponent,
                              'shifted complete-content norm sandwich')
                shifted.append(row)
    (OUTPUT/(Path(__file__).stem+'.json')).write_text(json.dumps(dict(checks=h.CHECKS,prefix=prefix_rows,shifted=shifted),indent=2)+'\n')
    print('PASS',h.CHECKS,'literal original-prefix and shifted-face checks',flush=True)

if __name__=='__main__':main()
