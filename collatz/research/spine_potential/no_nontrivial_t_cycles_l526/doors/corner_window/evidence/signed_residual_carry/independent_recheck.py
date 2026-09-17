#!/usr/bin/env python3
"""Independent re-derivation of the signed-residual carry's first lemma.

Written from `first_lemma.md`'s STATEMENTS only -- no code, helper, or table is
reused from the attack drivers.  Every table is rebuilt from the stated defining rule
(4), never from the attack's recursion, and the recursion (5) is then tested
against it.  All deciding arithmetic is exact (int / Fraction); the only Decimal
work is the corner-constant cross-check, run at a precision the attack did not
use.
"""

from __future__ import annotations

import json
import pathlib
import sys
from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import product
from math import comb

# Ledger constants, transcribed from the corpus rows (provenance checked
# separately against collatz/ in the record), not from the attack's engine.
K_CORNER = 205632218873398596256
A_CORNER = 325919355854421968365
T0_CORNER = 11235001691093021257301
XSTAR_CORNER = 17233559145553948757361

FAILURES: list[str] = []


def report(name: str, ok: bool, detail: str = "") -> None:
    if not ok:
        FAILURES.append(name)
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")


# ----------------------------------------------------------------------
# The lemma's objects, coded from the statement.
# ----------------------------------------------------------------------
def step(x: int, c: int) -> int:
    """T_c of first_lemma.md: x/2 on evens, (3x+c)/2 on odds."""
    return (3 * x + c) // 2 if x % 2 else x // 2


def budget(bits: tuple[int, ...]) -> Fraction:
    """B_i = sum_{j<i, eps_j=0} 2^j / 3^{f_j}, definition (4)/(2)."""
    f = 0
    total = Fraction(0)
    for j, eps in enumerate(bits):
        if eps:
            f += 1
        else:
            total += Fraction(1 << j, 3**f)
    return total


def residual_from_definition(x: Fraction, c: int, bits: tuple[int, ...], i: int) -> Fraction:
    """H_i by definition (1): (3^{f_i}/2^i)(c*delta*(x+c) - B_i)."""
    a = len(bits)
    k = sum(bits)
    delta = Fraction((1 << a) - 3**k, 3**k)
    f_i = sum(bits[:i])
    return Fraction(3**f_i, 1 << i) * (c * delta * (x + c) - budget(bits[:i]))


def residual_by_lift(x: Fraction, c: int, bits: tuple[int, ...], xi: Fraction, i: int) -> Fraction:
    """H_i by the claimed exact lift (2)."""
    a = len(bits)
    k = sum(bits)
    f_i = sum(bits[:i])
    return c * (Fraction((1 << (a - i)) * (x + c), 3 ** (k - f_i)) - (xi + c))


# ----------------------------------------------------------------------
# 1. Identities (1)-(3) and H_A = c(x - x_A) on genuine integer orbits.
# ----------------------------------------------------------------------
prefix_states = 0
bad_lift = bad_dyn = bad_terminal = 0
for c in (1, -1):
    for x0 in range(1, 400):
        for a in range(1, 11):
            bits: list[int] = []
            states = [x0]
            x = x0
            for _ in range(a):
                bits.append(x % 2)
                x = step(x, c)
                states.append(x)
            word = tuple(bits)
            for i in range(a + 1):
                h_def = residual_from_definition(Fraction(x0), c, word, i)
                if h_def != residual_by_lift(Fraction(x0), c, word, Fraction(states[i]), i):
                    bad_lift += 1
                if i < a:
                    h_next = residual_from_definition(Fraction(x0), c, word, i + 1)
                    predicted = (
                        Fraction(3, 2) * h_def if word[i] else (h_def - 1) / 2
                    )
                    if h_next != predicted:
                        bad_dyn += 1
                prefix_states += 1
            h_a = residual_from_definition(Fraction(x0), c, word, a)
            if h_a != c * (x0 - states[a]):
                bad_terminal += 1
report("(2) exact lift equals definition (1) on real orbits", bad_lift == 0,
       f"{prefix_states} prefix states, bad={bad_lift}")
report("(3) two-branch residual dynamics", bad_dyn == 0, f"bad={bad_dyn}")
report("H_A = c(x - x_A)", bad_terminal == 0, f"bad={bad_terminal}")

# ----------------------------------------------------------------------
# 2. The tail language: built from the DEFINING RULE (4) by brute force over
#    words, then compared with the claimed recursion (5).
# ----------------------------------------------------------------------
MAXLEN = 12
by_rule: dict[tuple[int, int], set[Fraction]] = {}
for n in range(0, MAXLEN + 1):
    for word in product((0, 1), repeat=n):
        o = sum(word)
        by_rule.setdefault((o, n - o), set()).add(budget(word))

by_recursion: dict[tuple[int, int], set[Fraction]] = {(0, 0): {Fraction(0)}}
for total in range(1, MAXLEN + 1):
    for o in range(total + 1):
        e = total - o
        acc: set[Fraction] = set()
        if o:
            acc |= {Fraction(2, 3) * v for v in by_recursion[(o - 1, e)]}
        if e:
            acc |= {1 + 2 * v for v in by_recursion[(o, e - 1)]}
        by_recursion[(o, e)] = acc

report("(5) recursion reproduces the rule-(4) language, all cells to length 12",
       by_rule == by_recursion, f"{len(by_rule)} cells")
report("|R_{o,e}| = binom(o+e, o) (word-budget injectivity)",
       all(len(v) == comb(o + e, o) for (o, e), v in by_rule.items()),
       f"{sum(len(v) for v in by_rule.values())} budgets total")

# The two branches of (5) are disjoint because v_2(element) = index of the
# first even symbol: check that directly, and check the min/max closed forms.
bad_v2 = bad_extrema = 0
for (o, e), values in by_rule.items():
    if e:
        for v in values:
            num, den = v.numerator, v.denominator
            if den % 2 != 1:
                bad_v2 += 1
    if by_rule[(o, e)]:
        want_min = Fraction((1 << o) * ((1 << e) - 1), 3**o)
        want_max = Fraction((1 << e) - 1)
        if min(values) != want_min or max(values) != want_max:
            bad_extrema += 1
report("every budget has odd denominator (v_2 well defined on numerators)",
       bad_v2 == 0, f"bad={bad_v2}")
report("closed-form extrema min=2^o(2^e-1)/3^o, max=2^e-1", bad_extrema == 0,
       f"bad={bad_extrema}")

# The v_2 branch separation, stated as the property that makes (5) disjoint.
bad_branch = 0
for (o, e), values in by_rule.items():
    if o and e:
        odd_branch = {Fraction(2, 3) * v for v in by_rule[(o - 1, e)]}
        even_branch = {1 + 2 * v for v in by_rule[(o, e - 1)]}
        if odd_branch & even_branch:
            bad_branch += 1
report("(5)'s two branches are disjoint in every cell", bad_branch == 0,
       f"bad={bad_branch}")

r22 = by_rule[(2, 2)]
report("R_{2,2} has a real-hull hole at 17/12",
       min(r22) < Fraction(17, 12) < max(r22) and Fraction(17, 12) not in r22,
       f"R_2,2={sorted(map(str, r22))}")

# ----------------------------------------------------------------------
# 3. Closure membership (6): a closed orbit's residual lies in the tail cell.
# ----------------------------------------------------------------------
closures = 0
bad_member = 0
for c in (1, -1):
    for x0 in range(1, 3000):
        for a in range(1, 13):
            x = x0
            bits = []
            for _ in range(a):
                bits.append(x % 2)
                x = step(x, c)
            if x != x0:
                continue
            word = tuple(bits)
            k = sum(word)
            if (1 << a) == 3**k:
                continue
            closures += 1
            for i in range(a + 1):
                h = residual_from_definition(Fraction(x0), c, word, i)
                f_i = sum(word[:i])
                cell = (k - f_i, (a - i) - (k - f_i))
                if cell not in by_rule or h not in by_rule[cell]:
                    bad_member += 1
                if h < 0:
                    bad_member += 1
                if i < a and word[i] == 0 and h < 1:
                    bad_member += 1
report("(6) closure residuals lie in R_{K-f_i, A-i-(K-f_i)}, are >=0, >=1 before an even step",
       bad_member == 0, f"{closures} closed orbits, bad={bad_member}")

# ----------------------------------------------------------------------
# 4. Odd-letter event form (7) and terminal power condition (8).
# ----------------------------------------------------------------------
bad_event = bad_power = 0
events = 0
for c in (1, -1):
    for x0 in range(1, 3000):
        for a in range(1, 13):
            x = x0
            bits = []
            for _ in range(a):
                bits.append(x % 2)
                x = step(x, c)
            if x != x0 or not bits or bits[0] != 1:
                continue
            word = tuple(bits)
            if (1 << a) == 3 ** sum(word):
                continue
            # letters: an odd symbol plus the following run of even symbols
            letters = []
            for sym in word:
                if sym:
                    letters.append(1)
                else:
                    letters[-1] += 1
            cursor = 0
            for letter in letters:
                h = residual_from_definition(Fraction(x0), c, word, cursor)
                cursor += letter
                h_next = residual_from_definition(Fraction(x0), c, word, cursor)
                if h_next != Fraction(3 * h + 2 - (1 << letter), 1 << letter):
                    bad_event += 1
                events += 1
            h_last = residual_from_definition(
                Fraction(x0), c, word, cursor - letters[-1]
            )
            if 3 * h_last + 2 != (1 << letters[-1]):
                bad_power += 1
report("(7) odd-letter event recurrence h' = (3h+2-2^a)/2^a", bad_event == 0,
       f"{events} letter events, bad={bad_event}")
report("(8) terminal power condition 3h+2 = 2^a", bad_power == 0,
       f"bad={bad_power}")

# ----------------------------------------------------------------------
# 5. Twin fixtures recomputed from the integers themselves (no fixture table).
# ----------------------------------------------------------------------
def closed_word(x0: int, c: int, limit: int = 60) -> tuple[int, ...] | None:
    x = x0
    bits = []
    for _ in range(limit):
        bits.append(x % 2)
        x = step(x, c)
        if x == x0:
            return tuple(bits)
    return None


twin_rows = []
bad_twin = 0
for x0 in (1, 5, 7, 10, 17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34):
    word = closed_word(x0, -1)
    if word is None:
        bad_twin += 1
        continue
    h0 = residual_from_definition(Fraction(x0), -1, word, 0)
    h_end = residual_from_definition(Fraction(x0), -1, word, len(word))
    twin_rows.append(
        {"x": x0, "A": len(word), "K": sum(word), "H0": str(h0), "HA": str(h_end)}
    )
    if h_end != 0 or h0 < 0:
        bad_twin += 1
report("all twin (c=-1) cycle representatives close at H_A = 0 with H_0 >= 0",
       bad_twin == 0, f"{len(twin_rows)} representatives")
h0_17 = next(row for row in twin_rows if row["x"] == 17)["H0"]
report("twin 17-cycle minimum has H_0 = 2224/2187 in (1,2)",
       h0_17 == "2224/2187" and 1 < Fraction(h0_17) < 2, f"H0={h0_17}")

# The sign-blind transport, recomputed independently: c=+1 coordinate on twins.
blind_negative = 0
for row in twin_rows:
    word = closed_word(row["x"], -1)
    assert word is not None
    if residual_from_definition(Fraction(row["x"]), +1, word, 0) < 0:
        blind_negative += 1
report("sign-blind (+1) initial residual is negative on every twin fixture",
       blind_negative == len(twin_rows), f"{blind_negative}/{len(twin_rows)}")

# ----------------------------------------------------------------------
# 6. Corner anchor (9): the exact integer comparison, independently.
# ----------------------------------------------------------------------
report("X* + 1 < 2*t0 (upper half of the anchor)",
       XSTAR_CORNER + 1 < 2 * T0_CORNER,
       f"{XSTAR_CORNER + 1} < {2 * T0_CORNER}")
report("window sits inside (2^73, 2^74)",
       (1 << 73) < T0_CORNER and XSTAR_CORNER < (1 << 74),
       f"t0/2^73={T0_CORNER / float(1 << 73):.6f}, X*/2^73={XSTAR_CORNER / float(1 << 73):.6f}")

# ----------------------------------------------------------------------
# 6b. The floor T is internal to the language, and Lambda_+ loses nothing.
#     min R_{K,A-K} = (2^A - 2^K)/3^K > 1 iff Delta > 2^K, which forces
#     H_0 > 1 with no window carrier at all; the integer consequence is
#     x >= t0 (one integer weaker than the dossier's x > T), and the single
#     integer t0 is inadmissible as a cycle minimum because a minimum is
#     3 mod 4.
# ----------------------------------------------------------------------
report("Delta > 2^K at the corner cell (so min R_{K,A-K} > 1 forces H_0 > 1)",
       A_CORNER - 74 > K_CORNER,
       f"log2(Delta) ~ A - 73.25 = {A_CORNER - 74}.. > K = {K_CORNER}")
report("t0 = 1 mod 4, so the integer x = t0 that x >= t0 admits is not a "
       "cycle minimum (minima are 3 mod 4)",
       T0_CORNER % 4 == 1, f"t0 mod 4 = {T0_CORNER % 4}")
# minimality forces x = 3 mod 4: x = 1 mod 4 sends x -> (3x+1)/4 < x for x > 1.
bad_min = 0
for c in (1,):
    for x0 in range(3, 20000):
        word = closed_word(x0, c, limit=200)
        if word is None:
            continue
        cycle = [x0]
        y = step(x0, c)
        while y != x0:
            cycle.append(y)
            y = step(y, c)
        low = min(cycle)
        if low % 4 != 3 and low != 1 and low != 2:
            bad_min += 1
report("every c=+1 cycle minimum found by search is 3 mod 4 (or the trivial cycle)",
       bad_min == 0, f"bad={bad_min}")

# ----------------------------------------------------------------------
# 7. Corner constants: independent high-precision cross-check at precisions
#    the attack did not use (it used 140 and 190).
# ----------------------------------------------------------------------
rows = []
for precision in (80, 300, 500):
    with localcontext() as ctx:
        ctx.prec = precision
        ln2 = Decimal(2).ln()
        theta = Decimal(A_CORNER) - Decimal(K_CORNER) * (Decimal(3).ln() / ln2)
        delta = (theta * ln2).exp() - 1
        t = 1 / delta
        rows.append((precision, int(t), str(+(t.ln() / ln2))[:20]))
report("floor(T) reproduces the ledger t0 at precisions 300 and 500",
       all(row[1] == T0_CORNER for row in rows if row[0] >= 300),
       "; ".join(f"prec {p}: floor(T)={v}, log2T={l}" for p, v, l in rows))

# ----------------------------------------------------------------------
# 8. Census of the m=92 candidate word class (new work, see CONVERGENCE.md).
# ----------------------------------------------------------------------
odd_runs = comb(K_CORNER - 1, 91)
even_runs = comb(A_CORNER - K_CORNER - 1, 91)
class_size = odd_runs * even_runs
log2_class = Fraction(class_size.bit_length())
print()
print("m=92 corner class census (92 maximal odd runs, 92 maximal even runs):")
print(f"  binom(K-1,91)   ~ 2^{odd_runs.bit_length() - 1}")
print(f"  binom(A-K-1,91) ~ 2^{even_runs.bit_length() - 1}")
print(f"  product         ~ 2^{class_size.bit_length() - 1}")
print(f"  window lattice points |Lambda_+| = (X*-t0)/4 ~ 2^"
      f"{((XSTAR_CORNER - T0_CORNER) // 4).bit_length() - 1}")

out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
out.mkdir(parents=True, exist_ok=True)
(out / "independent_recheck.json").write_text(
    json.dumps(
        {
            "failures": FAILURES,
            "twin_rows": twin_rows,
            "decimal_rows": [
                {"precision": p, "floor_T": str(v), "log2_T": l} for p, v, l in rows
            ],
            "class_census_log2": {
                "odd_runs": odd_runs.bit_length() - 1,
                "even_runs": even_runs.bit_length() - 1,
                "class": class_size.bit_length() - 1,
                "lattice": ((XSTAR_CORNER - T0_CORNER) // 4).bit_length() - 1,
            },
        },
        indent=2,
    )
    + "\n"
)
print()
print(f"INDEPENDENT RECHECK {'PASS' if not FAILURES else 'FAIL'}: "
      f"{len(FAILURES)} failures")
sys.exit(1 if FAILURES else 0)
