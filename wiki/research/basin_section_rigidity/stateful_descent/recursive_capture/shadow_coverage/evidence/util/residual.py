"""Complete normalized return query for -1-3**r/2**(D+r)."""
import json
from fractions import Fraction as F
from pathlib import Path
from coupled_runs import decode, affine


def query(D,r):
    out=[]
    for E in range(3):
        for h in range(D+E+1):
            price=F(2**E,3**h)*F(9,8)**((h+1)//2)
            if price>=1:
                continue
            f=r+h
            e=r+D+E
            c=2*3**f-3**r*2**E
            word=decode(f,e,c)
            if word is None or word.startswith('ou'):
                continue
            if affine(word)!=(f,e,c):
                raise ValueError('affine mismatch')
            out.append(dict(D=D,r=r,E=E,h=h,price=str(price),head=word))
    return out


if __name__=='__main__':
    rows=[]
    for D in range(3,49):
        first=None
        best=None
        for r in range(129):
            ans=query(D,r)
            if ans:
                first=r
                best=min(ans,key=lambda a:F(a['price']))
                break
        row=dict(D=D,first=first,best=best)
        rows.append(row)
        print(D,first,None if best is None else (best['price'],best['head']),flush=True)
    (Path(__file__).resolve().parents[1] / 'output' / 'residual.json').write_text(json.dumps(rows,indent=2)+'\n')
