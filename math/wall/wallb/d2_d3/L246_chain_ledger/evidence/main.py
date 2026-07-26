"""Machine evidence for L246 (the chain ledger law).

Checks every load-bearing numeric of the claim in exact arithmetic
(integers and Fractions; no floats):

  A. The L3 enclosure 84/53 < log2 3 < 485/306 by integer power
     comparison (page convention; L3 > 1).
  B. Shallow-boundary pinning: on x == 2 mod 4 the U_PRIMARY read
     vector is (1, 0, 0, 0, 0) exactly (proved residue arithmetic,
     verified on a sweep).
  C. Backward-built hop chains (both ends == 2 mod 4, every element
     >= 2^60), forward-verified hop by hop; on every chain x four
     beta samples x gamma tables m in {0, 4}:
       - telescoping identity: the summed per-hop responses equal
         R(end) - R(start) exactly;
       - shallow cancellation: that difference equals the gamma
         end-difference, INDEPENDENT of the betas;
       - the LAW: R(start) - R(end) <= [beta]+ start reads +
         [-beta]+ end reads + osc(gamma), and in shallow form
         r*delta budget = gamma_start - gamma_end <= osc(gamma).
     The kill display emits the budget in the law's orientation
     (gamma_start - gamma_end); a prior generation of this data
     emitted the end-minus-start value in the display string
     (every committed instance happened true; the defect is
     repaired here).
  D. Corollary (i) quantitative leg: for a candidate with NO
     strictly negative beta and a 2-mod-4 chain start, the ceiling
     (B0 + osc(gamma))/r strictly decreases along the chain ladder
     (r up to 16 in full mode).
  E. Forward cross-validation: hop trajectories from deterministic
     2-mod-4 starts; the longest both-ends-shallow segment obeys
     the same exact ledger identity.

The hop/read/chain machinery below is a fresh trimmed re-derivation
of the door-2 exact core (map, valuations, streaming hop, backward
stage constructor with the no-3-consecutive-deep lemma asserted
live), vendored into this file per the evidence self-containment
ruling.

Runtime: --quick ~1 s (chains r in {1, 2, 3, 5}, forward 200-bit);
full ~8 s (adds r in {8, 12, 16} and 2001/20011-bit forward starts).
Exit 0 = all checks pass.
"""

import sys

from fractions import Fraction

from tools import Checker, evidence_parser, v2

# ----------------------------------------------------------- core (vendored)

N0 = 1 << 60


def T(n):
    return (3 * n + 1) // 2 if n & 1 else n // 2


def horizon_k(x):
    return x.bit_length() - 1


def hop(x):
    y = x
    for _ in range(horizon_k(x)):
        y = T(y)
    return y


def reads(x):
    """Exact U_PRIMARY read vector (x, x+1, x-1, x+3, 3x+1)."""
    return (v2(x), v2(x + 1), v2(x - 1), v2(x + 3), v2(3 * x + 1))


def R_eval(x, betas, gamma, m):
    acc = Fraction(0)
    for b, d in zip(betas, reads(x)):
        acc += Fraction(b) * d
    return acc + Fraction(gamma[x & ((1 << m) - 1)])


def ledger_check(chain, betas, gamma, m):
    """Sum per-hop responses; assert the telescoping identity."""
    total = Fraction(0)
    for x, y in zip(chain, chain[1:]):
        resp = Fraction(0)
        for b, (rx, ry) in zip(betas, zip(reads(x), reads(y))):
            resp += Fraction(b) * (ry - rx)
        mask = (1 << m) - 1
        resp += Fraction(gamma[y & mask]) - Fraction(gamma[x & mask])
        total += resp
    assert total == R_eval(chain[-1], betas, gamma, m) - R_eval(
        chain[0], betas, gamma, m)
    return total


# backward constructor (doubling / odd backstep; stage invariant
# d = bitlen(v) - steps - 1; lands at d = 0 => hop(x) = head exactly)

def _steer(v, steps):
    n = 0
    while v % 9 not in (2, 8):
        assert v % 3 != 0
        v <<= 1
        steps += 1
        n += 1
        assert n <= 3  # 2 cycles the units mod 9 with order 6
    return v, steps


def _stage(head, n0, final_double):
    v, steps = head, 0
    d = v.bit_length() - 1
    deep_run = 0
    while d > 0:
        v, steps = _steer(v, steps)
        assert v % 3 == 2
        u = (2 * v - 1) // 3
        assert (2 * v - 1) % 3 == 0 and u & 1
        dd = (u.bit_length() - v.bit_length()) - 1
        assert dd in (-1, -2)
        if d + dd < 0:
            return None  # jam: forced deep step at d = 1
        v, steps, d = u, steps + 1, d + dd
        assert d == v.bit_length() - steps - 1
        if dd == -2:
            deep_run += 1
            assert deep_run <= 2, "3 consecutive deep steps (27 < 32 lemma)"
        else:
            deep_run = 0
    assert v & 1
    if final_double:
        v <<= 1
        steps += 1
        assert v % 4 == 2
    if v < n0:
        return None
    assert v.bit_length() - 1 == steps  # k(x) = steps exactly
    return v


def build_chain(z, r, n0, l_max=6):
    assert z >= n0 and z % 4 == 2 and z % 3 != 0
    chain = [z]
    for s in range(r):
        head, placed = chain[0], False
        for l in range(l_max + 1):
            if l and s == 0:
                return None  # never bump the chain end z
            x = _stage(head << (2 * l), n0, final_double=(s == r - 1))
            if x is not None:
                chain[0] = head << (2 * l)
                chain.insert(0, x)
                placed = True
                break
        if not placed:
            return None
    return chain


def build_chain_ladder(r, n0, tries=64):
    z0 = (1 << 60) + 6  # == 2 mod 4, == 1 mod 3
    step = ((1 << 60) // tries // 12) * 12
    z = z0
    for _ in range(tries):
        chain = build_chain(z, r, n0)
        if chain is not None:
            return chain
        z += step
    raise AssertionError(f"no chain of length {r}")


def verify_chain(chain, n0):
    for i, x in enumerate(chain):
        assert x >= n0
        if i + 1 < len(chain):
            assert hop(x) == chain[i + 1]
    assert chain[0] % 4 == 2 and chain[-1] % 4 == 2
    assert reads(chain[0]) == (1, 0, 0, 0, 0)
    assert reads(chain[-1]) == (1, 0, 0, 0, 0)


def forward_shallow_segment(x, n0):
    pts = [x]
    while True:
        y = hop(pts[-1])
        if y < n0:
            break
        pts.append(y)
    idx = [i for i, p in enumerate(pts) if p % 4 == 2]
    if len(idx) < 2:
        return None
    return pts[idx[0]:idx[-1] + 1]


# ----------------------------------------------------------------- fixtures

BETA_SAMPLES = (
    ("cone-interior", (Fraction(1), Fraction(2), Fraction(-1),
                       Fraction(1), Fraction(-3))),
    ("B0-only", (Fraction(1), Fraction(0), Fraction(0), Fraction(0),
                 Fraction(0))),
    ("rationals", (Fraction(4), Fraction(1, 3), Fraction(-5, 7),
                   Fraction(2, 9), Fraction(-1))),
    ("gamma-only", (Fraction(0),) * 5),
)


def gamma_table(m):
    return [Fraction((5 * c + 3) % 11 - 5, 2) for c in range(1 << m)]


def law_rhs(chain, betas, gamma):
    """[beta]+ start reads + [-beta]+ end reads + osc(gamma), exact."""
    pos = sum((Fraction(b) if b > 0 else Fraction(0)) * d
              for b, d in zip(betas, reads(chain[0])))
    neg = sum((-Fraction(b) if b < 0 else Fraction(0)) * d
              for b, d in zip(betas, reads(chain[-1])))
    return pos + neg + (max(gamma) - min(gamma))


# ----------------------------------------------------------------- sections


def main():
    args = evidence_parser(
        "L246: window composition telescopes delta-validity along hop "
        "chains; with alpha = 0 the drop budget is boundary reads + "
        "osc(gamma), beta-free on both-ends-shallow chains."
    ).parse_args()
    ch = Checker()
    quick = args.quick

    # -- A: L3 enclosure (page convention).
    ch.check("2^84 < 3^53 (L3 > 84/53 > 1)", 2**84 < 3**53)
    ch.check("3^306 < 2^485 (L3 < 485/306)", 3**306 < 2**485)

    # -- B: shallow read pinning on x == 2 mod 4.
    ok = all(reads(2 + 4 * j) == (1, 0, 0, 0, 0)
             for j in range(1, 2000))
    ok = ok and all(reads((1 << 61) + 2 + 4 * j) == (1, 0, 0, 0, 0)
                    for j in range(200))
    ch.check("x == 2 mod 4 pins U_PRIMARY reads at (1,0,0,0,0)", ok)

    # -- C: backward chains, ledger identity + shallow cancellation + law.
    r_list = (1, 2, 3, 5) if quick else (1, 2, 3, 5, 8, 12, 16)
    ladder = []
    for r in r_list:
        chain = build_chain_ladder(r, N0)
        verify_chain(chain, N0)
        ladder.append((r, chain))
        ch.check(f"r = {r}: chain built backward, forward-verified hop "
                 f"by hop, both ends == 2 mod 4, elements >= 2^60 "
                 f"(start bitlen {chain[0].bit_length()})", True)
        for m in (0, 4):
            gam = gamma_table(m)
            mask = (1 << m) - 1
            # law-orientation budget: gamma_start - gamma_end (the
            # sign-corrected display; r*delta <= this <= osc)
            budget = (Fraction(gam[chain[0] & mask])
                      - Fraction(gam[chain[-1] & mask]))
            osc = max(gam) - min(gam)
            totals = set()
            for label, betas in BETA_SAMPLES:
                total = ledger_check(chain, betas, gam, m)
                totals.add(total)
                # shallow cancellation: total = R(end) - R(start) =
                # -(gamma_start - gamma_end), independent of betas
                assert total == -budget, (r, m, label)
                # the general law on this chain
                assert -total <= law_rhs(chain, betas, gam)
            ch.check(f"r = {r}, m = {m}: ledger exact for 4 beta samples; "
                     f"response sum = gamma end-difference (beta-"
                     f"independent); law bound holds; kill budget "
                     f"r*delta <= {budget.numerator}/{budget.denominator} "
                     f"<= osc = {osc.numerator}/{osc.denominator}",
                     len(totals) == 1 and budget <= osc)

    # -- D: corollary (i) quantitative leg (no negative beta => a
    # 2-mod-4-START chain bounds r*delta by B0 + osc(gamma)).
    B0 = Fraction(1)
    for m in (0, 4):
        gam = gamma_table(m)
        osc = max(gam) - min(gam)
        ceil_prev = None
        ok = True
        for r, chain in ladder:
            assert chain[0] % 4 == 2  # start-shallow suffices here
            ceiling = (B0 + osc) / r
            if ceil_prev is not None:
                ok = ok and ceiling < ceil_prev
            ceil_prev = ceiling
        ch.check(f"corollary (i), m = {m}: ceilings (B0 + osc)/r strictly "
                 f"decrease along the ladder (last r = {ladder[-1][0]}: "
                 f"refutes every delta > "
                 f"{ceil_prev.numerator}/{ceil_prev.denominator})", ok)

    # -- E: forward cross-validation.
    bitlens = (200,) if quick else (200, 2001, 20011)
    import random
    rng = random.Random(20260724)
    for n_bits in bitlens:
        u = rng.getrandbits(n_bits - 2) | (1 << (n_bits - 3)) | 1
        sub = forward_shallow_segment(2 * u, N0)
        ch.check(f"forward {n_bits}-bit start: both-ends-shallow segment "
                 f"exists (r = {0 if sub is None else len(sub) - 1})",
                 sub is not None and len(sub) >= 2)
        if sub is None:
            continue
        verify_chain(sub, N0)
        gam = gamma_table(4)
        budget = Fraction(gam[sub[0] % 16]) - Fraction(gam[sub[-1] % 16])
        ok = True
        for _, betas in BETA_SAMPLES:
            ok = ok and ledger_check(sub, betas, gam, 4) == -budget
        ch.check(f"forward {n_bits}-bit: ledger exact on the segment, "
                 f"beta-independent", ok)

    return ch.finish()


if __name__ == "__main__":
    sys.exit(main())
