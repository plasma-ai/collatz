"""Native residue arithmetic and explicitly exploratory Fourier diagnostics."""

from __future__ import annotations

import bisect
import json
import math
from fractions import Fraction as F
from pathlib import Path

import numpy as np

EV = Path(__file__).resolve().parents[1]
from util.core import numerators


def req(x, msg):
    if not x:
        raise ValueError(msg)


def keys(r, A, M):
    t = A - r
    N = ((M + 1) * r + A - 1) // A
    req(N * A // r - 1 >= M, 'enough prefix valuation')
    cuts = {0}
    for i in range(N):
        cuts.update(((-i * A) % r, (1 - i * A) % r, (t - i * A) % r))

    def key(q):
        return tuple(
            ((q + i * A) // r, int(i > 0 and 0 < (q + i * A) % r < t)) for i in range(N)
        )

    pats = sorted({key(q) for q in cuts})
    if r < 1000:
        req(set(pats) == {key(q) for q in range(r)}, 'all factor classes retained')
    return N, pats


def cubes(r, A, M):
    Q = 1 << M
    N, pats = keys(r, A, M)
    inv = [pow(3, -i - 1, Q) for i in range(N)]
    for key in pats:
        for s0 in (0, 1):
            base = -inv[0]
            ds = []
            for i, (p, eligible) in enumerate(key[1:], 1):
                v = p + s0
                base -= inv[i] << v
                if eligible and v - 1 < M:
                    ds.append((inv[i] << (v - 1)) % Q)
            req(
                len({(d & -d).bit_length() for d in ds}) == len(ds), 'unique valuations'
            )
            yield base % Q, ds


def sums(ds, Q):
    out = [0]
    for d in ds:
        out += [(x + d) % Q for x in out]
    return out


def interval_points(base, ds, Q, lo, hi):
    """Meet in the middle; no float and no modulus reduction to a prime."""
    cut = len(ds) // 2
    left = sums(ds[:cut], Q)
    right = sorted(sums(ds[cut:], Q))
    out = set()
    for x in left:
        b = (base + x) % Q
        low = (lo - b) % Q
        high = (hi - b) % Q
        intervals = [(low, high)] if low <= high else [(low, Q - 1), (0, high)]
        for ll, hh in intervals:
            i, j = bisect.bisect_left(right, ll), bisect.bisect_right(right, hh)
            out.update((b + y) % Q for y in right[i:j])
    return out


def bounds(r, A):
    D = (1 << A) - 3**r
    T = 3 ** (r - 1)
    C = U = 0
    for j in range(r):
        C += T
        if 0 < j * A % r < A - r:
            U += T // 2
        if j + 1 < r:
            T = (T // 3) << (((j + 1) * A // r) - (j * A // r))
    return max(3, -(-(C - U) // D)), C // D


def fourier():
    rows = []
    for r, A, h, Ms in [
        (5, 8, 23, [7, 12]),
        (41, 65, 867, [12, 17, 20]),
        (306, 485, 72057, [18, 24, 29]),
        (15601, 24727, 206178385, [30, 37, 43]),
    ]:
        for M in Ms:
            Q, L = 1 << M, 2 * h + 2
            K = min(Q // 2 - 1, 4 * Q // L + 1)
            ks = np.arange(1, K + 1, dtype=np.uint64)
            # Modular products are exact even on uint64 overflow: Q divides 2^64.
            weights = np.abs(
                np.sin(np.pi * ((ks * np.uint64(L)) % np.uint64(Q)).astype(float) / Q)
            )
            weights /= np.sin(np.pi * ks.astype(float) / Q) * Q
            total = maxone = main = 0.0
            examples = list(cubes(r, A, M))
            for _, ds in examples:
                v = np.ones(K)
                for d in ds:
                    residue = (ks * np.uint64(d)) & np.uint64(Q - 1)
                    v *= np.abs(np.cos(np.pi * residue.astype(float) / Q))
                z = 2 * (1 << len(ds)) * float(weights @ v)
                total += z
                maxone = max(maxone, z)
                main += (1 << len(ds)) * L / Q
            row = dict(
                r=r,
                A=A,
                M=M,
                K=K,
                classes=len(examples),
                sum_main=main,
                low_frequency_absolute_sum=total,
                worst_class_sum=maxone,
                warning='floating exploratory lower part of absolute majorant, not a bound',
            )
            rows.append(row)
            print(json.dumps(row), flush=True)
    return rows


def collisions():
    out = []
    for r, A, M, h in [
        (41, 65, 20, 867),
        (306, 485, 29, 72057),
        (15601, 24727, 43, 206178385),
    ]:
        Q = 1 << M
        base, ds = max(cubes(r, A, M), key=lambda x: len(x[1]))
        xs = np.array(sorted((base + x) % Q for x in sums(ds, Q)), dtype=np.int64)
        L = 2 * h + 2
        # Circular window, diagonal included; exact ordered positive-direction pairs.
        doubled = np.concatenate((xs, xs + Q))
        counts = np.searchsorted(doubled, xs + L, side='left') - np.arange(len(xs))
        E_low = sum((d & -d) < L for d in ds)
        req(int(counts.max()) <= (1 << E_low), 'valuation packing upper bound')
        out.append(
            dict(
                r=r,
                A=A,
                M=M,
                E=len(ds),
                points=len(xs),
                L=L,
                circular_close_pairs=int(counts.sum()),
                max_window=int(counts.max()),
                valuation_bound=1 << E_low,
                global_pair_lower=max(0, len(xs) * (len(xs) * L // Q - 1)),
            )
        )
    # Dirichlet kernel at Q=8,K=1,d=4 is -1, so not a positive near-pair count.
    out.append(dict(Q=8, K=1, d=4, Dirichlet_kernel=-1))
    return out


def strip():
    # Rational slopes are exact, and a bounded level path retains all native-positive edges.
    out = []
    r, A = 190537, 301994
    for K in (2, 3):
        for N in (16, 32, 64, 128):
            states = {0: 1}
            for i in range(N):
                b = (i + 1) * A // r - i * A // r
                nxt = {}
                for s, v in states.items():
                    for z in range(-K, K + 1):
                        if b + s - z >= 1:
                            nxt[z] = nxt.get(z, 0) + v
                states = nxt
            V = N * A // r
            out.append(
                dict(
                    K=K,
                    N=N,
                    words=sum(states.values()),
                    bits_per_valuation=math.log2(sum(states.values())) / V,
                )
            )
        h = 101
        survivors = []
        for x0 in range(h, 9 * h + 5, 2):
            x = x0
            S = 0
            live = True
            for n in range(1, 65):
                z = 3 * x + 1
                a = (z & -z).bit_length() - 1
                S += a
                x = z >> a
                if abs(S - n * A // r) > K:
                    live = False
                    break
            if live:
                survivors.append(x0)
        out.append(dict(K=K, h=h, window_hi=9 * h + 4, depth=64, survivors=survivors))
    return out


def controls():
    out = []
    for word, m, c in [
        ([2], 3, 1),
        ([1, 2], 3, -1),
        ([1, 1, 1, 2, 1, 1, 4], 3, -1),
        ([1, 1, 5], 5, 1),
        ([1, 3, 3], 5, 1),
        ([1, 1, 3], 3, 1),
        ([1, 3], 3, 1),
    ]:
        D, C = numerators(word, m)
        vals = [F(c * z, D) for z in C]
        M = 16
        residues = []
        for off in range(len(word)):
            S = N = 0
            residue = 0
            while S < M:
                residue -= c * pow(m, -N - 1, 1 << M) * (1 << S)
                S += word[(off + N) % len(word)]
                N += 1
            residue %= 1 << M
            x = vals[off]
            req(
                (x.denominator * residue - x.numerator) % (1 << M) == 0,
                'exact rational residue',
            )
            if x.denominator == 1:
                req(residue == x, 'native ordinary control retained')
            residues.append(residue)
        out.append(
            dict(word=word, m=m, c=c, phases=list(map(str, vals)), residues=residues)
        )
    for name in ('wide_word', 'prime_word'):
        obj = json.loads((EV / 'assets' / f'{name}.json').read_text())
        word = obj['word']
        D, C = numerators(word)
        g = math.gcd(D, C[0])
        req(g == (1 if name == 'wide_word' else 929), 'full witness gcd')
        req(all(math.gcd(D, z) == g for z in C), 'every cyclic numerator gcd')
        out.append(
            dict(
                name=name,
                r=len(word),
                A=sum(word),
                gcd=g,
                D=str(D),
                reduced_denominator=str(D // g),
                all_C_preserved=True,
            )
        )
    return out


def mitm(quick=False):
    out = []
    for r, A, Ms in (
        [(5, 8, [7]), (41, 65, [20])]
        if quick
        else [
            (5, 8, [7]),
            (41, 65, [20]),
            (306, 485, [29]),
            (15601, 24727, [52]),
            (190537, 301994, [64, 72, 80, 84]),
        ]
    ):
        lo, hi = bounds(r, A)
        for M in Ms:
            Q = 1 << M
            pts = set()
            classes = 0
            maxE = 0
            for base, ds in cubes(r, A, M):
                pts.update(interval_points(base, ds, Q, lo, hi))
                classes += 1
                maxE = max(maxE, len(ds))
            row = dict(
                r=r,
                A=A,
                M=M,
                lo=lo,
                hi=hi,
                classes=classes,
                maxE=maxE,
                number_of_candidate_minima=len(pts),
                first_candidates=sorted(pts)[:10],
            )
            print(json.dumps(row), flush=True)
            out.append(row)
            if not pts:
                break
    return out


def repairs():
    out = {'prefix_decoder': [], 'all_height': [], 'basin_bound': []}
    for r, A, M in [(5, 8, 6), (5, 8, 7), (41, 65, 12), (41, 65, 17), (41, 65, 20)]:
        lo, hi = bounds(r, A)
        actual = set()
        for x0 in range(lo, hi + 1):
            if not x0 % 2:
                continue
            found = False
            for q in range(r):
                for s0 in (0, 1):
                    x = x0
                    S = 0
                    for n in range(1, M + 2):
                        z = 3 * x + 1
                        a = (z & -z).bit_length() - 1
                        S += a
                        x = z >> a
                        p = (q + n * A) // r
                        if S >= M:
                            if p + s0 >= M:
                                found = True
                            break
                        s = p + s0 - S
                        eligible = 0 < (q + n * A) % r < A - r
                        if s not in (0, 1) or (s and not eligible):
                            break
                    if found:
                        break
                if found:
                    break
            if found:
                actual.add(x0)
        cubic = set()
        for base, ds in cubes(r, A, M):
            cubic.update(interval_points(base, ds, 1 << M, lo, hi))
        req(cubic == actual, 'independent native decoder agrees with exact cube')
        out['prefix_decoder'].append(dict(r=r, A=A, M=M, count=len(actual)))
    # Isometry of stopping-sum subsets with odd residues. This is exact and
    # independent of any phase averaging or cycle hypothesis.
    for M in (4, 8, 12, 16):
        Q = 1 << M
        vals = set()
        high = set()
        cutoff = (15 * (M - 1) + 27) // 28
        for mask in range(1 << (M - 1)):
            positions = [0] + [j for j in range(1, M) if mask & (1 << (j - 1))]
            z = -sum(pow(3, -i - 1, Q) * (1 << p) for i, p in enumerate(positions)) % Q
            vals.add(z)
            if len(positions) - 1 >= cutoff:
                high.add(z)
        count = sum(math.comb(M - 1, k) for k in range(cutoff, M))
        req(
            len(vals) == Q // 2 and all(z % 2 for z in vals), 'subset-residue bijection'
        )
        req(len(high) == count, 'exact entropy-tail count')
        out['all_height'].append(
            dict(
                M=M,
                all_odd_residues=len(vals),
                cutoff=cutoff,
                high_density_residues=count,
            )
        )
    for word, c, M in [([1, 2], -1, 32), ([1, 1, 1, 2, 1, 1, 4], -1, 64)]:
        D, C = numerators(word)
        xs = [F(c * z, D) for z in C]
        h, X = min(xs), max(xs)
        # Rational sufficient upper bound K <= ceil(log2(X/h)), no float used.
        K = 0
        while h * (1 << K) < X:
            K += 1
        req(M >= 16 * (K + 1), 'all-height oversampling condition')
        Ns = []
        for off, x in enumerate(xs):
            S = N = 0
            while S < M:
                S += word[(off + N) % len(word)]
                N += 1
            req(
                28 * (N - 1) >= 15 * (M - 1),
                'control belongs to sparse residue language',
            )
            Ns.append(N)
        out['all_height'].append(dict(control=list(map(str, xs)), M=M, Ns=Ns))
    for r, A in [(3, 5), (5, 8), (41, 65)]:
        # Compare all single-word common-J rational profiles with the periodic
        # positive mechanical response v. Both cyclic numerator vectors retained.
        b = [(j + 1) * A // r - j * A // r for j in range(r)]
        D, C = numerators(b)
        v = [F(z, D) for z in C]
        req(max(v) < 2 * min(v), 'mechanical response has spread below two')
        picks = [j for j in range(r) if 0 < j * A % r < A - r]
        masks = (
            range(1 << len(picks))
            if len(picks) < 10
            else [0, 1, (1 << len(picks)) - 1, 0x555555]
        )
        for mask in masks:
            s = [0] * r
            for l, j in enumerate(picks):
                s[j] = (mask >> l) & 1
            word = [b[j] + s[j] - s[(j + 1) % r] for j in range(r)]
            DD, CC = numerators(word)
            req(DD == D, 'full conductor retained')
            x = [F(z, D) for z in CC]
            for j in range(r):
                u = x[j] / (1 << s[j])
                req(v[j] / 2 <= u <= v[j], 'periodic forcing sandwich')
            req(max(x) < 8 * min(x), 'comparison gives strict eight-spread bound')
        out['basin_bound'].append(
            dict(
                r=r,
                A=A,
                mechanical_spread=str(max(v) / min(v)),
                profiles_tested=len(masks),
            )
        )
    return out
