#!/usr/bin/env python3
"""Auxiliary checks for L13483: the 'Size of the bound' sentences, and a
witness for the evidence page's uniqueness sentence.

Part 1 (claim's own units, certified arb arithmetic, raising if undecided).
For each k in 2..K_MAX: lam = floor(k log2 3) from integers; the unique j with
4 lam <= 2^j < 8 lam; whether j <= k; and, when it is,
    D(k) = [k - 1 + j lam - (2^j + 1)/4] - [lam (log2 lam + 1) + k - 5/4] >= 0,
which is the step from the claim's second inequality to the Statement's
'Size of the bound' line. It also reports c(k) defined by
    lam (log2 lam + 1) + k - 5/4 = 1.585 k (log2 k + c(k)),
to compare with the card's 'about 1.585 k (log2 k + 1.7) bits', and checks
the proof's section-5 gloss that consecutive circuit starts differ by less
than one bit: 2^eps + 2^(-k) <= 2, so a_(i+1) < 2 a_i for every a_i >= 1.

Part 2. The evidence page says each primitive gap word with a positive cycle
'has exactly one such cycle, for one q'. Scaling a cycle of x -> (3x+q)/2 by
an odd c gives a cycle of x -> (3x+cq)/2 with the same parity word; the run
exhibits one census word with cycles for q and 3q.

Run from the repository root, with indep_census.py beside this file:
    nice -n 19 uv run --no-sync python wiki/theory/g0_cycles/\
L13483_equal_run_cycle_occupancy_floor/evidence/verify/refutation_review/\
aux_checks.py
"""

import sys
from fractions import Fraction

from flint import arb, ctx

from indep_census import Undecided, lam_of, word_cycle

K_MAX = 3000
PRECS = (128, 512, 2048)


def decide_nonneg(fn):
    """Return True if fn() >= 0 is certain, False if < 0 is certain."""
    for prec in PRECS:
        ctx.prec = prec
        value = fn()
        if value >= 0:
            return True
        if value < 0:
            return False
    raise Undecided(fn)


def part_one():
    """Check the 'Size of the bound' derivation for k = 2..K_MAX."""
    bad_j = []
    bad_d = []
    exact_zero = []
    c_values = {}
    c_min = [float("inf"), 0]
    one_bit_bad = []
    for k in range(2, K_MAX + 1):
        lam = lam_of(k)

        def slack():
            # 2 - 2^eps - 2^(-k) >= 0 makes a_(i+1) < 2 a_i for every a_i >= 1
            eps = k * arb(3).log() / arb(2).log() - lam
            return 2 - arb(2) ** eps - arb(2) ** (-k)

        if not decide_nonneg(slack):
            one_bit_bad.append(k)
    for k in range(2, K_MAX + 1):
        lam = lam_of(k)
        j = (4 * lam - 1).bit_length()
        assert 4 * lam <= (1 << j) < 8 * lam
        if j > k:
            bad_j.append(k)
            continue

        def gap():
            log2 = arb(2).log()
            lhs = k - 1 + j * lam - arb((1 << j) + 1) / 4
            rhs = lam * (arb(lam).log() / log2 + 1) + k - arb(5) / 4
            return lhs - rhs

        if lam & (lam - 1) == 0:
            # lam = 2^r: D(k) is rational, decide it exactly
            r = lam.bit_length() - 1
            exact = Fraction(4 * j * lam - (1 << j) - 4 * lam * (r + 1), 4)
            exact_zero.append((k, lam, j, exact))
            if exact < 0:
                bad_d.append(k)
        elif not decide_nonneg(gap):
            bad_d.append(k)
        ctx.prec = 128
        log2 = arb(2).log()
        bound = lam * (arb(lam).log() / log2 + 1) + k - arb(5) / 4
        c_k = float((bound / (arb(1585) / 1000 * k)
                     - arb(k).log() / log2).mid())
        if k >= 6 and c_k < c_min[0]:
            c_min[:] = [c_k, k]
        if k in (5, 6, 7, 10, 20, 50, 100, 1000, K_MAX):
            c_values[k] = c_k
    print(f"part 1: k = 2..{K_MAX}")
    print(f"  k with no j <= k in [4 lam, 8 lam): {bad_j}")
    print(f"  k where D(k) < 0: {bad_d}")
    print(f"  k with lam a power of 2, D(k) exact (k, lam, j, D): {exact_zero}")
    print("  c(k) with bound = 1.585 k (log2 k + c(k)): "
          + ", ".join(f"k={k}: {c:.4f}" for k, c in c_values.items()))
    print(f"  least c(k) over k = 6..{K_MAX} (value, k): {c_min}")
    print(f"  k where 2^eps + 2^(-k) > 2 (the 'less than one bit' "
          f"sentence fails for a_i = 1): {one_bit_bad}")
    return bad_d == [] and one_bit_bad == [] and all(k <= 4 for k in bad_j)


def part_two():
    """Exhibit a census word with integer cycles for q and for 3q."""
    k, word = 2, (0, 0, 1)
    orbit, q = word_cycle(k, word)
    scaled = [3 * x for x in orbit]
    y = scaled[0]
    for x in scaled[1:] + scaled[:1]:
        y = (3 * y + 3 * q) // 2 if y % 2 else y // 2
        assert y == x
    same_word = all((x % 2) == (z % 2) for x, z in zip(orbit, scaled))
    print(f"part 2: k = {k}, gap word {word}: reduced cycle q = {q}, "
          f"x_min = {min(orbit)}; the same parity word is a cycle of "
          f"x -> (3x + {3 * q})/2 through x_min = {min(scaled)}: {same_word}")
    return same_word


def main():
    """Run both parts and return the exit status."""
    ok = part_one()
    ok &= part_two()
    print("ALL PASS" if ok else "FAILURES")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
