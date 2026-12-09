"""Machine evidence for L247 (the shallow-chain kill).

Checks every load-bearing numeric of the claim in exact arithmetic
(integers and Fractions; no floats):

  A. Backward-step arithmetic: backstep legality (v == 2 mod 3 <=>
     (2v-1)/3 integral and odd), unit-child classes v == 2, 8 mod 9,
     ord_9(2) = 6 (so a legal unit-child backstep is reachable in
     <= 3 doublings — verified exhaustively on the units mod 9).
  B. The deep/shallow dichotomy is doubling-invariant (sweep), the
     b <= 4 residue is exhausted across every constructor steering
     gap (non-empty: the 1 <-> 2 orbit, below every n0), and the
     no-3-consecutive-deep comparison 27 < 32 is checked on exact
     integer sweeps of deep triples, undoubled and with steering
     doublings interleaved.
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

from __future__ import annotations

import hashlib
import itertools
import sys
from fractions import Fraction
from typing import Any

from tools import Checker, evidence_parser, v2

# ----------------------------------------------------------- core (vendored)

N0 = 1 << 60

# sha256 digests of the computed r = 12, 16 chain-start integers (expected
# values of the deterministic constructor, not digests of any file),
# reproduced in full mode
DIGEST_R12 = 'a8a45118202e281876d06d64b6d46f2b5d1d27874e3fadc9e936ebd0815e1472'
DIGEST_R16 = '822c595e2f8629222776c6ab12a1a25607c4cb2b1dc774a0eb27cf9686efe52a'


def T(n: Any) -> Any:
    """Compute T."""
    return (3 * n + 1) // 2 if n & 1 else n // 2


def horizon_k(x: Any) -> Any:
    """Compute horizon k."""
    return x.bit_length() - 1


def hop(x: Any) -> Any:
    """Compute hop."""
    y = x
    for _ in range(horizon_k(x)):
        y = T(y)
    return y


def reads(x: Any) -> Any:
    """Compute reads."""
    return (v2(x), v2(x + 1), v2(x - 1), v2(x + 3), v2(3 * x + 1))


def _steer(v: Any, steps: Any) -> Any:
    n = 0
    while v % 9 not in (2, 8):
        if not (v % 3 != 0):
            raise AssertionError('check failed: v % 3 != 0')
        v <<= 1
        steps += 1
        n += 1
        if not (n <= 3):
            raise AssertionError('check failed: n <= 3')
    return v, steps


def _stage(head: Any, n0: Any, final_double: Any, stats: Any) -> Any:
    v, steps = head, 0
    d = v.bit_length() - 1
    deep_run = 0
    while d > 0:
        v, steps = _steer(v, steps)
        if not (v % 3 == 2):
            raise AssertionError('check failed: v % 3 == 2')
        u = (2 * v - 1) // 3
        if not ((2 * v - 1) % 3 == 0 and u & 1):
            raise AssertionError('check failed: (2 * v - 1) % 3 == 0 and u & 1')
        dd = (u.bit_length() - v.bit_length()) - 1
        if dd not in (-1, -2):
            raise AssertionError('check failed: dd in (-1, -2)')
        if d + dd < 0:
            return None
        v, steps, d = u, steps + 1, d + dd
        if not (d == v.bit_length() - steps - 1):
            raise AssertionError('check failed: d == v.bit_length() - steps - 1')
        if dd == -2:
            deep_run += 1
            if not (deep_run <= 2):
                raise AssertionError('3 consecutive deep steps (27 < 32 lemma)')
            stats['max_deep'] = max(stats['max_deep'], deep_run)
        else:
            deep_run = 0
    if not (v & 1):
        raise AssertionError('check failed: v & 1')
    if final_double:
        v <<= 1
        steps += 1
        if not (v % 4 == 2):
            raise AssertionError('check failed: v % 4 == 2')
    if v < n0:
        return None
    if not (v.bit_length() - 1 == steps):
        raise AssertionError('check failed: v.bit_length() - 1 == steps')
    return v


def build_chain(z: Any, r: Any, n0: Any, stats: Any, l_max: Any = 6) -> Any:
    """Compute build chain."""
    if not (z >= n0 and z % 4 == 2 and z % 3 != 0):
        raise AssertionError('check failed: z >= n0 and z % 4 == 2 and z % 3 != 0')
    chain = [z]
    for s in range(r):
        head, placed = chain[0], False
        for ell_idx in range(l_max + 1):
            if ell_idx and s == 0:
                return None
            x = _stage(head << (2 * ell_idx), n0, s == r - 1, stats)
            if x is not None:
                stats['max_l'] = max(stats['max_l'], ell_idx)
                chain[0] = head << (2 * ell_idx)
                chain.insert(0, x)
                placed = True
                break
        if not placed:
            return None
    return chain


def build_chain_ladder(r: Any, n0: Any, stats: Any, tries: Any = 64) -> Any:
    """Compute build chain ladder."""
    z = (1 << 60) + 6
    step = ((1 << 60) // tries // 12) * 12
    for attempt in range(1, tries + 1):
        chain = build_chain(z, r, n0, stats)
        if chain is not None:
            stats['max_z_attempts'] = max(stats['max_z_attempts'], attempt)
            return chain
        z += step
    raise AssertionError(f'no chain of length {r}')


def gamma_table(m: Any) -> Any:
    """Compute gamma table."""
    return [Fraction((5 * c + 3) % 11 - 5, 2) for c in range(1 << m)]


def sha256_int(x: Any) -> Any:
    """Compute sha256 int."""
    return hashlib.sha256(x.to_bytes((x.bit_length() + 7) // 8, 'big')).hexdigest()


# ----------------------------------------------------------------- sections


def main() -> Any:
    """Run the evidence verification suite."""
    args = evidence_parser(
        'L247: finite both-ends-shallow hop-chain exhibits and the '
        'conditional s1 c=1 kill — the L559 shallow ledger bounds '
        'r*delta by osc(gamma) on every supplied chain.'
    ).parse_args()
    ch = Checker()
    quick = args.quick

    # -- A: backward-step arithmetic.
    ok = True
    for v in range(2, 4000):
        legal = v % 3 == 2
        if legal:
            u, rem = divmod(2 * v - 1, 3)
            ok = ok and rem == 0 and u % 2 == 1 and T(u) == v
        else:
            ok = ok and (2 * v - 1) % 3 != 0
    ch.check(
        'odd backstep v -> (2v-1)/3 legal iff v == 2 mod 3; child '
        'odd; T(child) = v (sweep v < 4000)',
        ok,
    )
    ok = all(((2 * v - 1) // 3) % 3 != 0 for v in range(2, 20000) if v % 9 in (2, 8))
    ch.check(
        'unit-child classes: v == 2, 8 mod 9 give (2v-1)/3 a unit mod 3 (sweep)', ok
    )
    orbit, x = [], 1
    for _ in range(6):
        x = (2 * x) % 9
        orbit.append(x)
    ch.check(
        'ord_9(2) = 6 and every unit mod 9 meets {2, 8} within 3 doublings',
        orbit[-1] == 1
        and len(set(orbit)) == 6
        and all(
            any((u << k) % 9 in (2, 8) for k in range(4)) for u in (1, 2, 4, 5, 7, 8)
        ),
    )

    # -- B: dichotomy invariance + the 27 < 32 lemma.
    ok = True
    for v in range(5, 3000):
        if v % 3 == 0:
            continue
        b = v.bit_length()
        deep0 = v <= 3 * (1 << (b - 2))  # dichotomy form at v
        for ell_idx in (1, 2, 3):
            w = v << ell_idx
            bw = w.bit_length()
            ok = ok and ((w <= 3 * (1 << (bw - 2))) == deep0)
        ok = ok and (deep0 == (not (v >= 3 * (1 << (b - 2)) + 1)))
    ch.check('deep/shallow dichotomy v <= 3*2^(b-2) is doubling-invariant (sweep)', ok)
    ch.check('27 < 32 (the no-3-consecutive-deep closing comparison)', 27 < 32)

    # The normalized inequality closes every initial bit length b >= 5; the
    # b <= 4 residue is exhausted here, and it is NOT empty: the degenerate
    # 1 <-> 2 orbit realizes deep runs of every length, below every n0.
    def deep_at(v: Any) -> Any:
        # mu(v) = v/2^(b-1) <= 3/2 <=> 2v <= 3*2^(b-1); exact, valid at b = 1.
        return 2 * v <= 3 * (1 << (v.bit_length() - 1))

    def unit_children(v: Any) -> Any:
        for a in range(4):
            w = v << a
            if w % 9 not in (2, 8):
                continue
            u, rem = divmod(2 * w - 1, 3)
            if not (rem == 0 and u & 1 and u % 3):
                raise AssertionError('check failed: rem == 0 and u & 1 and u % 3')
            yield w, u

    small_prefixes = 0
    small_triples = []
    for v0 in range(1, 16):
        if v0 % 3 == 0 or not deep_at(v0):
            continue
        for w0, v1 in unit_children(v0):
            if w0.bit_length() - v1.bit_length() != 1 or not deep_at(v1):
                continue
            for w1, v2 in unit_children(v1):
                if w1.bit_length() - v2.bit_length() != 1:
                    continue
                small_prefixes += 1
                if not deep_at(v2):
                    continue
                for w2, v3 in unit_children(v2):
                    if w2.bit_length() - v3.bit_length() == 1:
                        small_triples.append((v0, w0, v1, w1, v2, w2, v3))
    ch.check(
        f'no-3-deep b <= 4 residue: {small_prefixes} deep-deep prefixes '
        f'exhausted; every one of the {len(small_triples)} deep triples '
        f'passes through v = 1 and stays below n0 = 2^60',
        small_prefixes > 0
        and all(1 in (v0, v1, v2, v3) for v0, _, v1, _, v2, _, v3 in small_triples)
        and all(max(w0, w1, w2) < 1 << 60 for _, w0, _, w1, _, w2, _ in small_triples),
    )
    ok = True
    hits = 0
    recursion_hits = 0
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
        if not (9 * u2 == 4 * v - 5):
            raise AssertionError('check failed: 9 * u2 == 4 * v - 5')
        recursion_hits += 1
        if u2 <= 3 * (1 << (u2.bit_length() - 2)) and u2.bit_length() == b - 2:
            ok = ok and 4 * v - 5 <= 27 * (1 << (b - 4)) + 0  # 9*u2 bound
            ok = ok and v <= (27 * (1 << (b - 6)) * 4 + 5) // 4 + 1
            ok = ok and not (v >= (1 << (b - 1)))  # would contradict
            hits += 1
    ch.check(
        f'no-3-deep exact recursion 9*u2 = 4v - 5 verified on '
        f'{recursion_hits} deep-deep prefixes; {hits} deep triples '
        f'co-exist with v >= 2^(b-1) (expected 0)',
        ok and hits == 0,
    )

    # The interleaved regime the constructor actually runs in: deep steps
    # separated by steering doublings, any legal odd backstep, from every
    # start v0 >= 5. A deep triple would defeat the b >= 5 closure.
    def odd_backstep(v: Any) -> Any:
        if v % 3 != 2:
            return None
        u, rem = divmod(2 * v - 1, 3)
        if not (rem == 0 and u & 1):
            raise AssertionError('check failed: rem == 0 and u & 1')
        return u

    deep_deep = 0
    third_legal = 0
    triples = 0
    for v0 in range(5, 300000):
        if not deep_at(v0):
            continue
        for a0 in (0, 1, 2, 3):
            w0 = v0 << a0
            u1 = odd_backstep(w0)
            if u1 is None or w0.bit_length() - u1.bit_length() != 1:
                continue
            if not deep_at(u1):
                continue
            for a1 in (0, 1, 2, 3):
                w1 = u1 << a1
                u2 = odd_backstep(w1)
                if u2 is None or w1.bit_length() - u2.bit_length() != 1:
                    continue
                deep_deep += 1
                for a2 in (0, 1, 2, 3):
                    w2 = u2 << a2
                    u3 = odd_backstep(w2)
                    if u3 is None:
                        continue
                    third_legal += 1
                    if w2.bit_length() - u3.bit_length() == 1:
                        triples += 1
    ch.check(
        f'no-3-deep with steering doublings interleaved: {deep_deep} '
        f'deep-deep configurations, {third_legal} third-step '
        f'candidates from v0 in [5, 300000), {triples} deep triples '
        f'(expected 0)',
        deep_deep > 0 and third_legal > 0 and triples == 0,
    )

    # -- C: the X4 trick.
    ok = True
    for x in (3, 7, 27, (1 << 61) + 5, (1 << 61) + 2 + 4 * 9):
        h0, k0 = hop(x), horizon_k(x)
        for ell_idx in (1, 2, 3):
            y = x << (2 * ell_idx)
            ok = ok and hop(y) == h0 and horizon_k(y) == k0 + 2 * ell_idx
    ch.check(
        'X4 trick: hop(4^l x) = hop(x), k grows by exactly 2l '
        '(samples x l in {1, 2, 3})',
        ok,
    )

    # -- D: the kill exhibits, rebuilt and forward-verified.
    r_list = (1, 2, 3, 5) if quick else (1, 2, 3, 5, 8, 12, 16)
    envelope = {1: 85, 2: 131, 3: 199, 5: 445, 8: 1372, 12: 6193, 16: 28836}
    stats = {'max_deep': 0, 'max_l': 0, 'max_z_attempts': 0}
    chains = {}
    for r in r_list:
        chain = build_chain_ladder(r, N0, stats)
        chains[r] = chain
        ok = all(x >= N0 for x in chain)
        ok = ok and all(hop(chain[i]) == chain[i + 1] for i in range(len(chain) - 1))
        ok = ok and chain[0] % 4 == 2 and chain[-1] % 4 == 2
        ok = ok and reads(chain[0]) == (1, 0, 0, 0, 0)
        ok = ok and reads(chain[-1]) == (1, 0, 0, 0, 0)
        ok = ok and chain[0].bit_length() == envelope[r]
        ch.check(
            f'r = {r}: rebuilt chain forward-verified (start bitlen '
            f'{chain[0].bit_length()} = committed envelope; ends '
            f'== 2 mod 4, reads (1,0,0,0,0), elements >= 2^60)',
            ok,
        )
    ch.check(
        f'landing empirics: global max deep run {stats["max_deep"]} '
        f'<= 2 (27 < 32 lemma live), l-bumps <= '
        f'{stats["max_l"]} <= 1, z-attempts <= '
        f'{stats["max_z_attempts"]} <= 12',
        stats['max_deep'] <= 2
        and stats['max_l'] <= 1
        and stats['max_z_attempts'] <= 12,
    )
    if not quick:
        ch.check(
            'r = 12 chain start reproduces the committed sha256',
            sha256_int(chains[12][0]) == DIGEST_R12,
        )
        ch.check(
            'r = 16 chain start reproduces the committed sha256',
            sha256_int(chains[16][0]) == DIGEST_R16,
        )

    # -- E: kill arithmetic.
    for m in (0, 4):
        gam = gamma_table(m)
        osc = max(gam) - min(gam)
        ceilings = [osc / r for r in r_list]
        last = ceilings[-1]
        if osc == 0:
            ch.check(
                f'm = {m}: osc(gamma) = 0 — every ceiling is 0; '
                f'NO delta > 0 exists at all',
                all(d == 0 for d in ceilings),
            )
        else:
            ch.check(
                f'm = {m}: osc(gamma)/r ceilings strictly decrease '
                f'(last refutes every delta > '
                f'{last.numerator}/{last.denominator})',
                all(b < a for a, b in itertools.pairwise(ceilings)),
            )
    if not quick:
        gam = gamma_table(4)
        chain = chains[16]
        total = Fraction(gam[chain[-1] % 16]) - Fraction(gam[chain[0] % 16])
        ch.check(
            "committed m = 4 table: the r = 16 chain's response sum "
            'is +9/2 > 0 — that gamma admits NO delta > 0 at all',
            total == Fraction(9, 2) and total > 0,
        )

    return ch.finish()


if __name__ == '__main__':
    sys.exit(main())
