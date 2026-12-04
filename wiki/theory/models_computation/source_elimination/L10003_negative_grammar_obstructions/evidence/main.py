"""Negative grammar classification, two all-offset rational obstructions and actual first-exit tests."""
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


def rational_word(y, prefix, cap, expected_b):
    x, c, o = y-10, -10, 0
    first = None
    for t in range(cap+1):
        need('rational affine identity', 2**t*x==3**o*y+c)
        if first is None and c>=-2**t:
            first=t
        if t==cap:
            break
        b = x.numerator & 1
        need('rational native letter', b==int(t<len(prefix) and prefix[t]=='O'))
        if b:
            c,o,x=3*c+2**t,o+1,(3*x+1)/2
        else:
            x/=2
        if t+1<len(prefix):
            need('earlier negative source constant', c < -1 and c%2==1)
    need('rational first crossing', first==expected_b)
    need('rational zero tail', x==0)
    return c


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    values={-1}
    for t in range(17):
        need('negative grammar at '+str(t), {c for c in values if c<0}=={-2**r for r in range(t+1)})
        need('ternary units at '+str(t), all(c%3 for c in values))
        need('109 absent at '+str(t), 109 not in values)
        if t<16:
            values |= {3*c+2**t for c in values}
    need('negative zero-tail constant', rational_word(F(745,81),'OOOO',40,10)==-745)
    need('positive zero-tail constant', rational_word(-F(109,2187),'OOOOEEEEOOEEEEO',40,13)==109)
    need('109 last-O predecessors', [(109-2**s)//3 for s in (0,2,4,6)]==[36,35,31,15])
    # The proof gives an all-time cutoff; this finite set also checks it.
    values={-1}
    for t in range(7):
        if t==4:
            need('max G4', max(values)==11)
        values |= {3*c+2**t for c in values}
    need('109 absent at the complete positive-odd cutoff', 109 not in values)
    # A new positive carry immediately after a zero tail need not capture.
    for prefix,expected_count in (('OOOO',15),('OOOOEEEEOOEEEEO',12)):
        o,c=0,-10
        for t,b in enumerate(prefix):
            if b=='O':
                o,c=o+1,3*c+2**t
        captures=[]
        for v in range(15,161):
            cap,mod=v+1,1 << (v+9)
            y=(2**v-c)*pow(3**o,-1,mod)%mod
            rows,bits=native(y,cap)
            need('actual zero-tail exit word', bits==[int(b=='O') for b in prefix]+[0]*(v-len(prefix))+[1])
            need('actual exit carry', rows[-1]==(o+1,2**v+3*c))
            hits=[]
            for d in range(-cap,cap+1):
                cr,_=native(pow(3,d,mod)*y%mod,cap,-1)
                if rows[-1]==(d+cr[-1][0],cr[-1][1]):
                    hits.append(d)
            if hits:
                captures.append(v)
        need('complete finite exit-capture count', len(captures)==expected_count)
        print(f'{prefix}: immediate captures {len(captures)}/146')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
