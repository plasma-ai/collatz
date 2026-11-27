"""First test for bounded-defect return words, with exact convergent lifts.

The controls are positive full-H2 sources, not divergent counterexamples.
For large lifting exponents the integer is specified symbolically; the
congruence, prefix affine inequalities and power-of-two tail certify it.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


def need(p, message):
    if not p:
        raise ArithmeticError(message)


def affine(word):
    a, c = 1, 0
    for i, bit in enumerate(word):
        if bit == '1':
            a, c = 3*a, 3*c+2**i
    return a, c, 2**len(word)


def lift(word):
    A,C,Q = affine(word)
    L,O = len(word), word.count('1')
    need(C % 3 != 0, 'unit affine constant')
    e = 0 if C % 3 == 1 else 1
    order = 2
    for j in range(1,O):
        options = [e+k*order for k in range(3)
                   if pow(2,e+k*order,3**(j+1)) == C % (3**(j+1))]
        need(len(options) == 1, 'unique logarithm lift')
        e = options[0]
        order *= 3
    while e-L < 2 or e <= C.bit_length():
        e += order
    h = e-L
    need(pow(2,L+h,A) == C % A, 'positive integer endpoint lift')
    need(h >= 2 and e > C.bit_length(), 'positive source')
    # n=(2^(L+h)-C)/3^O.  Parity-word bijection identifies this exact source.
    tested = False
    if L+h <= 100000:
        n = (2**(L+h)-C)//A
        x = n
        for bit in word:
            need(x % 2 == int(bit), 'actual parity of same lift')
            x = (3*x+1)//2 if x%2 else x//2
        need(x == 2**h, 'actual power-of-two endpoint')
        tested = True
    return dict(word=word,L=L,O=O,C=C,h=h,source_formula='(2^(L+h)-C)/3^O',
                full_forward_replay=tested)


A,B = '110'*3+'10','110'*4+'10'
# Any length-15 window meets at most three blocks, since each has length
# at least 11. This covers every boundary placement of a forbidden word.
for blocks in product((A,B),repeat=3):
    need('110'*5 not in ''.join(blocks),'bounded pure 110 stretches')
checks = []
for w in (A,B,A+B,A+B+B+A,A*8):
    aa,cc,dd = affine(w)
    # Every selected macroblock increases every positive x; every prefix
    # remains >= x inside its own macroblock (the final 10 is compensated).
    for block in (A,B):
        for k in range(1,len(block)+1):
            p,c,q = affine(block[:k])
            need(p >= q, 'prefix has expansion slope')
            need(c >= 0, 'positive affine offset')
        r,c,q=affine(block)
        need(r > q, 'strict block expansion')
        need(F(c+5*q-5*r,q) == F(3,2), 'center-five defect injection')
    need('111' not in w and w[-1]=='0', 'depth-two prefix and halving join')
    checks.append(lift(w))

need([r['h'] for r in checks[:2]]==[1122,8412],'resolved ordinary lift exponents')
need(sum(r['full_forward_replay'] for r in checks)==2,'exact forward-replay scope')

report=dict(blocks=[dict(word=w,affine=affine(w)) for w in (A,B)],controls=checks)
OUT=Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(exist_ok=True)
out=OUT/'defect_controls.json'
out.write_text(json.dumps(report,indent=2)+'\n')
for row in checks:
    print({k:row[k] for k in ('L','O','C','h','full_forward_replay')})
print('All prefix expansions, center carries and convergent lifts checked.')

# A bounded orbit and a paid initial row do not imply that any edge exists.
# Constants: Ca=Cv=c=1, CJ=1/4, eta=0.  Free local bodies at X=1,2.
from math import gcd, isqrt
def core(z):
    for p in (2,3):
        while z%p == 0:
            z//=p
    return z
for X in (1,2):
    rows=sorted({F(N,a) for a in range(1,isqrt(X**3)+1)
                 for N in range(1,a*X+1)})
    eligible=[]
    for i,x in enumerate(rows):
        for y in rows[i+1:]:
            if y < X:
                continue
            ratio=y/x
            R,S=ratio.numerator,ratio.denominator
            price=y*F(core(R)*core(S)*core(R-S),R)
            eligible.append(price)
            need(price > F(1,4), 'boundedness does not supply a paid edge')
    print('Bounded free-body counterexample:',X,rows,'minimum price',min(eligible,default=None))
