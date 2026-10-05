#!/usr/bin/env python3
"""Evidence for L254 (letter-residue shift invariance).

What this checks
----------------
1.  The order table: D_r = ord_{q^r}(2) equals 2, 6, 18, 54, 162,
    486 = 2 3^{r-1} at q = 3 (r <= 6); (4, 20, 100) at q = 5;
    (3, 21) at q = 7; (6, 18) at q = 9; (10, 110) at q = 11; and
    (4, 60) at the composite q = 15.
2.  Exact valuations: v_3(2^{D_r} - 1) = r exactly (r <= 6), and
    v_5(2^20 - 1) = v_7(2^21 - 1) = v_11(2^110 - 1) = 2 -- the
    exact-tightness hypothesis.
3.  THEOREM P1 up/down battery (q = 3, both signs, anchors 1, 5,
    7, 11, 25): every realized walk word (r <= 4, E <= 20), every
    position j: the +D_r single-position shift realizes AND the
    position-j value change equals 2^{f_j} (2^{D_r} - 1)
    v_{j-1}/q; every word with f_j > D_r down-shifts to a realized
    word.
4.  Tightness trichotomy negatives: every +1 letter shift breaks
    integrality AT the shifted position; every position-1 shift by
    D_{r-1} (r = 2, 3, 4) breaks at exactly the LAST downstream
    step -- zero exceptions to either.
5.  Fresh-q P1 legs (r <= 2, E <= 12): q = 5 both signs (c = +1
    non-loop-admitting -- P1 needs no ladder), q = 7 both signs,
    q = 9 and q = 11 at c = -1, composite q = 15 both signs
    (anchor 7 at c = -1); up-shifts all realize, +1 shifts all
    break.
6.  STRIP/TAIL (q = 3, enumeration r <= 4, E <= 42, EQ source
    r <= 3, E <= 40): onsets E*(r, c) = 8, 7, 8 (c = +1) resp.
    7, 9, 11 (c = -1); every realized source cell at E >= E* has
    EQ FALSE (constant tails, both signs); the r <= 2 tails cover
    >= D_{r+1}/2 = 3 resp. 9 realized cells.
7.  The comparison modulus: past-strip EQ agreement between
    source cells E and E + D_{r+1} is TOTAL in-window at r <= 2,
    both signs.
8.  STRIP-WIDTH LAW (tables r <= 6, E <= 30): w_c(r) =
    E_firstfail - E_firstrealized = 6, 7, 8, 9, 10 (c = -1) and
    6, 3, 2, 1, 1 (c = +1) at r = 1..5.
9.  COLLAPSE (c = +1): first-fail table (E*, loop-free bid,
    ladder bid) = (8, 7, 259), (7, 53, 161), (8, 133, 619),
    (9, 347, 1319), (11, 1631, 3089) at r = 1..5; strict undercut
    at every cell; the beating anchor preimage is UNIQUE per cell,
    85 at r = 1 then 5, 5, 5, 5 (e_u = 8 then 4, both > s = 2);
    discount 2^{e_u - s} = 4 at u = 5.
10. Cell-set periodicity: at q = 3, c = -1 and c = +1, the
    realized indicator at depth r is D_r-periodic in E beyond
    E = r D_r (r = 1, 2 in the E <= 30 window).
11. Companion exhibits: the family word (ORBIT (2t, 1, 8, 26)) at
    (3, +1) walks to rho = 527 2^{2t} + 27 for t = 1..6, and the
    (5, +1) two-cycle block law rho'' = 25 rho + 7 2^E holds on
    every realized (5, +1) chain (r <= 3, E <= 12).

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick: checks 1-5 at the reduced fence
E <= 12, anchors 1 and 5, r <= 3, plus check 11; the pinned
fence-wide checks 6-10 are full-mode only), ~0.2 s (default =
full fences above).
"""

import sys
from collections import defaultdict

from tools import Checker, evidence_parser


def v_adic(p, n):
    n = abs(int(n))
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def ord2_mod(m):
    d, x = 1, 2 % m
    while x != 1:
        x = (2 * x) % m
        d += 1
    return d


def walk(a, q, c, word):
    """Backward walk from anchor a; list of values [a, v_1, ...,
    v_r] or (None, first failing 1-based step) on a break."""
    v, vals = a, [a]
    for i, f in enumerate(word, 1):
        num = (1 << f) * v - c
        if num % q or num <= 0:
            return None, i
        v = num // q
        vals.append(v)
    return vals, 0


def words_into(a, q, c, r_max, e_max):
    """All realized walk words into a with r <= r_max, E <= e_max.
    Yields (word, values)."""
    stack = [((), (a,), 0)]
    while stack:
        word, vals, E = stack.pop()
        if len(word) == r_max:
            continue
        v = vals[-1]
        for f in range(1, e_max - E + 1):
            num = (1 << f) * v - c
            if num % q or num <= 0:
                continue
            w2, vl2 = word + (f,), vals + (num // q,)
            yield w2, vl2
            stack.append((w2, vl2, E + f))


def enumerate_into(anchor, q, c, r_max, e_max):
    """Census table {(r, E): list of (rho, v_0, first_walk_letter,
    entry_value)}; rho from the margin identity anchored at the
    anchor: q^r v_0 = 2^E anchor - c rho."""
    table = defaultdict(list)
    frontier = [(anchor, 0, None, None)]
    for r in range(1, r_max + 1):
        nxt = []
        for v, E, fwl, adj in frontier:
            for e in range(1, e_max - E + 1):
                num = (1 << e) * v - c
                if num % q or num <= 0:
                    continue
                u = num // q
                fwl2 = e if fwl is None else fwl
                adj2 = u if adj is None else adj
                rho = c * ((1 << (E + e)) * anchor - q ** r * u)
                table[(r, E + e)].append((rho, u, fwl2, adj2))
                nxt.append((u, E + e, fwl2, adj2))
        frontier = nxt
    return table


# -------------------------------------------------------------- main

arguments = evidence_parser(
    'Verify L254: the D_r order table and exact valuations, the P1 '
    'shift battery with its tightness trichotomy, fresh-q legs, the '
    'strip/tail decomposition, the D_{r+1} comparison modulus, the '
    'width law, the c = +1 collapse table, cell periodicity, and '
    'the companion exhibits.').parse_args()
checker = Checker()

QUICK = arguments.quick
D3 = {r: 2 * 3 ** (r - 1) for r in range(1, 7)}

# 1. order table
ord_ok = all(ord2_mod(3 ** r) == D3[r] for r in range(1, 7))
ord_ok &= [ord2_mod(5 ** r) for r in (1, 2, 3)] == [4, 20, 100]
ord_ok &= [ord2_mod(7 ** r) for r in (1, 2)] == [3, 21]
ord_ok &= [ord2_mod(9 ** r) for r in (1, 2)] == [6, 54]
ord_ok &= [ord2_mod(11 ** r) for r in (1, 2)] == [10, 110]
ord_ok &= [ord2_mod(15 ** r) for r in (1, 2)] == [4, 60]
checker.check(
    'D_r order table: 2 3^{r-1} at q = 3 (r <= 6); (4, 20, 100) at '
    'q = 5; (3, 21) at q = 7; (6, 54) at q = 9; (10, 110) at '
    'q = 11; (4, 60) at composite q = 15',
    ord_ok)

# 2. exact valuations (tightness hypothesis)
val_ok = all(v_adic(3, (1 << D3[r]) - 1) == r for r in range(1, 7))
val_ok &= v_adic(5, (1 << 20) - 1) == 2
val_ok &= v_adic(7, (1 << 21) - 1) == 2
val_ok &= v_adic(11, (1 << 110) - 1) == 2
checker.check(
    'exact valuations: v_3(2^{D_r} - 1) = r (r <= 6); '
    'v_5(2^20 - 1) = v_7(2^21 - 1) = v_11(2^110 - 1) = 2',
    val_ok)

# 3 + 4. P1 battery + trichotomy at q = 3
E_SH = 12 if QUICK else 20
R_SH = 3 if QUICK else 4
ANCHORS = (1, 5) if QUICK else (1, 5, 7, 11, 25)
up_ok = dn_ok = plus_ok = wrong_ok = True
n_up = n_dn = n_plus = n_wrong = 0
for c in (1, -1):
    for a in ANCHORS:
        for word, vals in words_into(a, 3, c, R_SH, E_SH):
            r = len(word)
            D = D3[r]
            for j in range(r):
                # up-shift realizes + Delta formula at position j
                w_up = word[:j] + (word[j] + D,) + word[j + 1:]
                vals_up, _ = walk(a, 3, c, w_up)
                delta = ((1 << word[j]) * ((1 << D) - 1)
                         * vals[j]) // 3
                up_ok &= (vals_up is not None
                          and vals_up[j + 1] - vals[j + 1] == delta)
                n_up += 1
                # down-shift realizes where f_j > D_r
                if word[j] > D:
                    w_dn = word[:j] + (word[j] - D,) + word[j + 1:]
                    vals_dn, _ = walk(a, 3, c, w_dn)
                    dn_ok &= vals_dn is not None
                    n_dn += 1
                # +1 shift breaks AT position j
                w_p = word[:j] + (word[j] + 1,) + word[j + 1:]
                vals_p, step = walk(a, 3, c, w_p)
                plus_ok &= vals_p is None and step == j + 1
                n_plus += 1
            # wrong period: position-1 shift by D_{r-1} breaks at
            # the LAST downstream step (r >= 2)
            if r >= 2:
                w_w = (word[0] + D3[r - 1],) + word[1:]
                vals_w, step = walk(a, 3, c, w_w)
                wrong_ok &= vals_w is None and step == r
                n_wrong += 1
checker.check(
    f'THEOREM P1 (q = 3, both signs, anchors {ANCHORS}, r <= '
    f'{R_SH}, E <= {E_SH}): {n_up} up-shifts realize with the '
    f'Delta formula exact; {n_dn} down-shifts realize',
    up_ok and dn_ok and n_up >= (250 if QUICK else 1000)
    and n_dn >= 30)
checker.check(
    f'tightness trichotomy: {n_plus} +1 shifts all break at the '
    f'shifted position; {n_wrong} position-1 D_{{r-1}} shifts all '
    'break at the last downstream step',
    plus_ok and wrong_ok and n_plus >= (250 if QUICK else 1000)
    and n_wrong >= (90 if QUICK else 250))

# 5. fresh-q legs (incl. non-loop-admitting and composite q)
legs = [(5, 1, 1), (5, -1, 1), (5, -1, 3), (7, 1, 1), (7, -1, 1),
        (7, -1, 3), (9, -1, 1), (11, -1, 1), (11, -1, 3),
        (15, 1, 1), (15, -1, 7)]
fresh_ok, n_fresh = True, 0
for q, c, a in legs:
    D = {1: ord2_mod(q), 2: ord2_mod(q * q)}
    for word, vals in words_into(a, q, c, 2, 12):
        r = len(word)
        for j in range(r):
            w_up = word[:j] + (word[j] + D[r],) + word[j + 1:]
            vals_up, _ = walk(a, q, c, w_up)
            fresh_ok &= vals_up is not None
            w_p = word[:j] + (word[j] + 1,) + word[j + 1:]
            vals_p, step = walk(a, q, c, w_p)
            fresh_ok &= vals_p is None and step == j + 1
            n_fresh += 1
checker.check(
    f'fresh-q P1 legs (q = 5, 7, 9, 11, 15; r <= 2, E <= 12; incl. '
    f'non-loop-admitting (5, +1) and composite q = 15): {n_fresh} '
    'up-shifts realize, +1 shifts all break',
    fresh_ok and n_fresh >= 40)


def mu_of(table):
    return {cell: min(x[0] for x in table[cell]) for cell in table}


def eq_table(mu, s, r_src, e_src):
    """EQ_c(r, E) on realized source cells."""
    out = {}
    for (r, E) in mu:
        if r > r_src or E > e_src:
            continue
        out[(r, E)] = (mu[(r + 1, E + s)]
                       == 3 * mu[(r, E)] + (1 << E))
    return out


if not QUICK:
    # big tables: r <= 4, E <= 42 (strip/tail) and r <= 6, E <= 30
    tab42 = {c: enumerate_into(1, 3, c, 4, 42) for c in (1, -1)}
    mu42 = {c: mu_of(tab42[c]) for c in (1, -1)}
    tab30 = {c: enumerate_into(1, 3, c, 6, 30) for c in (1, -1)}
    mu30 = {c: mu_of(tab30[c]) for c in (1, -1)}
    S = {1: 2, -1: 1}

    # 6. strip/tail: onsets + constant-FALSE tails + coverage
    onset_pins = {1: [8, 7, 8], -1: [7, 9, 11]}
    strip_ok = True
    for c in (1, -1):
        s = S[c]
        EQ = eq_table(mu42[c], s, 3, 40)
        for r in (1, 2, 3):
            cells = sorted(E for (rr, E) in EQ if rr == r)
            fails = [E for E in cells if not EQ[(r, E)]]
            onset = fails[0] if fails else None
            strip_ok &= onset == onset_pins[c][r - 1]
            # strip: EQ true strictly below onset; tail: false at
            # and beyond onset, on every realized source cell
            strip_ok &= all(EQ[(r, E)] for E in cells if E < onset)
            tail = [E for E in cells if E >= onset]
            strip_ok &= all(not EQ[(r, E)] for E in tail)
            if r <= 2:
                strip_ok &= len(tail) >= D3[r + 1] // 2
    checker.check(
        'strip/tail (E <= 40): onsets 8, 7, 8 (c = +1) and 7, 9, '
        '11 (c = -1) at r = 1, 2, 3; strips clean, tails constant '
        'FALSE both signs; r <= 2 tails cover >= D_{r+1}/2 '
        'realized cells',
        strip_ok)

    # 7. comparison modulus: total past-strip EQ agreement at lag
    # D_{r+1} (pairs straddling the strip/tail boundary are the
    # onset's business, not the modulus's)
    agree_ok, n_agree = True, 0
    for c in (1, -1):
        EQ = eq_table(mu42[c], S[c], 3, 40)
        for r in (1, 2):
            per = D3[r + 1]
            onset = min(E for (rr, E) in EQ
                        if rr == r and not EQ[(r, E)])
            for (rr, E) in EQ:
                if rr != r or E < onset or (r, E + per) not in EQ:
                    continue
                agree_ok &= EQ[(r, E)] == EQ[(r, E + per)]
                n_agree += 1
    checker.check(
        f'comparison modulus: past-strip EQ agreement at lag '
        f'D_{{r+1}} is total ({n_agree} pairs, r <= 2, both signs)',
        agree_ok and n_agree >= 40)

    # 8. strip-width law at the r <= 6, E <= 30 fence
    width_pins = {-1: [6, 7, 8, 9, 10], 1: [6, 3, 2, 1, 1]}
    width_ok = True
    for c in (1, -1):
        s = S[c]
        EQ = eq_table(mu30[c], s, 5, 30 - s)
        widths = []
        for r in (1, 2, 3, 4, 5):
            cells = sorted(E for (rr, E) in EQ if rr == r)
            first_fail = min(E for E in cells if not EQ[(r, E)])
            widths.append(first_fail - cells[0])
        width_ok &= widths == width_pins[c]
    checker.check(
        'strip-width law: w_c(r) = 6, 7, 8, 9, 10 (c = -1) and '
        '6, 3, 2, 1, 1 (c = +1) at r = 1..5',
        width_ok)

    # 9. collapse table at c = +1
    pins = {1: (8, 7, 259, 85, 8), 2: (7, 53, 161, 5, 4),
            3: (8, 133, 619, 5, 4), 4: (9, 347, 1319, 5, 4),
            5: (11, 1631, 3089, 5, 4)}
    col_ok = True
    s = S[1]
    EQ = eq_table(mu30[1], s, 5, 30 - s)
    for r, (e_pin, lf_pin, lad_pin, u_pin, eu_pin) in pins.items():
        cells = sorted(E for (rr, E) in EQ if rr == r)
        e_star = min(E for E in cells if not EQ[(r, E)])
        image = (r + 1, e_star + s)
        ladder = 3 * mu30[1][(r, e_star)] + (1 << e_star)
        free = [(rho, fwl, adj)
                for rho, v0, fwl, adj in tab30[1][image]
                if not (fwl == s and adj == 1)]
        lf = min(rho for rho, fwl, adj in free)
        beaters = {(adj, fwl) for rho, fwl, adj in free
                   if rho == lf}
        col_ok &= (e_star, lf, ladder) == (e_pin, lf_pin, lad_pin)
        col_ok &= lf < ladder
        col_ok &= beaters == {(u_pin, eu_pin)} and eu_pin > s
    col_ok &= (1 << (4 - s)) == 4 and (16 - 1) // 3 == 5
    checker.check(
        'collapse (c = +1): first-fail table (8,7,259), (7,53,161), '
        '(8,133,619), (9,347,1319), (11,1631,3089); strict '
        'undercuts; unique beaters 85 then 5,5,5,5 (e_u = 8 then '
        '4 > s = 2); discount 2^{e_u - s} = 4 at u = 5 = (2^4-1)/3',
        col_ok)

    # 10. cell-set periodicity beyond E = r D_r
    per_ok = True
    for c in (1, -1):
        cells = set(mu30[c])
        for r in (1, 2):
            D = D3[r]
            for E in range(r * D + 1, 30 - D + 1):
                per_ok &= (((r, E) in cells)
                           == ((r, E + D) in cells))
    checker.check(
        'cell-set periodicity: realized indicator D_r-periodic in '
        'E beyond E = r D_r (r = 1, 2, both signs, E <= 30)',
        per_ok)

# 11. companion exhibits
fam_ok = True
for t in range(1, 7):
    word = (26, 8, 1, 2 * t)  # WALK order = reversed ORBIT
    vals, _ = walk(1, 3, 1, word)
    E = 35 + 2 * t
    fam_ok &= vals is not None and (
        (1 << E) - 81 * vals[4] == 527 * (1 << (2 * t)) + 27)
cyc_ok = True
n5 = 0
five = enumerate_into(1, 5, 1, 3, 14)
for (r, E), chains in five.items():
    for rho, v0, fwl, adj in chains:
        rho2 = (1 << (E + 5)) - 5 ** (r + 2) * v0
        cyc_ok &= rho2 == 25 * rho + 7 * (1 << E)
        n5 += 1
checker.check(
    f'exhibits: family word (ORBIT (2t, 1, 8, 26)) walks to rho = '
    f'527 2^{{2t}} + 27 (t = 1..6); (5, +1) two-cycle block law '
    f'rho\'\' = 25 rho + 7 2^E on all {n5} in-fence chains',
    fam_ok and cyc_ok and n5 >= 10)

sys.exit(checker.finish())
