"""The t-criterion measured on the LIVE NT enemy family.

The N5 eventual-class census showed the eventual self-disjointness class is rich in Z_2 but
that its greedy members are strongly NON-NT (parity-1 density ~0.09-0.12
against the NT threshold 0.6309).  The tension is structural: every admissible
1-bit of the seed FORCES a 0 label (a gap step), and NT needs 1-labels.

This script measures the criterion where the war actually is: on the CA/CB
separator family (NT by construction, globally bounded depth <= 4, H2_2 tight),
and on the c=2 logarithmic band.  It reports the frequency and the longest run
of t_j = 0, against the naive independence heuristic prod 2^{-d_{j+1}}.

No claim is made from these numbers beyond computational evidence at the
stated finite scope.
"""

import sys
from itertools import product

A, B, C = (2, 1), (3, 1), (4, 2)


def advance(state, d, g):
    D, N, c = state
    return (D + d, N + d + g, 3**d * c + 2**N * (3**d - 2**d))


def t_shift(state, d_next):
    D, N, c = state
    n = (-c * pow(3**D, -1, 2**N)) % 2**N or 2**N
    mod = 2 ** (N + d_next)
    npl = (-(c + 2**N) * pow(3**D, -1, mod)) % mod or mod
    return (npl - n) // 2**N


def walk(blocks):
    """Return the list of t_j along the word."""
    st = None
    ts = []
    for (d, g) in blocks:
        if st is not None:
            ts.append(t_shift(st, d))
            st = advance(st, d, g)
        else:
            st = advance((0, 0, 0), d, g)
    return ts


def longest_zero_run(ts):
    best = cur = 0
    for t in ts:
        cur = cur + 1 if t == 0 else 0
        best = max(best, cur)
    return best


def main():
    print("A. The CA/CB separator family (NT, depths <= 4, H2_2 tight).")
    print("   Every code of length m gives the block word C X_{u0} C X_{u1}...")
    print()
    print("     m   codes   prefixes   t=0 count   frac    longest t=0 run")
    for m in (4, 6, 8, 10):
        tot = zero = 0
        worst = 0
        for bits in range(2**m):
            code = [(bits >> i) & 1 for i in range(m)]
            blocks = []
            for b in code:
                blocks.append(C)
                blocks.append(B if b else A)
            ts = walk(blocks)
            tot += len(ts)
            zero += sum(1 for t in ts if t == 0)
            worst = max(worst, longest_zero_run(ts))
        print(f"   {m:3d} {2**m:7d} {tot:10d} {zero:11d} {zero / tot:7.4f} "
              f"{worst:16d}")

    # the naive independence heuristic: P(t=0) = 2^{-d_next}, and the
    # next-letter depths alternate C(4) / A(2) or B(3)
    naive = (2**-4 + 0.5 * 2**-2 + 0.5 * 2**-3) / 2
    print(f"\n   naive independence heuristic for P(t = 0): {naive:.4f}")
    print("   (average of 2^{-d_next} over the alternating C / A-or-B pattern)")

    print()
    print("B. Exhaustive small block words, split by NT-shape.")
    print("   d in {1,2,3,4}, g in {1,2}; NT-shaped means D/N > 1/log2(3).")
    import math
    thresh = 1 / math.log2(3)
    alph = [(d, g) for d in (1, 2, 3, 4) for g in (1, 2)]
    for nb in (5, 6):
        nt_tot = nt_zero = nt_worst = 0
        non_tot = non_zero = non_worst = 0
        for word in product(alph, repeat=nb):
            D = sum(d for d, _ in word)
            N = sum(d + g for d, g in word)
            ts = walk(list(word))
            z = sum(1 for t in ts if t == 0)
            r = longest_zero_run(ts)
            if D / N > thresh:
                nt_tot += len(ts); nt_zero += z; nt_worst = max(nt_worst, r)
            else:
                non_tot += len(ts); non_zero += z
                non_worst = max(non_worst, r)
        print(f"   blocks={nb}:  NT-shaped  frac(t=0) = "
              f"{nt_zero / nt_tot:.4f}  longest run = {nt_worst}")
        print(f"              non-NT      frac(t=0) = "
              f"{non_zero / non_tot:.4f}  longest run = {non_worst}")

    print()
    print("C. The c=2 logarithmic greedy band (the filed Lane-A witness word).")
    # gap-one greedy band: d_j - 1 = ceil f(j) - ceil f(j-1),
    # f(x) = (beta x + c log2(x+2))/lambda, lambda = log2(3/2), beta = 1-lambda
    lam = math.log2(1.5)
    beta = 1 - lam
    cc = 2.0

    def f(x):
        return (beta * x + cc * math.log2(x + 2)) / lam

    blocks = []
    for j in range(1, 60):
        d = 1 + (math.ceil(f(j)) - math.ceil(f(j - 1)))
        blocks.append((max(d, 1), 1))
    ts = walk(blocks)
    z = sum(1 for t in ts if t == 0)
    depths = sorted({d for d, _ in blocks})
    print(f"   depths present: {depths}")
    print(f"   prefixes = {len(ts)},  t = 0 at {z} ({z / len(ts):.4f}), "
          f"longest run = {longest_zero_run(ts)}")

    print()
    print("PASS cv_nt_side: computational evidence, exact finite scope.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
