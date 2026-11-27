"""Finite test only: charged losses over complete bounded-stretch word families.

Each word has its own least positive integer realizer. No distribution or
single-infinite-orbit conclusion follows from this enumeration.
"""

from checks import require
import argparse
import itertools
import json
import math
import sys
from pathlib import Path


from chain import chain, lg, realizer, stretch_map, word_from_blocks


STRETCHES = [(0,), (0, 0), (0, 0, 0), (0, 1, 0),
             (0, 0, 0, 0), (0, 0, 1, 0), (0, 1, 0, 0), (0, 1, 1, 0)]


def run(k, s, width, eps=.01):
    depths = range(s, s + width)
    data = [(st, *stretch_map(st)) for st in STRETCHES]
    options = [(d, st, o, a, g) for d in depths for st, o, a, g in data]
    best = None
    count = 0
    # Initial depth fixed at s; subsequent depths and all stretches vary.
    for word in itertools.product(options, repeat=k):
        D = K = E = 0
        sa = 0.0
        prev_d = s
        ds = [s]
        sts = []
        for d, st, o, a, g in word:
            stepD = prev_d + o
            stepK = g + d
            E = (3 ** stepD) * E + (a << K)
            D += stepD
            K += stepK
            sa += lg(a)
            prev_d = d
            ds.append(d)
            sts.append(st)
        modulus = 1 << (K + 1)
        p3 = 3 ** D
        M = (((1 << K) - E) * pow(p3, -1, modulus)) % modulus
        require(M > 0 and M & 1, 'entropy: M > 0 and M & 1')
        X = p3 * M + E
        R = K - lg(M) - sa - eps * lg(X)
        R0 = K - lg(M) - sa
        count += 1
        if best is None or R > best["R"]:
            best = dict(R=R, R0=R0, K=K, D=D, M=M, X=X,
                        sum_log_toll=sa, depths=ds, stretches=sts)
    require(count == len(options)**k, "complete finite grid count")
    require(best is not None, 'entropy: best is not None')
    ch = chain(best["depths"], best["stretches"], best["M"])
    require(ch["X"] == best["X"], "entropy: ch['X'] == best['X']")
    full_word = word_from_blocks(best["depths"], best["stretches"] + [(0,)])
    require(realizer(full_word) == (best["M"] << s) - 1, "entropy: realizer(full_word) == (best['M'] << s) - 1")
    return dict(k=k, s=s, width=width, count=count, log2_count=lg(count),
                excess=best["R"] - lg(count), per_reset=best["R"] / k,
                best=best)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--quick", action="store_true")
    args = p.parse_args()
    cases = [(2, 2, 2)] if args.quick else [(5, 3, 1), (6, 3, 1),
            (5, 10, 1), (6, 10, 1), (5, 30, 1), (6, 30, 1), (5, 3, 2)]
    for k, s, width in cases:
        print(json.dumps(run(k, s, width)), flush=True)
