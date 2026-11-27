"""Rebuild the complete finite enclosing bank and its supported prime interface.

The filter uses actual pair differences through cut148 and initial cores.
This is an enclosing support test, not acquisition or whole-source forcing.
"""
from fractions import Fraction as F
from math import gcd, isqrt, prod
from pathlib import Path
import json
import sys
import time

ROOT = Path(__file__).resolve().parents[6]
OUT = Path(__file__).resolve().parents[1] / 'output'
sys.path.insert(0, str(ROOT / 'wiki/theory/g2_divergence/L12992_paid_source_supported_exchange_paths/evidence/util'))
import support_bank as sb


def strip(x, s):
    while (g := gcd(x, s)) > 1:
        x //= g
    return x


def balanced(values):
    while len(values) > 1:
        values = [prod(values[i:i+2]) for i in range(0, len(values), 2)]
    return values[0]


def build():
    xs, ss = [sb.N0], [0]
    for _ in range(150):
        x = xs[-1]
        xs.append((3*x+1)//2 if x % 2 else x//2)
        ss.append(ss[-1] + x % 2)
    A, B = sb.INIT
    q0 = F(A*sb.N0+B, A)
    U0 = sb.unit(q0.numerator)
    xlo = min(xs[71:149])
    hmax = max(2*isqrt(x**3)**2*x for x in xs[71:149])
    cap = isqrt((hmax+2*xlo-1)//(2*xlo)) + 1
    trs = sb.triples(xlo, cap)
    if len(trs) != 45305:
        raise RuntimeError('unexpected regenerated enclosing bank')
    pool = balanced([U0, 11] + [abs(xs[j]-xs[i]) for j in range(1, 149)
                                for i in range(j) if xs[j] != xs[i]])
    good = [t for t in trs if strip(t[3], pool) == 1]
    return xs, ss, q0, U0, trs, good


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    xs,ss,q0,U0,trs,good=build()
    if len(good)!=61:
        raise RuntimeError('complete supported bank size')
    expected=(10460594176,10460353203,240973,300493331)
    for p in (43,3301):
        selected=[tuple(t[:4]) for t in good if t[3]%p==0]
        if selected!=[expected]:
            raise RuntimeError('unique complete supported prime interface')
        if (U0*11)%p==0:
            raise RuntimeError('target prime already present initially')
    M,Q,D,CS=expected
    if not (M==1247*2**23 and Q==3**21 and D==73*3301 and 1247==29*43):
        raise RuntimeError('native target factors')
    result=dict(source=str(sb.N0),first_payment=71,window=[71,148],
                triples=len(trs),supported_triples=len(good),unique_target=expected)
    (OUT/'supported_interface.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
