"""Native first tests of overlapping price edits and original-price transport."""
from fractions import Fraction as F
from pathlib import Path
import json

OUT = Path(__file__).resolve().parents[1] / 'output'


CHECK_COUNT = 0


def need(ok, label):
    global CHECK_COUNT
    CHECK_COUNT += 1
    if not ok:
        raise RuntimeError(label)


def follow(x, word, a=3, c=1):
    values = [x]
    for b in word:
        need((x & 1) == (b == 'O'), 'every specified branch is native')
        x = (a*x+c)//2 if b == 'O' else x//2
        values.append(x)
    return x, values


def affine(word, a=3, c=1):
    p, q = F(1), F(0)
    for b in word:
        p, q = (a*p/2, (a*q+c)/2) if b == 'O' else (p/2, q/2)
    return p, q


def canonical(R):
    return R >= 2 and R % 2 == 0 and R % 3 != 0


native = 0
for h in range(1, 41):
    W, V = 'O'*h+'EE', 'E'+'O'*(h-1)+'EO'
    p, q = affine(W)
    pp, qq = affine(V)
    need(p == pp and q == qq-p, 'complete overlapping affine identity')
    for a, c in [(3, -1), (5, 1)]:
        p, q = affine(W, a, c)
        pp, qq = affine(V, a, c)
        delta = (qq-q)/p
        expected = c*(sum((F(2**(r-1), a**r) for r in range(1, h)), F(0))
                      + F(3*2**(h-1), a**h))
        need(p == pp and delta == expected, 'native-map edit constant')
        if a == 3:
            need(delta == -1, 'minus-map raw input rises by one')
        else:
            need(F(1, 3) < delta < 1 and delta.denominator != 1,
                 'five-map counterpart is never integral')
    for u in range(1, 42, 2):
        if u % 3 == 0 or 3**h*u % 4 != 1:
            continue
        R = 2**h*u
        target, _ = follow(R-1, W)
        need(follow(R-2, V)[0] == target, 'edited ordinary input')
        if h >= 2:
            Q, Dword = R//2, 'O'*(h-1)+'EO'
        else:
            z = (u-1)//2
            Q, v = z+1, 0
            while Q % 3 == 0:
                Q //= 3
                v += 1
            Q *= 2**v
            Dword = 'O'*(v+1)
        need(canonical(Q) and Q < R, 'full canonical price after normalization')
        need(follow(Q-1, Dword)[0] == target, 'full canonical donor clock')
        native += 1

W = 'O'*6+'E'*10+'O'+'E'*6
V = 'O'*5+'E'*2+'O'+'E'*14+'O'
R, Q = 16013888, 16012000
need(len(W) == len(V) == 23 and W.count('O') == V.count('O') == 7,
     'paired-edit global lengths and odd ordinals')
need(follow(R-1, W)[0] == follow(Q-1, V)[0] == 4175,
     'paired edit has the claimed literal meeting')
need(canonical(R) and canonical(Q) and R-Q == 1888,
     'paired original price')
need(1+7*2**11 == 3**5*59, 'paired full ternary divisor')

target, source64 = follow(63, 'O'*6+'EE')
_, donor32 = follow(31, 'O'*5+'EO')
_, donor28 = follow(27, 'OOE'+'O'*5+'EO')
need(target == donor32[-1] == donor28[-1] == 182,
     'both canonical normalizations and their distinct clocks')
need(min(source64[1:]) > source64[0], 'meeting before own value descent')

# The full symbolic original-price differences, valid at every native R.
need(9**9-2*8**9 == 118985033 > 0, 'first local donor remains unpaid')
need(3*9**9-8**10 == 88519643 > 0, 'second local donor remains unpaid')
need(12*9**9-8**10 == 3575304044 > 0, 'second price constant')
prefix = 'OOE'*10+'EOOO'
p, q = affine(prefix)
den = 2**len(prefix)
residue = (-int(q*den)*pow(3, -prefix.count('O'), den)) % den
priced_examples = []
for k in range(12):
    R = residue+1+k*den
    if not canonical(R):
        continue
    follow(R-1, prefix)
    S = follow(R-1, 'OOE'*9)[0]+1
    need(F(S) == F(9, 8)**9*(R+4)-4, 'entire incoming original history')
    Q1, Q2 = S//2, (3*S+4)//8
    target = follow(S-1, 'OOEE')[0]
    need(follow(Q1-1, 'OEO')[0] == follow(Q2-1, 'O')[0] == target,
         'both local donors are native')
    need(canonical(Q1) and canonical(Q2) and Q1 > Q2 > R,
         'locally cheaper still exceeds unchanged original')
    need(F(Q1-R) == F((9**9-2*8**9)*R+4*(9**9-8**9), 2*8**9),
         'first exact incoming-price difference')
    need(F(Q2-R) == F(88519643*R+3575304044, 8**10),
         'second exact incoming-price difference')
    priced_examples.append(dict(R=R, Q1=Q1, Q2=Q2))

# A raw price increase at the minus control is not enough: stripping its
# first E can still create a locally cheaper donor. Check the true scope.
need(follow(41, 'OOOEE', 3, -1)[0] == follow(21, 'OOEO', 3, -1)[0] == 34,
     'minus control admits this local merger')
for minimum, h in [(5, 2), (17, 4)]:
    x = follow(minimum, 'O'*h+'E', 3, -1)[0]
    need(x % 2 == 1, 'two-E guard fails at the minimum of the control cycle')
need(21 > 17, 'local minus payer is unpaid against its cycle minimum')

out = dict(native_overlap_examples=native, paired=dict(R=16013888,Q=16012000,target=4175),
           source64=source64, donor32=donor32, donor28=donor28,
           incoming_price_examples=priced_examples,
           controls='minus local merger exists but misses cycle minima; five input is nonintegral')
(OUT/'price_edits.json').write_text(json.dumps(out, indent=2)+'\n')
print(json.dumps(out, indent=2))
print('overlap, paired cancellation, full incoming price, and native controls: passed')
