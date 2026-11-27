"""Direct affine annihilation of actual TM tail modes or full tail terms."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)
sys.path.insert(
    0, str(ROOT / 'wiki/theory/g1_tower/L3981_two_prime_complete_price/evidence/util')
)
import digit_price as dp

check = dp.gd.check

import math
import sys
import time
from pathlib import Path

from flint import fmpq_mat

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import digit_price as dp

gd, sh, Q = (dp.gd, dp.sh, dp.Q)


def term(k, j, s):
    n = 2 * k + j
    E = k + j // 2 + (gd.eps(k + j // 2) if j % 2 == 0 else 1)
    return (
        16
        * sh.csk.C7
        * sh.csk.R**E
        * sh.csk.q ** gd.ch2(n)
        * sh.csk.cs[s]
        * sh.csk.zs[s] ** n
    )


def run(N, a, kind):
    ts = time.monotonic()
    al = gd.heads(a + N - 1)

    def mode(k, l):
        if kind == 'modes':
            return term(k, l // 2, l % 2)
        return term(k, l, 0) + term(k, l, 1)

    last = N - 2
    entries = [[mode(a + i, l) for l in range(N - 1)] for i in range(N)]

    def det(x):
        return fmpq_mat(
            N, N, [v for i in range(N) for v in [27 * x + al[a + i]] + entries[i]]
        ).det()

    c0 = det(Q(0))
    c1 = det(Q(1)) - c0
    poly = sh.Poly([c0, c1])
    check(poly(Q(7)) == det(Q(7)), 'mode_annihilator.py: poly(Q(7))==det(Q(7))')
    pp, den, gcd = sh.primitive(poly)
    co = [int(c) for c in pp]
    if co[-1] < 0:
        co = [-c for c in co]
    check(
        len(co) == 2 and math.gcd(*co) == 1,
        'mode_annihilator.py: len(co)==2 and math.gcd(*co)==1',
    )
    pp = sh.Poly(co)
    norm = sum(abs(c) for c in co)
    bits = max(8192, norm.bit_length() + 1024)
    x0 = dp.source(bits)
    val = sh.evalmod(pp, x0, 1 << bits)
    check(val, 'mode_annihilator.py: val')
    H = sh.valuation(val, 2)
    x1 = dp.source(bits + 257)
    check(x1 % (1 << bits) == x0, 'mode_annihilator.py: x1%(1<<bits)==x0')
    check(
        sh.valuation(sh.evalmod(pp, x1, 1 << bits + 257), 2) == H,
        'mode_annihilator.py: sh.valuation(sh.evalmod(pp,x1,1<<(bits+257)),2)==H',
    )
    raw_H = sum(gd.vq(mode(a + i, N - 1 - i), 2) for i in range(N))
    k2 = min(gd.vq(c, 2) for c in poly)
    predicted = raw_H - k2
    check(predicted == H, 'mode_annihilator.py: predicted==H')
    ints = [int(c * den) for c in poly]
    cc = math.gcd(*ints)
    c6 = cc // (2 ** sh.valuation(cc, 2) * 3 ** sh.valuation(cc, 3))
    return dict(
        kind=kind,
        N=N,
        a=a,
        H=H,
        predicted_H=predicted,
        norm_bits=math.log2(norm),
        gain=H - math.log2(norm),
        positive_gain=norm < 1 << H,
        positive_coefficient_guard=all(c > 0 for c in co),
        coefficients=[str(c) for c in co],
        denominator=str(den),
        gcd=str(gcd),
        gcd_6free_bits=math.log2(c6),
        gcd_6free=str(c6),
        k2=k2,
        k3=min(gd.vq(c, 3) for c in poly),
        bits=bits,
        elapsed=time.monotonic() - ts,
    )
