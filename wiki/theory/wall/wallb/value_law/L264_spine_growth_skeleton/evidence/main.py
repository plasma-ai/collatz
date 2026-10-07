#!/usr/bin/env python3
"""Evidence for L264 (spine-growth skeleton).

What this checks
----------------
1.  Rung censuses: at q = 3 the non-leaf anchor preimages of 1
    are (5, 4), (85, 8), (341, 10), (5461, 14), (21845, 16) at
    c = +1 (leaves 21, 1365 excluded) and (11, 5), (43, 7),
    (683, 11), (2731, 13), (43691, 17), (174763, 19) at c = -1
    (leaves 3, 171 excluded); cutoff soundness: the next omitted
    preimages are the leaf 87381 (f = 18) then the rung at
    e_u = 20 (c = +1), resp. the leaf 699051 (f = 21) then the
    rung at e_u = 23 (c = -1), both above every in-window
    frontier value F.
2.  B spot values by hand (B_5(1) = 1, B_5(2) = 5, B_11(1) = 2,
    B_43(1) = 1) and every argmin word replays realized from its
    anchor.
3.  Two-path B agreement: DFS from u equals the INTO-1 table
    restricted to first walk letter e_u on every doubly-windowed
    cell (the prepend bijection).
4.  THE FRONTIER LAW: E_fail(r) = min_u [e_u + B~_u(r)] - s at
    every (sign, r) pair in-window, with the achiever pins
    (c = +1: 85 then 5 x6; c = -1: 43, 43, 11, {11, 43}, 11, 11,
    11) and the slack pins (6, 3, 2, 1, 1, 2, 2 resp. 6, 7, 8, 9,
    10, 11, 11).
5.  Strict undercut at every frontier cell: the image-cell census
    minimum is strictly below the ladder value.
6.  The r = 4, c = -1 ENTRY TIE: budgets 5 + 9 = 7 + 7 = 14, the
    achiever set is exactly {11, 43}, 43 wins on image-cell value
    383 < 869 with 383 = mu(5, 14); c = +1 achiever sets are all
    singletons.
7.  MONOTONE FLOOR: B_u(r + 1) >= B_u(r) + 1 on every
    doubly-defined cell, with the constructive leg (the argmin
    prefix replays realized within budget B_u(r)).
8.  P1 BOX COROLLARY exercised: every argmin word is box-minimal
    (letters in [1, D_r]) AND an up-shifted witness (letter
    + D_r) replays realized and reduces back to the argmin.
9.  Window stability: B values identical at the full and the
    10-smaller letter window on every doubly-windowed cell
    (a consistency check: the enumeration caps the total budget
    at the window, so every tabulated B is exact at every r).
10. MECHANISM PROBE (honest negative): the increment tables are
    exactly dB_5 = 4, 1, 1, 2, 3, 2 (c = +1), dB_11 = 4, 1, 2, 2,
    2, 1 and dB_43 = 2, 3, 1, 3, 2, 2 (c = -1) -- non-constant,
    all increments across all rungs in {1, 2, 3, 4}.
11. PARITY-VOID CELL: at c = -1 every INTO-11 letter is even,
    every realized rank-1 INTO-1 budget is odd, so B~_11(1) is
    void while B_11(1) = 2 exists.
12. Fresh-q refusal: (5, +1) is non-loop-admitting (no loop
    letter), the EQ frame is inapplicable, and the rung census is
    still exact ((3, 4), (51, 8), (819, 12); 51 = 3 x 17 KEPT).
13. Fresh-q law: at (5, -1) the frontier law holds on every
    testable cell r <= 3; at E <= 22 the r = 1 cell is
    window-skipped (no EQ failure, no ladder-defined spine
    in-window) and widening to E <= 24 exposes it -- the law
    holds at the exposed cell.
14. Negative control: a corrupted frontier F - 1 violates the law
    at (3, +1), r = 2 -- the law leg can fail.

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick: the whole battery at the reduced fence
r <= 5, E_WIN = 28, E_HI = 26 -- 10 law cells, tie cell and
parity-void cell included, dB pins as prefixes), ~0.2 s (default
= full fences r <= 7, E_WIN = 34, E_HI = 30, all 14 law cells,
full dB pins, plus the wider (5, -1) window leg).
"""

import sys

from tools import Checker, evidence_parser


def v2(n):
    n = abs(int(n))
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def ord2_mod(m):
    d, x = 1, 2 % m
    while x != 1:
        x = (2 * x) % m
        d += 1
    return d


def loop_letter(q, c):
    m = q + c
    return v2(m) if m == (1 << v2(m)) else None


def rungs(q, c, f_max):
    """Non-leaf anchor preimages of 1: [(u, e_u)] with
    q u + c = 2^{e_u}, u odd != 1, q not dividing u."""
    out = []
    for f in range(1, f_max + 1):
        num = (1 << f) - c
        if num % q:
            continue
        u = num // q
        if u == 1 or u % 2 == 0 or u % q == 0:
            continue
        out.append((u, f))
    return out


def walk(a, q, c, word):
    """Replay a walk word from anchor a; return the value list or
    None on a break."""
    v, vals = a, [a]
    for f in word:
        num = (1 << f) * v - c
        if num <= 0 or num % q:
            return None
        v = num // q
        if v % 2 == 0:
            return None
        vals.append(v)
    return vals


def spine_tables(q, c, u, e_u, r_max, e_max, mu, s):
    """One DFS from anchor u collecting, per depth r: B (min E),
    the argmin word, B~ (min E over ladder-defined words: base
    cell (r, e_u + E - s) realized INTO-1), and the min composed
    image rho among ladder-defined words at E = B~. mu/s may be
    None (non-loop-admitting): B~ legs skipped."""
    B, W, BT, RHO = {}, {}, {}, {}
    stack = [(u, 0, 0, ())]
    while stack:
        v, r, E, w = stack.pop()
        if r >= r_max:
            continue
        for f in range(1, e_max - E + 1):
            num = (1 << f) * v - c
            if num <= 0 or num % q:
                continue
            nv = num // q
            if nv % 2 == 0:
                continue
            r2, E2, w2 = r + 1, E + f, w + (f,)
            if r2 not in B or E2 < B[r2]:
                B[r2], W[r2] = E2, w2
            if mu is not None and (r2, e_u + E2 - s) in mu:
                img = c * ((1 << (e_u + E2)) - q ** (r2 + 1) * nv)
                if r2 not in BT or E2 < BT[r2]:
                    BT[r2], RHO[r2] = E2, img
                elif E2 == BT[r2] and img < RHO[r2]:
                    RHO[r2] = img
            stack.append((nv, r2, E2, w2))
    return B, W, BT, RHO


def into1_mu(q, c, r_max, e_max):
    """INTO-1 census minima {(r, E): mu} and per-(r, first-letter)
    budget minima {(r, f_1): min E} (the prepend-bijection side)."""
    mu, byfl = {}, {}
    stack = [(1, 0, 0, 0, None)]
    while stack:
        v, r, E, rho, f1 = stack.pop()
        if r >= r_max:
            continue
        for f in range(1, e_max - E + 1):
            num = (1 << f) * v - c
            if num <= 0 or num % q:
                continue
            nv = num // q
            if nv % 2 == 0:
                continue
            r2, E2 = r + 1, E + f
            nrho = q ** r + (1 << f) * rho
            nf1 = f if f1 is None else f1
            if (r2, E2) not in mu or nrho < mu[(r2, E2)]:
                mu[(r2, E2)] = nrho
            if (r2, nf1) not in byfl or E2 < byfl[(r2, nf1)]:
                byfl[(r2, nf1)] = E2
            stack.append((nv, r2, E2, nrho, nf1))
    return mu, byfl


def eq_fail_and_first(q, mu, c, s, r, e_hi):
    """(E_fail, E_firstrealized) at depth r from the census
    minima: EQ(r, E) iff mu(r+1, E+s) = q mu(r, E) + 2^E."""
    cells = sorted(E for (rr, E) in mu if rr == r and E <= e_hi)
    first = cells[0] if cells else None
    for E in cells:
        if mu.get((r + 1, E + s)) != q * mu[(r, E)] + (1 << E):
            return E, first
    return None, first


# -------------------------------------------------------------- main

arguments = evidence_parser(
    'Verify L264: rung censuses with cutoff soundness, two-path B '
    'agreement, the frontier law with achiever/slack pins and '
    'strict undercuts, the entry tie, the monotone floor, the P1 '
    'box corollary, window stability, the increment tables, the '
    'parity-void cell, fresh-q legs, and the negative control.'
).parse_args()
checker = Checker()

QUICK = arguments.quick
R_MAX = 5 if QUICK else 7
E_WIN = 28 if QUICK else 34
E_HI = 26 if QUICK else 30

# 1. rung censuses + cutoff soundness
R3 = {1: rungs(3, 1, 16), -1: rungs(3, -1, 19)}
leaf_p = [(1 << f) // 3 for f in (6, 12)]  # (2^f - 1)/3 rounds down
leaf_ok = (leaf_p == [21, 1365]
           and all(u % 3 == 0 for u in leaf_p)
           and [((1 << f) + 1) // 3 for f in (3, 9)] == [3, 171]
           and all((((1 << f) + 1) // 3) % 3 == 0 for f in (3, 9)))
next_p = ((1 << 18) - 1) // 3, ((1 << 20) - 1) // 3
next_n = ((1 << 21) + 1) // 3, ((1 << 23) + 1) // 3
cut_ok = (next_p[0] % 3 == 0 and next_p[1] % 3 != 0
          and next_p[1] % 2 == 1
          and next_n[0] % 3 == 0 and next_n[1] % 3 != 0
          and next_n[1] % 2 == 1)
checker.check(
    'rung censuses at q = 3: (5, 4), (85, 8), (341, 10), '
    '(5461, 14), (21845, 16) at c = +1 and (11, 5), (43, 7), '
    '(683, 11), (2731, 13), (43691, 17), (174763, 19) at c = -1; '
    'leaves 21, 1365 resp. 3, 171 are 3-divisible; next omitted '
    'preimages are a leaf then a rung at e_u = 20 resp. 23',
    R3[1] == [(5, 4), (85, 8), (341, 10), (5461, 14), (21845, 16)]
    and R3[-1] == [(11, 5), (43, 7), (683, 11), (2731, 13),
                   (43691, 17), (174763, 19)]
    and leaf_ok and cut_ok)

# INTO-1 tables (rank R_MAX + 1 for the EQ side of the law)
MU, BYFL = {}, {}
for c in (1, -1):
    MU[c], BYFL[c] = into1_mu(3, c, R_MAX + 1, E_HI)
S = {1: 2, -1: 1}

# spine tables, one DFS per (c, u)
T = {}
for c in (1, -1):
    for u, f in R3[c]:
        T[(c, u)] = spine_tables(3, c, u, f, R_MAX, E_WIN,
                                 MU[c], S[c])

# 2. spot values + argmin replays
sp_ok = (T[(1, 5)][0].get(1) == 1 and T[(1, 5)][0].get(2) == 5
         and T[(-1, 11)][0].get(1) == 2
         and T[(-1, 43)][0].get(1) == 1)
rp_ok = all(walk(u, 3, c, w) is not None
            for (c, u), (B, W, BT, RHO) in T.items()
            for w in W.values())
checker.check(
    'B spot values by hand (B_5(1) = 1, B_5(2) = 5, B_11(1) = 2, '
    'B_43(1) = 1) and every argmin word replays realized',
    sp_ok and rp_ok)

# 3. two-path B agreement (prepend bijection)
two_ok, n_two = True, 0
for c in (1, -1):
    for u, f in R3[c]:
        B = T[(c, u)][0]
        for r in range(1, R_MAX + 1):
            other = BYFL[c].get((r + 1, f))
            if r in B and other is not None:
                n_two += 1
                two_ok &= B[r] == other - f
checker.check(
    f'two-path B agreement on {n_two} doubly-windowed cells (DFS '
    'from u vs INTO-1 table restricted to first walk letter e_u)',
    two_ok and n_two >= (30 if QUICK else 40))

# 4. the frontier law + achiever and slack pins
ACH_PIN = {1: [{85}] + [{5}] * 6, -1: [{43}, {43}, {11}, {11, 43},
                                       {11}, {11}, {11}]}
SLACK_PIN = {1: [6, 3, 2, 1, 1, 2, 2], -1: [6, 7, 8, 9, 10, 11, 11]}
law_ok, pin_ok, n_law = True, True, 0
FRONT = {}
for c in (1, -1):
    s = S[c]
    FRONT[c] = []
    for r in range(1, R_MAX + 1):
        bids = {u: f + T[(c, u)][2][r]
                for u, f in R3[c] if r in T[(c, u)][2]}
        F = min(bids.values()) if bids else None
        ach = {u for u, b in bids.items() if b == F}
        ef, first = eq_fail_and_first(3, MU[c], c, s, r, E_HI - s)
        FRONT[c].append((r, ef, F, ach))
        n_law += 1
        law_ok &= ef is not None and F is not None and F - s == ef
        pin_ok &= (ach == ACH_PIN[c][r - 1]
                   and ef is not None and first is not None
                   and ef - first == SLACK_PIN[c][r - 1])
checker.check(
    f'THE FRONTIER LAW E_fail(r) = min_u[e_u + B~_u(r)] - s at '
    f'all {n_law} (sign, r) pairs, r <= {R_MAX} both signs',
    law_ok and n_law == 2 * R_MAX)
max_f = {c: max(F for _, _, F, _ in FRONT[c]) for c in (1, -1)}
cutf_ok = max_f[1] < 20 and max_f[-1] < 23
if not QUICK:
    cutf_ok &= max_f == {1: 18, -1: 19}
checker.check(
    'achiever pins (c = +1: 85 then 5; c = -1: 43, 43, 11, '
    '{11, 43}, 11, ...) and slack pins (6, 3, 2, 1, 1[, 2, 2] / '
    '6, 7, 8, 9, 10[, 11, 11]) exact at every pair; max frontier '
    'value F below every omitted rung entry (18 < 20 at c = +1, '
    '19 < 23 at c = -1 in full mode)',
    pin_ok and cutf_ok)

# 5. strict undercut at every frontier cell
und_ok = True
for c in (1, -1):
    s = S[c]
    for r, ef, F, ach in FRONT[c]:
        lad = 3 * MU[c][(r, ef)] + (1 << ef)
        img = MU[c].get((r + 1, ef + s))
        und_ok &= img is not None and img < lad
checker.check(
    'undercut STRICT at every frontier cell (image-cell census '
    'minimum < ladder value)', und_ok)

# 6. the r = 4, c = -1 entry tie
r4, ef4, F4, ach4 = FRONT[-1][3]
rho11 = T[(-1, 11)][3].get(4)
rho43 = T[(-1, 43)][3].get(4)
tie_ok = (F4 == 14 and ach4 == {11, 43}
          and T[(-1, 11)][2][4] == 9 and T[(-1, 43)][2][4] == 7
          and rho43 == 383 and rho11 == 869
          and MU[-1][(5, 14)] == 383)
sing_ok = all(len(ach) == 1 for r, ef, F, ach in FRONT[1])
checker.check(
    'ENTRY TIE at r = 4, c = -1: e_11 + B~_11(4) = 5 + 9 = 7 + 7 '
    '= e_43 + B~_43(4) = 14, achiever set {11, 43}, 43 wins on '
    'image value 383 < 869 with 383 = mu(5, 14); every c = +1 '
    'achiever set is a singleton',
    tie_ok and sing_ok)

# 7. monotone floor + constructive prefix leg
flo_ok, n_flo = True, 0
for (c, u), (B, W, BT, RHO) in T.items():
    for r in range(1, R_MAX):
        if r in B and r + 1 in B:
            n_flo += 1
            flo_ok &= B[r + 1] >= B[r] + 1
            pre = W[r + 1][:-1]
            flo_ok &= (walk(u, 3, c, pre) is not None
                       and sum(pre) >= B[r])
checker.check(
    f'MONOTONE FLOOR B_u(r + 1) >= B_u(r) + 1 on {n_flo} '
    'doubly-defined cells, argmin prefixes replay realized within '
    'budget', flo_ok and n_flo >= (25 if QUICK else 40))

# 8. box corollary: box-minimal argmins + shift/reduce round trip
box_ok, n_box = True, 0
for (c, u), (B, W, BT, RHO) in sorted(T.items()):
    for r, w in sorted(W.items()):
        D = ord2_mod(3 ** r)
        n_box += 1
        box_ok &= all(1 <= f <= D for f in w)
        w_up = (w[0] + D,) + w[1:]
        w_red = tuple(((f - 1) % D) + 1 for f in w_up)
        box_ok &= (walk(u, 3, c, w_up) is not None
                   and w_red == w
                   and walk(u, 3, c, w_red) is not None)
checker.check(
    f'P1 box corollary exercised on {n_box} cells: every argmin '
    'word box-minimal (letters in [1, D_r]), up-shifted witnesses '
    'replay realized and reduce back to the argmin',
    box_ok and n_box >= (40 if QUICK else 70))

# 9. window stability at the 10-smaller window
ws_ok, n_ws = True, 0
for c in (1, -1):
    for u, f in R3[c]:
        Bs = spine_tables(3, c, u, f, R_MAX, E_WIN - 10,
                          None, None)[0]
        B = T[(c, u)][0]
        for r in Bs:
            if r in B:
                n_ws += 1
                ws_ok &= Bs[r] == B[r]
checker.check(
    f'window stability: B identical at e_max {E_WIN} vs '
    f'{E_WIN - 10} on {n_ws} doubly-windowed cells (a consistency '
    'check; the budget-capped enumeration makes B exact)',
    ws_ok and n_ws >= (30 if QUICK else 60))

# 10. mechanism probe: increment pins, honest negative
DB_PIN = {(1, 5): [4, 1, 1, 2, 3, 2], (-1, 11): [4, 1, 2, 2, 2, 1],
          (-1, 43): [2, 3, 1, 3, 2, 2]}
n_pin = R_MAX - 1
db_ok = True
for (c, u), pin in DB_PIN.items():
    B = T[(c, u)][0]
    db = [B[r + 1] - B[r] for r in range(1, R_MAX) if r + 1 in B]
    db_ok &= db == pin[:n_pin] and len(set(db)) > 1
all_db = [B[r + 1] - B[r] for (c, u), (B, W, BT, RHO) in T.items()
          for r in range(1, R_MAX) if r in B and r + 1 in B]
checker.check(
    f'mechanism probe (honest negative): dB_5 = 4, 1, 1, 2[, 3, '
    f'2], dB_11 = 4, 1, 2, 2[, 2, 1], dB_43 = 2, 3, 1, 3[, 2, 2] '
    f'(first {n_pin} entries), each non-constant; all {len(all_db)} '
    'increments in {1, 2, 3, 4}',
    db_ok and all(1 <= d <= 4 for d in all_db))

# 11. parity-void cell at c = -1, u = 11
lets_11 = [f for f in range(1, 15)
           if ((1 << f) * 11 + 1) % 3 == 0
           and (((1 << f) * 11 + 1) // 3) % 2 == 1]
r1_budgets = sorted(E for (rr, E) in MU[-1] if rr == 1)
void_ok = (all(f % 2 == 0 for f in lets_11)
           and all(E % 2 == 1 for E in r1_budgets)
           and 1 not in T[(-1, 11)][2]
           and T[(-1, 11)][0][1] == 2)
checker.check(
    'parity-void cell: every INTO-11 letter even, every realized '
    'rank-1 INTO-1 budget odd, so B~_11(1) is void while '
    'B_11(1) = 2 exists (the ladder-defined constraint is '
    'load-bearing)', void_ok)

# 12. fresh-q refusal at (5, +1)
r5p = rungs(5, 1, 12)
checker.check(
    'fresh-q refusal: (5, +1) non-loop-admitting (no loop '
    'letter), rung census exact ((3, 4), (51, 8), (819, 12); '
    '51 = 3 x 17 KEPT -- the leaf test is divisibility by q = 5)',
    loop_letter(5, 1) is None
    and r5p == [(3, 4), (51, 8), (819, 12)])

# 13. fresh-q law at (5, -1), narrow then widened window
def fresh_leg(e_win, f_max):
    mu5, _ = into1_mu(5, -1, 4, e_win)
    rows = []
    for r in (1, 2, 3):
        bids = []
        for u, f in rungs(5, -1, f_max):
            BT5 = spine_tables(5, -1, u, f, 3, e_win, mu5, 2)[2]
            if r in BT5:
                bids.append(f + BT5[r])
        F = min(bids) if bids else None
        ef, _ = eq_fail_and_first(5, mu5, -1, 2, r, e_win - 2)
        rows.append((r, ef, F))
    return rows

leg22 = fresh_leg(22, 14)
narrow_ok = (leg22[0] == (1, None, None)  # r = 1 window-skipped
             and all(ef is not None and F is not None
                     and F - 2 == ef for r, ef, F in leg22[1:]))
if QUICK:
    wide_ok = True
else:
    # widened window: rung census extended to e_u = 22 (the rung
    # (2^22 + 1)/5 = 838861); the r = 1 cell is exposed and the
    # law holds there exactly: E_fail(1) = 22 = F - 2, F = 24.
    leg24 = fresh_leg(24, 22)
    wide_ok = (leg24[0] == (1, 22, 24)
               and ((1 << 22) + 1) // 5 == 838861
               and all(ef is not None and F is not None
                       and F - 2 == ef for r, ef, F in leg24))
checker.check(
    'fresh-q law at (5, -1): holds on every testable cell r <= 3; '
    'at E <= 22 the r = 1 cell is window-skipped honestly'
    + ('' if QUICK else
       '; widening to E <= 24 (rungs to e_u = 22) exposes it and '
       'the law HOLDS there: E_fail = 22 = F - 2'),
    narrow_ok and wide_ok)

# 14. negative control
r2, ef2, F2, _ = FRONT[1][1]
checker.check(
    'negative control: corrupted frontier F - 1 violates the law '
    'at (3, +1), r = 2 -- the law leg can fail',
    (F2 - 1) - S[1] != ef2)

sys.exit(checker.finish())
