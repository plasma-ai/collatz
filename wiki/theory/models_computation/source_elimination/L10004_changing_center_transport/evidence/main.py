"""Original-preserving successor-center replay and bounded negative carry after finite crossing."""
from fractions import Fraction as F
import json
from pathlib import Path

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
HERE = Path(__file__).resolve().parent
AREA = HERE.parent.parent
A0, DA = 121033243190, 125524238436
N0, DN = 181549864782, 188286357654


def need(name, condition):
    if not CHECKER.check(name, condition):
        raise ValueError(name)


def native(y, cap, c0=-10):
    z, o, c = (y + c0) % (1 << (cap + 8)), 0, c0
    rows, word = [(o, c)], []
    for t in range(cap):
        b = z & 1
        word.append(b)
        if b:
            o, c, z = o + 1, 3*c + 2**t, (3*z + 1)//2
        else:
            z //= 2
        rows.append((o, c))
    return rows, word


def originals():
    path = AREA / 'L10002_center_exit_mergers/evidence/assets/originals.json'
    return json.loads(path.read_text())


def v2(n):
    if not n:
        raise ValueError('v2 of zero: insufficient precision or false nonzero hypothesis')
    return (n & -n).bit_length() - 1


def first_meeting(y, rows, cap, mod):
    best = None
    for d in range(-cap, cap + 1):
        z, p, c = (pow(3, d, mod)*y - 1) % mod, 0, -1
        for t in range((best[0] if best else cap + 1)):
            if rows[t] == (d+p, c):
                best = (t, d)
                break
            if z & 1:
                p, c, z = p+1, 3*c+2**t, (3*z+1)//2
            else:
                z //= 2
    return best


def carry(a,cap):
    mod=1 << (cap+8)
    y=pow(3,a,mod)
    rows,word=native(y,cap)
    b=next((t for t,(_,c) in enumerate(rows) if c>=-2**t),None)
    tau=next((t for t,(_,c) in enumerate(rows) if c>0),None)
    need('finite tested crossing and carry', b is not None and b>=10 and tau is not None)
    ob,cb=rows[b]
    need('crossing still negative', cb<0)
    odd=[]
    for t in range(b,tau):
        o,c=rows[t]
        q=o-ob
        need('negative-phase odd count', c<0 and 4*q<7*b)
        need('negative carry height', -c<=-cb*3**q<2**b*3**q<3**(b+q))
        need('original coefficient height', o<=b+q)
        z=-F(c,3**o)
        need('uniform reduced height', max(abs(z.numerator),z.denominator)<3**(3*b))
        if word[t]:
            need('odd-checkpoint exact valuation', v2((z.denominator*y-z.numerator)%mod)==t)
            need('integer upper envelope of Yu bound', t<3*2**31*b*a.bit_length())
            odd.append(t)
            if t>=4*b:
                need('late O forces positivity', rows[t+1][1]>0)
    need('last negative point is odd', tau-1 in odd)
    need('first positive constant bound', 0<rows[tau][1]<2**(tau-1))
    return b,tau,rows,word


def centers(a,rows,word):
    cap=len(word)
    mod=1 << (cap+8)
    y=pow(3,a,mod)
    envelope=2**31*a.bit_length()
    s,count=0,0
    for _ in range(80):
        while s<cap and not word[s]:
            s+=1
        if s==cap:
            break
        k=0
        while s+k<cap and word[s+k]:
            k+=1
        if s+k==cap:
            break
        o,c=rows[s]
        if s:
            z=-F(c+2**s,3**o)
            need('native run unit', z.numerator%2 and z.denominator%2)
            need('native run height', max(abs(z.numerator),z.denominator)<=11*3**s)
            need('native run exact valuation', v2((z.denominator*y-z.numerator)%mod)==s+k)
            need('native run envelope', s+k<envelope*(s+3))
        r=-F(3**k-2**k,3**k-2**(k+1))
        z=(2**s*r-c)/3**o
        need('actual pulled-back unit', z.numerator%2 and z.denominator%2)
        need('actual pulled-back height', max(abs(z.numerator),z.denominator)<=11*3**(s+k))
        e=s
        while e<cap and word[e]==int((e-s)%(k+1)<k):
            e+=1
        if e==cap:
            break
        need('actual center exit valuation', v2((z.denominator*y-z.numerator)%mod)==e)
        need('actual center exit envelope', e<envelope*(s+k+3))
        if s:
            need('composed envelope', e<envelope**2*(s+3)+3*envelope)
        count+=1
        s=e
    return count


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    e,ln2,ln3,ln6=F(27183,10000),F(6931,10000),F(10987,10000),F(17918,10000)
    yu=29*F(1,9)*(128*e)**2*81*16*(4+ln6)/(2*ln2)**3
    need('rational Yu constant', yu<F(11,10)*10**9)
    need('D absorbs logarithms', F(11,10)*10**9*ln3**2<2**31)
    need('elementary exponential comparisons', 3**7>2**11 and 3**5<2**8)
    for r in originals():
        a,n=A0+DA*r['j'],N0+DN*r['j']
        b,tau,rows,word=carry(a,1800)
        need('original carry fixtures', (b,tau)==(r['tb'],r['positive']))
        need('positive constant at original price', tau<n-1)
        count=centers(a,rows,word)
        need('80 actual centers per original', count==80)
        print(f"{r['label']}: b={b} tau={tau} centers={count}")
    for a in range(6,4099,4):
        carry(a,2048)
    need('candidate-to-carry constant', F(3*2**31*32)/ln2<2**39)
    need('conditional window endpoint', 2**39*(60*F(6932,10000))**2+1<F(3*(2**60-2),140))
    need('conditional window increasing gap', F(3,140)>2**40*60*F(6932,10000)/2**60)
    for multiplier,increment,source,y,expected in ((3,-1,5,9,None),(5,1,13,25,190)):
        x,c,o=source,source-y,0
        first=None
        points=set()
        for t in range(1,513):
            if x&1:
                c=multiplier*c+increment*2**(t-1)
                o+=1
                x=(multiplier*x+increment)//2
            else:
                x//=2
            need('control affine identity', 2**t*x==multiplier**o*y+c)
            if c>0 and first is None:
                first=t
            points.add(x)
        need('control first positive carry', first==expected)
        need('control remains in positive cycle', points==({5,7,10} if multiplier==3 else {13,33,83,208,104,52,26}))
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
