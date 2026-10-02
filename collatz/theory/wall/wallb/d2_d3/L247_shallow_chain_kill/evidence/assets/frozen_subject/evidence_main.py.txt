"""Machine evidence for L247 (the shallow-chain kill).

Checks every load-bearing numeric of the claim in exact arithmetic
(integers and Fractions; no floats):

  A. Backward-step arithmetic: backstep legality (v == 2 mod 3 <=>
     (2v-1)/3 integral and odd), unit-child classes v == 2, 8 mod 9,
     ord_9(2) = 6 (so a legal unit-child backstep is reachable in
     <= 3 doublings — verified exhaustively on the units mod 9).
  B. The deep/shallow dichotomy is doubling-invariant (sweep), and
     the no-3-consecutive-deep lemma's closing comparison is
     27 < 32 with exact integer bound checks on a sweep of deep
     triples (undoubled recursion).
  C. The X4 trick: hop(4^l x) = hop(x) with k growing by exactly 2l
     (samples x l in {1, 2, 3}).
  D. The kill exhibits, rebuilt fresh by the deterministic backward
     constructor and forward-verified hop by hop: both ends
     == 2 mod 4 with read vector (1, 0, 0, 0, 0), every element
     >= 2^60; start bitlens match the committed envelope (85, 131,
     199, 445 quick; + 1372, 6193, 28836 full, the r = 12/16 chain
     starts reproducing the committed sha256 digests); the live
     no-3-deep assertion never fires (global max deep run <= 2).
  E. The kill arithmetic: r*delta <= osc(gamma) ceilings strictly
     decrease in r; for the committed m = 4 table the r = 16
     chain's response sum is +9/2 > 0 (that gamma admits NO
     delta > 0 at all; full mode).

The hop/read/constructor machinery below is a fresh trimmed
re-derivation of the door-2 exact core, vendored per the evidence
self-containment ruling.

Runtime: --quick ~1 s (r <= 5); full ~8 s (r <= 16 + digests).
Exit 0 = all checks pass.
"""

import hashlib
import sys

from fractions import Fraction

from tools import Checker, evidence_parser, v2

# ----------------------------------------------------------- core (vendored)

N0 = 1 << 60

# committed chain-start digests (r = 12, 16), reproduced in full mode
DIGEST_R12 = "a8a45118202e281876d06d64b6d46f2b5d1d27874e3fadc9e936ebd0815e1472"
DIGEST_R16 = "822c595e2f8629222776c6ab12a1a25607c4cb2b1dc774a0eb27cf9686efe52a"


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
    return (v2(x), v2(x + 1), v2(x - 1), v2(x + 3), v2(3 * x + 1))


def _steer(v, steps):
    n = 0
    while v % 9 not in (2, 8):
        assert v % 3 != 0
        v <<= 1
        steps += 1
        n += 1
        assert n <= 3
    return v, steps


def _stage(head, n0, final_double, stats):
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
            return None
        v, steps, d = u, steps + 1, d + dd
        assert d == v.bit_length() - steps - 1
        if dd == -2:
            deep_run += 1
            assert deep_run <= 2, "3 consecutive deep steps (27 < 32 lemma)"
            stats["max_deep"] = max(stats["max_deep"], deep_run)
        else:
            deep_run = 0
    assert v & 1
    if final_double:
        v <<= 1
        steps += 1
        assert v % 4 == 2
    if v < n0:
        return None
    assert v.bit_length() - 1 == steps
    return v


def build_chain(z, r, n0, stats, l_max=6):
    assert z >= n0 and z % 4 == 2 and z % 3 != 0
    chain = [z]
    for s in range(r):
        head, placed = chain[0], False
        for l in range(l_max + 1):
            if l and s == 0:
                return None
            x = _stage(head << (2 * l), n0, s == r - 1, stats)
            if x is not None:
                stats["max_l"] = max(stats["max_l"], l)
                chain[0] = head << (2 * l)
                chain.insert(0, x)
                placed = True
                break
        if not placed:
            return None
    return chain


def build_chain_ladder(r, n0, stats, tries=64):
    z = (1 << 60) + 6
    step = ((1 << 60) // tries // 12) * 12
    for attempt in range(1, tries + 1):
        chain = build_chain(z, r, n0, stats)
        if chain is not None:
            stats["max_z_attempts"] = max(stats["max_z_attempts"], attempt)
            return chain
        z += step
    raise AssertionError(f"no chain of length {r}")


def gamma_table(m):
    return [Fraction((5 * c + 3) % 11 - 5, 2) for c in range(1 << m)]


def sha256_int(x):
    return hashlib.sha256(
        x.to_bytes((x.bit_length() + 7) // 8, "big")).hexdigest()


# ----------------------------------------------------------------- sections


def main():
    args = evidence_parser(
        "L247: s1 at c = 1 is dead — the backward construction supplies "
        "both-ends-shallow hop chains at every length, and the L246 "
        "shallow ledger bounds r*delta by osc(gamma) on each."
    ).parse_args()
    ch = Checker()
    quick = args.quick

    # -- A: backward-step arithmetic.
    ok = True
    for v in range(2, 4000):
        legal = (v % 3 == 2)
        if legal:
            u, rem = divmod(2 * v - 1, 3)
            ok = ok and rem == 0 and u % 2 == 1 and T(u) == v
        else:
            ok = ok and (2 * v - 1) % 3 != 0
    ch.check("odd backstep v -> (2v-1)/3 legal iff v == 2 mod 3; child "
             "odd; T(child) = v (sweep v < 4000)", ok)
    ok = all(((2 * v - 1) // 3) % 3 != 0
             for v in range(2, 20000) if v % 9 in (2, 8))
    ch.check("unit-child classes: v == 2, 8 mod 9 give (2v-1)/3 a unit "
             "mod 3 (sweep)", ok)
    orbit, x = [], 1
    for _ in range(6):
        x = (2 * x) % 9
        orbit.append(x)
    ch.check("ord_9(2) = 6 and every unit mod 9 meets {2, 8} within 3 "
             "doublings",
             orbit[-1] == 1 and len(set(orbit)) == 6
             and all(any((u << k) % 9 in (2, 8) for k in range(4))
                     for u in (1, 2, 4, 5, 7, 8)))

    # -- B: dichotomy invariance + the 27 < 32 lemma.
    ok = True
    for v in range(5, 3000):
        if v % 3 == 0:
            continue
        b = v.bit_length()
        deep0 = v <= 3 * (1 << (b - 2))  # dichotomy form at v
        for l in (1, 2, 3):
            w = v << l
            bw = w.bit_length()
            ok = ok and ((w <= 3 * (1 << (bw - 2))) == deep0)
        ok = ok and (deep0 == (not (v >= 3 * (1 << (b - 2)) + 1)))
    ch.check("deep/shallow dichotomy v <= 3*2^(b-2) is doubling-"
             "invariant (sweep)", ok)
    ch.check("27 < 32 (the no-3-consecutive-deep closing comparison)",
             27 < 32)
    ok = True
    hits = 0
    for v in range(32, 300000):
        b = v.bit_length()
        if b < 6 or v % 3 != 2 or not v <= 3 * (1 << (b - 2)):
            continue
        u1 = (2 * v - 1) // 3
        if u1 % 3 != 2 or not u1 <= 3 * (1 << (u1.bit_length() - 2)):
            continue
        u2 = (2 * u1 - 1) // 3
        if u2 % 3 != 2:
            continue
        # two consecutive deep undoubled backsteps landed at u2: the
        # exact recursion bounds 9*u2 = 4v - 5, so a third deep step
        # (u2 <= 3*2^(b2-2) with b2 = b - 2 here) forces
        # v <= 27*2^(b-6) + 5/4 against v >= 2^(b-1) = 32*2^(b-6)
        assert 9 * u2 == 4 * v - 5
        if u2 <= 3 * (1 << (u2.bit_length() - 2)) and \
                u2.bit_length() == b - 2:
            ok = ok and 4 * v - 5 <= 27 * (1 << (b - 4)) + 0  # 9*u2 bound
            ok = ok and v <= (27 * (1 << (b - 6)) * 4 + 5) // 4 + 1
            ok = ok and not (v >= (1 << (b - 1)))  # would contradict
            hits += 1
    ch.check(f"no-3-deep exact recursion 9*u2 = 4v - 5 verified on a "
             f"sweep; no deep triple co-exists with v >= 2^(b-1) "
             f"({hits} deep-deep prefixes examined)", ok)

    # -- C: the X4 trick.
    ok = True
    for x in (3, 7, 27, (1 << 61) + 5, (1 << 61) + 2 + 4 * 9):
        h0, k0 = hop(x), horizon_k(x)
        for l in (1, 2, 3):
            y = x << (2 * l)
            ok = ok and hop(y) == h0 and horizon_k(y) == k0 + 2 * l
    ch.check("X4 trick: hop(4^l x) = hop(x), k grows by exactly 2l "
             "(samples x l in {1, 2, 3})", ok)

    # -- D: the kill exhibits, rebuilt and forward-verified.
    r_list = (1, 2, 3, 5) if quick else (1, 2, 3, 5, 8, 12, 16)
    envelope = {1: 85, 2: 131, 3: 199, 5: 445, 8: 1372, 12: 6193,
                16: 28836}
    stats = {"max_deep": 0, "max_l": 0, "max_z_attempts": 0}
    chains = {}
    for r in r_list:
        chain = build_chain_ladder(r, N0, stats)
        chains[r] = chain
        ok = all(x >= N0 for x in chain)
        ok = ok and all(hop(chain[i]) == chain[i + 1]
                        for i in range(len(chain) - 1))
        ok = ok and chain[0] % 4 == 2 and chain[-1] % 4 == 2
        ok = ok and reads(chain[0]) == (1, 0, 0, 0, 0)
        ok = ok and reads(chain[-1]) == (1, 0, 0, 0, 0)
        ok = ok and chain[0].bit_length() == envelope[r]
        ch.check(f"r = {r}: rebuilt chain forward-verified (start bitlen "
                 f"{chain[0].bit_length()} = committed envelope; ends "
                 f"== 2 mod 4, reads (1,0,0,0,0), elements >= 2^60)", ok)
    ch.check(f"landing empirics: global max deep run {stats['max_deep']} "
             f"<= 2 (27 < 32 lemma live), l-bumps <= "
             f"{stats['max_l']} <= 1, z-attempts <= "
             f"{stats['max_z_attempts']} <= 12",
             stats["max_deep"] <= 2 and stats["max_l"] <= 1
             and stats["max_z_attempts"] <= 12)
    if not quick:
        ch.check("r = 12 chain start reproduces the committed sha256",
                 sha256_int(chains[12][0]) == DIGEST_R12)
        ch.check("r = 16 chain start reproduces the committed sha256",
                 sha256_int(chains[16][0]) == DIGEST_R16)

    # -- E: kill arithmetic.
    for m in (0, 4):
        gam = gamma_table(m)
        osc = max(gam) - min(gam)
        ceilings = [osc / r for r in r_list]
        last = ceilings[-1]
        if osc == 0:
            ch.check(f"m = {m}: osc(gamma) = 0 — every ceiling is 0; "
                     f"NO delta > 0 exists at all",
                     all(d == 0 for d in ceilings))
        else:
            ch.check(f"m = {m}: osc(gamma)/r ceilings strictly decrease "
                     f"(last refutes every delta > "
                     f"{last.numerator}/{last.denominator})",
                     all(b < a for a, b in zip(ceilings, ceilings[1:])))
    if not quick:
        gam = gamma_table(4)
        chain = chains[16]
        total = (Fraction(gam[chain[-1] % 16])
                 - Fraction(gam[chain[0] % 16]))
        ch.check("committed m = 4 table: the r = 16 chain's response sum "
                 "is +9/2 > 0 — that gamma admits NO delta > 0 at all",
                 total == Fraction(9, 2) and total > 0)

    return ch.finish()


if __name__ == "__main__":
    sys.exit(main())
