"""Finite determinant factor diagnostics for the fully paid pair image."""
from pathlib import Path
import json
import math

HERE = Path(__file__).resolve().parent
from support import OUTPUT, FIXTURES, need
out=[]
for row in json.loads((OUTPUT / 'short_pairs.json').read_text()):
    value=int(row['determinant'])
    v2=(value&-value).bit_length()-1
    value>>=v2
    q=row['q'];vq=0
    while value%q==0:
        vq+=1
        value//=q
    outside=value
    factors=[]
    for j in range(1,2*(row['m']+row['r'])+1):
        for sign in (-1,1):
            candidate=q**j+sign*2**j
            divisor=math.gcd(value,candidate)
            if divisor>1:
                exponent=0
                while value%divisor==0:
                    exponent+=1
                    value//=divisor
                factors.append(dict(j=j,sign=sign,g=str(divisor),e=exponent))
    need((outside==value*math.prod(int(x['g'])**x['e'] for x in factors)), "check: outside == value * math.prod((int(x['g']) ** x['e'] for x in factors))")
    need((value==1), 'stated finite factor coverage')
    out.append(dict(n=row['n'],q=q,sign=row['sign'],v2=v2,vq=vq,
                    outside=str(outside),remaining=str(value),parts=factors))
(OUTPUT / 'image_factors.json').write_text(json.dumps(out,indent=2)+'\n')
print('Exact determinant factorizations:',len(out))
