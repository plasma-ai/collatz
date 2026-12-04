"""First test of balanced four-coordinate selection; positive witnesses only.

At moduli 2^a 3^b, sort actual pair sums by residue and real height. Adjacent
unequal images in a residue bucket with distance < 2^a 3^b give a norm
certificate. Float ordering proposes candidates; full numerators decide.
No absence conclusion is made if the selected list or moduli do not succeed.
"""

from common import ASSETS, LOCAL_WORD, OUTPUT, require
import argparse
import json
import math
import os
import time
from pathlib import Path

import numpy as np
from source import source, norm_num


def seek(w, count):
    D, ns, labels = source(w)
    ix = sorted(range(len(ns)), key=ns.__getitem__)[:count]
    ix = np.array(ix, dtype=np.int64)
    left, right = np.triu_indices(len(ix))
    il, ir = ix[left], ix[right]
    xs = np.array([N / D for N in ns])
    height = xs[il] + xs[ir]
    exact = zeros = 0
    started = time.monotonic()
    for a in (1, 2, 4, 6, 8, 12, 16, 20, 24):
        for b in range(0, 25):
            M = (1 << a) * 3 ** b
            require((2 * M < 2 ** 63), 'quad: 32')
            r = np.array([ns[int(i)] % M for i in ix], dtype=np.int64)
            sums = (r[left] + r[right]) % M
            order = np.lexsort((height, sums))
            j, k = order[:-1], order[1:]
            close = (sums[j] == sums[k]) & (
                height[k] - height[j] < M + 2 ** -45 * (height[k] + height[j]))
            for s, t in zip(j[close], k[close]):
                terms = {}
                for c, i in ((1, int(il[t])), (1, int(ir[t])),
                             (-1, int(il[s])), (-1, int(ir[s]))):
                    terms[i] = terms.get(i, 0) + c
                terms = {i:c for i,c in terms.items() if c}
                if not terms:
                    continue
                N = sum(c * ns[i] for i,c in terms.items())
                exact += 1
                if N == 0:
                    zeros += 1
                    continue
                f = norm_num(N, even=True)
                if f < D:
                    t2 = (abs(N) & -abs(N)).bit_length() - 1
                    v = N >> t2
                    t3 = 0
                    while v % 3 == 0:
                        v //= 3
                        t3 += 1
                    return dict(exists=True, count=count, a=a, b=b,
                                terms=[(c,labels[i]) for i,c in terms.items()],
                                norm=f/D, value=N/D, v2=t2, v3=t3,
                                mass=sum(abs(c) for c in terms.values()),
                                support=len(terms), height=max(map(abs,terms.values())),
                                exact=exact, zeros=zeros,
                                seconds=time.monotonic()-started)
    return dict(exists=False, complete=False, count=count, exact=exact,
                zeros=zeros, seconds=time.monotonic()-started)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('word')
    p.add_argument('--count', type=int, default=400)
    p.add_argument('--out', required=True)
    a = p.parse_args()
    print('pid', os.getpid(), flush=True)
    w = json.loads(Path(a.word).read_text())
    r = seek(w, a.count)
    Path(a.out).write_text(json.dumps(r, indent=2))
    print(json.dumps(r), flush=True)
