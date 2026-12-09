#!/usr/bin/env python3
"""Evidence for L157 (consumption necessity per cell).

What this checks
----------------
1. Lap anchors: the charter trivial cycle x = 1, V = (2) solves the
   cycle equation in cell (1, 2) with c = +1, and the cousin cycles
   at 1, 5, 17 (words reconstructed from the actual M_{3,-1} orbits)
   solve it with c = -1 in cells (1, 1), (2, 3), (7, 11), including
   rho = 2363 = 17 * 139 for the 17-cycle; each witness's mirror
   image solves the c = +1 equation with x negative.
2. Mirror bijection + fiber B-isomorphism, exhaustive over the cell
   sweep: for every word, mu maps the +1-fiber solution onto the
   -1-fiber solution, and the per-cell multisets of B-data
   (word, |x|, integrality) of the two fibers are identical.
3. Witness-free certificates (Theorem 2): in cells (2, 5), (3, 5),
   (4, 7), (5, 8), (3, 7) -- D = 23, 5, 47, 13, 101 -- no word of
   the full inventory has |D| dividing rho(V).
4. The (7, 11) contrast: |D| = 139, inventory C(10, 6) = 210 words,
   and divisibility holds EXACTLY at the 7 rotations of the
   17-cycle's word, with rho/139 ranging over {17, 25, 37, 41, 55,
   61, 91}.
5. Localization equivalence (IV) on every swept cell, both
   directions: divisibility hits exist iff the constructed witness
   x = rho/|D| solves the cycle equation at c = sign(D) as a
   positive integer (checked per hit), and hit-free cells admit no
   positive integral solution at either sign.
6. The boundary example: in witness cell (2, 3) the mu-invariant
   sentence "every integral solution satisfies c x < 0" is TRUE over
   both fibers -- the oriented atom c sign(x) is exclusionary where
   no B-only refutation exists.

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.2 s (--quick, cells m < 6, A < 10), ~1 s (default =
full, cells m < 8, A < 12 -- the sweep of the claim page).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from typing import Any

from tools import Checker, evidence_parser, syr_step

# ------------------------------------------------------- word calculus


def rho_of_word(word: Any) -> Any:
    """Rho for one cycle lap with word (e_1, ..., e_m): the exact recursion (odd step at accumulated halving depth e contributes 3 rho + 2^e; halvings leave rho unchanged)."""
    rho, e = 0, 0
    for ej in word:
        rho = 3 * rho + 2**e
        e += ej
    return rho


def compositions(total: Any, parts: Any) -> Any:
    """All compositions of `total` into `parts` positive integers."""
    if parts == 1:
        yield (total,)
        return
    for first in range(1, total - parts + 2):
        for rest in compositions(total - first, parts - 1):
            yield (first, *rest)


def cycle_word(x0: Any, c: Any, steps: Any) -> Any:
    """Halving word of the M_{3,c} cycle through odd x0 (steps odd steps), reconstructed from the actual orbit."""
    word, v = [], x0
    for _ in range(steps):
        v, e = syr_step(v, m=3, b=c)
        word.append(e)
    if not (v == x0):
        raise AssertionError((x0, c, word))
    return tuple(word)


# --------------------------------------------------------------- checks


def check_anchors(checker: Checker) -> None:
    """Leg 1: the known cycles pin the cycle equation's orientation."""
    # charter trivial cycle: x = 1, V = (2), cell (1, 2), c = +1
    word = cycle_word(1, +1, 1)
    d, rho = 2**2 - 3**1, rho_of_word(word)
    checker.check(
        'charter cycle: x = 1, V = (2) solves x D = +rho in (1, 2)',
        word == (2,) and d == 1 and rho == 1 and 1 * d == rho,
    )
    # cousin cycles at 1, 5, 17 land in the minus-witness cells
    for x0, m_steps, a_total in ((1, 1, 1), (5, 2, 3), (17, 7, 11)):
        word = cycle_word(x0, -1, m_steps)
        d = 2**a_total - 3**m_steps
        rho = rho_of_word(word)
        ok = sum(word) == a_total and x0 * d == -rho and (-x0) * d == rho
        checker.check(
            f'cousin cycle at {x0}: cell ({m_steps}, {a_total}), '
            f'x D = -rho and mirror witness -{x0} at c = +1',
            ok,
            f'D={d}, rho={rho}',
        )
        if x0 == 17:
            checker.check('17-cycle rho = 2363 = 17 * 139', rho == 2363 == 17 * 139)


def check_mirror_and_localization(checker: Checker, m_max: Any, a_max: Any) -> None:
    """Legs 2 + 5: the mirror sweep and the localization equivalence over all cells m < m_max, A < a_max."""
    ok_bij = ok_fiber = ok_loc = True
    cells = hits_cells = 0
    for m in range(1, m_max):
        for a in range(1, a_max):
            d = 2**a - 3**m
            if d == 0:
                continue
            cells += 1
            fiber_plus, fiber_minus, hits = [], [], []
            for word in compositions(a, m):
                rho = rho_of_word(word)
                x_plus = Fraction(rho, d)
                x_minus = Fraction(-rho, d)
                # mu sends (+1, x_plus, V) to (-1, -x_plus, V)
                if -x_plus != x_minus:
                    ok_bij = False
                fiber_plus.append((word, abs(x_plus), x_plus.denominator == 1))
                fiber_minus.append((word, abs(x_minus), x_minus.denominator == 1))
                if rho % abs(d) == 0:
                    hits.append((word, rho))
            if sorted(fiber_plus) != sorted(fiber_minus):
                ok_fiber = False
            # localization: every hit's constructed witness solves the
            # cycle equation at c = sign(D) as a positive integer, and
            # hit-free cells have no integral solution at either sign
            if hits:
                hits_cells += 1
                for _word, rho in hits:
                    c = 1 if d > 0 else -1
                    x = rho // abs(d)
                    if not (x > 0 and x * d == c * rho):
                        ok_loc = False
            else:
                for _word, rho in ((w, rho_of_word(w)) for w in compositions(a, m)):
                    if Fraction(rho, d).denominator == 1:
                        ok_loc = False
    checker.check(
        f'mirror bijection: mu maps +fiber onto -fiber solutions '
        f'({cells} cells, m < {m_max}, A < {a_max})',
        ok_bij,
    )
    checker.check(
        'fiber B-isomorphism: per-cell B-data multisets identical across fibers',
        ok_fiber,
    )
    checker.check(
        f'localization equivalence: divisibility hit <=> positive '
        f'integral witness at sign(D), both directions '
        f'({hits_cells} witnessed cells in sweep)',
        ok_loc and hits_cells > 0,
    )


def check_certificates(checker: Checker) -> None:
    """Leg 3: the five witness-free B-only divisibility certificates."""
    for (m, a), want_d in (
        ((2, 5), 23),
        ((3, 5), 5),
        ((4, 7), 47),
        ((5, 8), 13),
        ((3, 7), 101),
    ):
        d = 2**a - 3**m
        words = list(compositions(a, m))
        bad = [w for w in words if rho_of_word(w) % abs(d) == 0]
        checker.check(
            f'witness-free cell ({m}, {a}): D = {d}, |inventory| = '
            f'{len(words)}, zero divisibility hits',
            d == want_d and len(bad) == 0,
        )


def check_contrast(checker: Checker) -> None:
    """Leg 4: (7, 11) divisibility fails exactly off the 17-cycle's rotations."""
    m, a = 7, 11
    d = 2**a - 3**m
    words = list(compositions(a, m))
    div_words = {w for w in words if rho_of_word(w) % abs(d) == 0}
    word17 = cycle_word(17, -1, 7)
    rotations = {word17[i:] + word17[:i] for i in range(7)}
    checker.check(
        '(7, 11): D = -139 and the inventory has 210 words',
        d == -139 and len(words) == 210,
    )
    checker.check(
        '(7, 11): divisibility hits = exactly the 7 rotations of the 17-cycle word',
        div_words == rotations and len(rotations) == 7,
    )
    quotients = sorted(rho_of_word(w) // 139 for w in rotations)
    checker.check(
        '(7, 11): rho/139 over the rotations = {17, 25, 37, 41, 55, 61, 91}',
        quotients == [17, 25, 37, 41, 55, 61, 91],
    )


def check_boundary_example(checker: Checker) -> None:
    """Leg 6: the mu-invariant oriented sentence in cell (2, 3)."""
    m, a = 2, 3
    d = 2**a - 3**m
    ok = True
    for word in compositions(a, m):
        rho = rho_of_word(word)
        for c in (+1, -1):
            x = Fraction(c * rho, d)
            if x.denominator == 1 and not c * x < 0:
                ok = False
    checker.check(
        'boundary example (2, 3): every integral solution satisfies '
        'c x < 0 on BOTH fibers (mu-invariant, oriented, exclusionary)',
        ok,
    )


# ----------------------------------------------------------------- main


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L157: mirror fiber isomorphism, witness cells, '
        'witness-free certificates, and the localization '
        'equivalence.'
    ).parse_args()
    checker = Checker()
    m_max, a_max = (6, 10) if arguments.quick else (8, 12)
    check_anchors(checker)
    check_mirror_and_localization(checker, m_max, a_max)
    check_certificates(checker)
    check_contrast(checker)
    check_boundary_example(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
