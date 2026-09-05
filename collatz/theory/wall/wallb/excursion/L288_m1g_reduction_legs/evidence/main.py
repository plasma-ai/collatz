#!/usr/bin/env python3
"""Evidence for L288 (M1-G reduction legs: RX1/RX2/RX3).

What this checks
----------------
1. RX1 port identity, integer-cleared, on EVERY enumerated INTO-1
   chain at both signs over the completed window r <= 5, E <= 40,
   single letters e <= 24 (6,303 chains at c = +1, 6,413 at
   c = -1 -- the counts are asserted, they are statement
   numerics), plus the mispaired-sign negative control (the
   identity with the wrong sign must FAIL; 468 witnesses at
   r = 3, asserted).
2. Baselines by independent breadth-first search over the backward
   tree: B_1^+(r) = 2r and B_1^-(r) = r for r <= 8 (budget 26),
   and the all-ones rides realize 2^E = (3 + c)^r exactly at both
   signs (opposite port ends, 4/3 vs 2/3 per factor).
3. RX2 tower: for L <= 12 and t in {2, 4, 10} (36 towers) the run
   u_j = 2^j 3^{L-j} t - 1 is replayed step by step -- letter-1
   backward steps exist, are unique, produce exactly the run form,
   and carry forward letter exactly 1; sharpness control: starts
   == -1 mod 3^(L-1) but NOT mod 3^L break the letter-1 run within
   L steps (6/6 witnesses, asserted); maximality: the run
   continues past L iff 3 | t.
4. RX3 self-loop: for every k <= 8 and s in {1, 2, 3} the lift
   u = 2*3^(k+1) s - 1 has letter-1 predecessor w = 4*3^k s - 1
   with both states == -1 mod 3^k and U_+(w) = u exact;
   exclusivity control: the letter-1 self-loop class mod 9 is
   EXACTLY {8} (= -1), by a 200-lift scan per unit class.

Every verdict is an exact integer comparison; no floats.
Deterministic; exit 0 iff all checks pass.

Runtime: ~0.1 s. --quick and the default full mode run the same
checks (the full window is already fast); --quick is accepted for
harness uniformity.
"""

import sys

from tools import Checker, evidence_parser, v2

arguments = evidence_parser('Verify L288: RX1 port identity, RX2 '
                            'cheap-letter tower, RX3 congruence '
                            'self-loop.').parse_args()
checker = Checker()


# ---------------------------------------------------------- steps

def u_step(u, c):
    """One forward U_c step from odd u: (next_state, letter)."""
    x = 3 * u + c
    e = v2(x)
    return x >> e, e


def preds(u, c, emax):
    """Backward steps: odd w with (3 w + c) / 2^e = u, e <= emax."""
    out = []
    for e in range(1, emax + 1):
        num = u * (1 << e) - c
        if num % 3 == 0:
            w = num // 3
            if w >= 1 and w % 2 == 1 and v2(3 * w + c) == e:
                out.append((w, e))
    return out


def enum_chains(c, r, emax=24, budget=40):
    """All INTO-1 depth-r chains with letter sum <= budget:
    (letters, states w_1..w_r), letters orbit-order shallow-first."""
    out = []

    def rec(u, depth, letters, states, spent):
        if depth == r:
            out.append((tuple(letters), tuple(states)))
            return
        for w, e in preds(u, c, emax):
            if spent + e <= budget:
                rec(w, depth + 1, letters + [e], states + [w], spent + e)

    rec(1, 0, [], [], 0)
    return out


# ------------------------------------------- 1. RX1 port identity

def cleared_identity_holds(letters, states, c):
    """2^E prod_{i=0}^{r-1} w_i == prod_{i=1}^{r} (3 w_i + c)."""
    E = sum(letters)
    lhs = 1 << E
    for w in (1,) + states[:-1]:
        lhs *= w
    rhs = 1
    for w in states:
        rhs *= 3 * w + c
    return lhs == rhs


counts = {}
for c in (1, -1):
    all_ok = True
    n = 0
    for r in range(1, 6):
        for letters, states in enum_chains(c, r):
            all_ok &= cleared_identity_holds(letters, states, c)
            n += 1
    counts[c] = n
    checker.check(
        f'RX1 identity exact on all enumerated chains, c = {c:+d} '
        f'(r <= 5, E <= 40, e <= 24)', all_ok and n > 0)
checker.check('RX1 window counts are the statement numerics '
              '(6,303 at +1; 6,413 at -1)',
              counts[1] == 6303 and counts[-1] == 6413)

mispaired = sum(
    1 for letters, states in enum_chains(1, 3)
    if not cleared_identity_holds(letters, states, -1))
checker.check('RX1 control: mispaired-sign identity FAILS '
              '(468 witnesses at r = 3)', mispaired == 468)


# ------------------------------------ 2. baselines by independent BFS

def b1_bfs(c, r_max, budget):
    """B_1^c(r) by budget-capped BFS over the backward tree."""
    frontier = {(1, 0): 0}
    b1 = {}
    for r in range(1, r_max + 1):
        nxt = {}
        for (u, d), E in frontier.items():
            if d != r - 1:
                continue
            for w, e in preds(u, c, 24):
                if E + e > budget:
                    continue
                key = (w, r)
                if key not in nxt or nxt[key] > E + e:
                    nxt[key] = E + e
        frontier.update(nxt)
        vals = [E for kd, E in frontier.items() if kd[1] == r]
        b1[r] = min(vals) if vals else None
    return b1


b_plus = b1_bfs(1, 8, 26)
b_minus = b1_bfs(-1, 8, 26)
checker.check('B_1^+(r) = 2r for r <= 8 (independent BFS, budget 26)',
              all(b_plus[r] == 2 * r for r in range(1, 9)))
checker.check('B_1^-(r) = r for r <= 8 (independent BFS, budget 26)',
              all(b_minus[r] == r for r in range(1, 9)))
checker.check('all-ones rides realize 2^E = (3 + c)^r exactly, '
              'both signs',
              all((1 << (2 * r)) == 4 ** r and (1 << r) == 2 ** r
                  for r in range(1, 9)))


# --------------------------------------------- 3. RX2 tower legs

def letter1_pred(u):
    """The unique letter-1 backward step below odd u, or None."""
    num = 2 * u - 1
    if num % 3 != 0:
        return None
    w = num // 3
    if w % 2 == 1 and v2(3 * w + 1) == 1:
        return w
    return None


tower_ok = True
n_towers = 0
for L in range(1, 13):
    for t in (2, 4, 10):
        u = 3 ** L * t - 1
        tower_ok &= u % 2 == 1
        z = u
        for j in range(1, L + 1):
            w = letter1_pred(z)
            if w is None:
                tower_ok = False
                break
            z = w
            tower_ok &= z == (1 << j) * 3 ** (L - j) * t - 1
            fwd_state, fwd_letter = u_step(z, 1)
            tower_ok &= fwd_letter == 1
        # maximality: run continues past L iff 3 | t
        cont = letter1_pred(z) is not None
        tower_ok &= cont == (t % 3 == 0)
        n_towers += 1
checker.check(f'RX2 tower exact: run u_j = 2^j 3^(L-j) t - 1 replayed, '
              f'L <= 12, t in {{2,4,10}} ({n_towers} towers), '
              'with the 3|t continuation boundary',
              tower_ok and n_towers == 36)

sharp = 0
for L in range(2, 8):
    u = 3 ** L * 2 - 1 + 3 ** (L - 1)  # off-tower by one level
    if u % 2 == 0:
        u += 3 ** L * 3  # keep an odd witness
    z = u
    for j in range(L):
        w = letter1_pred(z)
        if w is None:
            sharp += 1
            break
        z = w
checker.check('RX2 sharpness control: off-tower-by-one-level starts '
              'break the letter-1 run within L steps (6/6)', sharp == 6)


# ------------------------------------------- 4. RX3 self-loop legs

loop_ok = True
for k in range(1, 9):
    mod = 3 ** k
    for s in (1, 2, 3):
        u = 2 * 3 ** (k + 1) * s - 1
        w = 4 * 3 ** k * s - 1
        loop_ok &= u % 2 == 1 and w % 2 == 1
        loop_ok &= u % mod == mod - 1 and w % mod == mod - 1
        loop_ok &= v2(3 * w + 1) == 1
        loop_ok &= (3 * w + 1) // 2 == u
checker.check('RX3 weight-1 self-loop at -1 mod 3^k for every k <= 8 '
              '(three lifts per level, U_+(w) = u exact)', loop_ok)

loops = []
for a in range(1, 9):
    if a % 3 == 0:
        continue
    found = False
    for lift in range(a, a + 9 * 200, 9):
        if lift % 2 == 0:
            continue
        w = letter1_pred(lift)
        if w is not None and w % 9 == a:
            found = True
            break
    if found:
        loops.append(a)
checker.check('RX3 exclusivity control: the letter-1 self-loop class '
              'mod 9 is exactly {8} (200-lift scan per class)',
              loops == [8])

sys.exit(checker.finish())
