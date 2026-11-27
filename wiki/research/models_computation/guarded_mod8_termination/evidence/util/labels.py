"""Exact construction of expanding guarded block pairs through every live D label."""
import json
from pathlib import Path

U='10110110'
W='10110110110'

def check(ok, data):
    if not ok:
        raise RuntimeError(data)

def T(n):
    return (3*n+1)//2 if n%2 else n//2

def parities(n,k):
    result=''
    for _ in range(k):
        result+=str(n%2)
        n=T(n)
    return result

def affine(s):
    a=gamma=0
    for i,b in enumerate(s):
        if b=='1':
            a+=1
            gamma=3*gamma+2**i
    return a,gamma

rows=[]
for rule,suffix in [('fR',None),('fftR',1),('fttR',3),('tftR',5)]:
    for q in range(16):
        n=2*q if suffix is None else 8*q+suffix
        window=parities(n,5 if suffix is None else 7)
        dead='111' in window
        row={'rule':rule,'q':q,'window':window,'dead':dead}
        if dead:
            row['hit_offset']=window.index('111')
            check(1<=row['hit_offset']<=4,row)
        else:
            E='00'+window+'00'
            ell=1
            while True:
                X=U+E+W*ell
                Y=W+E+W*ell
                ax,gx=affine(X)
                ay,gy=affine(Y)
                if 3**ax>2**len(X):
                    break
                ell+=1
            check(ay-ax==2 and len(Y)-len(X)==3,row)
            check(3**ay>2**len(Y),row)
            check('111' not in X+Y+X,row)
            check(window in X and window in Y,row)
            c=3**ay*gx+2**len(X)*gy-3**ax*gy-2**len(Y)*gx
            check(c!=0,row)
            H=E+W*ell
            ah,gh=affine(H)
            check(c==2**8*3**(5+ah)*(gh-5*3**ah+7*2**len(H)),row)
            nu=(abs(c)&-abs(c)).bit_length()-1
            check(nu==8,row)
            row.update({'W_padding':ell,'mX':len(X),'aX':ax,'mY':len(Y),'aY':ay,
                        'commutator_v2':nu,'commutator_odd_part':str(c//2**nu)})
        rows.append(row)

for rule in ('fR','fftR','fttR','tftR'):
    rs=[r for r in rows if r['rule']==rule]
    print(rule, 'live=', [r['q'] for r in rs if not r['dead']],
          'dead=',[r['q'] for r in rs if r['dead']])
live=[r for r in rows if not r['dead']]
print('Verified:',len(live),'live copies,',len(rows)-len(live),'forced-hit copies')
print('Largest padding:',max(r['W_padding'] for r in live),
      'largest block length:',max(r['mY'] for r in live),
      'largest commutator valuation:',max(r['commutator_v2'] for r in live))
out=Path(__file__).resolve().parents[1]/'output'/'live_labels.json'
out.parent.mkdir(parents=True,exist_ok=True)
out.write_text(json.dumps(rows,indent=2)+'\n')
