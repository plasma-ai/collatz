"""Deterministic cyclotomic checks; see the evidence index for scope."""
from checks import require
from fractions import Fraction as F
import itertools
import json
import math
from pathlib import Path
import random
import sys
import flint
from fixtures import p, q, least_t0, native_ok, history, Rstar, GAMMA, V0
from recurrences import bm, cyclotomic, interleaving
sys.set_int_max_str_digits(0)
BASE = Path(__file__).resolve().parents[1] / 'output'

def homogeneous(c, a, b):
    v = c[-1]
    bp = b
    for x in c[-2::-1]:
        v = v * a + x * bp
        bp *= b
    return v

def cyclo_tests():
    out = []
    P = flint.fmpz_poly([1])
    for k in range(1, 129):
        P *= flint.fmpz_poly.cyclotomic(k)
        if k not in (1, 4, 8, 16, 32, 64, 128):
            continue
        c = list(map(int, P.coeffs()))
        h = len(c) - 1
        H = sum(map(abs, c))
        require(k ** 3 <= 8 * h * h, 'cyclotomic: k ** 3 <= 8 * h * h')
        row = dict(k=k, h=h, H_bits=H.bit_length(), charts=[])
        for a, b in ((243, 128), (9, 8), (2187, 2048)):
            ev = homogeneous(c, a, b)
            require(ev > 0, 'cyclotomic: ev > 0')
            N = 2 * h
            ok = a ** (N + 1) * ev > H * b ** (N + 1) * a ** h
            row['charts'].append(dict(p=a, q=b, N=N, named_inequality=ok, log_ratio=(N + 1 - h) * math.log(a / b) + math.log(ev) - h * math.log(b) - math.log(H)))
        out.append(row)
        print('CYCLO', row, flush=True)
    return out

def actual_interleave():
    rr = interleaving()
    wa = list(map(int, rr['period_a']))
    wb = list(map(int, rr['period_b']))
    B = rr['B']
    a = len(wa)
    b = len(wb)
    eps = [wa[i // 2 % a] if i % 2 == 0 else wb[i // 2 % b] for i in range(B)]
    P = flint.fmpz_poly([1])
    indices = (1, 2, a, 2 * a, b, 2 * b)
    for n in indices:
        P *= flint.fmpz_poly.cyclotomic(n)
    c = list(map(int, P.coeffs()))
    h = len(c) - 1
    J = B - h
    require(h == 254, 'cyclotomic: h == 254')
    nz = [(i, x) for i, x in enumerate(c) if x]
    require(all((sum((x * eps[j + i] for i, x in nz)) == 0 for j in range(J))), 'cyclotomic: all((sum((x * eps[j + i] for i, x in nz)) == 0 for j in range(J)))')
    ds = [9 - e for e in eps]
    E = 0
    qp = 1
    for d in ds:
        E = p * E + d * qp
        qp *= q
    t0 = E * pow(p ** B, -1, qp) % qp
    if not t0:
        t0 = qp
    ts = [t0]
    for d in ds:
        v = p * ts[-1] - d
        require(v % q == 0, 'cyclotomic: v % q == 0')
        ts.append(v // q)
    require(native_ok(t0, ds), 'cyclotomic: native_ok(t0, ds)')
    x = 36 * t0 - 5
    for d in ds:
        for ch in {9: '1110110', 8: '1101110'}[d]:
            require(x > 1 and x % 2 == int(ch), 'cyclotomic: x > 1 and x % 2 == int(ch)')
            x = (3 * x + 1) // 2 if x % 2 else x // 2
    ys = [115 * t - 9 for t in ts]
    NN = sum((x * ys[i] for i, x in nz))
    require(NN > 0 and NN % q ** J == 0, 'cyclotomic: NN > 0 and NN % q ** J == 0')
    Hp = homogeneous(list(map(abs, c)), p, q)
    require(q ** (J + h) <= (ys[0] + 1) * Hp, 'cyclotomic: q ** (J + h) <= (ys[0] + 1) * Hp')
    Ap = homogeneous(c, p, q)
    Bp = q ** h * NN - Ap * ys[0]
    An = 115 * Ap
    Bn = 251 * Ap + 36 * Bp
    n0 = 36 * t0 - 5
    require(An * n0 + Bn == 36 * q ** h * NN, 'cyclotomic: An * n0 + Bn == 36 * q ** h * NN')
    g = math.gcd(An, Bn)
    vg = (g & -g).bit_length() - 1
    primitive_value = (An * n0 + Bn) // g
    precision = 7 * (h + J) + 2 - vg
    require(primitive_value != 0 and primitive_value % 2 ** precision == 0, 'cyclotomic: primitive_value != 0 and primitive_value % 2 ** precision == 0')
    dep, sw, root = history(ts[-1])
    ans = dict(t0=str(t0), root=str(root), source_height=t0.bit_length(), B=B, h=h, J=J, factor_indices=indices, coefficient_l1=sum(map(abs, c)), native_steps=7 * B, N_nonzero=True, precision=precision, content=str(g), source_bound_bits=7 * J - (math.log2(Hp) - 7 * h), root_depth=dep, switches=sw, Rstar=Rstar(ts[-1]))
    print('ACTUAL_INTERLEAVE', {k: v for k, v in ans.items() if k not in ('t0', 'root', 'content')}, flush=True)
    return ans

def finite_rigidity_repair():
    s = list(map(int, '010001001010110'))
    h, C = bm(s)
    c = [int(x) for x in C[::-1]]
    ext = s[:]
    while len(ext) < 100:
        nxt = -sum((C[i] * ext[-i] for i in range(1, h + 1)))
        ext.append(nxt)
        if nxt not in (0, 1):
            break
    ans = dict(bits=''.join(map(str, s)), degree=h, P=c, first_nonbinary_index=len(ext) - 1, first_nonbinary_value=str(ext[-1]), charts=[])
    require(homogeneous(c, 243, 128) > 0, 'cyclotomic: homogeneous(c, 243, 128) > 0')
    for a, b in ((243, 128), (9, 8), (2187, 2048)):
        N = len(s) - 1
        ev = homogeneous(c, a, b)
        H = sum(map(abs, c))
        ans['charts'].append(dict(p=a, q=b, evaluation_sign=(ev > 0) - (ev < 0), useful=a ** (N + 1) * abs(ev) > H * b ** (N + 1) * a ** h))
    print('RIGIDITY', ans, flush=True)
    return ans
