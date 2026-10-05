#!/usr/bin/env python3
"""Evidence for L106 (deviation cell derivation).

What this checks
----------------
1. Coding solution formula (a), m = 3 and 5: for EVERY length-l word,
   the congruence solution s has that genuine parity word under
   T_{m,+1} and final value (m^a s + c_w)/2^l; the classes hit are
   exactly [0, 2^l) (coding bijection).
2. Window dictionary (b), m = 3 and 5: each word constant pins a
   unique state via the congruence-plus-window test (the Remark under
   (b)), and the dictionary state set for a >= 1 equals the state set
   of independent step-by-step forward simulation, as sets.
3. Column-opening law (c): closed forms c* = (m^l - 2^l)/(m - 2)
   against the enumerated all-odd constant; for m = 3, s* = 2^l - 1,
   u* = 3^l - 1 == 0 (mod 2^j) at l = ord_{2^j}(3), unique
   unit-multiplier state at the opening, cell = +1; for m = 5 the
   flip Delta(1,1) = -1 (u* = 3) and the silent zero Delta(1,2) = 0
   at ord_4(5) = 1 -- all three trichotomy cases realized.
4. Cell reproduction (d): the m = 3 table via Lemma A's indicators on
   the run's (l, j) range has nonzero cells EXACTLY at the 12 recorded
   cells (their restriction to the range in --quick), all +1; the
   m = 5 table on its range matches its recorded cells, including the
   (1,1) = -1 flip, (4,3) present, (9,5) absent.
5. Boundary law (A) re-verification: Lemma-A Delta equals the direct
   count difference |pi_j(S^-_l)| - |pi_j(S^+_l)| with BOTH rigs
   enumerated by independent step-by-step simulation (no affine
   formulas on the direct side), m = 3 and 5.

Exact integer arithmetic throughout; exhaustive enumeration, no
sampling. Deterministic.

Runtime: ~0.1 s (--quick: table l <= 12, j <= 6; simulations l <= 8),
~1 s (full: table l <= 20, j <= 7; boundary-law simulations l <= 14,
j <= 8).
"""

import sys

from tools import Checker, evidence_parser

# ------------------------------------------------------------ machinery

# The recorded m = 3 table (l <= 20, j <= 7): 12 cells, all +1.
CELLS_M3 = {
    (1, 1): 1, (2, 2): 1, (2, 3): 1, (3, 2): 1, (3, 3): 1, (4, 4): 1,
    (5, 4): 1, (6, 4): 1, (8, 5): 1, (9, 5): 1, (16, 6): 1, (17, 6): 1,
}
# The recorded m = 5 table (l <= 12, j <= 5): the (1,1) flip and nine +1s.
CELLS_M5 = {
    (1, 1): -1, (2, 2): 1, (2, 3): 1, (3, 2): 1, (3, 3): 1, (4, 3): 1,
    (4, 4): 1, (5, 4): 1, (6, 4): 1, (8, 5): 1,
}


def ord2j(m, j):
    """ord_{2^j}(m) for odd m."""
    mod = 1 << j
    k, p = 1, m % mod
    while p != 1:
        p = p * m % mod
        k += 1
    return k


def words(l, m):
    """All length-l words as (a, c) pairs, by the doubling recursion.

    Adding a new top position i to a word multiplies its constant by m
    and adds 2^i, so the full list doubles per position.
    """
    out = [(0, 0)]
    for i in range(l):
        bit = 1 << i
        out += [(a + 1, m * c + bit) for (a, c) in out]
    return out


def plus_states(l, m):
    """(a, u) over all classes via the coding formula (a), a >= 0."""
    mod = 1 << l
    pw = [pow(m, a, mod) for a in range(l + 1)]
    inv = [pow(p, -1, mod) for p in pw]
    big = [m**a for a in range(l + 1)]
    out = []
    for a, c in words(l, m):
        s = (-c * inv[a]) % mod
        out.append((a, (big[a] * s + c) >> l))
    return out


def simulate_states(l, m, b):
    """(a, u) over all classes by step-by-step simulation of T_{m,b}."""
    out = []
    for s in range(1 << l):
        n, a = s, 0
        for _ in range(l):
            if n % 2:
                n, a = (m * n + b) // 2, a + 1
            else:
                n //= 2
        out.append((a, n))
    return out


def lemma_a_table(l_max, j_max, m):
    """Delta(l, j) for l <= l_max, j <= j_max via Lemma A's indicators."""
    d = {j: ord2j(m, j) for j in range(1, j_max + 1)}
    table = {}
    for l in range(1, l_max + 1):
        mod = 1 << l
        pw = [pow(m, a, mod) for a in range(l + 1)]
        inv = [pow(p, -1, mod) for p in pw]
        big = [m**a for a in range(l + 1)]
        # per a: the columns j whose unit-multiplier condition d_j | a holds
        cols = [[j for j in d if a % d[j] == 0] for a in range(l + 1)]
        seen = {j: [False, False] for j in d}  # u == 0 / u == 1 (mod 2^j)
        for a, c in words(l, m):
            if a == 0:
                continue  # s = 0, excluded from S
            js = cols[a]
            if not js:
                continue
            s = (-c * inv[a]) % mod
            u = (big[a] * s + c) >> l
            for j in js:
                r = u & ((1 << j) - 1)
                if r <= 1:
                    seen[j][r] = True
        for j in d:
            table[(l, j)] = (0 if seen[j][1] else 1) - (0 if seen[j][0] else 1)
    return table


# ---------------------------------------------------------------- checks

arguments = evidence_parser(
    "Verify L106: the coding solution formula, the backward-window "
    "dictionary, the column-opening law with its sign trichotomy, the "
    "m = 3 and m = 5 deviation tables via Lemma A, and the boundary law "
    "against direct two-rig simulation."
).parse_args()

L_TABLE, J_TABLE = (12, 6) if arguments.quick else (20, 7)
L_M5 = 8 if arguments.quick else 12
L_SIM = 8 if arguments.quick else 12  # checks 1-2 (word/dict vs simulation)
L_LAW = 8 if arguments.quick else 14  # check 5 (boundary law, both rigs)
checker = Checker()

# 1. coding solution formula vs simulated parity words, m = 3 and 5.
#    The simulated word's constant is rebuilt by the same incremental
#    rule as words(): each later odd step multiplies prior terms by m.
for m in (3, 5):
    ok_word = ok_bij = True
    for l in range(1, L_SIM + 1):
        mod = 1 << l
        classes = set()
        for a, c in words(l, m):
            s = (-c * pow(m, -a, mod)) % mod
            classes.add(s)
            n, aa, cc = s, 0, 0
            for i in range(l):
                if n % 2:
                    n, aa, cc = (m * n + 1) // 2, aa + 1, m * cc + (1 << i)
                else:
                    n //= 2
            ok_word = ok_word and (aa, cc) == (a, c)
            ok_word = ok_word and n == (m**a * s + c) >> l
        ok_bij = ok_bij and classes == set(range(mod))
    checker.check(f"(a) coding solutions have claimed words, m={m}", ok_word)
    checker.check(f"(a) coding is a class bijection, m={m}", ok_bij)

# 2. window dictionary: unique pinned state per constant; set equality
#    against independent simulation, a >= 1.
for m in (3, 5):
    ok_pin = ok_sets = True
    for l in range(1, L_SIM + 1):
        mod = 1 << l
        inv2l = {}
        dict_states = set()
        for a, c in words(l, m):
            if a == 0:
                continue
            ma = m**a
            if a not in inv2l:
                inv2l[a] = pow(mod, -1, ma)
            r = c * inv2l[a] % ma  # u must be == c 2^{-l} (mod m^a)
            lo = -(-c // mod)  # ceil(c / 2^l): window lower end
            u = lo + (r - lo) % ma
            # pinned u agrees with the coding-formula state of c's class
            s = (-c * pow(m, -a, mod)) % mod
            ok_pin = ok_pin and u == (ma * s + c) >> l
            dict_states.add((a, u))
        sim = {(a, u) for (a, u) in simulate_states(l, m, 1) if a >= 1}
        ok_sets = ok_sets and dict_states == sim
    checker.check(f"(b) window pins the unique state, m={m}", ok_pin)
    checker.check(f"(b) dictionary set == simulated set, m={m}", ok_sets)

table3 = lemma_a_table(L_TABLE, J_TABLE, 3)
table5 = lemma_a_table(L_M5, 5, 5)

# 3. column-opening law: closed forms and the trichotomy.
ok_cstar = True
for m in (3, 5):
    for l in range(1, 13):
        all_odd = max(words(l, m), key=lambda t: t[0])
        ok_cstar = ok_cstar and all_odd == (l, (m**l - (1 << l)) // (m - 2))
checker.check("(c) c* = (m^l - 2^l)/(m - 2) is the all-odd constant", ok_cstar)

ok_open3 = True
for j in range(1, J_TABLE + 1):
    dj = ord2j(3, j)
    if dj > L_TABLE:
        continue
    mod = 1 << dj
    cstar = 3**dj - mod
    sstar = (-cstar * pow(3, -dj, mod)) % mod
    ustar = (3**dj * sstar + cstar) >> dj
    ok_open3 = ok_open3 and sstar == mod - 1 and ustar == 3**dj - 1
    ok_open3 = ok_open3 and ustar % (1 << j) == 0
    ok_open3 = ok_open3 and table3[(dj, j)] == 1
    ok_open3 = ok_open3 and all(table3[(l, j)] == 0 for l in range(1, dj))
    # uniqueness of the unit-multiplier state at the opening length
    unit = [
        (a, u)
        for (a, u) in plus_states(dj, 3)
        if a >= 1 and pow(3, a, 1 << j) == 1
    ]
    ok_open3 = ok_open3 and len(unit) == 1 and unit[0] == (dj, ustar)
checker.check("(c) m=3: every column opens at ord_{2^j}(3), Delta=+1", ok_open3)

ustar5 = (5 * 1 + 1) // 2  # l = 1, c* = 1, s* = 1
checker.check(
    "(c) m=5 trichotomy: flip Delta(1,1)=-1 and silent zero Delta(1,2)=0",
    ustar5 == 3
    and ord2j(5, 1) == 1
    and ord2j(5, 2) == 1
    and table5[(1, 1)] == -1
    and table5[(1, 2)] == 0,
)

# 4. cell reproduction: both tables match their recorded cells exactly.
expect3 = {k: v for k, v in CELLS_M3.items() if k[0] <= L_TABLE and k[1] <= J_TABLE}
got3 = {k: v for k, v in table3.items() if v != 0}
checker.check(
    f"(d) m=3 table on l<={L_TABLE}, j<={J_TABLE}: nonzero cells exactly "
    f"the {len(expect3)} recorded, all +1",
    got3 == expect3,
)
expect5 = {k: v for k, v in CELLS_M5.items() if k[0] <= L_M5}
got5 = {k: v for k, v in table5.items() if v != 0}
checker.check(
    f"(d) m=5 table on l<={L_M5}, j<=5 matches its recorded cells",
    got5 == expect5,
)

# 5. boundary law vs direct two-rig simulation.
for m in (3, 5):
    ok_law = True
    law_table = lemma_a_table(L_LAW, 8, m)
    for l in range(1, L_LAW + 1):
        plus = simulate_states(l, m, 1)
        minus = simulate_states(l, m, -1)
        for j in range(1, 9):
            mod = 1 << j
            direct = len({(pow(m, a, mod), u % mod) for a, u in minus}) - len(
                {(pow(m, a, mod), u % mod) for a, u in plus}
            )
            ok_law = ok_law and law_table[(l, j)] == direct
    checker.check(
        f"(A) Lemma-A Delta == direct count difference, l<={L_LAW}, "
        f"j<=8, m={m}",
        ok_law,
    )

sys.exit(checker.finish())
