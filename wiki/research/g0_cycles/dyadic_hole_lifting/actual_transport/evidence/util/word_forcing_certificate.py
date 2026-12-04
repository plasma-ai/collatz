"""Exact first tests of the word-forcing repairs, including native controls."""
from fractions import Fraction as F
from itertools import product, combinations
import json

def require(ok, message):
    if not ok: raise ArithmeticError(message)

def v2(n):
    n = abs(n)
    return (n & -n).bit_length()-1 if n else 1000000

def aff(w, a=3, b=1):
    p, c = F(1), F(0)
    for e in w: p, c = a*p/2**e, (a*c+b)/2**e
    return p,c

word_pairs = 0; max_loss = None
for r in range(1,10):
    groups = {}
    for w in product((1,3), repeat=r):
        f = sum(w); p,c = aff(w)
        cc = int(c*2**f)
        residue = ((2**f-cc)*pow(3**r,-1,2**(f+1))) % 2**(f+1)
        groups.setdefault(f,[]).append((w,residue))
        # Independently decode the affine map, retaining the final letter.
        remaining, length, total = cc,r,f; decoded=[]
        while length>1:
            e = v2(remaining-3**(length-1))
            decoded.append(e)
            remaining = (remaining-3**(length-1))//2**e
            total -= e; length -= 1
        decoded.append(total)
        require(tuple(decoded)==w, 'affine map decoding')
    for f, ww in groups.items():
        for (w,x),(w2,y) in combinations(ww,2):
            require(v2(x-y)<=f-3,'equal-total word forcing')
            word_pairs += 1
            loss = f-v2(x-y)
            max_loss = min(max_loss,loss) if max_loss else loss

# The proposed overlap conditions alone do not distinguish two all-one periods.
# The new proof uses the exact slope equation and density instead.
n,F1,d,n2,F2,d2,r,f = 5,5,3,7,7,5,20,20
W = [1]*60
require(all(W[i]==W[i+n] for i in range(40)), 'period n')
require(all(W[i]==W[i+n2] for i in range(40)), 'period n prime')
require(F1-d==F2-d2, 'V offset')
require(abs(F1-F2)<4, 'S coarse size')
require(F(3**n-2**(F1-d),2**d-1)!=F(3**n2-2**(F2-d2),2**d2-1),
        'the full slope equation distinguishes the overlap example')

# E3 forward's only suffix-compatible family fails by 4P at every tested r.
e3_family = 0
for r in range(1,101):
    p,cw = aff([1]*r)
    pu,cu = aff([3]+[1]*(r-1))
    left = F(23,4)*cu+F(19,4)
    right = -F(11,16)*p+cw
    require(left-right==4*p,'E3 forward affine defect')
    e3_family += 1

controls=[]
for multiplier,offset,start in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17)]:
    x=start; xs=[]; word=[]
    while x not in xs:
        require(len(xs)<100,'control cycle bound')
        xs.append(x); q=multiplier*x+offset; e=v2(q)
        require(e>=1,'odd control input')
        x=q//2**e; word.append(e)
    require(x==start,'control full cyclic closure')
    p,c=aff(word,multiplier,offset)
    require(p*start+c==start,'control affine return')
    phi=F(-offset,multiplier-2)
    require(aff([1],multiplier,offset)[0]*phi+aff([1],multiplier,offset)[1]==phi,
            'native fixed point and shifted constant')
    controls.append(dict(multiplier=multiplier,offset=offset,start=start,
                         states=xs,word=word,one_letter_fixed_point=str(phi)))
print(json.dumps(dict(word_pairs=word_pairs,tight_loss=max_loss,
                      e3_family=e3_family,overlap_example=[5,5,3,7,7,5],
                      native_controls=controls),indent=2))
