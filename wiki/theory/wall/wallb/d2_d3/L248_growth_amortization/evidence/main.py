"""Machine evidence for L248 (growth-tied amortization: bar-FAIL).

Checks every load-bearing numeric of the claim in exact arithmetic
(integers and Fractions; no floats). Sign decisions on expressions
a + b*log2(3) are made by exact integer power comparison (the
enclosure 84/53 < L3 < 485/306 is re-proved from 2^84 < 3^53 and
3^306 < 2^485 at every run; the E4 bracket 4/7 < L3 - 1 < 3/5 from
3^7 > 2^11 and 3^5 < 2^8).

  E1. Reading A (uniform correction C) at c = 1: scoped multi-hop
      validity applied once at a chain start plus the L559 shallow
      form give r*delta <= osc(gamma) + C; ceilings (osc + C)/r
      strictly decrease along the rebuilt chain ladder (C in
      {0, 10, 100}, gamma tables m in {0, 4}); the finite
      delta <= (osc + C)/16 fixture in full mode is asserted only
      at its exact validity-point threshold.
  E2. Reading B (per-window average, vanishing error) at c in
      (0, 1]: the delta-shifted slope system alpha*(L3 - 1) <=
      -delta and -alpha <= -delta is infeasible for every
      delta > 0 (deltas 1, 1/10, 1/10^6).
  E3. Power-of-2 chains at c in {1/2, 2/3} (the fence-free c < 1
      kill): (a) the hop identity hop_c(2^s) = 2^(s - floor(cs))
      streamed on materialized members; (b) exponent-recursion
      chains r in {20, 40}, start exponents matching the committed
      figures, ending at exponent 61 in exactly r steps, gamma
      difference EXACTLY 0 at m <= 4 (2^s == 0 mod 2^m for
      s >= m): r*delta <= C with r unbounded, no delta > 0 at all
      at C = 0; (c) a full chain streamed end to end bridging (a)
      and (b) (full mode).
  E4. Weak-cone forcing at c in {1/2, 2/3}: the degraded (weak)
      rows still pin alpha = B0 = B1 = 0 — the (1-c, 1)
      combinations cancel B1 resp. B0 EXACTLY, leaving
      alpha*(L3 - 1) <= 0 and -alpha <= 0.
  E5. Scoping exhibit: hop(2^200) = 1 in ONE hop — below every n0,
      with the x - 1 read equal to nu2(0) (outside the MARF read
      domain); unscoped multi-hop readings are ill-posed.
  E6. Finite chain-scale data (the reading-A'' corridor): the seven
      rebuilt backward-chain start bitlens match the committed
      envelope, and each displayed adjacent ratio, normalized per
      stage, lies within (7/5, 8/5). No asymptotic law is inferred
      from this finite inventory.

The hop/read/constructor machinery below is a fresh trimmed
re-derivation of the door-2 exact core, vendored per the evidence
self-containment ruling.

Runtime: --quick ~0.1 s (chains r <= 5, streamed s <= 500); full
~0.8 s (chains r <= 16, streamed s <= 4001 + the end-to-end bridge).
Exit 0 = all checks pass.
"""

from __future__ import annotations

import itertools
import sys
from fractions import Fraction
from typing import Any

from tools import Checker, evidence_parser

# ----------------------------------------------------------- core (vendored)

N0 = 1 << 60

# committed power-of-2 chain start exponents ((c_num, c_den), r)
POW2_STARTS = {
    ((1, 2), 20): 63963136,
    ((1, 2), 40): 67070209294336,
    ((2, 3), 20): 212693848461,
    ((2, 3), 40): 741617593002472656861,
}

# committed backward-chain envelope (r -> start bitlen)
ENVELOPE = {1: 85, 2: 131, 3: 199, 5: 445, 8: 1372, 12: 6193, 16: 28836}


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


class L3Lin:
    """Exact linear form a + b*L3, L3 = log2 3; the sign is decided by integer power comparison (L3 > p/q iff 3^q > 2^p for q > 0), never by floats.

    L3 is irrational, so the form is nonzero whenever (a, b) != (0, 0) with b != 0.
    """

    def __init__(self, a: Any, b: Any) -> None:
        """Initialize the instance."""
        self.a, self.b = Fraction(a), Fraction(b)

    def sign(self) -> Any:
        """Compute sign."""
        a, b = self.a, self.b
        if b == 0:
            return (a > 0) - (a < 0)
        t = -a / b
        p, q = t.numerator, t.denominator
        gt = True if p < 0 else (3**q > 2**p)  # L3 > p/q?
        return 1 if gt == (b > 0) else -1

    def scale(self, f: Any) -> Any:
        """Compute scale."""
        return L3Lin(self.a * f, self.b * f)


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


def _stage(head: Any, n0: Any, final_double: Any) -> Any:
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


def build_chain(z: Any, r: Any, n0: Any, l_max: Any = 6) -> Any:
    """Compute build chain."""
    if not (z >= n0 and z % 4 == 2 and z % 3 != 0):
        raise AssertionError('check failed: z >= n0 and z % 4 == 2 and z % 3 != 0')
    chain = [z]
    for s in range(r):
        head, placed = chain[0], False
        for ell_idx in range(l_max + 1):
            if ell_idx and s == 0:
                return None
            x = _stage(head << (2 * ell_idx), n0, s == r - 1)
            if x is not None:
                chain[0] = head << (2 * ell_idx)
                chain.insert(0, x)
                placed = True
                break
        if not placed:
            return None
    return chain


def build_chain_ladder(r: Any, n0: Any, tries: Any = 64) -> Any:
    """Compute build chain ladder."""
    z = (1 << 60) + 6
    step = ((1 << 60) // tries // 12) * 12
    for _ in range(tries):
        chain = build_chain(z, r, n0)
        if chain is not None:
            return chain
        z += step
    raise AssertionError(f'no chain of length {r}')


def gamma_table(m: Any) -> Any:
    """Compute gamma table."""
    return [Fraction((5 * c + 3) % 11 - 5, 2) for c in range(1 << m)]


def pow2_hop_exp(c_num: Any, c_den: Any, s: Any) -> Any:
    """Exponent recursion of hop_c on powers of 2: 2^s -> 2^(s - floor(c*s))."""
    return s - (c_num * s) // c_den


# ----------------------------------------------------------------- sections


def main() -> Any:
    """Run the evidence verification suite."""
    args = evidence_parser(
        'L248: growth-tied amortization is a bar-FAIL — constants and '
        'vanishing errors drop out of slope extraction, the surviving '
        'weak cones force alpha = 0 (c = 1) resp. alpha = B0 = B1 = 0 '
        '(c < 1), and chain composition kills both (reading B dies by '
        'slope arithmetic alone).'
    ).parse_args()
    ch = Checker()
    quick = args.quick
    c_list = ((1, 2), (2, 3))
    c_samples = (Fraction(0), Fraction(10), Fraction(100))

    # -- L3 sign layer: the enclosure and the E4 bracket, re-proved.
    ch.check(
        'enclosure 84/53 < L3 < 485/306 re-proved (2^84 < 3^53 and 3^306 < 2^485)',
        2**84 < 3**53 and 3**306 < 2**485,
    )
    ch.check(
        'bracket 4/7 < L3 - 1 < 3/5 re-proved (3^7 > 2^11 and 3^5 < 2^8)',
        3**7 > 2**11 and 3**5 < 2**8,
    )
    l3m1 = L3Lin(-1, 1)  # L3 - 1
    ch.check('L3 - 1 > 0 decided by exact power comparison', l3m1.sign() > 0)

    # -- E1: reading-A ceilings at c = 1 on rebuilt chains.
    r_list = (1, 2, 3, 5) if quick else (1, 2, 3, 5, 8, 12, 16)
    chains = {}
    for r in r_list:
        chain = build_chain_ladder(r, N0)
        chains[r] = chain
        ok = all(x >= N0 for x in chain)
        ok = ok and all(hop(chain[i]) == chain[i + 1] for i in range(len(chain) - 1))
        ok = ok and chain[0] % 4 == 2 and chain[-1] % 4 == 2
        ok = ok and chain[0].bit_length() == ENVELOPE[r]
        ch.check(
            f'r = {r}: chain rebuilt, forward-verified, ends '
            f'== 2 mod 4, start bitlen {chain[0].bit_length()} = '
            f'committed envelope',
            ok,
        )
    for m in (0, 4):
        gam = gamma_table(m)
        osc = max(gam) - min(gam)
        ok = True
        for C in c_samples:
            ceilings = [(osc + C) / r for r in r_list]
            if osc + C == 0:
                ok = ok and all(d == 0 for d in ceilings)
            else:
                ok = ok and all(b < a for a, b in itertools.pairwise(ceilings))
        ch.check(
            f'E1 m = {m}: reading-A ceilings (osc + C)/r strictly '
            f'decrease in r for C in {{0, 10, 100}} '
            f'(osc = {osc})',
            ok,
        )
    if not quick:
        gam = gamma_table(4)
        osc = max(gam) - min(gam)
        validity_min = min(chains[16][:-1])
        expected_validity_min = 9673040141129092653018155
        ok = (
            osc == 5
            and validity_min == expected_validity_min
            and all((osc + C) / 16 == Fraction(5 + C, 16) for C in c_samples)
        )
        ch.check(
            'E1 finite r = 16 fixture: delta <= '
            '(osc(gamma) + C)/16 only for '
            f'n0 <= {expected_validity_min} (m = 4: osc = 5, '
            'so 5/16 at C = 0, 15/16 at C = 10, '
            '105/16 at C = 100)',
            ok,
        )

    # -- E2: reading-B infeasibility (no chain input).
    ok = True
    for delta in (Fraction(1), Fraction(1, 10), Fraction(1, 10**6)):
        # -alpha <= -delta forces alpha >= delta > 0; then
        # alpha*(L3 - 1) >= delta*(L3 - 1) > 0 > -delta: the system
        # alpha*(L3 - 1) <= -delta AND -alpha <= -delta is infeasible.
        lhs_min = l3m1.scale(delta)  # min of alpha*(L3 - 1)
        ok = ok and lhs_min.sign() > 0 > -delta
    ch.check(
        'E2: reading-B slope system alpha*(L3-1) <= -delta and '
        '-alpha <= -delta infeasible for delta in '
        '{1, 1/10, 1/10^6} (exact L3 sign arithmetic)',
        ok,
    )

    # -- E3a: the power-of-2 hop identity, streamed.
    s_stream = (61, 100, 500) if quick else (61, 100, 500, 1001, 2001, 4001)
    ok = True
    for c_num, c_den in c_list:
        for s in s_stream:
            k = (c_num * s) // c_den
            y = 1 << s
            for _ in range(k):
                y = T(y)
            ok = ok and y == 1 << (s - k)
    ch.check(
        f'E3a: hop_c(2^s) = 2^(s - floor(cs)) streamed on '
        f'materialized members for c in {{1/2, 2/3}}, s in '
        f'{list(s_stream)}',
        ok,
    )

    # -- E3b: exponent-recursion chains r in {20, 40}.
    for c_num, c_den in c_list:
        for r_target in (20, 40):
            s1 = 61
            for _ in range(r_target):
                # smallest s' with s' - floor(c*s') >= s1
                lo = (s1 * c_den + (c_den - c_num) - 1) // (c_den - c_num)
                while lo - (c_num * lo) // c_den < s1:
                    lo += 1
                s1 = lo
            exps = [s1]
            while len(exps) <= r_target:
                exps.append(pow2_hop_exp(c_num, c_den, exps[-1]))
            gam = gamma_table(4)
            # 2^s == 0 mod 16 for s >= 4: both ends read the same
            # gamma class, so the gamma difference is EXACTLY 0
            gdiff = gam[0] - gam[0]
            ok = (
                s1 == POW2_STARTS[((c_num, c_den), r_target)]
                and len(exps) == r_target + 1
                and all(s >= 61 for s in exps)
                and exps[-1] == 61
                and all(s >= 4 for s in exps)
                and gdiff == 0
            )
            ch.check(
                f'E3b c = {c_num}/{c_den}, r = {r_target}: start '
                f'exponent {s1} matches committed, chain ends at '
                f'exponent 61 in exactly {r_target} hops, every '
                f'element >= 2^61, gamma difference exactly 0 at '
                f'm = 4 — r*delta <= C with r unbounded; at C = 0 '
                f'no delta > 0 at all',
                ok,
            )

    # -- E3 bridge (full): one chain streamed end to end.
    if not quick:
        exps = [1001]
        while pow2_hop_exp(1, 2, exps[-1]) >= 61:
            exps.append(pow2_hop_exp(1, 2, exps[-1]))
        y = 1 << exps[0]
        ok = exps == [1001, 501, 251, 126, 63]
        for s_prev, s_next in itertools.pairwise(exps):
            for _ in range((1 * s_prev) // 2):
                y = T(y)
            ok = ok and y == 1 << s_next
        ch.check(
            'E3 bridge: the c = 1/2 chain from 2^1001 streamed end '
            'to end (exponents 1001 -> 501 -> 251 -> 126 -> 63, '
            'r = 4), every hop verified on materialized members',
            ok,
        )

    # -- E4: weak-cone forcing at c in {1/2, 2/3}.
    # Rows as linear forms LHS <= 0 in (alpha, B0, B1), each
    # coefficient an exact a + b*L3 pair:
    #   ANCHOR (weak):  alpha*(L3-1) - B1 <= 0
    #   JUMP_X1:        c*alpha*(L3-1) + (1-c)*B1 <= 0
    #   DESC (weak):    -alpha - B0 <= 0
    #   JUMP_X:         -c*alpha + (1-c)*B0 <= 0
    for c_num, c_den in c_list:
        c = Fraction(c_num, c_den)
        row_a = {
            'alpha': (Fraction(-1), Fraction(1)),
            'B1': (Fraction(-1), Fraction(0)),
        }
        row_jx1 = {'alpha': (-c, c), 'B1': (1 - c, Fraction(0))}
        row_d = {
            'alpha': (Fraction(-1), Fraction(0)),
            'B0': (Fraction(-1), Fraction(0)),
        }
        row_jx = {'alpha': (-c, Fraction(0)), 'B0': (1 - c, Fraction(0))}

        def comb(w1: Any, r1: Any, w2: Any, r2: Any) -> Any:
            """Compute comb."""
            out = {}
            for k in set(r1) | set(r2):
                a1, b1 = r1.get(k, (Fraction(0), Fraction(0)))
                a2, b2 = r2.get(k, (Fraction(0), Fraction(0)))
                out[k] = (w1 * a1 + w2 * a2, w1 * b1 + w2 * b2)
            return out

        comb1 = comb(1 - c, row_a, Fraction(1), row_jx1)
        comb2 = comb(1 - c, row_d, Fraction(1), row_jx)
        # comb1: B1 cancels EXACTLY, leaving alpha*(L3-1) <= 0; with
        # L3 - 1 > 0 this gives alpha <= 0. comb2: B0 cancels EXACTLY,
        # leaving -alpha <= 0, i.e. alpha >= 0. Hence alpha = 0; then
        # JUMP_X1 gives (1-c)*B1 <= 0 so B1 <= 0, ANCHOR gives
        # -B1 <= 0 so B1 = 0; DESC/JUMP_X pin B0 = 0 the same way.
        ok = (
            comb1['B1'] == (0, 0)
            and comb1['alpha'] == (Fraction(-1), Fraction(1))
            and comb2['B0'] == (0, 0)
            and comb2['alpha'] == (Fraction(-1), Fraction(0))
            and l3m1.sign() > 0
            and 0 < c < 1
        )
        ch.check(
            f'E4 c = {c_num}/{c_den}: (1-c, 1) combinations cancel '
            f'B1 resp. B0 exactly; residual rows alpha*(L3-1) <= 0 '
            f'and -alpha <= 0 force alpha = 0, then B1 = 0 (JUMP_X1'
            f' + ANCHOR) and B0 = 0 (JUMP_X + DESC): the weak cone '
            f'pins (alpha, B0, B1) = (0, 0, 0)',
            ok,
        )

    # -- E5: the scoping exhibit.
    y = 1 << 200
    for _ in range(horizon_k(y)):
        y = T(y)
    ch.check(
        'E5 scoping: hop(2^200) = 1 in ONE hop — below every n0, '
        'the x - 1 read is nu2(0) (outside the MARF read domain), '
        'and hop(1) = T^0(1) = 1 is stationary',
        y == 1 and y < N0 and 1 - 1 == 0 and horizon_k(1) == 0,
    )

    # -- E6: realized chain-scale fence data (the A'' corridor).
    pairs = [(r, chains[r][0].bit_length()) for r in r_list]
    ok = all(b == ENVELOPE[r] for r, b in pairs)
    for (r1, b1), (r2, b2) in itertools.pairwise(pairs):
        d = r2 - r1
        ok = ok and b2 * 5**d >= b1 * 7**d  # ratio >= (7/5)^stage
        ok = ok and b2 * 5**d <= b1 * 8**d  # ratio <= (8/5)^stage
    ch.check(
        f'E6 finite fence data: start bitlens '
        f'{[b for _, b in pairs]} have every displayed per-stage '
        f'ratio within (7/5, 8/5) exactly; this finite inventory '
        f'does not certify an asymptotic Theta law',
        ok,
    )

    return ch.finish()


if __name__ == '__main__':
    sys.exit(main())
