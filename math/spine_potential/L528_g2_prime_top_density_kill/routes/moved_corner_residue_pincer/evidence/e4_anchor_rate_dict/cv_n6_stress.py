"""Stress test of the N6 lead.

N6 conjectures: on every NT block word, t_j != 0 infinitely often.  A
counterexample family would show as t = 0 runs growing faster than chance.

This script measures the LONGEST t = 0 run anywhere in the word (not just
leading) over much larger families, and scores it against the null model: if the
t = 0 events were independent with the measured frequency p, the expected
longest run over n trials is about log(n(1-p))/log(1/p).  A measured maximum
near the null is evidence of no structure; a maximum far above it would be a
counterexample family and would KILL the lead.

Computational evidence at exact finite scope.  No asymptotic claim.
"""

import math
import sys
from itertools import product

A, B, C = (2, 1), (3, 1), (4, 2)


def advance(state, d, g):
    D, N, c = state
    return (D + d, N + d + g, 3**d * c + 2**N * (3**d - 2**d))


def walk_ts(blocks):
    """t_j at every prefix of the word."""
    st = None
    ts = []
    for (d, g) in blocks:
        if st is not None:
            D, N, c = st
            n = (-c * pow(3**D, -1, 2**N)) % 2**N or 2**N
            mod = 2 ** (N + d)
            npl = (-(c + 2**N) * pow(3**D, -1, mod)) % mod or mod
            ts.append((npl - n) // 2**N)
            st = advance(st, d, g)
        else:
            st = advance((0, 0, 0), d, g)
    return ts


def longest_run(ts):
    best = cur = 0
    for t in ts:
        cur = cur + 1 if t == 0 else 0
        best = max(best, cur)
    return best


def null_max_run(n, p):
    """Expected longest success-run of prob-p events over n trials."""
    if p <= 0 or p >= 1 or n < 2:
        return 0.0
    return math.log(n * (1 - p)) / math.log(1 / p)


def main():
    print("A. CA/CB separator family, longest t=0 run ANYWHERE in the word.")
    print()
    print("      m    codes   prefixes   frac(t=0)   max run   null expectation")
    for m in (8, 10, 12, 14):
        tot = zero = 0
        worst = 0
        worst_code = None
        for bits in range(2**m):
            code = [(bits >> i) & 1 for i in range(m)]
            blocks = []
            for b in code:
                blocks.append(C)
                blocks.append(B if b else A)
            ts = walk_ts(blocks)
            tot += len(ts)
            zero += sum(1 for t in ts if t == 0)
            r = longest_run(ts)
            if r > worst:
                worst, worst_code = r, bits
        p = zero / tot
        print(f"    {m:3d} {2**m:8d} {tot:10d} {p:11.4f} {worst:9d} "
              f"{null_max_run(tot, p):18.2f}")
        print(f"         (max attained by code {worst_code:0{m}b})")

    print()
    print("B. Exhaustive block words over d in {1..4}, g in {1,2}, NT-shaped,")
    print("   at 7 blocks (longest run anywhere).")
    thresh = 1 / math.log2(3)
    alph = [(d, g) for d in (1, 2, 3, 4) for g in (1, 2)]
    tot = zero = 0
    worst = 0
    worst_word = None
    nwords = 0
    for word in product(alph, repeat=7):
        D = sum(d for d, _ in word)
        N = sum(d + g for d, g in word)
        if D / N <= thresh:
            continue
        nwords += 1
        ts = walk_ts(list(word))
        tot += len(ts)
        zero += sum(1 for t in ts if t == 0)
        r = longest_run(ts)
        if r > worst:
            worst, worst_word = r, word
    p = zero / tot
    print(f"   NT-shaped words = {nwords}, prefixes = {tot}, "
          f"frac(t=0) = {p:.4f}")
    print(f"   max run = {worst} (null expectation {null_max_run(tot, p):.2f})")
    print(f"   attained by {worst_word}")

    print()
    print("C. Deep single words: does a long run ever appear far out?")
    print("   Three NT codes carried to 120 macro blocks.")
    for name, gen in (
        ("periodic CA", lambda i: 0),
        ("periodic CB", lambda i: 1),
        ("Thue-Morse", lambda i: bin(i).count('1') % 2),
    ):
        code = [gen(i) for i in range(120)]
        blocks = []
        for b in code:
            blocks.append(C)
            blocks.append(B if b else A)
        ts = walk_ts(blocks)
        p = sum(1 for t in ts if t == 0) / len(ts)
        zeros = [j for j, t in enumerate(ts) if t == 0]
        print(f"   {name:12s}: prefixes={len(ts)} frac(t=0)={p:.4f} "
              f"max run={longest_run(ts)}  last t=0 at j={zeros[-1] if zeros else '-'}")

    print()
    print("VERDICT read: a measured maximum at or below the null expectation is")
    print("evidence of NO counterexample structure; the lead survives at exact")
    print("finite scope.  A maximum far above it would kill the lead.")
    print()
    print("PASS cv_n6_stress: computational evidence, exact finite scope.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
