#!/usr/bin/env python3
"""CONVERGE 135.3 new work (2) -- the conserved-offset window condition.
Exact rational arithmetic (Fraction), stdlib only.  See OFFSET_WINDOW.md."""
from fractions import Fraction
import random
import sys

LO, HI = Fraction(8, 11), Fraction(4)


def v2(n):
    return (n & -n).bit_length() - 1


def cylinder_seed(word):
    """least positive z0 whose unit-gap block depths are exactly `word`."""
    z0, mod = 0, 1
    for d in word:
        # need v2(z_k) = d where z_k = (3^{D}z0 + B)/2^{N}; lift bit by bit
        for _ in range(d + 1):
            z = z0
            ok = True
            for dd in word:
                if z % 2 ** (dd + 1) != 2**dd:
                    ok = False
                    break
                z = (3**dd * z + 2**dd) // 2 ** (dd + 1)
                if _prefix_len(z0, word) * 0:  # no-op guard
                    pass
            if ok:
                break
            z0 += mod
            mod = mod  # placeholder
        break
    # simple exhaustive lift over the cylinder modulus
    N = sum(d + 1 for d in word)
    cand = [0]
    for bit in range(N):
        nxt = []
        for c in cand:
            for b in (0, 1):
                v = c + (b << bit)
                if _prefix_ok(v, word, bit + 1):
                    nxt.append(v)
        cand = nxt
    reps = [c for c in cand if c > 0] or [c + 2**N for c in cand]
    return min(reps)


def _prefix_len(z0, word):
    return 0


def _prefix_ok(z0, word, known):
    z, used = z0, 0
    for d in word:
        if used + d + 1 > known:
            return True
        if z % 2 ** (d + 1) != 2**d:
            return False
        z = (3**d * z + 2**d) // 2 ** (d + 1)
        used += d + 1
    return True


def analyse(name, word):
    J = len(word)
    z0 = cylinder_seed(word)
    z, zs = z0, [z0]
    for d in word:
        assert z % 2 ** (d + 1) == 2**d, "depth mismatch"
        z = (3**d * z + 2**d) // 2 ** (d + 1)
        zs.append(z)
    N, D = [0], [0]
    for d in word:
        N.append(N[-1] + d + 1); D.append(D[-1] + d)
    S = [Fraction(0)]
    for i, d in enumerate(word):
        S.append(S[-1] + Fraction(2 ** (N[i] + d), 3 ** D[i + 1]))
    tr = [Fraction(3 ** D[j], 2 ** N[j]) for j in range(J + 1)]

    ledger_ok = all(tr[j] * (z0 + S[j]) == zs[j] for j in range(J + 1))
    margin = 40                                     # tail truncation margin
    # truncation: the true tail exceeds the computed one by
    # (tr[j]/tr[J]) * Sigma^{(J)}_inf, itself in (tr[j]/tr[J])*[8/11, 4].
    eps = [tr[j] / tr[J] * HI for j in range(J + 1)]
    tails = [tr[j] * (S[J] - S[j]) for j in range(J - margin + 1)]
    tail_ok = all(LO - eps[j] <= t <= HI for j, t in enumerate(tails))
    # window test on the exact bracket Theta_j in [Th_lo, Th_lo + eps_j]
    fails, uniq_fail = 0, 0
    for j in range(J - margin + 1):
        Th_lo = tr[j] * (z0 + S[J])
        Th_hi = Th_lo + eps[j]
        r = Th_hi - 4 * (Th_hi // 4)
        if not (r >= LO or r <= eps[j]):
            fails += 1
        cand = [4 * m for m in range(int(Th_lo // 4) - 2, int(Th_hi // 4) + 2)
                if Th_lo - HI <= 4 * m <= Th_hi - LO]
        if len(cand) != 1 or cand[0] != zs[j]:
            uniq_fail += 1
    print(f"{name:22s} J={J:4d} z0 bits={z0.bit_length():5d} | ledger={ledger_ok} "
          f"| tail in [8/11,4]: {tail_ok} (min={float(min(tails)):.6f}, "
          f"max={float(max(tails)):.6f}) | window fails={fails} | "
          f"unique-mult-of-4 fails={uniq_fail}")
    return fails + uniq_fail + (0 if ledger_ok and tail_ok else 1)


def main():
    rng = random.Random(1353)
    total = 0
    print("exact tails of the extremal germs:")
    for nm, w in (("all-2", [2] * 600), ("all-3", [3] * 600), ("alt 2,3", [2, 3] * 300)):
        s, f = Fraction(0), Fraction(1)
        for d in w:
            f *= Fraction(2 ** (d + 1), 3**d); s += f / 2
        print(f"  {nm:8s} Sigma_inf = {float(s):.12f}   "
              f"[8/11 = 0.727272..., 4]")
    print()
    total += analyse("all-2 word", [2] * 200)
    total += analyse("all-3 word", [3] * 200)
    total += analyse("alternating 23", [2, 3] * 100)
    total += analyse("thue-morse depths", [2 + (bin(i).count('1') & 1) for i in range(200)])
    for k in range(3):
        total += analyse(f"random word #{k}", [rng.choice((2, 3)) for _ in range(200)])
    print()
    print(f"total failures across all families: {total}")
    print("PASS offset_window" if total == 0 else "FAIL offset_window")
    return 0 if total == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
