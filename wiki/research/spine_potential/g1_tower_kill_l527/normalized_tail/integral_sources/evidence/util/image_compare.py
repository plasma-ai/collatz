"""Exact minima of the actual L3295 images versus root escape.

For each (h,n,r,k): projection image J0=J(n,r,k), smaller image
Js=J(n-1,r+1,k+1).  Reported, all in bits:
  V, det, odd index I=det/2^V, exact 1-norm lambda_1, lambda_2;
  Dirichlet lattice D_V(rho) at the same V and its exact minima;
  root range: a hypothetical integer bank M has I*(-M,1) in J, so
    M >= lambda_1(J)/I - 1 (J-certified) and M >= lambda_1(D_V)-1;
  realized escape margins m_J=V-log2 lambda_2(J), m_D=V-log2 lambda_2(D_V);
  source-basis margins: m_S=V-log2 max_j |ev(b_j)|_1 over the LLL source
    basis (an M-independent certificate: some b_j escapes for every M),
    m_T=V-log2(max_j |Q_j|_1 * opnorm(ev)) (triangle inequality only);
  L3295 bound with exact minima: V-log2(lambda_1(P0)+2|gamma|lambda_2(K0)).
"""

from checks import require
import json, sys, time
from math import gcd, lcm, log2
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import image_minima as im
from image_minima import single, source, raw_pair, fmpq, residue, phi
from lattice2 import minima1, dirichlet, n1


def bits(x):
    x = abs(x)
    if isinstance(x, int):
        return x.bit_length()
    return round(log2(float(x)) if x < 2**1000 else log2(float(x / 2**900)) + 900, 2)


def analyse(h, n, r, k):
    j = single(h, n, r, k)
    V = j['V']
    u, v = map(tuple, j['hnf'])
    l1, l2, x1, x2 = minima1(u, v)
    odd = j['det'] >> V
    require(
        odd << V == j['det'] and odd % 2 == 1,
        "exact obligation: odd << V == j['det'] and odd % 2 == 1",
    )
    prec = max(1024, 2 * V + 64)
    rho = residue(3, 1, 1, h, prec)
    d1, d2, y1, y2 = dirichlet(V, rho)
    sc = j['scale']
    src = source(h, n, r)
    evs = [[sc * x for x in raw_pair(P, Q, k, h)] for P, Q in src]
    require(
        all((z.denominator == 1 for e in evs for z in e)),
        'exact obligation: all((z.denominator == 1 for e in evs for z in e))',
    )
    evn = max((sum((abs(int(z)) for z in e)) for e in evs))
    qn = max((sum((abs(int(z)) for z in Q)) for P, Q in src))
    q = fmpq(3, 2)
    op = 0
    for i in range(n + 1):
        Q = [fmpq(int(t == i)) for t in range(n + 1)]
        P = [q ** (-phi(t - i, h)) if t >= i else fmpq(0) for t in range(n + 1)]
        e = [sc * x for x in raw_pair(P, Q, k, h)]
        op = max(op, sum((abs(z) for z in e)))
    return dict(
        V=V,
        det_bits=j['det'].bit_length(),
        odd_bits=odd.bit_length(),
        l1=l1,
        l2=l2,
        d1=d1,
        d2=d2,
        l1_bits=bits(l1),
        l2_bits=bits(l2),
        d1_bits=bits(d1),
        d2_bits=bits(d2),
        root_J_bits=round(log2(l1) - log2(odd), 2),
        root_D_bits=bits(d1),
        m_J=round(V - log2(l2), 2),
        m_D=round(V - log2(d2), 2),
        m_S=round(V - log2(evn), 2),
        m_T=round(V - log2(qn) - bits(op), 2),
        source_rank=len(src),
        source_max_bits=qn.bit_length(),
        ev_max_bits=evn.bit_length(),
        op_bits=bits(op),
        scale=str(sc),
    )


def run(h, n, r, k):
    t = time.monotonic()
    a0 = analyse(h, n, r, k)
    a1 = single(h, n, r, k + 1)
    s = analyse(h, n - 1, r + 1, k + 1)
    V = max(a0['V'], a1['V'])
    al0, al1 = (1 << V - a0['V'], 1 << V - a1['V'])
    gamma = -al1 * a1['scale'] * fmpq(2 ** (k + 2), 3) / fmpq(s['scale'])
    require(gamma.denominator == 1, 'exact obligation: gamma.denominator == 1')
    gamma = abs(int(gamma))
    bound = al0 * a0['l1'] + 2 * gamma * s['l2']
    return dict(
        h=h,
        n=n,
        r=r,
        k=k,
        V=V,
        gamma_bits=gamma.bit_length(),
        L3295_exact_margin=round(V - log2(bound), 2),
        projection={x: y for x, y in a0.items() if x not in ('l1', 'l2', 'd1', 'd2')},
        smaller={x: y for x, y in s.items() if x not in ('l1', 'l2', 'd1', 'd2')},
        seconds=round(time.monotonic() - t, 1),
    )
