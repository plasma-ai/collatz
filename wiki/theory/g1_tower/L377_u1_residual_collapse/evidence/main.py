#!/usr/bin/env python3
"""Evidence for L377 (the u = 1 residual collapse).

What this checks
----------------
1. The fence prefix, re-certified: CF of L3 = log2(3) by
   dual-bracket agreement, max quotient 55 through index 217,
   q_13 = 190537, q_217 > 10^100 (so the SQ envelope's fence
   hypothesis covers every O in the censuses).
2. LEMMA TOWER, LEMMA Q, the depth ledger, and the GU display,
   end-to-end on u = 1 mantissa-return windows harvested from real
   T-orbits: first d_A steps odd, O >= d_A, s >= 0 with the exact
   lattice identity Lambda = ln2 (gamma(O) + s), the ledger
   E = (c - O) + s + (d_A - d_B) exact, and the GU inequality
   ln2 (gamma + s) <= E ln(1 + 1/(X_f+1)) certified on every
   window; slack histogram concentrated on s in {0, 1}.
3. The SQ constant: 57 ln3/(ln2)^2 in (130.33, 130.35), the SQ
   bound X_f + 1 < 57 O (O ln3 - ln2)/(ln2)^2 + 1/ln2 certified on
   every harvested window, and the SQ coverage threshold at 2^71
   pinned exactly: O*(71) = 4,256,284,534 by certified boundary
   flip, below the minimal census row.
4. THE 2^88 ZERO CENSUS AS A THEOREM: the fence floor
   gamma(O) > 1/(57 O) beats the GU threshold at floor 2^88 for
   every O <= 10^12 — certified by the endpoint inequality
   57 O (O L3 + 1) 2^{-88} < ln2 at O = 10^12 (the left side is
   increasing in O), plus the s = 0 forcing hypothesis. Zero rows
   below O = 10^12 at 2^88, by inequality, not by scan.
5. The 2^32 census, exhaustively: exactly 271 GU survivors below
   O = 10^6 (every O decided by disjoint certified brackets).
6. (full only) The 2^40 census, exhaustively: exactly 107 survivors
   below O = 10^7, of which exactly 52 are multiples of q_13.
7. The 2^71 extremal rows, exactly: the minimal survivor
   O = 72,057,431,991 satisfies the survivor condition; the worked
   depth-taxed row O = 85,231,069,331 has gamma = 3.716e-11,
   E_nat = 49,856,979,455, E_min = 60,817,329,056, tax =
   10,960,349,601.
8. The per-O benchmark at O = 10^6: gamma in (0.4992, 0.4993); the
   unconditional per-O kill line sits between floors 2^22 and 2^23
   (kill at 2^23, no kill at 2^22).
9. Negative control with teeth: a planted fake constant
   L3 + 1/100 breaks the GU display on the harvest.

Exact integer/rational arithmetic only; no floats anywhere.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~7 s full (the O <= 10^7 census dominates), ~0.7 s --quick
(skips the 2^40 census, smaller harvest).
"""

from __future__ import annotations

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, v2
from tools.core.exactlog import log2_enclosure

arguments = evidence_parser(
    'Verify L377: tower/quantization/ledger lemmas and the GU display '
    'on real orbits, the SQ constant, the 2^88 zero census by certified '
    'inequality, and the 2^32/2^40 censuses exhaustively.'
).parse_args()
checker = Checker()

SEED_MAX = 2001 if arguments.quick else 6001
WINDOW_CAP = 200 if arguments.quick else 800

# certified constants -----------------------------------------------------
lo3, hi3 = log2_enclosure(3, 800)
ln2_lo = sum(Fraction(1, k * 2**k) for k in range(1, 121))
ln2_hi = ln2_lo + Fraction(1, 121 * 2**120)

S = 320
L3LO = (lo3.numerator << S) // lo3.denominator  # floor
L3HI = -((-hi3.numerator << S) // hi3.denominator)  # ceil
LN2LO = (ln2_lo.numerator << S) // ln2_lo.denominator
LN2HI = -((-ln2_hi.numerator << S) // ln2_hi.denominator)
ONE = 1 << S


def cf_digits(fr: Fraction, limit: int) -> list[int]:
    """Return up to limit continued-fraction partial quotients of fr."""
    out = []
    num, den = fr.numerator, fr.denominator
    while den and len(out) < limit:
        a, rem = divmod(num, den)
        out.append(a)
        num, den = den, rem
    return out


def ln1p_inv_bounds(x: int) -> tuple[Fraction, Fraction]:
    """Return certified (lo, hi) Fractions for ln(1 + 1/(x+1))."""
    u = Fraction(1, x + 1)
    return u - u * u / 2, u


def ceil_l3(o: int) -> int:
    """Return certified ceil(o * L3) (both bracket ends must agree)."""
    flo = (o * L3LO) >> S
    fhi = (o * L3HI) >> S
    if flo != fhi:
        raise RuntimeError(f'L3 bracket too wide at O = {o}')
    return flo + 1


def gamma_bounds(o: int, c: int) -> tuple[Fraction, Fraction]:
    """Return certified (lo, hi) Fractions for gamma(O) = c - O * L3."""
    return c - o * hi3, c - o * lo3


# 1. the fence prefix -----------------------------------------------------
cf_lo = cf_digits(lo3, 240)
cf_hi = cf_digits(hi3, 240)
prefix = 0
while prefix < min(len(cf_lo), len(cf_hi)) and cf_lo[prefix] == cf_hi[prefix]:
    prefix += 1
CF = cf_lo[: prefix - 1]
P = [0, 1]
Q = [1, 0]
for a in CF:
    P.append(a * P[-1] + P[-2])
    Q.append(a * Q[-1] + Q[-2])
q_k = Q[2:]
checker.check(
    'fence prefix: CF certified past index 217, max quotient 55 '
    'through 217, q_13 = 190537, q_217 > 10^100',
    len(CF) > 218 and max(CF[1:218]) == 55 and q_k[13] == 190537 and q_k[217] > 10**100,
)


# 2. tower / quantization / ledger / GU on real orbits --------------------
def window_walk(x0: int, x1: int) -> tuple[int, Fraction, int, list[int]]:
    """Return (O, P, x_min, first_parities) walking T from odd x0 to odd x1."""
    o = 0
    prod = Fraction(1)
    x_min = x0
    parities = []
    x = x0
    while x != x1:
        x_min = min(x_min, x)
        if len(parities) < 64:
            parities.append(x % 2)
        if x % 2 == 1:
            o += 1
            x = (3 * x + 1) // 2
        else:
            prod *= 1 + Fraction(1, x + 1)
            x = x // 2
    x_min = min(x_min, x1)
    return o, prod, x_min, parities


def anchor_stream(x: int, max_anchors: int) -> list[tuple[int, int, int, int]]:
    """Collect up to max_anchors odd-anchor tuples along the T-orbit of x."""
    out = []
    steps = 0
    u = x
    while u != 1 and len(out) < max_anchors:
        if u % 2 == 1:
            y = u + 1
            d = v2(y)
            out.append((y >> d, d, steps, u))
            u = (3 * u + 1) // 2
        else:
            u //= 2
        steps += 1
    return out


pairs = 0
tower_bad = quant_bad = ledger_bad = gu_bad = sq_bad = 0
slack_hist = {}
control_teeth = 0
for seed in range(3, SEED_MAX, 2):
    if pairs >= WINDOW_CAP:
        break
    stream = anchor_stream(seed, 250)
    seen = {}
    for m, d, steps, u in stream:
        if m in seen and pairs < WINDOW_CAP:
            d0, s0, u0 = seen[m]
            n_steps = steps - s0
            if n_steps > 4000:
                seen[m] = (d, steps, u)
                continue
            o_w, prod, x_min, parities = window_walk(u0, u)
            e_w = n_steps - o_w
            n_prime = n_steps + d - d0
            c = ceil_l3(o_w)
            s_val = n_prime - c
            pairs += 1
            # LEMMA TOWER: first d0 steps odd, O >= d0
            head = min(d0, len(parities))
            if any(p == 0 for p in parities[:head]) or o_w < d0:
                tower_bad += 1
            # LEMMA Q: s >= 0 and 2^{N'} = 3^O P exactly (the lattice)
            if s_val < 0 or 2**n_prime != 3**o_w * prod:
                quant_bad += 1
            slack_hist[s_val] = slack_hist.get(s_val, 0) + 1
            # ledger: E = (c - O) + s + (d_A - d_B), exact integers
            if e_w != (c - o_w) + s_val + (d0 - d):
                ledger_bad += 1
            # GU display, certified: ln2 (gamma + s) <= E ln(1+1/(x_min+1))
            g_lo, g_hi = gamma_bounds(o_w, c)
            l_lo, l_hi = ln1p_inv_bounds(x_min)
            if not ln2_hi * (g_hi + s_val) <= e_w * l_lo:
                gu_bad += 1
            # SQ bound, certified: x_min + 1 < 57 O (O ln3 - ln2)/ln2^2
            # + 1/ln2, i.e. (x_min + 1) < (57 O (O L3 - 1) + 1)/ln2
            if not (x_min + 1) * ln2_hi < 57 * o_w * (o_w * lo3 - 1) + 1:
                sq_bad += 1
            # negative control: fake constant L3 + 1/100
            fake = hi3 + Fraction(1, 100)
            c_f = o_w * fake
            g_f = c_f.__ceil__() - c_f
            if ln2_lo * g_f > e_w * l_hi:
                control_teeth += 1
        seen[m] = (d, steps, u)
checker.check(
    f'LEMMA TOWER on {pairs} harvested windows: first d_A steps odd, O >= d_A',
    pairs >= WINDOW_CAP and tower_bad == 0,
)
checker.check(
    'LEMMA Q: s >= 0 and the exact lattice identity '
    f"2^N' = 3^O P on all {pairs} windows",
    quant_bad == 0,
)
checker.check(
    f'depth ledger E = (c - O) + s + Dd exact on all {pairs} windows', ledger_bad == 0
)
majority0 = slack_hist.get(0, 0) > sum(slack_hist.values()) // 2
checker.check(
    f'GU display certified on all {pairs} windows; slack '
    f'histogram {dict(sorted(slack_hist.items()))} concentrated '
    'at s = 0',
    gu_bad == 0 and majority0 and all(k in (0, 1, 2) for k in slack_hist),
)
checker.check(f'SQ bound certified on all {pairs} windows', sq_bad == 0)
checker.check(
    'negative control: the fake constant L3 + 1/100 breaks the '
    'GU display on the harvest',
    control_teeth > 0,
)

# 3. the SQ constant and its coverage threshold ---------------------------
sq_lo = 57 * lo3 / ln2_hi
sq_hi = 57 * hi3 / ln2_lo
checker.check(
    'SQ constant 57 ln3/(ln2)^2 in (130.33, 130.35)',
    Fraction(13033, 100) < sq_lo and sq_hi < Fraction(13035, 100),
)


def sq_kills(o: int, f: int) -> bool:
    """Return whether SQ kills O at floor 2^f from the safe side.

    Checks (2^f + 1) * ln2_lo >= 57 O (O * hi3 - 1) + 1.
    """
    return (2**f + 1) * ln2_lo >= 57 * o * (o * hi3 - 1) + 1


O_STAR_71 = 4256284534
checker.check(
    'SQ threshold O*(71) = 4,256,284,534 (boundary flip; '
    '~2^{F/2}/11.4165), below the minimal 2^71 census row',
    sq_kills(O_STAR_71, 71)
    and not (
        (2**71 + 1) * ln2_hi >= 57 * (O_STAR_71 + 1) * ((O_STAR_71 + 1) * lo3 - 1) + 1
    )
    and O_STAR_71 < 72057431991,
)

# 4. the 2^88 zero census as a theorem ------------------------------------
O_MAX = 10**12
l88_hi = Fraction(1, 2**88)  # ln(1 + 1/(2^88+1)) < 2^-88
forcing = ln2_lo > (O_MAX * hi3 + 1) * l88_hi
endpoint = 57 * O_MAX * (O_MAX * hi3 + 1) * l88_hi < ln2_lo
checker.check(
    '2^88 zero census: s = 0 forcing and the fence-floor '
    'endpoint inequality 57 O (O L3 + 1) 2^-88 < ln2 at '
    'O = 10^12 (increasing in O; kill extends past 1.5e12)',
    forcing
    and endpoint
    and not (57 * 2 * O_MAX * (2 * O_MAX * lo3 + 1) * l88_hi < ln2_hi),
)


# 5./6. the 2^32 and 2^40 censuses, exhaustively --------------------------
def census(floor_x: int, o_max: int, step_label: str) -> list[int]:
    """Return GU survivors below o_max at floor 2^floor_x via certified brackets.

    Every O is decided by disjoint certified brackets (loud failure otherwise);
    certifies the s = 0 forcing hypothesis over the whole table first.
    """
    l_lo, l_hi = ln1p_inv_bounds(2**floor_x)
    # scaled integer bounds for the threshold comparison
    llo_i = (l_lo.numerator << (2 * S)) // l_lo.denominator
    lhi_i = -((-l_hi.numerator << (2 * S)) // l_hi.denominator)
    # s = 0 forcing ln2 > (O L3 + 1) ln(1 + 1/(2^F + 1)) for every
    # O <= o_max: the right side is increasing in O, so o_max decides
    if not ((o_max * L3HI + (1 << S)) * lhi_i < (LN2LO << (2 * S))):
        raise RuntimeError(f's = 0 forcing fails at {step_label}')
    survivors = []
    for o in range(1, o_max + 1):
        flo = (o * L3LO) >> S
        c = flo + 1
        g_lo_i = (c << S) - o * L3HI  # gamma lo, scaled 2^S
        g_hi_i = (c << S) - o * L3LO
        # survivor iff gamma ln2 <= (c-1) L; certified either way
        lhs_hi = g_hi_i * LN2HI  # scale 2^{2S}
        lhs_lo = g_lo_i * LN2LO
        rhs_lo = (c - 1) * llo_i  # scale 2^{2S}
        rhs_hi = (c - 1) * lhi_i
        if lhs_hi <= rhs_lo:
            survivors.append(o)
        elif lhs_lo > rhs_hi:
            continue
        else:
            raise AssertionError(f'undecided O = {o} at {step_label}')
    return survivors


sv32 = census(32, 10**6, 'F=32')
checker.check(
    '2^32 census: s = 0 forcing over the table, exactly 271 GU '
    'survivors below O = 10^6',
    len(sv32) == 271,
)
if not arguments.quick:
    sv40 = census(40, 10**7, 'F=40')
    mult13 = [o for o in sv40 if o % 190537 == 0]
    checker.check(
        '2^40 census: s = 0 forcing over the table, exactly 107 '
        'survivors below O = 10^7, 52 multiples of q_13 = 190537',
        len(sv40) == 107 and len(mult13) == 52,
    )


# 7. the 2^71 extremal rows -----------------------------------------------
def survivor_at(o: int, floor_x: int) -> tuple[bool, int, tuple[Fraction, Fraction]]:
    """Decide whether O is a GU survivor at floor 2^floor_x by exact brackets."""
    c = ceil_l3(o)
    g_lo, g_hi = gamma_bounds(o, c)
    l_lo, l_hi = ln1p_inv_bounds(2**floor_x)
    if ln2_hi * g_hi <= (c - 1) * l_lo:
        return True, c, (g_lo, g_hi)
    if ln2_lo * g_lo > (c - 1) * l_hi:
        return False, c, (g_lo, g_hi)
    raise AssertionError(f'undecided O = {o}')


min_row, _, _ = survivor_at(72057431991, 71)
worked, c_w, (gw_lo, gw_hi) = survivor_at(85231069331, 71)
e_nat = c_w - 85231069331
l71_lo, l71_hi = ln1p_inv_bounds(2**71)
emin_lo = -(
    (-(gw_lo * ln2_lo).numerator * l71_hi.denominator)
    // ((gw_lo * ln2_lo).denominator * l71_hi.numerator)
)
emin_hi = -(
    (-(gw_hi * ln2_hi).numerator * l71_lo.denominator)
    // ((gw_hi * ln2_hi).denominator * l71_lo.numerator)
)
gamma_box = Fraction(3715, 10**14) < gw_lo and gw_hi < Fraction(3717, 10**14)
checker.check(
    '2^71 extremal rows: min survivor O = 72,057,431,991 '
    'confirmed; worked row O = 85,231,069,331 has gamma = '
    '3.716e-11, E_nat = 49,856,979,455, E_min = 60,817,329,056, '
    'tax = 10,960,349,601',
    min_row
    and worked
    and gamma_box
    and e_nat == 49856979455
    and emin_lo == emin_hi == 60817329056
    and emin_lo - e_nat == 10960349601,
)

# 8. the per-O benchmark at O = 10^6 --------------------------------------
c6 = ceil_l3(10**6)
g6_lo, g6_hi = gamma_bounds(10**6, c6)
kill23 = ln2_lo * g6_lo > (c6 - 1) * ln1p_inv_bounds(2**23)[1]
live22 = ln2_hi * g6_hi <= (c6 - 1) * ln1p_inv_bounds(2**22)[0]
checker.check(
    'per-O benchmark: gamma(10^6) in (0.4992, 0.4993); kill at '
    'floor 2^23, no kill at 2^22',
    Fraction(4992, 10**4) < g6_lo
    and g6_hi < Fraction(4993, 10**4)
    and kill23
    and live22,
)

sys.exit(checker.finish())
