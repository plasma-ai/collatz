"""One-block lookahead repair: separate affine states for each current block.

A state (H,u) reads current block u. For every next block z it must have some
literal edge T_v H=H' T_u to a state (H',z). This is weaker than requiring one
H to read every u. H is only required to be odd on the cylinder u followed
by a block starting with 2. A pair of rational suffixes -7 and 37/5 proves
the necessary bounds v2(lambda)>=-A_u-2 and H(center_u) odd, where
center_u=(2^A_u-C_u)/3^n_u mod 2^(A_u+3).

Every allowed box state is enumerated. Output words are decoded at
T_u^{-1}(C_z/D_z); a complete brute-force comparison checks small samples.
No dip is built into the test. A positive outcome would still require one.
"""

from storage import output_path
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import argparse
import json
import time
from finite_cover import carry, det, valuation2, compositions


def run(a):
    tick = time.monotonic()
    blocks = [
        (2,) * i + (1,) * j for i in range(1, a.amax + 1) for j in range(1, a.tmax + 1)
    ]
    bpar = [(len(u), sum(u), carry(u), det(u)) for u in blocks]
    centers = [
        (2**A - C) * pow(3**n, -1, 2 ** (A + 3)) % 2 ** (A + 3) for n, A, C, D in bpar
    ]
    L = 2**a.s * 3**a.r * a.prime
    slopes = {}
    for i, j in product(range(-a.ib, a.ib + 1), range(-a.jb, a.jb + 1)):
        lam = Q(a.lam) * Q(3) ** i * Q(2) ** j * L
        if lam.denominator == 1:
            slopes[i, j] = int(lam)
    states = []
    for u, (_, A, _, _) in enumerate(bpar):
        for (i, j), ll in slopes.items():
            if valuation2(ll) - a.s < -A - 2:
                continue
            residue = (2**a.s - ll * centers[u]) % 2 ** (a.s + 1)
            first = -a.mb * L + (residue + a.mb * L) % 2 ** (a.s + 1)
            states.extend(
                ((u, i, j, M) for M in range(first, a.mb * L + 1, 2 ** (a.s + 1)))
            )

    def target_ok(z, i, j, M):
        return (
            (i, j) in slopes
            and abs(M) <= a.mb * L
            and (valuation2(slopes[i, j]) - a.s >= -bpar[z][1] - 2)
            and ((M + slopes[i, j] * centers[z] - 2**a.s) % 2 ** (a.s + 1) == 0)
        )

    def nexts(st, z, witness=False):
        u, i, j, M = st
        n, A, cu, du = bpar[u]
        _, _, cz, dz = bpar[z]
        xn, xd = (2**A * cz - cu * dz, 3**n * dz)
        ynum = slopes[i, j] * xn + M * xd
        if not ynum % 2**a.s == 0:
            raise RuntimeError('Requirement failed: ynum % 2 ** a.s == 0')
        yn, yd = (ynum // 2**a.s, L // 2**a.s * xd)
        if not (yn % 2 and yd % 2):
            raise RuntimeError('Requirement failed: yn % 2 and yd % 2')
        av, cv = (0, 0)
        outs = []
        word = []
        for nv in range(1, n + 2):
            zz = 3 * yn + yd
            if not zz:
                break
            e = valuation2(zz)
            if not e >= 1:
                raise RuntimeError('Requirement failed: e >= 1')
            yn = zz // 2**e
            cv = 3 * cv + 2**av
            av += e
            word.append(e)
            k, h = (nv - n, av - A)
            if nv < n - 1 or abs(h) > 1 or (i + k, j - h) not in slopes:
                continue
            term = slopes[i, j] * 3**k * cu if k >= 0 else Q(slopes[i, j] * cu, 3)
            num = 3**nv * M - term + L * cv
            if isinstance(num, Q):
                if num.denominator != 1:
                    continue
                num = int(num)
            if num % 2**av:
                continue
            mm = num // 2**av
            if target_ok(z, i + k, j - h, mm):
                st2 = (z, i + k, j - h, mm)
                if a.prime > 1:
                    root = -M * pow(slopes[i, j], -1, a.prime) % a.prime
                    root2 = -mm * pow(slopes[i + k, j - h], -1, a.prime) % a.prime
                    if (
                        not root2
                        == (3**n * root + cu) * pow(2**A, -1, a.prime) % a.prime
                    ):
                        raise RuntimeError(
                            'Requirement failed: root2 == (3 ** n * root + cu) * pow(2 ** A, -1, a.prime) % a.prime'
                        )
                outs.append((st2, tuple(word)) if witness else st2)
        return outs

    def brute(st, z):
        u, i, j, M = st
        n, A, cu, du = bpar[u]
        out = set()
        for k, h in product((-1, 0, 1), repeat=2):
            nv, av = (n + k, A + h)
            if nv < 1 or av < nv or (i + k, j - h) not in slopes:
                continue
            for v in compositions(nv, av):
                mm = (
                    Q(3) ** nv * M - slopes[i, j] * Q(3) ** k * cu + L * carry(v)
                ) / 2**av
                if mm.denominator == 1 and target_ok(z, i + k, j - h, int(mm)):
                    out.add(((z, i + k, j - h, int(mm)), v))
        return out

    if a.check:
        sample = states[:: max(1, len(states) // 80)]
        for st in sample:
            for z in range(len(blocks)):
                if not set(nexts(st, z, True)) == brute(st, z):
                    raise RuntimeError(
                        'Requirement failed: set(nexts(st, z, True)) == brute(st, z)'
                    )
        print('lookahead brute comparison passed', len(sample), flush=True)
    E = {}
    for st in states:
        row = []
        for z in range(len(blocks)):
            outs = nexts(st, z)
            if not outs:
                break
            row.append(outs)
        if len(row) == len(blocks):
            E[st] = row
    alive = set(E)
    counts = [len(states), len(alive)]
    while alive:
        kept = {
            st
            for st in alive
            if all((any((t in alive for t in outs)) for outs in E[st]))
        }
        if kept == alive:
            break
        alive = kept
        counts.append(len(alive))
    result = dict(
        parameters=vars(a),
        complete=True,
        elimination_counts=counts,
        survivors=len(alive),
        per_input=[sum((st[0] == u for st in alive)) for u in range(len(blocks))],
        seconds=time.monotonic() - tick,
        sample=[
            [''.join(map(str, blocks[u])), str(Q(slopes[i, j], L)), str(Q(M, L))]
            for u, i, j, M in sorted(alive)[:20]
        ],
    )
    if getattr(a, 'analyze_dips', False):

        def dips(st, word):
            u, i, j, M = st
            aa = blocks[u].index(1)
            ll = slopes[i, j]
            nn, AA, CC = (0, 0, 0)
            for e in (None,) + word:
                if e is not None:
                    CC = 3 * CC + 2**AA
                    AA += e
                    nn += 1
                slope_ok = 4**aa * 3**nn * ll <= 3**aa * 2**AA * L
                at_three = 3**nn * ll * (3**aa + 2 * 4**aa) + 3**aa * (
                    3**nn * M + L * CC
                )
                if slope_ok and at_three < 3 * 3**aa * 2**AA * L:
                    return True
            return False

        dip_edges = {
            st: [
                {t for t, w in nexts(st, z, True) if t in alive and dips(st, w)}
                for z in range(len(blocks))
            ]
            for st in alive
        }
        panels = []
        for required in range(len(blocks)):
            kept = set(alive)
            hist = [len(kept)]
            while kept:
                after = {
                    st
                    for st in kept
                    if all(
                        (
                            any(
                                (
                                    t in kept
                                    for t in (
                                        dip_edges[st][z]
                                        if st[0] == required
                                        else E[st][z]
                                    )
                                )
                            )
                            for z in range(len(blocks))
                        )
                    )
                }
                if after == kept:
                    break
                kept = after
                hist.append(len(kept))
            panels.append(
                dict(
                    minimum_block=list(blocks[required]),
                    counts=hist,
                    survivors=len(kept),
                )
            )
        result['minimum_block_dip_tests'] = panels
    if a.output:
        Path(a.output).write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result), flush=True)
    return result


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--lam', default='11/18')
    p.add_argument('--prime', type=int, default=1)
    p.add_argument('--amax', type=int, default=4)
    p.add_argument('--tmax', type=int, default=2)
    p.add_argument('--ib', type=int, default=2)
    p.add_argument('--jb', type=int, default=3)
    p.add_argument('--s', type=int, default=10)
    p.add_argument('--r', type=int, default=4)
    p.add_argument('--mb', type=int, default=8)
    p.add_argument('--check', action='store_true')
    p.add_argument('--analyze-dips', action='store_true')
    p.add_argument('--output')
    run(p.parse_args())
