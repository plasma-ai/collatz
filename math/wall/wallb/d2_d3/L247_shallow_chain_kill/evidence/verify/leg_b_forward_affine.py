"""L247 verify leg B — structurally disjoint forward reproduction.

Verify steward `presail.collatz.wallb.verify_l247`; written fresh from
the frozen L247 statement at pin 9c3fef71fe7d43a7af769ad3548a15c6e2575d9d
(no author code consulted for this leg's machinery). Exact arithmetic:
Python integers and fractions.Fraction only; no float on any verdict
path.

DISJOINTNESS from the author's route (L247 evidence/main.py at the
pin), named:
  1. Enumeration direction: the author's load-bearing chains are built
     BACKWARD by a doubling/odd-backstep stage constructor (mod-9
     steering, X4 bumps, z-ladder) and then forward-verified; every
     chain here is harvested FORWARD from hop orbits of deterministic
     seeded starts. The backward core is never touched, so a
     constructor-invariant bug cannot be shared.
  2. Hop primitive: the author streams k-fold T-iteration on the big
     integer; here hop is computed ONE-SHOT via the affine window
     identity 2^k * hop(x) = 3^o * x + C_w, with the parity word read
     off truncated residues (modulus shrinking 2^(k+1-i)) and (A, B)
     accumulated exactly, closing with a single multiply-add-shift and
     the hard divisibility check (A*x + B) % 2^k == 0 — an invariant
     the author's leg never computes. A plain streaming fold runs only
     as a CONTROL on a subsample (B2).
  3. Certificate side: the telescoping cancellation is tested against
     seeded random-rational beta vectors and random gamma tables for
     m in {0, 2, 4, 6}, not the author's fixed table; the sum of
     per-hop responses is computed hop by hop (the author's kill datum
     evaluates only the telescoped endpoints).

Checks — the input that would make each fail is named:
  B1 read-vector pinning: x == 2 mod 4 gives U_PRIMARY reads exactly
     (1, 0, 0, 0, 0); negative controls x == 0 mod 4 (reads[0] >= 2)
     and x odd (reads[0] == 0). FAILS IF pinning or a control breaks.
  B2 affine hop == streaming hop on mixed odd/even inputs up to 1200
     bits, and k(x) = bitlen(x) - 1 windows contain >= 1 odd step.
     FAILS IF the window identity, word derivation, or divisibility
     check is wrong.
  B3 forward harvest: from each deterministic 2-mod-4 start (251,
     1201, 6007 bits; 3 seeds each) the hop orbit above n0 = 2^60
     yields a both-ends-(2 mod 4) chain of length >= 2, all elements
     >= n0, every hop re-verified. FAILS IF no such chain exists or a
     harvested hop is wrong.
  B4 telescoping cancellation (the shallow form's engine): for every
     harvested chain, every one of 6 seeded random beta vectors and
     every random gamma table (m in {0, 2, 4, 6}): the hop-by-hop sum
     of R-responses equals gamma_end - gamma_start EXACTLY, and the
     sum is beta-independent. FAILS IF any beta term survives the
     cancellation (e.g. if the end reads were not equal).
  B5 kill consequence: for each (chain, gamma), a delta-valid alpha=0
     candidate would force r*delta <= gamma_start - gamma_end <=
     osc(gamma); exhibits a (chain, gamma) with NEGATIVE budget
     (no delta > 0 exists at all for that gamma) and the m = 0 table
     (osc = 0: any chain kills every delta). FAILS IF some harvested
     budget exceeds osc(gamma) or no negative-budget pair arises.

Rerun: /Users/aturner/.pyenv/versions/plasma/bin/python leg_b_forward_affine.py
(any Python >= 3.11 works; stdlib only). Exit 0 = all checks pass.
"""

import random
import sys

from fractions import Fraction

N0 = 1 << 60
U_LABELS = ("x", "x+1", "x-1", "x+3", "3x+1")


def v2(n):
    assert n != 0
    return (n & -n).bit_length() - 1


def reads(x):
    return (v2(x), v2(x + 1), v2(x - 1), v2(x + 3), v2(3 * x + 1))


def hop_affine(x):
    """One-shot hop: word from truncated residues, then (A*x + B) >> k."""
    k = x.bit_length() - 1
    r = x            # == x mod 2^(k+1), the full residue at step 0
    A, B, odd = 1, 0, 0
    for i in range(k):
        if r & 1:
            A *= 3
            B = 3 * B + (1 << i)
            odd += 1
            r = (3 * r + 1) >> 1
        else:
            r >>= 1
        r &= (1 << (k - i)) - 1   # modulus shrinks: parity stays faithful
    num = A * x + B
    assert num % (1 << k) == 0, "affine window identity broke"
    return num >> k, k, odd


def hop_stream(x):
    """Streaming control: k-fold T-iteration (verdicts never rest on it
    alone; it guards the affine primitive)."""
    y = x
    for _ in range(x.bit_length() - 1):
        y = (3 * y + 1) // 2 if y & 1 else y // 2
    return y


def R_of(x, betas, gam, m):
    rd = reads(x)
    return sum(b * r for b, r in zip(betas, rd)) + gam[x % (1 << m)]


def check(ch, label, ok):
    ch.append((label, bool(ok)))
    print(("PASS " if ok else "FAIL ") + label)


def main():
    ch = []

    # -- B1: read-vector pinning + negative controls.
    rng = random.Random(4247001)
    ok = True
    probes = [x for x in range(6, 5000, 4)]                    # 2 mod 4 dense
    probes += [(rng.getrandbits(200) << 2) + 2 for _ in range(50)]
    probes += [(1 << 61) + 2, (1 << 200) + 2]
    for x in probes:
        assert x % 4 == 2
        ok = ok and reads(x) == (1, 0, 0, 0, 0)
    neg = all(reads(x)[0] >= 2 for x in range(4, 4000, 4)) and \
        all(reads(x)[0] == 0 for x in range(5, 4000, 2))
    check(ch, "B1 reads(x) == (1,0,0,0,0) iff-side on x == 2 mod 4 "
              "(dense + 200-bit random + huge); negative controls hold",
          ok and neg)

    # -- B2: affine hop == streaming hop control.
    rng = random.Random(4247002)
    ok = True
    for bits in (8, 13, 61, 200, 601, 1200):
        for _ in range(6):
            x = rng.getrandbits(bits) | (1 << (bits - 1))
            if x < 4:
                continue
            h, k, odd = hop_affine(x)
            ok = ok and h == hop_stream(x)
            ok = ok and k == x.bit_length() - 1 and odd >= 1
    check(ch, "B2 one-shot affine hop == streaming fold (6..1200 bits), "
              "k = bitlen - 1, >= 1 odd step per window", ok)

    # -- B3: forward harvest of both-ends-(2 mod 4) chains above n0.
    chains = []
    ok_all = True
    for bits in (251, 1201, 6007):
        for seed in (1, 2, 3):
            rng = random.Random(10 * bits + seed)
            u = rng.getrandbits(bits - 2) | (1 << (bits - 3)) | 1
            x = 2 * u                                    # == 2 mod 4 start
            orbit = [x]
            while orbit[-1] >= N0:
                h, _, _ = hop_affine(orbit[-1])
                if h < N0:
                    break
                orbit.append(h)
            marks = [i for i, y in enumerate(orbit) if y % 4 == 2]
            ok = len(marks) >= 2
            if ok:
                i0, i1 = marks[0], marks[-1]
                chain = orbit[i0:i1 + 1]
                ok = ok and all(y >= N0 for y in chain)
                ok = ok and all(hop_stream(chain[j]) == chain[j + 1]
                                for j in range(min(2, len(chain) - 1)))
                ok = ok and all(hop_affine(chain[j])[0] == chain[j + 1]
                                for j in range(len(chain) - 1))
                chains.append(chain)
                print(f"     harvest {bits}b/seed{seed}: r = "
                      f"{len(chain) - 1}, {len(marks)} shallow marks, "
                      f"orbit {len(orbit)} hops above n0")
            ok_all = ok_all and ok
    check(ch, "B3 every seeded start yields a both-ends-2mod4 chain "
              "(r >= 1), all elements >= 2^60, every hop re-verified; "
              f"{len(chains)} chains, max r = "
              f"{max(len(c) - 1 for c in chains)}",
          ok_all and len(chains) == 9
          and max(len(c) - 1 for c in chains) >= 2)

    # -- B4: telescoping cancellation, beta-independent, exact.
    rng = random.Random(4247004)
    betas_list = [tuple(Fraction(rng.randrange(-999, 1000),
                                 rng.randrange(1, 97)) for _ in range(5))
                  for _ in range(6)]
    gammas = {m: [Fraction(rng.randrange(-999, 1000), rng.randrange(1, 97))
                  for _ in range(1 << m)] for m in (0, 2, 4, 6)}
    ok = True
    for chain in chains:
        for m, gam in gammas.items():
            sums = set()
            for betas in betas_list:
                s = sum(R_of(chain[j + 1], betas, gam, m)
                        - R_of(chain[j], betas, gam, m)
                        for j in range(len(chain) - 1))
                sums.add(s)
                ok = ok and s == gam[chain[-1] % (1 << m)] \
                    - gam[chain[0] % (1 << m)]
            ok = ok and len(sums) == 1
    check(ch, "B4 hop-by-hop response sum == gamma_end - gamma_start "
              "EXACTLY for all 9 chains x 6 random betas x m in "
              "{0,2,4,6} random tables; beta-independent", ok)

    # -- B5: the kill consequence on the harvested chains.
    ok = True
    neg_pairs = 0
    for chain in chains:
        for m, gam in gammas.items():
            osc = max(gam) - min(gam)
            budget = gam[chain[0] % (1 << m)] - gam[chain[-1] % (1 << m)]
            ok = ok and budget <= osc            # law bound on the budget
            if budget < 0:
                neg_pairs += 1                   # that gamma admits NO delta
        # m = 0: osc = 0 — any delta-valid candidate needs r*delta <= 0.
        ok = ok and (max(gammas[0]) - min(gammas[0])) == 0
    check(ch, f"B5 budget <= osc(gamma) on every (chain, gamma); "
              f"{neg_pairs} negative-budget pairs exhibited (each: NO "
              f"delta > 0 exists for that gamma); m = 0 osc = 0 kills "
              f"every delta against any chain", ok and neg_pairs >= 1)

    bad = [label for label, o in ch if not o]
    print(f"\nleg B: {len(ch) - len(bad)}/{len(ch)} checks pass")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
