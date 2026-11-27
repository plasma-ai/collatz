"""Construct joint rational centers from two exact Euclidean algorithms.

The source center is NOT restricted to an earlier prefix. The endpoint center
is coupled to it through one fully primitive direction. Searches are finite
controls, never a cofinal-existence claim.
"""
from local_checks import require, OUT
from pathlib import Path
import importlib.util
import json
import math
from fractions import Fraction as F
import partitions as ch
ex = ch.ex

def convergents(n, d):
    p0, p1, q0, q1 = (0, 1, 1, 0)
    while d:
        t, n, d = (n // d, d, n % d)
        p0, p1 = (p1, t * p1 + p0)
        q0, q1 = (q1, t * q1 + q0)
        yield F(p1, q1)

def test(E, e, f, shift2=0, shift3=0):
    ms, ns, ss = ex.hist(E)
    M, m = (ms[e], ms[f])
    N, S = (ns[f] - ns[e], ss[f] - ss[e])
    require(0 <= shift2 < N and 0 <= shift3 < S, 'joint_rays.py:31')
    R = F(3 ** (S - shift3), 1 << N - shift2)
    allconvs = list(convergents(R.numerator, R.denominator))
    best = None
    tested = 0
    direction_count = 0
    best_zero = None
    zeroW = ex.price(M, m, N, S, F(0), F(0))
    if zeroW is not None:
        best_zero = ex.lg(zeroW)
    for conv in allconvs[:-1]:
        b1, a1 = (conv.numerator, conv.denominator)
        if not b1 or a1 % 2 == 0 or b1 % 3 == 0:
            continue
        a = (1 << shift2) * a1
        b = 3 ** shift3 * b1
        rayg = math.gcd(a, b)
        a //= rayg
        b //= rayg
        smooth = math.gcd(3 ** S * a, b << N)
        Q = ((b << N) - a * 3 ** S) // smooth
        require(Q == (b1 << N - shift2) - a1 * 3 ** (S - shift3), 'joint_rays.py:53')
        require(smooth * rayg == (1 << shift2) * 3 ** shift3, 'joint_rays.py:54')
        require(math.gcd(Q, 6) == 1, 'joint_rays.py:55')
        Delta = a * m - b * M
        cs = {F(0), F(Delta, b)}
        cs.update(convergents(Delta, b))
        for target in (F(M, a), F(m, b)):
            cs.update((a * lam - M for lam in convergents(target.numerator, target.denominator)))
        direction_count += 1
        for q0 in sorted(cs):
            qj = (b * q0 - Delta) / a
            if M + q0 <= 0 or m + qj <= 0:
                continue
            require((m + qj) / (M + q0) == F(b, a), 'joint_rays.py:68')
            p, q = (q0.numerator, q0.denominator)
            d = math.gcd(q, b)
            eroot = math.gcd(a, p + M * q)
            require(math.gcd(a * q, b * p - Delta * q) == d * eroot, 'joint_rays.py:72')
            require(ex.H(qj) * d * eroot == max(abs(b * p - Delta * q), a * q), 'joint_rays.py:73')
            den = math.lcm(q0.denominator, qj.denominator)
            A = int(den * (M + q0))
            B = int(den * (m + qj))
            require(A % a == 0 and B % b == 0 and (A // a == B // b), 'joint_rays.py:77')
            g = math.gcd(3 ** S * A, (1 << N) * B)
            require(g == smooth * (A // a), 'joint_rays.py:79')
            require(g == smooth * ((p + M * q) // eroot), 'joint_rays.py:80')
            remainder = ((B << N) - 3 ** S * A) // g
            require(remainder == Q, 'joint_rays.py:82')
            W = (M + 1) * ex.H(q0) * ex.H(qj) * abs(Q)
            require(W == ex.price(M, m, N, S, q0, qj), 'joint_rays.py:84')
            gamma = max(F(1), abs(qj))
            Lambda = F(1 << N, a * abs(Q))
            require(F(W, 1 << N) == F((M + 1) * ex.H(q0) * q, d * eroot) * gamma / Lambda, 'joint_rays.py:87')
            tested += 1
            if best is None or W < best['W_int']:
                best = dict(W_int=W, q0=str(q0), qj=str(qj), a=str(a), b=str(b), Q=str(Q), full_gcd=str(g), source_height=str(ex.H(q0)), endpoint_height=str(ex.H(qj)), source_height_bits=ex.lg(ex.H(q0)), endpoint_height_bits=ex.lg(ex.H(qj)), delta=str(Delta), source_root_divisor=str(eroot), denominator_divisor=str(d), inner_denominator=str(q), quotient_factor=str(Lambda), alignment=str(gamma), smooth_content=str(smooth), primitive_ray_content=str(rayg))
    if best is not None:
        W = best.pop('W_int')
        best.update(W=str(W), logW=ex.lg(W), ratio=ex.lg(W) / N, below_binary_clock=W < 1 << N)
        ph = max(3 ** S * int(best['a']) // int(best['smooth_content']), abs(int(best['Q'])))
        best['primitive_pair_height_bits'] = ex.lg(ph)
        best['margin_eps01_before_constant'] = N - ex.lg(W) - 0.01 * ex.lg(ph)
    return dict(window=[e, f], N=N, S=S, shifts=[shift2, shift3], source=str(M), endpoint=str(m), proper_directions=direction_count, constructed_centers=tested, zero_centers_logW=best_zero, best=best)

def main():
    result = []
    for name, x, E in ch.histories():
        windows = {(0, len(E))}
        if name.startswith('phase4'):
            windows.update({(1, len(E)), (0, 2)})
        if name == 'fixed_2pow25_minus1':
            windows.update({(0, 8), (0, 9)})
        rows = []
        for e, f in sorted(windows):
            row = test(E, e, f)
            rows.append(row)
            best = row['best']
            print(name, (e, f), 'pairs', row['constructed_centers'], 'ratio', None if best is None else round(best['ratio'], 6), 'margin', None if best is None else round(best['margin_eps01_before_constant'], 6), flush=True)
        result.append(dict(history=name, source_x=str(x), windows=rows))
    (OUT / 'joint_rays.json').write_text(json.dumps(result, indent=2) + '\n')
if __name__ == '__main__':
    main()
