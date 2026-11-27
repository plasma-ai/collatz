"""Fresh complete scan, exact filtering, and independent low-pool audit."""

import argparse
import json
import math
from pathlib import Path
import subprocess
import sys
import time
import numpy as np
from common import HERE, ASSETS, ROOT, need, numerators, strip


def load(path):
    raw = json.loads(Path(path).read_text())
    return raw['word'] if isinstance(raw, dict) else raw


def full():
    w = load(ASSETS / 'dip_11.json')
    D, cs = numerators(w)
    bs = [cs[(i + 1) % len(w)] - c for i, c in enumerate(cs)]
    max_floor = max((abs(c // D) for c in cs + bs))
    need(max_floor.bit_length() < 120, 'max_floor.bit_length() < 120')
    q = 3**39
    data = HERE / 'vdip11.in'
    data.write_text(
        str(len(w))
        + '\n'
        + ''.join((f'{c // D} {c % q} {b // D} {b % q}\n' for c, b in zip(cs, bs)))
    )
    source = (
        ROOT
        / 'wiki/research/g0_cycles/nonaffine_words/source_selection/evidence/util/increments.cpp'
    )
    subprocess.run(
        ['c++', '-O3', '-std=c++17', str(source), '-o', str(HERE / 'increments')],
        check=True,
    )
    start = time.monotonic()
    result = subprocess.run(
        [str(HERE / 'increments'), str(data), '10000000'],
        capture_output=True,
        text=True,
        check=True,
    )
    (HERE / 'complete.scan').write_text(result.stderr)
    need('complete 1 ' in result.stderr, "'complete 1 ' in result.stderr")
    hits = []
    boundary = []
    for line in result.stdout.splitlines():
        i, j, k, sign, p = map(int, line.split())
        N = bs[i] + bs[j] + sign * cs[k]
        need(N % 2 == 1, 'N % 2 == 1')
        core, vals = strip(N)
        need(
            vals[1] == p or (p == 39 and vals[1] >= 39),
            'vals[1] == p or (p == 39 and vals[1] >= 39)',
        )
        if core < D:
            hits.append([i, j, k, sign, vals[1]])
        if core == D:
            need(
                i == j == k and sign == -1 and (w[i] == 1) and (N == D),
                'i == j == k and sign == -1 and (w[i] == 1) and (N == D)',
            )
            boundary.append(i)
    need(
        sorted(boundary) == [i for i, a in enumerate(w) if a == 1],
        'sorted(boundary) == [i for i, a in enumerate(w) if a == 1]',
    )
    need(not hits, 'not hits')
    need(math.gcd(D, cs[0]) == 1, 'math.gcd(D, cs[0]) == 1')
    need(min(cs) // D >= 330750, 'min(cs) // D >= 330750')
    out = dict(
        K=len(w),
        A=sum(w),
        gcd_counts=math.gcd(len(w), sum(w)),
        gcd_admission=math.gcd(D, cs[0]),
        floor_min=min(cs) // D,
        maximum_floor_bits=max_floor.bit_length(),
        candidates=len(result.stdout.splitlines()),
        boundary=len(boundary),
        strict=hits,
        seconds=time.monotonic() - start,
    )
    (HERE / 'complete.json').write_text(json.dumps(out, indent=2))
    print(json.dumps(out), flush=True)


def low(path, M):
    """Enumerate all low triples with rigorous integer-floor filtering.

    This has no trie and never uses floating values to reject a candidate.
    Each true |N/D|<3^p candidate obeys |floor(Bi/D)+floor(Bj/D)
    +/-floor(Ck/D)|<=3^p+3. All residue-zero cases are kept regardless of size.
    """
    w = load(path)
    D, cs = numerators(w)
    bs = [cs[(i + 1) % len(w)] - c for i, c in enumerate(cs)]
    low_ids = sorted(range(len(w)), key=lambda i: cs[i])[:M]
    q = 3**38
    inv = pow(D, -1, q)
    rr = np.array([cs[i] * inv % q for i in low_ids], dtype=np.int64)
    rb = np.array([bs[i] * inv % q for i in low_ids], dtype=np.int64)
    fr0 = [cs[i] // D for i in low_ids]
    fb0 = [bs[i] // D for i in low_ids]
    need(max(map(abs, fr0 + fb0)) < 2**60, 'max(map(abs, fr0 + fb0)) < 2 ** 60')
    fr, fb = (np.array(fr0, dtype=np.int64), np.array(fb0, dtype=np.int64))
    ii, jj = np.triu_indices(M)
    sr = (rb[ii] + rb[jj]) % q
    sf = fb[ii] + fb[jj]
    hits = []
    candidates = 0
    for kk in range(M):
        for sign in (-1, 1):
            res = (sr + sign * rr[kk] % q) % q
            powers = np.ones(res.shape, dtype=np.int64)
            t = res.copy()
            active = t != 0
            for _ in range(38):
                mask = active & (t % 3 == 0)
                if not mask.any():
                    break
                powers[mask] *= 3
                t[mask] //= 3
                active = mask
            mask = (res == 0) | (np.abs(sf + sign * fr[kk]) <= powers + 3)
            for pos in np.flatnonzero(mask):
                i, j, k = (low_ids[ii[pos]], low_ids[jj[pos]], low_ids[kk])
                core, vals = strip(bs[i] + bs[j] + sign * cs[k])
                candidates += 1
                if core < D:
                    hits.append([i, j, k, sign, vals[1]])
        if kk % 100 == 0:
            print('low progress', kk, flush=True)
    out = dict(
        input=str(Path(path).relative_to(ASSETS)),
        M=M,
        tuples=M * M * (M + 1),
        candidates=candidates,
        strict=len(hits),
        hits=hits,
    )
    (HERE / (Path(path).stem + f'.low{M}.json')).write_text(json.dumps(out, indent=2))
    print(json.dumps(out), flush=True)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('mode', choices=['full', 'low'])
    ap.add_argument('--word', default=str(ASSETS / 'dip_11.json'))
    ap.add_argument('--M', type=int, default=1000)
    a = ap.parse_args()
    if a.mode == 'full':
        full()
    else:
        low(a.word, a.M)
