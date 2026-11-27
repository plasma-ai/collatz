"""Repair test: B_i - B_j + sign*C_k, retaining all clocks and full D."""

import json
from pathlib import Path
import random
import subprocess
import sys
import time
from common import ROOT, ASSETS, HERE, load, need, numerators, strip


def compile_scanner():
    source = Path(__file__).resolve().with_name('signed.cpp')
    subprocess.run(
        ['c++', '-O3', '-std=c++17', str(source), '-o', str(HERE / 'signed')],
        check=True,
    )


def scan(w, name):
    D, cs = numerators(w)
    need(D > 0, 'D > 0')
    bs = [cs[(i + 1) % len(w)] - c for i, c in enumerate(cs)]
    path = HERE / (name + '.signed.in')
    q = 3**39
    need(
        max((abs(c // D) for c in cs + bs)).bit_length() < 120,
        'max((abs(c // D) for c in cs + bs)).bit_length() < 120',
    )
    path.write_text(
        str(len(w))
        + '\n'
        + ''.join((f'{c // D} {c % q} {b // D} {b % q}\n' for c, b in zip(cs, bs)))
    )
    start = time.monotonic()
    run = subprocess.run(
        [str(HERE / 'signed'), str(path), '10000000'],
        capture_output=True,
        text=True,
        check=True,
    )
    need('complete 1 ' in run.stderr, "'complete 1 ' in run.stderr")
    (HERE / (name + '.signed.scan')).write_text(run.stderr)
    hits = []
    boundary = 0
    for line in run.stdout.splitlines():
        i, j, k, sign, p = map(int, line.split())
        N = bs[i] - bs[j] + sign * cs[k]
        need(N % 2 == 1, 'N % 2 == 1')
        core, vals = strip(N)
        need(
            vals[1] == p or (p == 39 and vals[1] >= 39),
            'vals[1] == p or (p == 39 and vals[1] >= 39)',
        )
        boundary += core == D
        if core < D:
            hits.append(
                dict(
                    phases=[i, j, k],
                    sign=sign,
                    v3=vals[1],
                    ratio=N / D,
                    core_over_D=core / D,
                    clocks=[w[i], w[j]],
                )
            )
    row = dict(
        input=name,
        K=len(w),
        candidates=len(run.stdout.splitlines()),
        boundary=boundary,
        strict=len(hits),
        hits=hits,
        seconds=time.monotonic() - start,
    )
    (HERE / (name + '.signed.json')).write_text(json.dumps(row, indent=2))
    print(json.dumps({**row, 'hits': hits[:4]}), flush=True)
    return (hits, D, cs, bs)


def validation():
    rng = random.Random(7179)
    for K in (7, 13, 23):
        w = [1] * K
        for _ in range(int(K * 1.585) + 1 - K):
            w[rng.randrange(K)] += 1
        hits, D, cs, bs = scan(w, f'validate{K}')
        found = {
            (h['phases'][0], h['phases'][1], h['phases'][2], h['sign']) for h in hits
        }
        brute = {
            (i, j, k, s)
            for i in range(K)
            for j in range(i, K)
            for k in range(K)
            for s in (-1, 1)
            if strip(bs[i] - bs[j] + s * cs[k])[0] < D
        }
        need(found == brute, 'found == brute')


if __name__ == '__main__':
    compile_scanner()
    validation()
    for s in sys.argv[1:] or ['11']:
        scan(load(ASSETS / f'dip_{s}.json'), f'vdip{s}')
