"""Native carry recurrence first tests and unchanged cycling controls."""
from pathlib import Path
import json
OUT=Path(__file__).resolve().parents[1]/'output'
COUNT=0
def ck(x,s):
    global COUNT
    COUNT+=1
    if not x:raise ArithmeticError(s)
def v2(n):
    if n<=0:raise ArithmeticError('valuation needs positive integer')
    return (n&-n).bit_length()-1
def main():
    rows=[]
    for m in range(3,103,2):
        x=3**m-1;C=-1;E=0;j=0;word='';oldD=None
        while x!=1 and j<18:
            b=v2(x);word+='E'*b;x//=2**b;E+=b
            if x==1:break
            C=3*C+2**E;E+=1;j+=1;word+='O';x=(3*x+1)//2
            D=3**(m+j)+C
            ck(D==2**E*x,'full original affine identity')
            ck(j==1 or (C>=5 and C%2==1),'positive carry after second odd')
            if oldD is not None:ck(D<=4*oldD,'uniform numerator growth')
            oldD=D
        rows.append(dict(m=m,odds_tested=j,stopped_at_one=x==1,C=C,E=E,word=word))
    controls=[(3,-1,[5,7,10]),(3,-1,[17,25,37,55,82,41,61,91,136,68,34]),
              (5,1,[13,33,83,208,104,52,26]),(5,1,[17,43,108,54,27,68,34])]
    for a,b,cycle in controls:
        for x,y in zip(cycle,cycle[1:]+cycle[:1]):
            ck(((a*x+b)//2 if x%2 else x//2)==y,'complete cycling control')
    (OUT/'carry_recursion.json').write_text(json.dumps(dict(checks=COUNT,rows=rows,
        controls=controls,scope='Finite first tests of the written native recurrence; no global terminal or payment assertion.'),indent=2)+'\n')
    print('checks',COUNT,'positive original exponents',len(rows),'four controls retained')
if __name__=='__main__':main()
