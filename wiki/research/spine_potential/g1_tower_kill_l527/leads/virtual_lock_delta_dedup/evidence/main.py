#!/usr/bin/env python3
"""The virtual-LOCK / exact-delta dedup: one identity, both instruments.

Exact stdlib arithmetic only (integers and fractions.Fraction); no float
decides any verdict.  Expected runtime: under a minute.  Exit 0 = green.

LEG 1 (the identity, two independent routes, random battery).  On 200
seeded random block words, at every complete block J >= 1:
  - the demand-law object  xhat_J = P_{r_J}(1 + S_{r_J})  (P by powers, S
    by direct Fraction summation of 2^k 3^{-O_{k+1}}) equals the bridge
    object  Lambda_{r_J}/2^{r_J},  Lambda_t = 3^{O_t} + C_t  (O,C by the
    cylinder ledger) -- exactly;
  - the floor identity  -delta(r_J,d_J) = d_J - floor(log2 xhat_J),  where
    delta(t,L) = floor(log2 Lambda_t) - t - L and floor(log2 .) is computed
    generically on the Fraction;
  - floor(log2(2^{d_J}/xhat_J)) is -delta-1 or -delta (the two firing
    predicates differ by the fractional part of log2 Lambda);
  - sub-window domination: every all-one window inside a maximal run has
    -delta(window) <= -delta(run), so the limsup over all-one windows is
    read off maximal runs;
  - the corridor inequality 1 + S_{r_J} < 2 H_J.

LEG 2 (the seven named words; per block O_{r_J} = A_J, the floor identity,
and the quotient-floor coincidence; then the verdict cross-assertions):
  w*    (pinch tower, 9 blocks, 40,302 letters): delta at the nine anchors
        equals THEOREM T's T5 lock margins -17, 1, 57, 192, 491, 1125,
        2435, 5105, 10505 exactly; -delta strictly decreasing along the
        anchors; the global -delta maximum over ALL runs sits at anchor 1
        -- sub-critical and VL-silent, one fact under the identity.
  w**   (R2's endpoint family, A=64, c=5/8, 13 blocks): -delta strictly
        increasing from anchor 3 on and 100*(-delta) >= 3*t_i from anchor
        6 on (slope 13/8 - log2 3 > 3/100); R2's own bound
        26*(-deltahat) >= t_i - 52 -- super-critical, so the virtual LOCK
        fires with the delta channel.
  8/5 ray, STRATA-2: -delta rises (last > middle; last >= 100 resp. 10)
        -- both instruments fire.
  ceil-3d/2 ray, L614 linear ray: -delta falls (last < middle; last <=
        -100 resp. -400) -- both instruments silent.
  (10)^infty: xhat_J = 1, -delta = 1, VL quotient = 2 at EVERY block --
        exact -- and the realizer M = 1 replays the word's parities.
  DIV*-side quotient agreement: on the 8/5 ray, H_J <= 3(1+S_{r_J}) + E_J
        at every block (the exact form of H/(1+S) <= 3 + o(1) on DIV*).

LEG 3 (the N1' opposite-sign exhibit family, t = 20..160): the word
  0^{t-8} 1^7 0 1 1 0 has C_t = 2059*2^{t-8}, delta(t,2) = 1 constant,
  deltahat(t,2) = 9 - t; the block-height quotient Phi and the VL quotient
  both lie in (1/4, 1) (silent) and agree within a quarter bit
  (((1+S)/H)^4 in [1/2, 2]) -- the carry-free scalar deltahat diverges
  while BOTH carry-aware quotients stay bounded: the separation is
  deltahat against both instruments, never Phi against the virtual LOCK.
"""

from __future__ import annotations

import itertools
import random
from fractions import Fraction

FAILS: list[str] = []

T5_MARGINS = [-17, 1, 57, 192, 491, 1125, 2435, 5105, 10505]


def check(name: str, ok: bool, detail: object = '') -> None:
    """Record and print a named check result."""
    if not ok:
        FAILS.append(name)
    print(('PASS ' if ok else 'FAIL ') + name + (f' -- {detail}' if detail else ''))


def T(x: int) -> int:
    """Return one shortcut Collatz step T(x)."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def floor_log2(fr: Fraction) -> int:
    """Return floor(log2(fr)) for a positive Fraction, exact."""
    num, den = fr.numerator, fr.denominator

    def ge(k: int) -> bool:  # 2^k <= num/den ?
        return num >= (den << k) if k >= 0 else (num << (-k)) >= den

    k = num.bit_length() - den.bit_length()
    if not ge(k):
        k -= 1
    if not (ge(k) and not ge(k + 1)):
        raise AssertionError(f'floor_log2 bracket failed for {fr}: k={k}')
    return k


def block_word(ds: list[int], gs: list[int]) -> list[int]:
    """Build a binary word from alternating one-run lengths and zero-gap lengths."""
    out: list[int] = []
    for d, g in zip(ds, gs):
        out += [1] * d + [0] * g
    return out


def parse_runs(w: list[int]) -> list[tuple[int, int]]:
    """Return complete maximal one-runs [(r, d)], dropping a run cut by word end."""
    runs: list[tuple[int, int]] = []
    i, n = 0, len(w)
    while i < n:
        if w[i] == 0:
            i += 1
            continue
        r = i
        while i < n and w[i] == 1:
            i += 1
        if i < n:
            runs.append((r, i - r))
    return runs


def audit_blocks(w: list[int]) -> list[dict[str, int]]:
    """Audit complete blocks J >= 1 against the demand-law and bridge identities.

    Records the (O, C) ledger snapshot, verifies A_J = O_{r_J}, computes delta,
    checks the floor identity and quotient-floor coincidence, and returns row
    dicts with Lam kept exact.
    """
    runs = parse_runs(w)
    jstart = 1 if (w and w[0] == 1) else 0  # run 0 = leading run (E_0 = 1)
    starts: dict[int, tuple[int, int, int] | None] = {r: None for r, _ in runs}
    odd_cnt, C, p3 = 0, 0, 1
    for n_pos, bit in enumerate(w):
        if n_pos in starts:
            starts[n_pos] = (odd_cnt, C, p3)
        if bit:
            C = 3 * C + (1 << n_pos)
            odd_cnt += 1
            p3 *= 3
    rows: list[dict[str, int]] = []
    A = 0
    for j, (r, d) in enumerate(runs):
        snap = starts[r]
        if snap is None:
            raise AssertionError(f'missing snapshot at r={r}')
        Or, Cr, p3r = snap
        if j >= jstart:  # block index J = j - jstart + 1
            if Or != A:
                raise AssertionError(f'O_(r_J) != A_J at r={r}')
            Lam = p3r + Cr
            delta = (Lam.bit_length() - 1) - r - d
            xhat = Fraction(Lam, 1 << r)
            fl = floor_log2(xhat)
            if -delta != d - fl:
                check(
                    'floor identity -delta = d - floor(log2 xhat)',
                    False,
                    f'r={r} d={d}',
                )
                return rows
            vfl = floor_log2(Fraction(1 << d, 1) / xhat)
            if vfl not in (-delta - 1, -delta):
                check(
                    'floor(log2 VL quotient) in {-delta-1, -delta}',
                    False,
                    f'r={r} d={d}',
                )
                return rows
            rows.append(
                {'r': r, 'A': A, 'd': d, 'Lam': Lam, 'Cr': Cr, 'neg_delta': -delta}
            )
        A += d
    return rows


# --------------------------------------------------------------------------
# LEG 1: the identity on 200 seeded random block words, two routes.
# --------------------------------------------------------------------------


def leg1() -> None:
    """Check the identity on 200 seeded random block words via two routes."""
    random.seed(20260805)
    n_blocks = n_dom = 0
    for _ in range(200):
        nb = 10
        ds = [random.randint(1, 6) for _ in range(nb)]
        gs = [random.randint(1, 5) for _ in range(nb)]
        w = block_word(ds, gs)
        # route 2 (bridge): the (O,C) ledger, positionwise, Lambda everywhere
        O_list: list[int] = [0]
        Lam_list: list[int] = []
        odd_cnt, C, p3 = 0, 0, 1
        for n_pos, bit in enumerate(w):
            Lam_list.append(p3 + C)
            if bit:
                C = 3 * C + (1 << n_pos)
                odd_cnt += 1
                p3 *= 3
            O_list.append(odd_cnt)
        # route 1 (demand law): P by powers, S by direct Fraction summation
        A = r = 0
        rows: list[dict[str, int]] = []
        for d, g in zip(ds, gs):
            rows.append({'A': A, 'r': r, 'd': d})
            A += d
            r += d + g
        H = Fraction(1)
        for J in range(1, nb):
            H += Fraction(2 ** rows[J]['r'], 3 ** rows[J]['A'])
            P = Fraction(3 ** rows[J]['A'], 2 ** rows[J]['r'])
            S = Fraction(0)
            for k in range(rows[J]['r']):
                if w[k]:
                    S += Fraction(2**k, 3 ** O_list[k + 1])
            xhat1 = P * (1 + S)
            rJ, dJ = rows[J]['r'], rows[J]['d']
            xhat2 = Fraction(Lam_list[rJ], 1 << rJ)
            if xhat1 != xhat2:
                check(
                    'xhat = P(1+S) = Lambda/2^r (two routes)',
                    False,
                    (rJ, dJ),
                )
                return
            delta = (Lam_list[rJ].bit_length() - 1) - rJ - dJ
            if -delta != dJ - floor_log2(xhat1):
                check('floor identity on the random battery', False, (rJ, dJ))
                return
            if floor_log2(Fraction(1 << dJ, 1) / xhat1) not in (-delta - 1, -delta):
                check(
                    'quotient-floor coincidence on the random battery',
                    False,
                    (rJ, dJ),
                )
                return
            if not (1 + S < 2 * H):
                check('corridor inequality 1 + S < 2H', False, (rJ, dJ))
                return
            n_blocks += 1
        # sub-window domination inside every maximal run
        for r0, d0 in parse_runs(w):
            run_nd = r0 + d0 - (Lam_list[r0].bit_length() - 1)
            for t in range(r0, r0 + d0):
                for L in range(1, r0 + d0 - t + 1):
                    nd = t + L - (Lam_list[t].bit_length() - 1)
                    if nd > run_nd:
                        check('sub-window domination', False, (r0, d0, t, L))
                        return
                    n_dom += 1
    check(
        'LEG1: xhat = P(1+S) = Lambda/2^r, the floor identity, the '
        'quotient-floor coincidence, and 1+S < 2H',
        True,
        f'{n_blocks} blocks, 200 words',
    )
    check(
        'LEG1: sub-window domination -delta(window) <= -delta(run)',
        True,
        f'{n_dom} windows',
    )


# --------------------------------------------------------------------------
# LEG 2: the seven named words.
# --------------------------------------------------------------------------


def word_85_ray() -> list[int]:
    """Return the 8/5 geometric ray word."""
    ds = [3]
    for _ in range(18):
        ds.append(-(-8 * ds[-1] // 5))
    return block_word(ds, [1] * len(ds))


def word_ceil32_ray() -> list[int]:
    """Return the ceil(3d/2) geometric ray word."""
    ds = [18]
    for _ in range(11):
        ds.append(-(-3 * ds[-1] // 2))
    return block_word(ds, [1] * len(ds))


def word_l614_linear() -> list[int]:
    """Return the L614 linear ray word."""
    ds = [4 + i for i in range(45)]
    return block_word(ds, [1] * len(ds))


def word_strata2() -> list[int]:
    """Return the STRATA-2 strip word."""
    ds, gs, o, n = [1], [], 1, 1
    for lev in range(4, 14):
        for _ in range(lev):
            gs.append(lev)
            n += lev
            d = 0
            while 3 ** (o + d) < 2 ** (n + d):
                d += 1
            ds.append(d)
            n += d
            o += d
    gs.append(14)
    return block_word(ds, gs)


def word_tower() -> tuple[list[int], list[tuple[int, int]]]:
    """Return w*: THEOREM T's standing instance with nine anchor blocks.

    Uses L_i = 2^(i+4) and kappa_i = 25(i+1) for 9 blocks, with one trailing
    zero appended to close the last anchor run.
    """
    w: list[int] = []
    anchors: list[tuple[int, int]] = []
    for i in range(1, 10):
        L, kappa = 2 ** (i + 4), 25 * (i + 1)
        depths, u = [], 3 * L
        while u > kappa:
            D = (u - 3) // 5
            depths.append(D)
            u = u - 2 * D - 2
        pattern = [0]
        for D in reversed(depths):
            pattern.extend([1] * D)
            pattern.append(0)
        w.extend(pattern)
        anchors.append((len(w), L))
        w.extend([1] * L)
    if len(w) != 40302:
        raise AssertionError(f'unexpected w* length: {len(w)}')
    return [*w, 0], anchors


def word_endpoint() -> tuple[list[int], list[tuple[int, int]]]:
    """Return w**: THEOREM R2's endpoint family, A = 64, c = 5/8, 13 blocks."""
    w, t, sched = [1] * 63 + [0], 64, []
    for _ in range(13):
        L = -((-5 * t) // 8)
        w += [1] * L + [0]
        sched.append((t, L))
        t = t + L + 1
    return w, sched


def trend_verdict(
    name: str,
    rows: list[dict[str, int]],
    fires: bool,
    floor_val: int,
) -> None:
    """Check whether -delta rises or falls across a ray's audited blocks."""
    nds = [row['neg_delta'] for row in rows]
    mid, last = nds[len(nds) // 2], nds[-1]
    if fires:
        ok = last > mid and last >= floor_val
    else:
        ok = last < mid and last <= floor_val
    check(
        f'LEG2 {name}: -delta {"rises (fires)" if fires else "falls (silent)"}',
        ok,
        f'middle {mid}, last {last}',
    )


def leg2() -> None:
    """Run the seven named-word audits and verdict cross-assertions."""
    # w*: the exact T5 margins, and the sub-critical/VL-silent verdict
    w, anchors = word_tower()
    rows = audit_blocks(w)
    by_r = {row['r']: row for row in rows}
    margins = []
    for t, L in anchors:
        row = by_r.get(t)
        if row is None or row['d'] != L:
            check('LEG2 w*: anchors are maximal runs', False, (t, L))
            return
        margins.append(-row['neg_delta'])
    check(
        "LEG2 w*: delta at the nine anchors = THEOREM T's T5 lock margins",
        margins == T5_MARGINS,
        margins,
    )
    anchor_nd = [-m for m in margins]
    check(
        'LEG2 w*: -delta strictly decreasing along the anchors '
        '(sub-critical, VL-silent)',
        all(a > b for a, b in itertools.pairwise(anchor_nd)),
        anchor_nd,
    )
    global_max = max(row['neg_delta'] for row in rows)
    check(
        "LEG2 w*: global -delta maximum over ALL runs is anchor 1's",
        global_max == anchor_nd[0] == 17,
        f'max {global_max} over {len(rows)} runs',
    )

    # w**: super-critical in the exact-delta channel, R2's deltahat bound
    w, sched = word_endpoint()
    rows = audit_blocks(w)
    check(
        'LEG2 w**: 13 anchors parsed as maximal runs',
        [(row['r'], row['d']) for row in rows] == sched,
        len(rows),
    )
    nds = [row['neg_delta'] for row in rows]
    check(
        'LEG2 w**: -delta strictly increasing from anchor 3 on (super-critical)',
        all(a < b for a, b in itertools.pairwise(nds[2:])),
        nds,
    )
    ok_slope = all(100 * nd >= 3 * t for (t, _), nd in list(zip(sched, nds))[5:])
    check(
        'LEG2 w**: 100*(-delta) >= 3*t_i from anchor 6 on '
        '(slope 13/8 - log2 3 > 3/100)',
        ok_slope,
        f'last t={sched[-1][0]}, -delta={nds[-1]}',
    )
    ok_hat = True
    for (t, L), row in zip(sched, rows):
        neg_dhat = t + L - ((3 ** row['A']).bit_length() - 1)
        if 26 * neg_dhat < t - 52:
            ok_hat = False
    check("LEG2 w**: 26*(-deltahat) >= t_i - 52 (R2's own bound)", ok_hat)

    # the two rays and STRATA-2: verdicts through the identity
    rows85 = audit_blocks(word_85_ray())
    trend_verdict('8/5 ray', rows85, fires=True, floor_val=100)
    trend_verdict(
        'ceil-3d/2 ray',
        audit_blocks(word_ceil32_ray()),
        fires=False,
        floor_val=-100,
    )
    trend_verdict(
        'L614 linear ray',
        audit_blocks(word_l614_linear()),
        fires=False,
        floor_val=-400,
    )
    trend_verdict(
        'STRATA-2 strip',
        audit_blocks(word_strata2()),
        fires=True,
        floor_val=10,
    )

    # DIV*-side quotient agreement: H <= 3(1+S) + E on the 8/5 ray
    ok_div, H = True, Fraction(1)
    for row in rows85:
        E = Fraction(1 << row['r'], 3 ** row['A'])
        H += E
        S = Fraction(row['Cr'], 3 ** row['A'])
        if H > 3 * (1 + S) + E:
            ok_div = False
    check(
        'LEG2 8/5 ray (DIV*): H_J <= 3(1 + S_{r_J}) + E_J at every block',
        ok_div,
        f'{len(rows85)} blocks',
    )

    # (10)^infty: exact constants at every block, realizer M = 1 replays
    w10 = block_word([1] * 40, [1] * 40)
    x, ok_replay = 1, True
    for bit in w10:
        if (x & 1) != bit:
            ok_replay = False
        x = T(x)
    check("LEG2 (10)^inf: M = 1 replays the word's parities", ok_replay)
    ok_const = True
    for row in audit_blocks(w10):
        xhat = Fraction(row['Lam'], 1 << row['r'])
        if not (xhat == 1 and row['neg_delta'] == 1 and Fraction(2, 1) / xhat == 2):
            ok_const = False
    check(
        'LEG2 (10)^inf: xhat = 1, -delta = 1, VL quotient = 2 at every '
        'block (both instruments silent; the word is realized)',
        ok_const,
    )


# --------------------------------------------------------------------------
# LEG 3: the N1' opposite-sign exhibit family.
# --------------------------------------------------------------------------


def leg3() -> None:
    """Verify the N1' opposite-sign exhibit family for t = 20..160."""
    ok_c = ok_d = ok_dhat = ok_band = ok_bits = True
    for t in range(20, 161):
        w = [0] * (t - 8) + [1] * 7 + [0] + [1, 1] + [0]
        rows = audit_blocks(w)
        if [(row['r'], row['d']) for row in rows] != [(t - 8, 7), (t, 2)]:
            raise AssertionError(f'unexpected runs at t={t}: {rows}')
        win = rows[1]
        if win['Cr'] != 2059 * (1 << (t - 8)):
            ok_c = False
        if -win['neg_delta'] != 1:  # delta(t,2) = 1
            ok_d = False
        dhat = ((3**7).bit_length() - 1) - t - 2  # deltahat(t,2)
        if dhat != 9 - t:
            ok_dhat = False
        E1 = Fraction(1 << (t - 8), 1)
        E2 = Fraction(1 << t, 3**7)
        H = 1 + E1 + E2
        P = Fraction(3**7, 1 << t)
        S = Fraction(win['Cr'], 3**7)
        phi = Fraction(4, 1) / (P * H)
        vlq = Fraction(4, 1) / (P * (1 + S))
        if not (Fraction(1, 4) < phi < 1 and Fraction(1, 4) < vlq < 1):
            ok_band = False
        ratio = (1 + S) / H  # = phi / vlq
        if not (Fraction(1, 2) <= ratio**4 <= 2):
            ok_bits = False
    check('LEG3 exhibit: C_t = 2059*2^(t-8)', ok_c, 't = 20..160')
    check('LEG3 exhibit: delta(t,2) = 1 constant (exact channel silent)', ok_d)
    check(
        'LEG3 exhibit: deltahat(t,2) = 9 - t (carry-free scalar diverges)',
        ok_dhat,
    )
    check(
        'LEG3 exhibit: Phi and the VL quotient both in (1/4, 1) '
        '(both carry-aware instruments silent)',
        ok_band,
    )
    check(
        'LEG3 exhibit: Phi/VL-quotient within a quarter bit (((1+S)/H)^4 in [1/2, 2])',
        ok_bits,
    )


if __name__ == '__main__':
    leg1()
    leg2()
    leg3()
    print(f'\nFAILURES={len(FAILS)}' + (f' -- {FAILS}' if FAILS else ''))
    raise SystemExit(1 if FAILS else 0)
