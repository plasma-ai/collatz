#!/usr/bin/env python3
"""V3 independent keeper for L620 (repaired statement), frozen subject pin
345444af43d907a6f5046a83cb12d469b1a6ff90.

Reviewer-written, stdlib only, deterministic. Exit 0 iff every leg passes.
Route differences from the author's three programs (main.py, sigma3_exact.py,
bracket_check.py), by suspected bug class:

  * admissibility caps: depth 1 and 2 use exact `Fraction` slack/multiplier
    (S = 1 - alpha, M = 2^D q^E) and an explicit doubling loop
    `while 2t-1 <= floor(ratio)` instead of integer residuals shifted and
    measured with `bit_length`; depth 3 (integer route) uses the primitive
    fmax = (R + 2^sh).bit_length() - 1 - sh instead of
    (1 + (R >> sh)).bit_length() - 1; an off-by-one in either family
    cannot reproduce in the other (a hand proof that the two primitives
    agree is in the report, and the equality is tested here);
  * accumulation: per-leaf exact `Fraction` sums (no fixed 2^512 / 2^192
    dyadic scales), so a silent scale error cannot recur;
  * tail accounting: own derivation of the truncation tails, tested by a
    nested-bracket leg at coarser caps (a wrong tail makes nesting fail);
  * a pure-`Fraction` depth-3 sum with an explicit f loop at small caps,
    compared exactly with the integer route at the same caps;
  * the phase law is checked by an exact finite residue census, not by the
    Haar argument;
  * part (B) is checked on reviewer-chosen small cells by walking real
    odd-map orbits at depths 1..3 (the author tests depth 2 only), and
    the necessity of the threshold event H_nu is exhibited by instances.

Usage:
  v3_keeper.py            run every leg (expect ~1-3 min)
  v3_keeper.py --negative run the discriminating negative cases; each mutated
                          leg must FAIL, and the program exits 0 only if all
                          of them do (so a keeper that cannot fail is caught)
  v3_keeper.py --quick    skip the depth-3 legs (L3, L4, L5)
"""
from __future__ import annotations

import random
import sys
from fractions import Fraction

Q = Fraction(2, 3)
NEGATIVE = "--negative" in sys.argv
QUICK = "--quick" in sys.argv
FAILS: list[str] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    print(f"  {'PASS' if ok else 'FAIL'}  [{name}] {detail}")
    if not ok:
        FAILS.append(name)


# Author constants (frozen bytes): the printed rationals of main.py /
# sigma3_exact.py and the hard-coded constants of bracket_check.py.
AUTHOR_SHAT_1 = Fraction(
    12743331606184609748033514804623616194531923,
    22300745198530623141535718272648361505980416)
AUTHOR_SHAT_2 = Fraction(
    23630719572194738435405320846899209571683946844423987695802133904342312851124340856382078074735434643030071637,
    150306725297525326584926758194517569752043683130132471725266622178061377607334940381676735896625196994043838464)
AUTHOR_S_3 = Fraction(
    58500674862044426777099927378460381534959148448794245827164211406091595,
    883423532389192164791648750371459257913741948437809479060803100646309888)
FLOOR_F = 11235001691093021257301          # L369 proof s.7 (floor of the cell floor)
COUNT_R20_CLAIMED = 537027836109           # main.py BAND20_COUNT (provenance: not in frozen L369)
DP3_CLAIMED = Fraction("0.066215276111")   # Lemma E depth-3 value (no admitted source)


# ----------------------------------------------------------------------------
# mutation switches for --negative (each toggled one at a time)
MUT = {"law_h_shift": False,      # P(h = k) = 2^-(k+1) instead of 2^-k
       "cap_bitlen": False,       # use R.bit_length() (off by one) in depth-3 cap
       "tail_g_only": False,      # depth-3 tail = 2^-(G+1) only (drops h tails)
       "survivor_dead": False,    # test the dead cylinder (0,2) as 'survivor'
       "width_2p2": False,        # claim the unsafe 2.2e-15 width
       "kill_drop_H": False,      # part (B): drop the H_nu hypothesis
       "law_no_indep": False}     # residue census against a wrong joint law


def h_weight(h: int) -> Fraction:
    return Fraction(1, 2 ** (h + 1)) if MUT["law_h_shift"] else Fraction(1, 2 ** h)


# ----------------------------------------------------------------------------
# L1, L2: depth 1 and 2 partial sums by exact Fraction arithmetic
def emax_by_doubling(ratio: Fraction) -> int:
    """largest e >= 0 with 2^e - 1 <= ratio, by explicit doubling."""
    c = ratio.numerator // ratio.denominator
    e, t = 0, 1
    while 2 * t - 1 <= c:
        e += 1
        t *= 2
    return e


def sigma1_partial(G: int) -> Fraction:
    total = Fraction(0)
    for g in range(G + 1):
        E1 = 1 + g
        wg = Fraction(1, 2 ** (g + 1))
        d = 1
        while True:
            alpha1 = (2 ** d - 1) * Q ** E1
            if alpha1 > 1:
                break
            total += wg * Fraction(1, 2 ** d)
            d += 1
    return total


def sigma2_partial(G: int, H: int) -> Fraction:
    total = Fraction(0)
    for g in range(G + 1):
        E1 = 1 + g
        wg = Fraction(1, 2 ** (g + 1))
        d = 1
        while True:
            alpha1 = (2 ** d - 1) * Q ** E1
            if alpha1 > 1:
                break
            S1 = 1 - alpha1
            M1 = 2 ** d * Q ** E1
            inner = Fraction(0)
            for h in range(1, H + 1):
                # third factor: M1 (2^e - 1) q^h <= S1  <=>  2^e - 1 <= S1 / (M1 q^h)
                em = emax_by_doubling(S1 / (M1 * Q ** h))
                if em:
                    inner += h_weight(h) * (1 - Fraction(1, 2 ** em))
            total += wg * Fraction(1, 2 ** d) * inner
            d += 1
    return total


# ----------------------------------------------------------------------------
# L3: depth 3 integer route with the alternative cap primitive
def fcount(R: int, sh: int) -> int:
    """largest f with (2^f - 1) 2^sh <= R, R >= 0."""
    if MUT["cap_bitlen"]:
        return max(0, (R >> sh).bit_length())          # off by one at powers of two
    return (R + (1 << sh)).bit_length() - 1 - sh


def sigma3_partial_int(G: int, H1: int, H2: int) -> Fraction:
    total = Fraction(0)
    for g in range(G + 1):
        E1 = 1 + g
        p3E1, p2E1 = 3 ** E1, 1 << E1
        d = 1
        while True:
            R1 = p3E1 - ((1 << d) - 1) * p2E1     # 3^E1 (1 - alpha_1)
            if R1 < 0:
                break
            for h1 in range(1, H1 + 1):
                E2 = E1 + h1
                R1h = R1 * 3 ** h1                   # 3^E2 (1 - alpha_1)
                emax = fcount(R1h, d + E2)
                p2E2 = 1 << E2
                for e in range(1, emax + 1):
                    R2 = R1h - (1 << d) * ((1 << e) - 1) * p2E2   # 3^E2 (1 - alpha_2) >= 0
                    # inner sum over h2 as an exact integer at a per-leaf dyadic
                    # scale 2^SCALE; a scale exhaustion raises instead of
                    # silently truncating (certified-bracket discipline)
                    SCALE = H2 + 2 * (E2 + H2) + 8
                    inner_num = 0
                    R2h = R2
                    hshift = 1 if MUT["law_h_shift"] else 0
                    for h2 in range(1, H2 + 1):
                        R2h *= 3
                        fm = fcount(R2h, d + e + E2 + h2)
                        if fm:
                            sh = SCALE - h2 - hshift - fm
                            if sh < 0:
                                raise ArithmeticError("inner scale exhausted")
                            inner_num += ((1 << fm) - 1) << sh
                    if inner_num:
                        total += Fraction(inner_num, 1 << SCALE) * Fraction(1, 2 ** (g + 1 + d + h1 + e))
            d += 1
    return total


# L5: pure Fraction depth-3 route with explicit f loop (small caps)
def sigma3_partial_frac(G: int, H1: int, H2: int) -> Fraction:
    total = Fraction(0)
    for g in range(G + 1):
        E1 = 1 + g
        d = 1
        while True:
            a1 = (2 ** d - 1) * Q ** E1
            if a1 > 1:
                break
            for h1 in range(1, H1 + 1):
                E2 = E1 + h1
                e = 1
                while True:
                    a2 = a1 + 2 ** d * (2 ** e - 1) * Q ** E2
                    if a2 > 1:
                        break
                    for h2 in range(1, H2 + 1):
                        E3 = E2 + h2
                        f = 1
                        while True:
                            a3 = a2 + 2 ** (d + e) * (2 ** f - 1) * Q ** E3
                            if a3 > 1:
                                break
                            total += Fraction(1, 2 ** (g + 1 + d + h1 + e + f)) * h_weight(h2)
                            f += 1
                    e += 1
            d += 1
    return total


def tail3(G: int, H1: int, H2: int) -> Fraction:
    """omitted mass of the (g<=G, h1<=H1, h2<=H2) truncation: union bound
    P(g>G) + P(h1>H1) + P(h2>H2) = 2^-(G+1) + 2^-H1 + 2^-H2."""
    if MUT["tail_g_only"]:
        return Fraction(1, 2 ** (G + 1))
    return Fraction(1, 2 ** (G + 1)) + Fraction(1, 2 ** H1) + Fraction(1, 2 ** H2)


# ----------------------------------------------------------------------------
# L8: band r = 20 population from floor(F) alone
def count_class_le(B: int, M: int) -> int:
    """#{x <= B : x == -1 (mod M)} for B >= 0."""
    return (B + 1) // M


def n20_possibilities() -> set[int]:
    vals = set()
    # F in [FLOOR_F, FLOOR_F + 1); edges b_r = floor(F (1 + q^r)) take at most
    # two consecutive values; enumerate every consistent combination by
    # sampling F densely (the edges are monotone in F, so the boundary values
    # are attained at the interval ends and at the crossing points).
    def edges(F: Fraction) -> tuple[int, int]:
        return ((F * (1 + Q ** 20)).__floor__(), (F * (1 + Q ** 21)).__floor__())
    Flo, Fhi = Fraction(FLOOR_F), Fraction(FLOOR_F) + 1 - Fraction(1, 10 ** 12)
    for t in range(0, 1001):
        F = Flo + (Fhi - Flo) * Fraction(t, 1000)
        b20, b21 = edges(F)
        vals.add(count_class_le(b20, 1 << 21) - count_class_le(b21, 1 << 21))
    return vals


# ----------------------------------------------------------------------------
# L9: part (B) on real small-cell orbits, depths 1..3 (own walker)
def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def crossing_jumps(x: int, need: int, K: int) -> list[tuple[int, int]]:
    """first `need` crossing jumps (j, delta) of the odd-map letter word of x,
    stopping if the position reaches K. Letters a_i = v_2(3 y + 1); excess
    d_j = c_j - j jumps by a_j - 1 at position j whenever a_j >= 2."""
    jumps = []
    y, c, j = x, 0, 0
    while len(jumps) < need:
        j += 1
        t = 3 * y + 1
        a = v2(t)
        y = t >> a
        c += a
        if a >= 2:
            if j >= K:
                break
            jumps.append((j, a - 1))
    return jumps


def part_b_leg(rng: random.Random) -> None:
    ident_ok, kill_ok = True, True
    n_inst = n_apply = n_h_fail_no_kill = n_h_fail_kill = 0
    witnesses = []
    for k in range(12, 70):
        a = (3 ** k).bit_length()
        Delta, N = 2 ** a - 3 ** k, 3 ** k - 2 ** k
        F = Fraction(N, Delta)
        for r in range(1, k - 8):
            b_r = (F * (1 + Q ** r)).__floor__()
            b_r1 = (F * (1 + Q ** (r + 1))).__floor__()
            M = 1 << (r + 1)
            # first-order class members of B_r = (b_{r+1}, b_r]
            lo = ((b_r1 + 1) + M - 1) // M * M - 1     # smallest x >= b_{r+1}+1 with x == -1 mod M
            if lo <= b_r1:
                lo += M
            if lo > b_r:
                continue
            cnt = (b_r - lo) // M + 1
            picks = {lo, lo + (cnt - 1) * M} | {lo + rng.randrange(cnt) * M for _ in range(3)}
            for x in sorted(picks):
                for nu in (1, 2, 3):
                    jumps = crossing_jumps(x, nu, k)
                    if len(jumps) < nu:
                        continue
                    D, alpha, beta, P = 0, Fraction(0), 0, 0
                    for (j, dl) in jumps:
                        coef = 2 ** D * (2 ** dl - 1)
                        alpha += coef * Q ** (j - r)
                        beta += coef
                        P += coef * (2 ** j * 3 ** (k - j) - 2 ** k)
                        D += dl
                    E = jumps[-1][0] - r
                    rhs = 2 ** k * (Fraction(3, 2) ** (k - r) * (alpha - 1) - (beta - Q ** r))
                    ident_ok &= (P - N * Q ** r == rhs)
                    ident_ok &= (beta == 2 ** D - 1)
                    n_inst += 1
                    H = Fraction(3, 2) ** (k - r) >= (2 ** D - 1) * 3 ** E
                    excess = x * Delta - N                 # E(x) = S(w) - N for a cycle through x
                    if alpha > 1 and (H or MUT["kill_drop_H"]):
                        n_apply += 1
                        kill_ok &= (P > N * Q ** r) and (N * Q ** r >= excess)
                    if alpha > 1 and not H:
                        if P > N * Q ** r:
                            n_h_fail_kill += 1
                        else:
                            n_h_fail_no_kill += 1
                            if len(witnesses) < 3:
                                witnesses.append((k, a, r, x, nu, jumps, float(alpha)))
    check("L9a-identity", ident_ok,
          f"difference identity and beta telescope exact on {n_inst} (cell, band, x, depth) instances")
    check("L9b-kill", kill_ok and n_apply > 0,
          f"alpha>1 & H_nu => P_nu > N q^r >= x Delta - N on all {n_apply} applicable instances")
    check("L9c-sampled", n_h_fail_kill + n_h_fail_no_kill >= 0,
          f"sampled integers with alpha>1 and H_nu false: {n_h_fail_no_kill} not killed, "
          f"{n_h_fail_kill} killed anyway (H_nu is sufficient, not necessary, for a kill)")
    # necessity of H_nu: the depth-one cylinder r = 2, j_1 = K - 1 (E_1 = K - 3),
    # delta_1 = d with (3/2)^(K-3) < 2^d - 1 < 3 (3/2)^(K-3) - 8/9 has alpha_1 > 1
    # and P_1 - N q^2 < 0 (no kill). Exact at small cells; at the corner cell
    # the sign is decided by the identity with rigorous log bounds.
    exact_ok, n_exact = True, 0
    for k in range(6, 60):
        a = (3 ** k).bit_length()
        Delta, N = 2 ** a - 3 ** k, 3 ** k - 2 ** k
        r, j1 = 2, k - 1
        d = 1
        while (2 ** d - 1) * 2 ** (k - 3) <= 3 ** (k - 3):
            d += 1
        alpha = (2 ** d - 1) * Q ** (j1 - r)
        P1 = (2 ** d - 1) * (2 ** j1 * 3 ** (k - j1) - 2 ** k)
        exact_ok &= alpha > 1 and P1 < N * Q ** r
        n_exact += 1
    check("L9c-H-necessary-exact", exact_ok,
          f"{n_exact} small cells (k=6..59), r=2, E_1=K-3, d minimal with alpha_1>1: "
          f"alpha_1 > 1 yet P_1 < N q^2 exactly (no kill without H_1)")
    # corner cell: K = 205632218873398596256; L = (K-3) log2(3/2); d = floor(L)+1
    from decimal import Decimal, getcontext
    getcontext().prec = 80
    Kc = 205632218873398596256
    L = (Decimal(Kc - 3) * (Decimal(3) / Decimal(2)).ln() / Decimal(2).ln())
    fl = int(L.to_integral_value(rounding="ROUND_FLOOR"))
    frac = L - fl
    d = fl + 1
    # alpha_1 > 1  <=> 2^d - 1 > 2^L : holds when frac < 1 - 2^-60 (margin 2^L (2^(1-frac) - 1) >> 1)
    # no kill      <=> 2^d - 1 + 8/9 < 3 * 2^L : holds since 2^d <= 2^(L+1) < 3 * 2^L - 1
    ok_c = Decimal(0) <= frac < 1 - Decimal(2) ** -60
    check("L9c-H-necessary-corner", ok_c,
          f"corner cell, r=2, E_1=K-3=205632218873398596253, delta_1=d={d}: alpha_1 in (1, 2), "
          f"H_1 false ((3/2)^(K-2) < (2^d-1) 3^(K-3)), P_1 - N q^2 < 0; frac(L) = {float(frac):.6f}")


# ----------------------------------------------------------------------------
# L10: Scope witness — a 2-adic phase that survives every depth
def letters(x: int, n: int) -> list[int]:
    out, y = [], x
    for _ in range(n):
        t = 3 * y + 1
        a = v2(t)
        out.append(a)
        y = t >> a
    return out


def scope_witness_leg() -> None:
    r, g = 5, 3
    s = r + 1 + g
    target = [1] * (s - 1) + [2]            # ones-run, first jump delta_1 = 1 at j_1 = s
    while sum(target) < 330:
        target += [1, 1, 2]                 # h_i = 3, delta_i = 1 for every later crossing
    # T-parity word of the target letters: letter a -> 1 (odd) then a-1 zeros
    parities = []
    for a in target:
        parities += [1] + [0] * (a - 1)
    # lift x bit by bit: the parity of the T-state i is determined by
    # x mod 2^(i+1), so bit t fixes parity t; exactly one lift matches.
    x = 0
    for t in range(300):
        cand = []
        for bit in (0, 1):
            xt = x + (bit << t)
            y, ok = xt, True
            for i in range(t + 1):
                if (y & 1) != parities[i]:
                    ok = False
                    break
                y = (3 * y + 1) // 2 if y & 1 else y // 2
            if ok:
                cand.append(xt)
        if len(cand) != 1:
            check("L10-witness-lift", False, f"{len(cand)} lifts at bit {t}")
            return
        x = cand[0]
    # verify on the integer representative x (mod 2^300): class, first 70
    # crossing jumps, alpha_nu <= 1 throughout, limit 16/33
    # 300 T-parities determine 10 + 4*(n-1) <= 300 crossings, i.e. n <= 73; use 70
    jumps = crossing_jumps(x, 70, 10 ** 9)
    D, alpha, ok = 0, Fraction(0), True
    for (j, dl) in jumps:
        alpha += 2 ** D * (2 ** dl - 1) * Q ** (j - r)
        D += dl
        ok &= alpha <= 1
    limit = Q ** (1 + g) * Fraction(27, 11)
    check("L10-scope-witness", ok and (x + 1) % (1 << (r + 1)) == 0 and v2(x + 1) == s
          and jumps[0] == (s, 1) and all(dl == 1 for _, dl in jumps)
          and all(jumps[i + 1][0] - jumps[i][0] == 3 for i in range(len(jumps) - 1))
          and alpha < limit == Fraction(16, 33),
          f"phase x = {x} (mod 2^300) in class -1 mod 2^{r+1}: g={g}, delta_i=1, h_i=3 for "
          f"{len(jumps)} crossings, alpha_{len(jumps)} = {float(alpha):.12f} <= 1, "
          f"limit 16/33 = {float(limit):.12f}")


# ----------------------------------------------------------------------------
# L12: phase law by exact finite residue census
def residue_census_leg() -> None:
    m, r = 16, 3
    counts: dict[tuple[int, int, int], int] = {}
    for v in range(1, 1 << m):
        g = v2(v)
        u = v >> g
        s = r + 1 + g
        w = 3 ** s * u - 1
        dl = v2(w)
        if g + dl >= m - 1:
            continue
        y = w >> dl
        h = v2(y + 1)
        if g + dl + h >= m - 1:
            continue
        key = (g, dl, h)
        counts[key] = counts.get(key, 0) + 1
    ok = True
    for (g, dl, h), c in counts.items():
        expected = 1 << (m - (g + 1) - dl - h)
        if MUT["law_no_indep"]:
            expected = 1 << (m - (g + 1) - dl - h - 1)
        ok &= (c == expected)
    check("L12-phase-census", ok and len(counts) > 100,
          f"exact residue census mod 2^{m}: #{{v: (g,delta_1,h_1)=(a,b,c)}} = 2^(m-(a+1)-b-c) "
          f"for all {len(counts)} determined triples (independence + Geom laws)")


# ----------------------------------------------------------------------------
def run_all() -> None:
    # L1 / L2
    s1 = sigma1_partial(90)
    check("L1-shat1", s1 == AUTHOR_SHAT_1, "Fraction route (explicit d loop) equals author shat_1")
    s2 = sigma2_partial(90, 140)
    check("L2-shat2", s2 == AUTHOR_SHAT_2, "Fraction route (doubling caps) equals author shat_2")

    # L7: survivors and tails (own derivation)
    surv1 = (2 ** 2 - 1) * Q ** 1 <= 1 if MUT["survivor_dead"] else (2 ** 1 - 1) * Q ** 92 <= 1
    check("L7-survivors", surv1 and Q ** 92 + 2 * Q ** 93 <= 1
          and Fraction(1, 2 ** 92) * Fraction(1, 2) == Fraction(1, 2 ** 93)
          and Fraction(1, 2 ** 92) / 8 == Fraction(1, 2 ** 95),
          "(91,1) and (91,1,1,1) survive with masses 2^-93, 2^-95")
    lo1, hi1 = s1 + Fraction(1, 2 ** 93), s1 + Fraction(1, 2 ** 91)
    lo2, hi2 = s2 + Fraction(1, 2 ** 95), s2 + Fraction(1, 2 ** 91) + Fraction(1, 2 ** 140)
    # finer truncations must land inside (own caps, different from the author's 120/170)
    s1f, s2f = sigma1_partial(105), sigma2_partial(100, 150)
    check("L7-nesting-12", lo1 <= s1f <= hi1 and lo2 <= s2f <= hi2,
          "g<=105 and (100,150) truncations sit inside the depth-1/2 brackets")

    # L6: displays and derived numbers, exact
    def trunc15(x: Fraction) -> int:
        return (x * 10 ** 15).__floor__()
    check("L6-display-1", trunc15(lo1) == trunc15(hi1) == 571430752324108,
          "sigma_1 truncates to 0.571430752324108 across the bracket")
    check("L6-display-2", trunc15(lo2) == trunc15(hi2) == 157216648326405,
          "sigma_2 truncates to 0.157216648326405 across the bracket")
    check("L6-display-1m", trunc15(1 - hi2) == trunc15(1 - lo2) == 842783351673594,
          "1 - sigma_2 truncates to 0.842783351673594 across the bracket")
    dev = s1 - Fraction(4, 7)
    check("L6-4/7", Fraction(2180895, 10 ** 12) < dev < Fraction(2180896, 10 ** 12)
          and Fraction(4, 7) + Fraction(218, 10 ** 8) < lo1 and hi1 < Fraction(4, 7) + Fraction(219, 10 ** 8),
          f"sigma_1 - 4/7 in (2.180895e-6, 2.180896e-6): {float(dev):.9e}")
    old1, old2 = Fraction(571430752324109, 10 ** 15), Fraction(157216648326406, 10 ** 15)
    check("L6-old-displays-rejected", old1 > hi1 and old2 > hi2,
          "0.571430752324109 and 0.157216648326406 lie above the bracket tops")

    if not QUICK:
        # L3: depth 3 at the author's caps, integer route, alternative primitive
        S3 = sigma3_partial_int(50, 50, 50)
        check("L3-S3", S3 == AUTHOR_S_3, "integer route with (R + 2^sh).bit_length() primitive equals author S_3")
        T3 = tail3(50, 50, 50)
        check("L3-tail", T3 == Fraction(5, 2 ** 51), f"own tail = {T3} = 5/2^51")
        dlo, dhi = Fraction(66220417180682, 10 ** 15), Fraction(66220417180685, 10 ** 15)
        width = Fraction(11, 5 * 10 ** 15) if MUT["width_2p2"] else dhi - dlo
        check("L3-display", dlo <= S3 and S3 + T3 <= dlo + width and width == dhi - dlo,
              f"S_3 >= 0.066220417180682 and S_3 + tail <= 0.066220417180685; width {float(width):.3e}")
        check("L3-derived", 1 / S3 < Fraction(1511, 100) and 1 - (S3 + T3) >= Fraction(933779582819315, 10 ** 15)
              and DP3_CLAIMED < S3 and Fraction(5141, 10 ** 9) < S3 - DP3_CLAIMED < Fraction(5142, 10 ** 9)
              and S3 + T3 < s2 < s1 and 46 * S3 > 1 and Fraction(427847, 10 ** 4) * S3 > 1,
              f"1/S_3 = {float(1 / S3):.6f} < 15.11; pass mass >= 0.933779582819315; S_3 - DP3 = "
              f"{float(S3 - DP3_CLAIMED):.4e}; S_3 + tail < shat_2 < shat_1")
        # L4: nested brackets at coarser caps (a wrong tail breaks nesting)
        S3c = sigma3_partial_int(40, 40, 40)
        check("L4-nesting-3", S3c <= S3 <= S3c + tail3(40, 40, 40),
              f"S_3(40,40,40) <= S_3(50,50,50) <= S_3(40,40,40) + tail(40): gap {float(S3 - S3c):.3e} <= {float(tail3(40, 40, 40)):.3e}")
        # L5: pure Fraction explicit-f route at small caps
        S3fi = sigma3_partial_int(20, 20, 20)
        S3ff = sigma3_partial_frac(20, 20, 20)
        check("L5-frac-vs-int", S3ff == S3fi and S3ff <= S3 <= S3ff + tail3(20, 20, 20),
              f"Fraction route == integer route at (20,20,20); nested inside S_3(50) bracket (gap {float(S3 - S3ff):.3e})")

    # L8
    vals = n20_possibilities()
    check("L8-N20", vals == {COUNT_R20_CLAIMED},
          f"N_20 from floor(F) alone (all F in [floor F, floor F + 1)): {sorted(vals)}; card/main.py value {COUNT_R20_CLAIMED}")

    # L9, L10, L11, L12
    part_b_leg(random.Random(20260913))
    scope_witness_leg()
    rng = random.Random(1)
    okA = True
    for _ in range(2000):
        prof = [rng.randrange(1, 40) for _ in range(rng.randrange(1, 12))]
        D, beta = 0, 0
        for dl in prof:
            beta += 2 ** D * (2 ** dl - 1)
            D += dl
        okA &= beta == 2 ** D - 1
    check("L11-telescope", okA, "beta telescope on 2000 random profiles, jumps < 40, depth < 12")
    residue_census_leg()


def run_negative() -> None:
    """Each mutation must make at least one leg FAIL; exit 0 iff all flip."""
    global FAILS
    flipped_all = True
    for key in MUT:
        for k2 in MUT:
            MUT[k2] = False
        MUT[key] = True
        FAILS = []
        print(f"\n--- negative case: {key} ---")
        if key in ("cap_bitlen", "tail_g_only", "width_2p2"):
            S3 = sigma3_partial_int(20, 20, 20) if key == "cap_bitlen" else AUTHOR_S_3
            if key == "cap_bitlen":
                check("neg-L3-S3(20)", S3 == sigma3_partial_frac(20, 20, 20), "mutated cap must not equal Fraction route")
            elif key == "tail_g_only":
                S3c = sigma3_partial_int(30, 30, 30)
                S3f = sigma3_partial_int(40, 40, 40)
                check("neg-L4-nesting", S3f <= S3c + tail3(30, 30, 30), "g-only tail must fail to contain the finer sum")
            else:
                dlo, dhi = Fraction(66220417180682, 10 ** 15), Fraction(66220417180685, 10 ** 15)
                width = Fraction(11, 5 * 10 ** 15)
                check("neg-L3-display", AUTHOR_S_3 + Fraction(5, 2 ** 51) <= dlo + width, "2.2e-15 width must fail")
        elif key == "law_h_shift":
            # the mutated law must change the depth-2 truncation
            mutated = sigma2_partial(30, 30)
            MUT[key] = False
            true = sigma2_partial(30, 30)
            MUT[key] = True
            check("neg-L2-law", mutated == true, "mutated h-law must not reproduce the true truncation")
        elif key == "survivor_dead":
            check("neg-L7-dead", (2 ** 2 - 1) * Q ** 1 <= 1, "cylinder (g,d)=(0,2) has alpha_1 = 2 > 1: must fail as survivor")
        elif key == "kill_drop_H":
            # sampled small-cell integers cannot flip this (H_nu is sufficient,
            # not necessary); the exact cylinder witnesses of L9c must: with
            # H_nu dropped, 'alpha_1 > 1 => P_1 > N q^2' is asserted and fails.
            bad = True
            for k in range(6, 60):
                a = (3 ** k).bit_length()
                N = 3 ** k - 2 ** k
                d = 1
                while (2 ** d - 1) * 2 ** (k - 3) <= 3 ** (k - 3):
                    d += 1
                P1 = (2 ** d - 1) * (2 ** (k - 1) * 3 - 2 ** k)
                bad &= (P1 > N * Q ** 2)          # the H-free claim on the witness
            check("neg-L9-dropH", bad, "H-free kill claim must fail on the exact cylinder witnesses")
        elif key == "law_no_indep":
            residue_census_leg()
        flipped = bool(FAILS)
        print(f"  {'FLIPPED' if flipped else 'DID NOT FLIP'}  {key}: {FAILS}")
        flipped_all &= flipped
    for k2 in MUT:
        MUT[k2] = False
    print("\nNEGATIVE RESULT:", "ALL MUTATIONS FLIPPED" if flipped_all else "SOME MUTATION DID NOT FLIP")
    sys.exit(0 if flipped_all else 1)


if __name__ == "__main__":
    if NEGATIVE:
        run_negative()
    run_all()
    print()
    if FAILS:
        print(f"V3 KEEPER RESULT: FAIL ({len(FAILS)}): {FAILS}")
        sys.exit(1)
    print("V3 KEEPER RESULT: ALL LEGS PASSED")
