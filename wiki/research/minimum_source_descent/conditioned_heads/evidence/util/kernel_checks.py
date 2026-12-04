"""Exact endpoint-flow identity and a rigorous pure-A kernel tail.

Finite checks supplement the all-order argument on L12179 and the research page.
"""
import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from .kernels import exact_table
from .words import info

def residue(x, j):
    m = 3 ** j
    return x.numerator * pow(x.denominator, -1, m) % m if j else 0

def check_flow(bits, tables):
    x, c, j, total = (F(0), F(1), 0, F(0))
    for b in bits:
        if b == '1':
            x, c, j = ((3 * x + 1) / 2, 3 * c / 2, j + 1)
            alt, c0, jj = (2 * x, F(1, 2), j)
        else:
            x, c = (x / 2, c / 2)
            if residue(x, 1) != 2:
                continue
            alt, c0, jj = ((2 * x - 1) / 3, F(3, 2), j - 1)
        total += (c0 / c) ** 2 * tables[jj][residue(alt, jj)]
    if not total == tables[j][residue(x, j)] / c ** 2 - 1:
        raise ValueError((bits, total))
    return total

def main():
    gs = [[F(1)]]
    for j in range(1, 7):
        gs.append(exact_table(j, gs[-1]))
        if sum(gs[-1]) != 3**j or not all(0 <= x <= 3**j for x in gs[-1]):
            raise ValueError(('kernel Haar sum and bounds', j))
    if gs[1] != [F(0), F(3, 5), F(12, 5)]:
        raise ValueError('one-trit kernel used in the fiber bound')
    checked = 0
    for k in range(1, 4):
        for word in product('AB', repeat=k):
            for tag in ('own', 'F'):
                bits = ''.join(('110' if c == 'A' else '101' if tag == 'own' else '011' for c in word))
                if bits[0] != '1':
                    continue
                check_flow(bits, gs)
                checked += 1
    if checked != 21:
        raise ValueError('endpoint-flow domain coverage')
    rows = []
    lam, r = (F(9, 8), F(162, 169))
    for j in range(1, 7):
        for q in (14, 20):
            actual = gs[j][-q % 3 ** j] / lam ** j
            bound = F(q * q, 16) * r ** j
            if not actual <= bound:
                raise ValueError((j, q, actual, bound))
            rows.append(dict(J=j, q=q, normalized=float(actual), bound=float(bound)))
    tails = []
    coeff = F(29, 25) * (F(196, 128) * r + F(400, 256) * r * r) / (1 - r * r)
    for k in (20, 50, 100, 150, 200):
        bound = coeff * r ** (2 * k)
        tails.append(dict(K=k, upper=float(bound), exact=str(bound)))
    x = F(19, 11)
    orbit = [x]
    for bit in '1110':
        if not x.numerator % 2 == int(bit):
            raise ValueError('evidence obligation failed')
        x = (3 * x - 1) / 2 if bit == '1' else x / 2
        orbit.append(x)
    if not x == orbit[0]:
        raise ValueError('evidence obligation failed')
    out = dict(flow_identities=checked, exact_kernel_levels=6, checks=rows, pure_A_tail=tails, rational_cycle=list(map(str, orbit)), rational_cycle_potential_product='2^3/4=2>1', scope='Pure-A forced residues only; not arbitrary switching or residual positivity')
    print(json.dumps({k: v for k, v in out.items() if k not in ('checks', 'pure_A_tail')}))
    print(json.dumps([dict(K=t['K'], upper=t['upper']) for t in tails]))
