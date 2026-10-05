"""Independent attack leg for L246 (the chain ledger law).

Verifier-owned; exact integer/Fraction arithmetic only on verdict
paths. Structural independence from the author's evidence: the
author's chains are built BACKWARD by a staged odd-backstep
constructor (mod-9 steering, no-3-consecutive-deep lemma) and then
forward-verified; this leg constructs every chain FORWARD ONLY, by
hop-iterating raw big integers from fixed-seed starts and harvesting
both-ends-shallow segments — the backward core is never touched, so
a constructor-invariant bug cannot be shared. Additionally every hop
window is cross-pinned by the affine word identity
2^k x_k = 3^o x_0 + C_w (C_w accumulated from the parity word with
its +1 terms), an invariant the author's L246 leg never computes.

Sign-bearing contact (seed requirement): chains are CONSTRUCTED and
forward-checked under T(x) = (3x+1)/2 on odd inputs — the +1 enters
every odd step and is pinned exactly by the C_w accumulator in C1;
--sabotage map flips the odd branch to (3x-1)/2 and C1 fails.

Checks:
  C1 hop windows on forward T-orbits: k(x) = bitlen - 1, the affine
     word identity at every window, odd steps present (>= 1 hard).
  C2 shallow pinning: on x == 2 mod 4 the U_PRIMARY read vector is
     (1, 0, 0, 0, 0) exactly (residue sweep + huge members), so
     R(x) = B0 + gamma there.
  C3 forward-harvested both-ends-shallow chains (all elements
     >= n0 = 2^60): telescoping identity exact, shallow cancellation
     beta-independent (7 beta samples incl. fixed-seed random
     rationals), the general law bound, m in {0, 2, 4}; at least one
     harvested chain has nonzero gamma budget (makes --sabotage
     orient deterministic).
  C4 corollary (i): ceilings (B0 + osc)/r strictly decrease along
     harvested 2-mod-4-START chains; max harvested r >= 16, so the
     committed refutation threshold (B0 + osc)/16 is reproduced by
     forward-only construction.
  C5 corollary (ii) rearrangement skeleton on an n0-high hop sample
     ladder: R(h_0) - R(h_i) <= [beta]+ reads(h_0) + S * maxneg(h_i)
     + osc(gamma) exactly, for an R with strictly negative betas.

Named failing inputs, demonstrable via --sabotage:
  map     C1 fails with T's odd branch flipped to (3x-1)/2 while the
          word accumulator keeps the law's +1 (the sign site).
  pin     C2 fails when the pinning is asserted on x == 0 mod 4
          (reads there are not (1, 0, 0, 0, 0)).
  orient  C3 fails with the budget orientation flipped to
          gamma_end - gamma_start (the claim page's own dated defect
          class; fails on every nonzero-budget chain).
  hop     C3 fails with an interior chain element corrupted by +4
          (forward hop re-verification catches it).
  rmax    C4 fails with trajectories truncated at 15 hops (the
          r >= 16 exhibit disappears).

Rerun: python l246_chain_leg.py            (full, ~10 s)
       python l246_chain_leg.py --sabotage map|pin|orient|hop|rmax
"""

import argparse
import random
import sys

from fractions import Fraction

N0 = 1 << 60

CHECKS = []


def check(name, ok):
    CHECKS.append((name, ok))
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    return ok


def nu2(n):
    assert n != 0
    v = 0
    n = abs(n)
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def make_T(sabotage):
    if sabotage == "map":
        return lambda x: (3 * x - 1) // 2 if x % 2 == 1 else x // 2
    return lambda x: (3 * x + 1) // 2 if x % 2 == 1 else x // 2


def hop_with_window(x, T):
    """One horizon hop; returns (endpoint, word, ones, C_w).

    The affine accumulator carries the +1 of every odd step:
    processing letter i, an odd step maps C -> 3C + 2^i.
    """
    k = x.bit_length() - 1
    y, word, ones, cw = x, [], 0, 0
    for i in range(k):
        bit = y % 2
        word.append(bit)
        if bit:
            cw = 3 * cw + (1 << i)
            ones += 1
        y = T(y)
    return y, tuple(word), ones, cw


def reads(x):
    return (nu2(x), nu2(x + 1), nu2(x - 1), nu2(x + 3), nu2(3 * x + 1))


def R_eval(x, betas, gamma, m):
    acc = Fraction(0)
    for b, d in zip(betas, reads(x)):
        acc += b * d
    return acc + gamma[x & ((1 << m) - 1)]


def beta_samples():
    rng = random.Random(20260726)
    samples = [
        ("B0-only", (Fraction(1), Fraction(0), Fraction(0), Fraction(0),
                     Fraction(0))),
        ("gamma-only", (Fraction(0),) * 5),
        ("all-negative", (Fraction(-1), Fraction(-2), Fraction(-1, 2),
                          Fraction(-3), Fraction(-1))),
    ]
    for j in range(4):
        vec = tuple(Fraction(rng.randrange(-40, 41),
                             rng.randrange(1, 12)) for _ in range(5))
        samples.append((f"random-{j}", vec))
    return samples


def gamma_table(m):
    # verifier-owned table, distinct from the author's fixture
    return [Fraction((7 * cell + 2) % 13 - 6, 3) for cell in range(1 << m)]


def harvest(x, T, n0, max_hops):
    """Forward hop trajectory from x while >= n0; both-ends-shallow
    segment between the first and last 2-mod-4 points (or None)."""
    pts = [x]
    while len(pts) <= max_hops:
        y, _, _, _ = hop_with_window(pts[-1], T)
        if y < n0:
            break
        pts.append(y)
    idx = [i for i, p in enumerate(pts) if p % 4 == 2]
    if len(idx) < 2:
        return pts, None
    return pts, pts[idx[0]:idx[-1] + 1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sabotage",
                    choices=["map", "pin", "orient", "hop", "rmax"])
    args = ap.parse_args()
    sab = args.sabotage
    T = make_T(sab)

    # -- C1: hop windows + affine word identity on forward T-orbits.
    rng = random.Random(20260726)
    c1_starts = [rng.getrandbits(bits) | (1 << bits) | 1
                 for bits in (61, 100, 400)]
    c1_starts.append((1 << 61) + 5)  # deterministic odd member
    c1_starts.append(((1 << 200) - 1))  # all-ones climb member
    ok = True
    for x in c1_starts:
        k = x.bit_length() - 1
        y, word, ones, cw = hop_with_window(x, T)
        ok &= len(word) == k and ones >= 1
        # the affine word identity: 2^k x_k = 3^o x_0 + C_w, where the
        # accumulator's +1 terms pin the map's sign site exactly
        ok &= (y << k) == 3 ** ones * x + cw
    check("C1 horizon windows k = bitlen - 1 on forward T-orbits; "
          "affine word identity 2^k x_k = 3^o x_0 + C_w exact at "
          "every window (5 starts, 61 to 400 bits)", ok)

    # -- C2: shallow pinning on x == 2 mod 4.
    residue = 0 if sab == "pin" else 2
    ok = all(reads(residue + 4 * j) == (1, 0, 0, 0, 0)
             for j in range(1, 3000))
    ok = ok and all(reads((1 << 62) + residue + 4 * j) == (1, 0, 0, 0, 0)
                    for j in range(300))
    # R(x) = B0 + gamma there, every beta sample
    x_sh = (1 << 62) + residue + 4
    for _, betas in beta_samples():
        for m in (0, 2, 4):
            gam = gamma_table(m)
            ok = ok and R_eval(x_sh, betas, gam, m) == (
                betas[0] + gam[x_sh & ((1 << m) - 1)])
    check("C2 x == 2 mod 4 pins U_PRIMARY reads at (1,0,0,0,0), so "
          "R(x) = B0 + gamma_x (sweep + 2^62-scale members, all beta "
          "samples, m in {0,2,4})", ok)

    # -- C3: forward-harvested both-ends-shallow chains + the law.
    max_hops = 15 if sab == "rmax" else 64
    seeds = []
    for bits in (3000, 9000, 22000):
        u = rng.getrandbits(bits) | (1 << bits) | 1
        seeds.append(u)
    chains = []
    for x in seeds:
        _, seg = harvest(x, T, N0, max_hops)
        if seg is not None and len(seg) >= 2:
            chains.append(seg)
    ok = len(chains) >= 2
    nonzero_budget = False
    for chain in chains:
        # forward re-verification hop by hop, ends shallow, n0-high
        probe = list(chain)
        if sab == "hop" and len(probe) > 2:
            probe[1] += 4
        for i, x in enumerate(probe):
            ok &= x >= N0
            if i + 1 < len(probe):
                y, _, _, _ = hop_with_window(x, T)
                ok &= y == probe[i + 1]
        ok &= probe[0] % 4 == 2 and probe[-1] % 4 == 2
        for m in (0, 2, 4):
            gam = gamma_table(m)
            mask = (1 << m) - 1
            osc = max(gam) - min(gam)
            # the law's budget orientation: gamma_start - gamma_end
            if sab == "orient":
                budget = gam[chain[-1] & mask] - gam[chain[0] & mask]
            else:
                budget = gam[chain[0] & mask] - gam[chain[-1] & mask]
            if budget != 0:
                nonzero_budget = True
            for _, betas in beta_samples():
                r_start = R_eval(chain[0], betas, gam, m)
                r_end = R_eval(chain[-1], betas, gam, m)
                # telescoping: per-hop responses sum to the difference
                total = Fraction(0)
                for x, y in zip(chain, chain[1:]):
                    total += R_eval(y, betas, gam, m) - R_eval(
                        x, betas, gam, m)
                ok &= total == r_end - r_start
                # shallow cancellation: drop = budget, beta-free
                ok &= r_start - r_end == budget
                # the general law bound on this chain
                pos = sum((b if b > 0 else Fraction(0)) * d
                          for b, d in zip(betas, reads(chain[0])))
                neg = sum((-b if b < 0 else Fraction(0)) * d
                          for b, d in zip(betas, reads(chain[-1])))
                ok &= r_start - r_end <= pos + neg + osc
    ok &= nonzero_budget
    check(f"C3 forward-harvested both-ends-shallow chains "
          f"(r = {sorted(len(ch) - 1 for ch in chains)}): telescoping "
          f"exact, drop = gamma budget (beta-independent, 7 samples), "
          f"law bound holds, m in {{0,2,4}}; nonzero budget witnessed",
          ok)

    # -- C4: corollary (i) ceilings; r >= 16 by forward construction.
    r_max = max((len(ch) - 1 for ch in chains), default=0)
    ok = r_max >= 16
    B0 = Fraction(1)
    for m in (0, 2, 4):
        gam = gamma_table(m)
        osc = max(gam) - min(gam)
        prev = None
        for r in sorted(len(ch) - 1 for ch in chains):
            ceiling = (B0 + osc) / r
            ok &= prev is None or ceiling < prev
            prev = ceiling
    check(f"C4 corollary (i): ceilings (B0 + osc)/r strictly decrease; "
          f"max forward-harvested r = {r_max} >= 16 reproduces the "
          f"committed refutation scale (B0 + osc)/16", ok)

    # -- C5: corollary (ii) rearrangement skeleton on hop samples.
    betas = (Fraction(1, 2), Fraction(-1), Fraction(-2), Fraction(0),
             Fraction(-1, 2))
    S = sum(-b for b in betas if b < 0)
    neg_idx = [j for j, b in enumerate(betas) if b < 0]
    m = 4
    gam = gamma_table(m)
    osc = max(gam) - min(gam)
    h = rng.getrandbits(9000) | (1 << 9000) | 1
    ladder = [h]
    while len(ladder) < 12:
        y, _, _, _ = hop_with_window(ladder[-1], T)
        if y < N0:
            break
        ladder.append(y)
    ok = len(ladder) >= 6
    c_of_x = sum((b if b > 0 else Fraction(0)) * d
                 for b, d in zip(betas, reads(ladder[0]))) + osc
    for i, hi in enumerate(ladder):
        maxneg = max(reads(hi)[j] for j in neg_idx)
        lhs = R_eval(ladder[0], betas, gam, m) - R_eval(hi, betas, gam, m)
        ok &= lhs <= c_of_x + S * maxneg
    check(f"C5 corollary (ii) skeleton: R(h_0) - R(h_i) <= C(x) + "
          f"S*maxneg(h_i) exactly along an n0-high hop ladder "
          f"(len {len(ladder)}, negative betas, S = {S})", ok)

    bad = [name for name, ok_ in CHECKS if not ok_]
    if bad:
        print(f"FAILED: {len(bad)} of {len(CHECKS)} checks")
        return 1
    print(f"ALL CHECKS PASS ({len(CHECKS)} checks)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
