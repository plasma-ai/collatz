"""Finite-lookahead affine cover, with complete bounded state enumeration.

A state (H,window) has d known future source blocks. It reads the first
block u, then for every appended block z selects a literal target and a new
state (H',window[1:]+z). The 2-adic cylinder after the complete known window
ends with an unknown block starting in 2. This gives a necessary filter
v2(lambda)>=-A_window-2 and H(center_window) odd. Edges are decoded at an
exact rational point whose suffix is z repeated forever and verified by
the affine identity. A brute target-composition enumerator cross-checks
small samples. This remains a sufficient online model, not the general
actual-source cyclic selector.
"""

from storage import output_path
import argparse
from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path
import sys
import time
from finite_cover import carry, det, valuation2, compositions


def run(a):
    began = time.monotonic()
    blocks = [
        (2,) * i + (1,) * j for i in range(1, a.amax + 1) for j in range(1, a.tmax + 1)
    ]
    B = len(blocks)
    params = [(len(w), sum(w), carry(w), det(w)) for w in blocks]
    windows = list(product(range(B), repeat=a.depth))
    widx = {w: k for k, w in enumerate(windows)}
    centers = []
    sums = []
    tests = []
    shifts = []
    for ww in windows:
        whole = sum((blocks[k] for k in ww), ())
        n, A, c = (len(whole), sum(whole), carry(whole))
        centers.append((2**A - c) * pow(3**n, -1, 2 ** (A + 3)) % 2 ** (A + 3))
        sums.append(A)
        row = []
        sr = []
        for z in range(B):
            _, _, cz, dz = params[z]
            row.append((2**A * cz - c * dz, 3**n * dz))
            sr.append(widx[ww[1:] + (z,)])
        tests.append(row)
        shifts.append(sr)
    L = 2**a.s * 3**a.r * a.prime
    slopes = {}
    for i, j in product(range(-a.ib, a.ib + 1), range(-a.jb, a.jb + 1)):
        ll = Q(a.lam) * Q(3) ** i * Q(2) ** j * L
        if ll.denominator == 1:
            slopes[i, j] = int(ll)
    states = []
    for q in range(len(windows)):
        for (i, j), ll in slopes.items():
            if valuation2(ll) - a.s < -sums[q] - 2:
                continue
            residue = (2**a.s - ll * centers[q]) % 2 ** (a.s + 1)
            first = -a.mb * L + (residue + a.mb * L) % 2 ** (a.s + 1)
            states.extend(
                ((q, i, j, M) for M in range(first, a.mb * L + 1, 2 ** (a.s + 1)))
            )

    def admissible(q, i, j, M):
        return (
            (i, j) in slopes
            and abs(M) <= a.mb * L
            and (valuation2(slopes[i, j]) - a.s >= -sums[q] - 2)
            and ((M + slopes[i, j] * centers[q] - 2**a.s) % 2 ** (a.s + 1) == 0)
        )

    def nexts(st, z, witness=False):
        q, i, j, M = st
        u = windows[q][0]
        q2 = shifts[q][z]
        n, A, cu, du = params[u]
        xn, xd = tests[q][z]
        numer = slopes[i, j] * xn + M * xd
        if not numer % 2**a.s == 0:
            raise RuntimeError('Requirement failed: numer % 2 ** a.s == 0')
        yn, yd = (numer // 2**a.s, L // 2**a.s * xd)
        if not (yn % 2 and yd % 2):
            raise RuntimeError('Requirement failed: yn % 2 and yd % 2')
        av = cv = 0
        word = []
        out = []
        for nv in range(1, n + a.charge + 1):
            yn = 3 * yn + yd
            if not yn:
                break
            e = valuation2(yn)
            if not e >= 1:
                raise RuntimeError('Requirement failed: e >= 1')
            yn //= 2**e
            cv = 3 * cv + 2**av
            av += e
            word.append(e)
            k, h = (nv - n, av - A)
            if abs(k) > a.charge or abs(h) > a.charge or (i + k, j - h) not in slopes:
                continue
            term = (
                slopes[i, j] * 3**k * cu if k >= 0 else Q(slopes[i, j] * cu, 3 ** (-k))
            )
            num = 3**nv * M - term + L * cv
            if isinstance(num, Q):
                if num.denominator != 1:
                    continue
                num = int(num)
            if num % 2**av:
                continue
            M2 = num // 2**av
            if admissible(q2, i + k, j - h, M2):
                st2 = (q2, i + k, j - h, M2)
                if a.prime > 1:
                    r = -M * pow(slopes[i, j], -1, a.prime) % a.prime
                    r2 = -M2 * pow(slopes[i + k, j - h], -1, a.prime) % a.prime
                    if not r2 == (3**n * r + cu) * pow(2**A, -1, a.prime) % a.prime:
                        raise RuntimeError(
                            'Requirement failed: r2 == (3 ** n * r + cu) * pow(2 ** A, -1, a.prime) % a.prime'
                        )
                out.append((st2, tuple(word)) if witness else st2)
        return out

    def brute(st, z):
        q, i, j, M = st
        n, A, cu, du = params[windows[q][0]]
        q2 = shifts[q][z]
        out = set()
        for k, h in product(range(-a.charge, a.charge + 1), repeat=2):
            nv, av = (n + k, A + h)
            if nv < 1 or av < nv or (i + k, j - h) not in slopes:
                continue
            for v in compositions(nv, av):
                mm = (
                    Q(3) ** nv * M - slopes[i, j] * Q(3) ** k * cu + L * carry(v)
                ) / 2**av
                if mm.denominator == 1 and admissible(q2, i + k, j - h, int(mm)):
                    out.add(((q2, i + k, j - h, int(mm)), v))
        return out

    if a.check:
        sample = states[:: max(1, len(states) // 80)]
        for st in sample:
            for z in range(B):
                if not set(nexts(st, z, True)) == brute(st, z):
                    raise RuntimeError(
                        'Requirement failed: set(nexts(st, z, True)) == brute(st, z)'
                    )
        print('composition check PASS', len(sample), flush=True)
    E = {}
    for st in states:
        row = []
        for z in range(B):
            out = nexts(st, z)
            if not out:
                break
            row.append(out)
        if len(row) == B:
            E[st] = row
    alive = set(E)
    counts = [len(states), len(alive)]
    while alive:
        kept = {
            s for s in alive if all((any((t in alive for t in row)) for row in E[s]))
        }
        if kept == alive:
            break
        alive = kept
        counts.append(len(alive))
    result = dict(
        parameters=vars(a),
        complete=True,
        counts=counts,
        survivors=len(alive),
        seconds=time.monotonic() - began,
        sample=[
            dict(
                context=[list(blocks[u]) for u in windows[q]],
                H=[str(Q(slopes[i, j], L)), str(Q(M, L))],
            )
            for q, i, j, M in sorted(alive)[:12]
        ],
    )
    if a.output:
        Path(a.output).write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result), flush=True)
    return result


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--lam', default='11/18')
    p.add_argument('--prime', type=int, default=1)
    p.add_argument('--depth', type=int, default=2)
    p.add_argument('--amax', type=int, default=3)
    p.add_argument('--tmax', type=int, default=2)
    p.add_argument('--ib', type=int, default=2)
    p.add_argument('--jb', type=int, default=3)
    p.add_argument('--s', type=int, default=10)
    p.add_argument('--r', type=int, default=3)
    p.add_argument('--mb', type=int, default=8)
    p.add_argument('--charge', type=int, default=1)
    p.add_argument('--check', action='store_true')
    p.add_argument('--output')
    run(p.parse_args())
