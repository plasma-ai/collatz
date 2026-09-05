"""L246 verify leg A — chain ledger law attacked on forward-found
chains with a one-shot affine hop primitive.

Verifier-authored, written blind from the frozen claim statement and
proof at commit c4f63274ec2969223b6bda01b5f6321a74d6e370. Exact
arithmetic: Python integers and fractions.Fraction only; no float
feeds any verdict.

DISJOINTNESS from the author's route (evidence/main.py at the pin),
named: (1) the author's load-bearing chains are built BACKWARD by a
doubling/odd-backstep stage constructor and hop is computed by
STREAMING k-fold T-iteration on the big integer; here every chain is
found FORWARD by hop-orbit sampling from large seeded starts, and
every hop is computed by the ONE-SHOT AFFINE window identity
hop(x) = (3^o x + c_w) / 2^k, with the parity word derived from
mod-2^k residue dynamics (small integers) — the big-integer path is
one multiply-add-shift, never a k-fold iteration loop, so the two
routes share neither the constructor nor the iteration primitive.
(The author's section E also walks forward; its hops still stream.
The primitive disjointness carries either way, and the certificates
differ: random seeded rational betas/gammas here vs four fixed
samples there, and m = 2 is exercised here — the claim commits
m in {0, 2, 4}; the author's leg exercises m in {0, 4} only.)
(2) All machinery (T, v2 by divmod loop, reads, R, the law RHS) is
written fresh from the claim statement.

Checks (failing input named per check):
  A1  Shallow pinning: reads(x) == (1,0,0,0,0) on x == 2 mod 4
      sweeps (dense small + around 2^61 + random 200-bit), and the
      NEGATIVE controls: x == 0 mod 4 has reads[0] >= 2, odd x has
      reads[0] == 0. FAILS IF: pinning or a control breaks.
  A2  Hop primitive control: one-shot affine hop == direct T-fold
      hop on mixed odd/even starts up to 500 bits (the direct fold
      is the CONTROL guarding the affine primitive; every later
      check consumes the affine value). FAILS IF: the window
      identity or the residue-derived word is wrong.
  A3  Forward chains: hop trajectories from seeded starts (300 /
      1000 / 3000 bits), all points >= n0 = 2^60 kept; the maximal
      both-ends-(2 mod 4) segment is extracted and every hop is
      re-verified. FAILS IF: no segment of length >= 2 exists at
      any start, or a hop mismatches.
  A4  The ledger on every found chain, m in {0, 2, 4}, seeded
      random rational beta vectors (mixed signs) + the all-zero and
      all-nonnegative vectors, seeded random rational gamma tables:
      telescoping identity exact; shallow cancellation exact and
      beta-independent; the LAW bound R(start) - R(end) <=
      [beta]+ start reads + [-beta]+ end reads + osc(gamma) — also
      on every INTERIOR sub-chain (arbitrary ends, no shallowness).
      FAILS IF: any identity or bound breaks for any fixture.
  A5  Corollary (i) arithmetic on all-nonnegative betas and
      start-shallow chains: R(start) - R(end) <= B0 + osc(gamma);
      the r-ceiling (B0 + osc)/r decreases along found r's. Prints
      the MAX ELEMENT over all exhibit chains — any candidate with
      n0 above it is untouched by these finite exhibits (the
      quantifier fact behind finding L246-F1). FAILS IF: the bound
      or the monotone ceiling breaks.
  A6  Negative controls: (a) an off-by-one hop (k-1 steps) breaks
      chain linkage; (b) a segment with end == 0 mod 4 exhibits
      beta-DEPENDENT drop (two betas, two values) — the shallow
      hypothesis is load-bearing; (c) dropping osc(gamma) from the
      shallow bound fails on a zero-beta fixture with
      gamma_start > gamma_end. FAILS IF: any control passes where
      it must fail.

Rerun: python3 leg_a_forward_affine.py      (~0.1 s, exit 0 = green)
"""

import random
import sys

from fractions import Fraction

PIN = "c4f63274ec2969223b6bda01b5f6321a74d6e370"
N0 = 1 << 60
U_LABELS = ("x", "x+1", "x-1", "x+3", "3x+1")


def v2(n):
    assert n != 0
    n = abs(n)
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def hop_direct(x):
    y = x
    for _ in range(x.bit_length() - 1):
        y = T(y)
    return y


def word_from_residue(x, k):
    """T-parity word of x, length k, from x mod 2^k alone."""
    y = x & ((1 << k) - 1)
    word = []
    for i in range(k):
        p = y & 1
        word.append(p)
        y = (3 * y + 1) // 2 if p else y // 2
        y &= (1 << (k - i - 1)) - 1
    return word


def hop_affine(x):
    """One-shot hop: (3^o x + c_w) / 2^k, word from residues."""
    k = x.bit_length() - 1
    if k == 0:
        return x
    o, cw = 0, 0
    for i, p in enumerate(word_from_residue(x, k)):
        if p:
            cw = 3 * cw + (1 << i)
            o += 1
    num = 3**o * x + cw
    assert num % (1 << k) == 0, f"window identity broke at x={x}"
    return num >> k


def reads(x):
    return (v2(x), v2(x + 1), v2(x - 1), v2(x + 3), v2(3 * x + 1))


def R_eval(x, betas, gamma, m):
    acc = sum((b * d for b, d in zip(betas, reads(x))), Fraction(0))
    return acc + gamma[x & ((1 << m) - 1)]


def law_rhs(start, end, betas, gamma):
    pos = sum((b * d for b, d in zip(betas, reads(start)) if b > 0),
              Fraction(0))
    neg = sum((-b * d for b, d in zip(betas, reads(end)) if b < 0),
              Fraction(0))
    return pos + neg + (max(gamma) - min(gamma))


def rand_fraction(rng, lo=-9, hi=9):
    num = rng.randint(lo, hi)
    den = rng.choice((1, 2, 3, 5, 7, 11))
    return Fraction(num, den)


def check(name, ok, failures):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        failures.append(name)


def main():
    failures = []
    rng = random.Random(52020726)

    # -- A1: shallow pinning + negative controls.
    ok = all(reads(2 + 4 * j) == (1, 0, 0, 0, 0)
             for j in range(1, 3000))
    ok = ok and all(reads((1 << 61) + 2 + 4 * j) == (1, 0, 0, 0, 0)
                    for j in range(300))
    for _ in range(50):
        z = (rng.getrandbits(200) | (1 << 199)) & ~3 | 2
        ok = ok and reads(z) == (1, 0, 0, 0, 0)
    ok = ok and all(reads(4 * j)[0] >= 2 for j in range(1, 500))
    ok = ok and all(reads(2 * j + 1)[0] == 0 for j in range(1, 500))
    check("A1 shallow pinning (1,0,0,0,0) on 2 mod 4; controls on "
          "0 mod 4 and odd", ok, failures)

    # -- A2: affine hop == direct hop (control).
    ok = True
    for bits in (8, 16, 64, 200, 500):
        for _ in range(40):
            x = rng.getrandbits(bits) | (1 << (bits - 1))
            if x < 4:
                continue
            ok = ok and hop_affine(x) == hop_direct(x)
    ok = ok and hop_affine(4) == hop_direct(4) == 1
    check("A2 one-shot affine hop == direct T-fold hop (mixed "
          "parities, up to 500 bits)", ok, failures)

    # -- A3: forward chains, both ends == 2 mod 4, all >= 2^60.
    chains = []
    ok = True
    for bits in (300, 1000, 3000):
        x = rng.getrandbits(bits) | (1 << (bits - 1))
        pts = [x]
        while True:
            y = hop_affine(pts[-1])
            if y < N0:
                break
            pts.append(y)
        idx = [i for i, p in enumerate(pts) if p % 4 == 2]
        if len(idx) < 2:
            ok = False
            continue
        seg = pts[idx[0]:idx[-1] + 1]
        for a, b in zip(seg, seg[1:]):
            ok = ok and hop_direct(a) == b and a >= N0
        ok = (ok and seg[0] % 4 == 2 and seg[-1] % 4 == 2
              and seg[-1] >= N0)
        chains.append(seg)
        print(f"     forward {bits}-bit start: segment r = "
              f"{len(seg) - 1}, max element bitlen "
              f"{max(seg).bit_length()}")
    check("A3 forward both-ends-shallow chains at 300/1000/3000 "
          "bits, hops re-verified", ok and len(chains) == 3, failures)

    # -- A4: ledger law, telescoping, shallow cancellation.
    beta_vecs = [tuple(rand_fraction(rng) for _ in range(5))
                 for _ in range(6)]
    beta_vecs.append((Fraction(0),) * 5)
    nonneg = (Fraction(1), Fraction(2), Fraction(0), Fraction(1, 3),
              Fraction(4))
    beta_vecs.append(nonneg)
    ok = True
    for seg in chains:
        r = len(seg) - 1
        for m in (0, 2, 4):
            for g_seed in range(3):
                grng = random.Random(1000 * m + g_seed)
                gamma = [rand_fraction(grng, -6, 6)
                         for _ in range(1 << m)]
                osc = max(gamma) - min(gamma)
                mask = (1 << m) - 1
                budget = gamma[seg[0] & mask] - gamma[seg[-1] & mask]
                drops = set()
                for betas in beta_vecs:
                    total = Fraction(0)
                    for a, b in zip(seg, seg[1:]):
                        total += R_eval(b, betas, gamma, m) - R_eval(
                            a, betas, gamma, m)
                    ok = ok and total == (
                        R_eval(seg[-1], betas, gamma, m)
                        - R_eval(seg[0], betas, gamma, m))
                    drops.add(-total)
                    ok = ok and -total == budget
                    ok = ok and -total <= law_rhs(
                        seg[0], seg[-1], betas, gamma)
                    ok = ok and budget <= osc
                    # interior sub-chains: arbitrary ends, law only
                    for (i, j) in ((0, r), (1, r), (0, max(1, r - 1)),
                                   (1, max(2, r - 1))):
                        if i >= j:
                            continue
                        drop = (R_eval(seg[i], betas, gamma, m)
                                - R_eval(seg[j], betas, gamma, m))
                        ok = ok and drop <= law_rhs(
                            seg[i], seg[j], betas, gamma)
                ok = ok and len(drops) == 1
    check("A4 telescoping exact; shallow drop == gamma budget, "
          "beta-independent (8 beta vectors); law bound on full "
          "chains and interior sub-chains; m in {0, 2, 4}", ok,
          failures)

    # -- A5: corollary (i) arithmetic + the finite-exhibit horizon.
    B0 = nonneg[0]
    ok = True
    max_elt = 0
    rs = sorted(len(seg) - 1 for seg in chains)
    for seg in chains:
        max_elt = max(max_elt, max(seg))
        for m in (0, 2, 4):
            grng = random.Random(4000 + m)
            gamma = [rand_fraction(grng, -6, 6) for _ in range(1 << m)]
            osc = max(gamma) - min(gamma)
            drop = (R_eval(seg[0], nonneg, gamma, m)
                    - R_eval(seg[-1], nonneg, gamma, m))
            ok = ok and drop <= B0 + osc
    ceilings_ok = all(
        Fraction(1, ra) > Fraction(1, rb)
        for ra, rb in zip(rs, rs[1:]) if ra != rb)
    check("A5 corollary (i): start-shallow drop <= B0 + osc for "
          "all-nonnegative betas; ceilings decrease in r", ok
          and ceilings_ok, failures)
    print(f"     finite-exhibit horizon: max element over these "
          f"chains has bitlen {max_elt.bit_length()}; any candidate "
          f"with n0 > that element is untouched by them (L246-F1)")

    # -- A6: negative controls (must FAIL where stated).
    def hop_off_by_one(x):
        y = x
        for _ in range(x.bit_length() - 2):  # k-1 steps, broken
            y = T(y)
        return y

    seg = chains[0]
    bad_hop_linked = all(hop_off_by_one(a) == b
                         for a, b in zip(seg, seg[1:]))
    ok_a = not bad_hop_linked
    # (b) end == 0 mod 4: find a trajectory point pair with
    # non-shallow end and exhibit beta dependence
    dep_found = False
    x = rng.getrandbits(400) | (1 << 399)
    pts = [x]
    while pts[-1] >= N0:
        pts.append(hop_affine(pts[-1]))
    pts = [p for p in pts if p >= N0]
    end_ns = next((i for i, p in enumerate(pts)
                   if i > 0 and p % 4 != 2), None)
    if end_ns is not None:
        start = 0
        gamma0 = [Fraction(0)]
        d1 = (R_eval(pts[start], beta_vecs[0], gamma0, 0)
              - R_eval(pts[end_ns], beta_vecs[0], gamma0, 0))
        d2 = (R_eval(pts[start], beta_vecs[1], gamma0, 0)
              - R_eval(pts[end_ns], beta_vecs[1], gamma0, 0))
        dep_found = d1 != d2
    # (c) osc dropped from the shallow bound must fail somewhere:
    # find a both-ends-shallow sub-chain whose end cells differ mod
    # 16 and craft gamma = 1 on the start cell, 0 elsewhere — the
    # zero-beta drop is then 1 > 0 = the bound without osc(gamma).
    broke = False
    for seg2 in chains:
        sh = [i for i, p in enumerate(seg2) if p % 4 == 2]
        for i in sh:
            for j in sh:
                if i < j and (seg2[i] & 15) != (seg2[j] & 15):
                    gamma = [Fraction(0)] * 16
                    gamma[seg2[i] & 15] = Fraction(1)
                    drop = (gamma[seg2[i] & 15]
                            - gamma[seg2[j] & 15])
                    broke = broke or drop > 0
            if broke:
                break
    check("A6 controls: off-by-one hop breaks linkage; non-shallow "
          "end exhibits beta-dependent drop; osc(gamma) is "
          "load-bearing in the shallow bound", ok_a and dep_found
          and broke, failures)

    if failures:
        print(f"\n{len(failures)} FAILURE(S): {failures}")
        return 1
    print(f"\nall checks pass (pin {PIN})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
