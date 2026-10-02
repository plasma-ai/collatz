"""Machine evidence for L559, the quantifier-honest chain ledger.

All verdict paths use exact Python integers and fractions.Fraction;
no float enters a check.

  A. Page-convention L3 enclosure by integer power comparisons.
  B. The x == 2 mod 4 U_PRIMARY pin (1,0,0,0,0), including an
     offset-omission negative control that makes the +1 sign-site
     visible.
  C. The finite exhibit inventory r in {1,2,3,5,8,12,16} (quick:
     r <= 5), rebuilt from the vendored constructor and checked:
       * every shortcut-map horizon hop;
       * endpoint residues and reads;
       * exact start bit lengths, common endpoint, whole-chain
         minima, and validity-point minima min(x_1,...,x_r);
       * telescope, general endpoint ledger, and shallow
         cancellation for four beta samples and m in {0,2,4};
       * budget orientation gamma_start - gamma_end.
  D. Threshold/gap checks: each M'_r < 2^85 < 2^100, no listed
     chain is admissible at n0 = 2^100, and the finite ceilings
     osc(gamma)/r and ([B0]+ + osc(gamma))/r descend with r.
  E. Map fence: replay at the same horizon clock with charter map C
     fails every displayed link.
  F. Forward-only cross-validation from deterministic seeded starts.

The file vendors the needed exact map/read/hop/backward-constructor
core. It asserts only the listed finite inventory, never constructor
totality for arbitrary r or n0.

Runtime on the filing machine: --quick ~0.1 s for r in {1,2,3,5}
plus a 200-bit forward start; full ~1.1 s, adding r in {8,12,16}
plus 2001/20011-bit starts. Exit 0 means all named checks pass.
"""

import sys

from fractions import Fraction

from tools import Checker, evidence_parser, v2

# ----------------------------------------------------------- core (vendored)

N0 = 1 << 60
FULL_RS = (1, 2, 3, 5, 8, 12, 16)
QUICK_RS = (1, 2, 3, 5)
EXPECTED_ENDPOINT = 1_351_079_888_211_148_762
EXPECTED_START_BITLENS = {
    1: 85,
    2: 131,
    3: 199,
    5: 445,
    8: 1372,
    12: 6193,
    16: 28836,
}
EXPECTED_VALIDITY_MINIMA = {
    1: 19_346_080_282_258_185_306_036_310,
    2: 9_673_040_141_129_092_653_018_155,
    3: 9_673_040_141_129_092_653_018_155,
    5: 9_673_040_141_129_092_653_018_155,
    8: 9_673_040_141_129_092_653_018_155,
    12: 9_673_040_141_129_092_653_018_155,
    16: 9_673_040_141_129_092_653_018_155,
}


def T(n):
    return (3 * n + 1) // 2 if n & 1 else n // 2


def C(n):
    """Charter-map negative control: odd branch is 3n+1, not halved."""
    return 3 * n + 1 if n & 1 else n // 2


def horizon_k(x):
    return x.bit_length() - 1


def iter_horizon(x, step):
    y = x
    for _ in range(horizon_k(x)):
        y = step(y)
    return y


def hop(x):
    return iter_horizon(x, T)


def hop_charter_clock(x):
    return iter_horizon(x, C)


def reads(x):
    """Exact U_PRIMARY read vector (x, x+1, x-1, x+3, 3x+1)."""
    return (v2(x), v2(x + 1), v2(x - 1), v2(x + 3), v2(3 * x + 1))


def reads_without_plus_one(x):
    """Negative control: remove the affine offset from the fifth read."""
    return (v2(x), v2(x + 1), v2(x - 1), v2(x + 3), v2(3 * x))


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
            return None  # jam: the only available deep step misses d = 0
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
        for bump in range(l_max + 1):
            if bump and s == 0:
                return None  # never bump the chain end z
            x = _stage(head << (2 * bump), n0,
                       final_double=(s == r - 1))
            if x is not None:
                chain[0] = head << (2 * bump)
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
        "L559: exact finite evidence for the quantifier-honest horizon "
        "chain ledger, its validity-point thresholds, and map/sign fences."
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
    omitted = reads_without_plus_one((1 << 61) + 2)
    ch.check("offset-omission control: replacing 3x+1 by 3x breaks "
             "the shallow read pin at its fifth coordinate",
             omitted == (1, 0, 0, 0, 1))

    # -- C: the exact finite inventory and all endpoint-ledger clauses.
    r_list = QUICK_RS if quick else FULL_RS
    ladder = []
    charter_failures = 0
    charter_links = 0
    nonzero_oriented_budget = False
    for r in r_list:
        chain = build_chain_ladder(r, N0)
        verify_chain(chain, N0)
        ladder.append((r, chain))
        validity_min = min(chain[:-1])
        charter_bad_here = sum(
            hop_charter_clock(x) != y for x, y in zip(chain, chain[1:])
        )
        charter_failures += charter_bad_here
        charter_links += r
        fixture_ok = (
            len(chain) == r + 1
            and chain[0].bit_length() == EXPECTED_START_BITLENS[r]
            and chain[-1] == EXPECTED_ENDPOINT
            and min(chain) == EXPECTED_ENDPOINT
            and validity_min == EXPECTED_VALIDITY_MINIMA[r]
            and all(x >= N0 for x in chain)
            and charter_bad_here == r
        )
        ch.check(
            f"r = {r}: {r + 1} points; every T-hop forward-verified; "
            f"start bitlen {EXPECTED_START_BITLENS[r]}; endpoint and "
            f"whole minimum {EXPECTED_ENDPOINT}; validity minimum "
            f"M'_r = {EXPECTED_VALIDITY_MINIMA[r]}; every same-clock "
            f"charter-map link fails",
            fixture_ok,
        )
        for m in (0, 2, 4):
            gam = gamma_table(m)
            mask = (1 << m) - 1
            # Law orientation: gamma_start - gamma_end.
            budget = (Fraction(gam[chain[0] & mask])
                      - Fraction(gam[chain[-1] & mask]))
            osc = max(gam) - min(gam)
            nonzero_oriented_budget |= budget != 0
            totals = set()
            for label, betas in BETA_SAMPLES:
                total = ledger_check(chain, betas, gam, m)
                totals.add(total)
                assert total == -budget, (r, m, label)
                assert -total <= law_rhs(chain, betas, gam)
            ch.check(f"r = {r}, m = {m}: ledger exact for 4 beta samples; "
                     f"response sum = gamma end-difference (beta-"
                     f"independent); law bound holds; oriented budget "
                     f"r*delta <= {budget.numerator}/{budget.denominator} "
                     f"<= osc = {osc.numerator}/{osc.denominator}",
                     len(totals) == 1 and budget <= osc)

    ch.check("map fence across the in-scope inventory: every displayed "
             f"shortcut-map link fails under same-clock C replay "
             f"({charter_failures}/{charter_links})",
             charter_failures == charter_links)
    ch.check("sign-orientation control: a nonzero gamma_start-gamma_end "
             "budget is witnessed, so reversing it changes the exact drop",
             nonzero_oriented_budget)

    # -- D: exact threshold gap and the two finite budget sequences.
    all_thresholds_below = all(
        EXPECTED_VALIDITY_MINIMA[r] < (1 << 85) < (1 << 100)
        for r in r_list
    )
    none_admissible_at_stress = all(
        not all(x >= (1 << 100) for x in chain[:-1])
        for _, chain in ladder
    )
    ch.check(
        f"in-scope M'_r are all < 2^85 < 2^100, and none of the "
        f"{len(ladder)} finite exhibits is admissible at n0 = 2^100",
        all_thresholds_below and none_admissible_at_stress,
    )
    ch.check("threshold relation M'_1 = 2 M'_2 exact",
             EXPECTED_VALIDITY_MINIMA[1]
             == 2 * EXPECTED_VALIDITY_MINIMA[2])

    B0 = Fraction(1)
    for m in (0, 2, 4):
        gam = gamma_table(m)
        osc = max(gam) - min(gam)
        shallow_prev = None
        start_prev = None
        monotone = True
        for r, chain in ladder:
            assert chain[0] % 4 == 2
            shallow = osc / r
            start = (B0 + osc) / r
            if shallow_prev is not None:
                monotone &= shallow <= shallow_prev
                monotone &= (shallow < shallow_prev) == (osc > 0)
                monotone &= start < start_prev
            shallow_prev = shallow
            start_prev = start
        ch.check(
            f"m = {m}: osc/r is nonincreasing (strict iff osc > 0) "
            f"and ([B0]+ + osc)/r is strictly decreasing through "
            f"last in-scope r = {ladder[-1][0]}",
            monotone,
        )

    # -- F: forward-only cross-validation.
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
