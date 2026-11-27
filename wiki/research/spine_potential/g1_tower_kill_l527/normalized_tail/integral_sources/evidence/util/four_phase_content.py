"""Exact h=4 first test: scalar content, margin, and source norm."""

from checks import require
import json
import sys
from math import log2
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3] / 'pade_images/evidence/util'))
from hgrid import pencil, vp
from residue import residue


def run(h, n):
    prim, content, den = pencil(n, 3, 1, 1, h)
    H = sum(map(abs, prim)).bit_length()
    prec = max(1024, 2 * H + 512)
    m = 1 << prec
    rho = residue(3, 1, 1, h, prec)
    v = 0
    for a in reversed(prim):
        v = (v * rho + a) % m
    require(v, 'exact obligation: v')
    V = vp(v, 2)
    v2 = vp(content, 2)
    v3 = vp(content, 3)
    rest = content // (2**v2 * 3**v3)
    cyclo = []
    for k in range(1, n // 2 + 1):
        z = 3**k - 2**k
        for j in range(1, k):
            if k % j == 0:
                z //= cyclo[j - 1]
        cyclo.append(z)
    lemma = 1
    for k, z in enumerate(cyclo, 1):
        if k >= 2:
            lemma *= z ** max(n - 2 * k, 0)
    require(rest % lemma == 0, 'exact obligation: rest % lemma == 0')
    return dict(
        h=h,
        n=n,
        V=V,
        H=H,
        margin=V - H,
        v3_content=v3,
        odd_content_bits=log2(content) - v2,
        non3_content_bits=log2(rest),
        cyclotomic_bits=log2(lemma),
        extra_content_bits=log2(rest // lemma),
        primitive=prim,
    )
