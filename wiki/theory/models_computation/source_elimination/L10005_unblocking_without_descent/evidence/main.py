"""One fixed positive original refutes mandatory descent and reciprocal-budget repayment."""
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


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    r=next(r for r in originals() if r['label']=='carry_counterexample')
    a,n=A0+DA*r['j'],N0+DN*r['j']
    word='OOOO'+'OOOOOEEE'*26
    length=len(word)
    mod=1 << (length+9)
    y=pow(3,a,mod)
    rows,bits=native(y,length+1)
    need('prescribed native word and odd endpoint', bits==[int(b=='O') for b in word]+[1])
    b=next(t for t,(_,c) in enumerate(rows) if c>=-2**t)
    need('first floor crossing', b==204)
    mus=[F(3**o,2**t) for t,(o,c) in enumerate(rows)]
    need('no multiplicative descent through crossing', min(mus[:b+1])==1)
    q,p=3**9-2**10,9*(3**9-2**10)-2**9
    v=v2((q*y-p)%mod)
    need('initial exact exit', v==10 and 2+v2(a-2)==9)
    budget=mus[v]*(9-F(2**9,3**9))
    need('exact residual budget', budget==F(176635,1024))
    need('failure of reciprocal-budget inference', min(mus[v:b+1])/mus[v]>1/budget)
    need('complete no formal meeting through 212', first_meeting(y,rows,length,mod) is None)
    need('original clock and price inequalities', 1<=a-length<a+length<n-1 and 2*length+10<n//35)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
