"""Exact all-r completion of the residual query at each fixed D.

Specializes the retained unique-count decoder to offset 3**r*A, so the
parameter never has to be materialized. Each non-o decision decreases b-a.
"""
import json
from fractions import Fraction as F
from pathlib import Path
from coupled_runs import decode, affine
from residual import query


def mod4(x):
    return x.numerator*pow(x.denominator,-1,4)%4


def eventual(D,E,h0):
    A = 2*F(3)**h0-2**E
    h,beta = h0,D+E
    prefix = ''
    cutoff = 0
    for _ in range(D+E-h0+2):
        if beta < h or A < 0:
            return dict(cutoff=cutoff, family=None)
        if A == 0:
            cutoff=max(cutoff,-beta)
            family = dict(prefix=prefix,shift=beta) if h == beta else None
            return dict(cutoff=cutoff,family=family)
        v = (A.numerator & -A.numerator).bit_length()-1
        cutoff=max(cutoff,v+1-h,v+2-beta)
        A /= 2**v
        h -= v
        beta -= v
        prefix += 'o'*v
        if mod4(A-F(3)**h) == 0:
            A=(A-F(3)**h)/4
            beta -= 2
            prefix += 'p'
        elif mod4(A-F(3)**(h-1)) == 0:
            A=(A-F(3)**(h-1))/4
            beta -= 2
            h -= 1
            prefix += 'u'
        else:
            raise ValueError('missing decoder residue')
    raise ValueError('inner rank did not terminate')


def complete(D):
    pairs=[]
    for E in range(3):
        for h in range(D+E+1):
            price=F(2**E,3**h)*F(9,8)**((h+1)//2)
            if price>=1:
                continue
            result=eventual(D,E,h)
            fallback=[]
            for r in range(result['cutoff']):
                word=decode(r+h,r+D+E,2*3**(r+h)-3**r*2**E)
                if word is not None:
                    fallback.append(dict(r=r,head=word))
            pairs.append(dict(E=E,h=h,price=str(price),fallback=fallback,**result))
    return pairs


def main():
    allrows=[]
    checks=0
    for D in range(3,49):
        rows=complete(D)
        cutoff=max(row['cutoff'] for row in rows)
        if D <= 16:
            for r in range(max(160,cutoff+5)):
                got=[]
                for row in rows:
                    if r < row['cutoff']:
                        got.extend((row['E'],row['h'],z['head'])
                                   for z in row['fallback'] if z['r']==r)
                    elif row['family']:
                        f=row['family']
                        head=f['prefix']+'o'*(r+f['shift'])
                        a,b,c=affine(head)
                        if (a,b,c)!=(r+row['h'],r+D+row['E'],
                                     2*3**(r+row['h'])-3**r*2**row['E']):
                            raise ValueError('symbolic affine verification')
                        got.append((row['E'],row['h'],head))
                want=[(z['E'],z['h'],z['head']) for z in query(D,r)]
                if sorted(got)!=sorted(want):
                    raise ValueError(('complete mismatch',D,r,got,want))
                checks+=1
        positive=[row for row in rows if row['family'] or row['fallback']]
        allrows.append(dict(D=D,cutoff=cutoff,queries=len(rows),paying=positive,
                            all_pairs=rows if D==6 else None))
        print(D, 'all-r', bool(positive), 'cutoff',cutoff,flush=True)
    (Path(__file__).resolve().parents[1] / 'output' / 'residual_symbolic.json').write_text(
        json.dumps(dict(rows=allrows,complete_comparisons=checks),indent=2)+'\n')
    print('complete comparisons',checks,flush=True)


if __name__=='__main__':
    main()
