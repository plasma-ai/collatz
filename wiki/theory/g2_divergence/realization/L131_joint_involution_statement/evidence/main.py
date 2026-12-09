#!/usr/bin/env python3
"""Evidence for L131 (joint involution statement).

What this checks
----------------
1. The ord table: ord_{2^j}(3) = 1, 2, 2, 4, 8, 16, 32, 64 for
   j = 1..8 by direct computation -- the support-law thresholds.
2. Chain coding, exhaustively per word for l <= 12 (l <= 8 quick),
   both signs: the 2^l mixed-congruence solutions are exactly the
   2^l classes (word <-> class bijection); u is integral; the
   chain-derived state equals the orbit state (3^a, T_eps^l(s)) --
   derived through the congruence, corroborated against the orbit;
   the window form holds: u mod 2^j = ((3^a s + c) mod 2^(l+j))/2^l.
3. Lemma 1 (chain transport), exhaustively per word at the same
   levels: c_-(w) = -c_+(w); s_-(w) = (-s_+(w)) mod 2^l;
   u_-(w) = 3^a - u_+(w) for every word except all-E; the all-E
   word is the fixed point (1, 0) in both signs; only the all-E
   word has s_+ = 0 (the valuation argument's conclusion).
4. State sets S_eps(l) for l <= 22 (l <= 14 quick), each sign
   derived independently through its own mixed congruences via the
   prefix recursion on chain data (a, c) -- never through orbit
   iteration: count identity |S_-(l)| = |S_+(l)| at every l; count
   prefix |S_+(l)| = 2, 4, 7, 12, 21, 38 at l = 1..6; set-level
   involution S_-(l) = phi(S_+(l) - {(1,0)}) union {(1,0)} with
   phi(A, u) = (A, A - u).
5. The deviation table Delta(l, j) = |pi_j(S_-(l))| - |pi_j(S_+(l))|
   on l <= 22, j <= 8 (l <= 14 quick): EXACTLY the 12 pinned cells
   (1,1) (2,2) (2,3) (3,2) (3,3) (4,4) (5,4) (6,4) (8,5) (9,5)
   (16,6) (17,6), all Delta = +1 (the quick range holds the 10
   cells with l <= 14); the boundary law [(1,0) in pi_j(S')] -
   [(1,1) in pi_j(S')], S' = S_+(l) - {(1,0)}, reproduces Delta at
   EVERY (l, j); every cell obeys the support law l >= ord_{2^j}(3);
   columns j = 7, 8 are empty in range (first possible cells at
   l = 32, 64).
6. Column openings (m = 3): for each j with ord_{2^j}(3) <= the
   sweep depth, the first cell in column j sits exactly at
   l = ord_{2^j}(3) with Delta = +1 -- the m = 3 branch of the
   column-opening trichotomy (L106).
7. The m = 5 prediction: the same chain recursion with multiplier 5
   on l <= 10, j <= 4: the first cell in column 1 is (1, 1) with
   Delta = -1 (the opening state u* = 3 is 1 mod 2) and there is NO
   (1, 2) cell (u* = 3 is neither 0 nor 1 mod 4: the silent
   branch) -- the (5,-1) first-cell sign flip predicted through the
   backward dictionary.

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.2 s (--quick), ~18 s (full; the exhaustive 2^l chain
sweep at l = 15..22 dominates).
"""

from __future__ import annotations

import sys
from typing import Any

from tools import Checker, evidence_parser

ORD_TABLE = {1: 1, 2: 2, 3: 2, 4: 4, 5: 8, 6: 16, 7: 32, 8: 64}
CELLS = {
    (1, 1),
    (2, 2),
    (2, 3),
    (3, 2),
    (3, 3),
    (4, 4),
    (5, 4),
    (6, 4),
    (8, 5),
    (9, 5),
    (16, 6),
    (17, 6),
}
COUNT_PREFIX = {1: 2, 2: 4, 3: 7, 4: 12, 5: 21, 6: 38}

# ------------------------------------------------------- chain algebra


def ord2j(m: Any, j: Any) -> Any:
    """Multiplicative order of m modulo 2^j (m odd, j >= 1)."""
    modulus, order, power = 1 << j, 1, m % (1 << j)
    while power != 1:
        power = power * m % modulus
        order += 1
    return order


def word_chain_data(word: Any, m: Any, eps: Any) -> Any:
    """(a, c_eps) for a parity word (tuple of 0 = E / 1 = O bits)."""
    a = sum(word)
    c = 0
    rank = 0
    for position, bit in enumerate(word):
        if bit:
            rank += 1
            c += m ** (a - rank) * (1 << position)
    return a, eps * c


def solve_state(a: Any, c: Any, ell_idx: Any, m: Any) -> Any:
    """(s, u) from the mixed congruence m^a s + c == 0 (mod 2^l)."""
    modulus = 1 << ell_idx
    s = (-c * pow(m, -a, modulus)) % modulus
    numerator = m**a * s + c
    if not (numerator % modulus == 0):
        raise AssertionError('check failed: numerator % modulus == 0')
    return s, numerator >> ell_idx


def orbit_state(s: Any, ell_idx: Any, m: Any, eps: Any) -> Any:
    """(m^a, T_eps^l(s)) by direct orbit iteration (corroboration)."""
    a, value = 0, s
    for _ in range(ell_idx):
        if value % 2:
            value = (m * value + eps) // 2
            a += 1
        else:
            value //= 2
    return a, value


# -------------------------------------------------- exhaustive levels


def check_words(checker: Checker, lmax: Any, m: Any = 3) -> None:
    """Checks 2-3: per-word chain coding + transport, l <= lmax."""
    ok_bijection = ok_integral = ok_orbit = ok_window = True
    ok_negc = ok_negs = ok_phi = ok_fixed = ok_zero = True
    for ell_idx in range(1, lmax + 1):
        seen_plus = set()
        for index in range(1 << ell_idx):
            word = tuple((index >> i) & 1 for i in range(ell_idx))
            a, c_plus = word_chain_data(word, m, +1)
            _, c_minus = word_chain_data(word, m, -1)
            ok_negc &= c_minus == -c_plus
            s_plus, u_plus = solve_state(a, c_plus, ell_idx, m)
            s_minus, u_minus = solve_state(a, c_minus, ell_idx, m)
            seen_plus.add(s_plus)
            ok_integral &= (m**a * s_plus + c_plus) % (1 << ell_idx) == 0
            ok_orbit &= orbit_state(s_plus, ell_idx, m, +1) == (a, u_plus)
            ok_orbit &= orbit_state(s_minus, ell_idx, m, -1) == (a, u_minus)
            for j in range(1, 5):
                window = (m**a * s_plus + c_plus) % (1 << (ell_idx + j))
                ok_window &= u_plus % (1 << j) == window >> ell_idx
            ok_negs &= s_minus == (-s_plus) % (1 << ell_idx)
            if any(word):
                ok_phi &= u_minus == m**a - u_plus
                ok_zero &= s_plus != 0
            else:
                ok_fixed &= (a, s_plus, u_plus) == (0, 0, 0)
                ok_fixed &= (s_minus, u_minus) == (0, 0)
        ok_bijection &= len(seen_plus) == 1 << ell_idx
    checker.check(f'word <-> class bijection at every l <= {lmax}', ok_bijection)
    checker.check('u integral (congruence solution) at every word', ok_integral)
    checker.check('chain state == orbit state, both signs, every word', ok_orbit)
    checker.check('window form u mod 2^j = (m^a s + c mod 2^(l+j))/2^l', ok_window)
    checker.check('c_-(w) = -c_+(w) at every word', ok_negc)
    checker.check('transport (a): s_- = -s_+ mod 2^l at every word', ok_negs)
    checker.check('transport (b): u_- = 3^a - u_+ off the all-E word', ok_phi)
    checker.check('all-E word is the fixed point (1,0) in both signs', ok_fixed)
    checker.check('only the all-E word has s_+ = 0', ok_zero)


def level_sweep(lmax: Any, m: Any) -> Any:
    """Per-level state sets by prefix recursion on chain data.

    Returns {l: (S_plus, S_minus)} with states keyed (a, u); each
    sign solved through its own mixed congruence, no orbit calls.
    """
    exponents = [0]
    constants = [0]
    result = {}
    for ell_idx in range(1, lmax + 1):
        shift = 1 << (ell_idx - 1)
        exponents = exponents + [a + 1 for a in exponents]
        constants = constants + [m * c + shift for c in constants]
        modulus = 1 << ell_idx
        inv_m = pow(m, -1, modulus)
        powers = [1]
        inverses = [1]
        for _ in range(ell_idx):
            powers.append(powers[-1] * m)
            inverses.append(inverses[-1] * inv_m % modulus)
        s_plus, s_minus = set(), set()
        for a, c in zip(exponents, constants):
            power = powers[a]
            s = (-c * inverses[a]) % modulus
            if not ((power * s + c) % modulus == 0):
                raise AssertionError('check failed: (power * s + c) % modulus == 0')
            s_plus.add((a, (power * s + c) >> ell_idx))
            s = (c * inverses[a]) % modulus
            if not ((power * s - c) % modulus == 0):
                raise AssertionError('check failed: (power * s - c) % modulus == 0')
            s_minus.add((a, (power * s - c) >> ell_idx))
        result[ell_idx] = (s_plus, s_minus)
    return result


def deviation_table(levels: Any, m: Any, jmax: Any) -> Any:
    """{(l, j): Delta} over the swept levels, nonzero entries only."""
    table = {}
    for ell_idx, (s_plus, s_minus) in levels.items():
        for j in range(1, jmax + 1):
            mask = (1 << j) - 1
            reduced_plus = {(pow(m, a, 1 << j), u & mask) for a, u in s_plus}
            reduced_minus = {(pow(m, a, 1 << j), u & mask) for a, u in s_minus}
            delta = len(reduced_minus) - len(reduced_plus)
            if delta:
                table[(ell_idx, j)] = delta
    return table


def check_levels(checker: Checker, lmax: Any, m: Any = 3, jmax: Any = 8) -> None:
    """Checks 4-6: sweep, involution, deviation table, openings."""
    levels = level_sweep(lmax, m)
    ok_counts = all(len(sp) == len(sm) for sp, sm in levels.values())
    checker.check(f'count identity |S_-(l)| = |S_+(l)|, l <= {lmax}', ok_counts)
    checker.check(
        'count prefix 2, 4, 7, 12, 21, 38 at l = 1..6',
        all(
            len(levels[ell_idx][0]) == COUNT_PREFIX[ell_idx]
            for ell_idx in COUNT_PREFIX
            if ell_idx <= lmax
        ),
    )
    ok_involution = True
    for s_plus, s_minus in levels.values():
        transported = {(a, m**a - u) for a, u in s_plus if (a, u) != (0, 0)}
        ok_involution &= s_minus == transported | {(0, 0)}
    checker.check('S_-(l) = phi(S_+(l) - {(1,0)}) union {(1,0)}', ok_involution)

    table = deviation_table(levels, m, jmax)
    expected = {cell: 1 for cell in CELLS if cell[0] <= lmax}
    checker.check(
        f'deviation table on l <= {lmax}, j <= {jmax} is exactly the '
        f'{len(expected)} pinned cells, all Delta = +1',
        table == expected,
    )
    checker.check(
        'support law l >= ord_{2^j}(3) at every cell',
        all(ell_idx >= ORD_TABLE[j] for ell_idx, j in table),
    )
    checker.check('columns j = 7, 8 empty in range', all(j < 7 for _l, j in table))

    ok_boundary = True
    for ell_idx, (s_plus, _s_minus) in levels.items():
        pruned = [(a, u) for a, u in s_plus if (a, u) != (0, 0)]
        for j in range(1, jmax + 1):
            mask = (1 << j) - 1
            reduced = {(pow(m, a, 1 << j), u & mask) for a, u in pruned}
            law = ((1, 0) in reduced) - ((1, 1 & mask) in reduced)
            ok_boundary &= law == table.get((ell_idx, j), 0)
    checker.check('boundary law reproduces Delta at every (l, j)', ok_boundary)

    for j in range(1, jmax + 1):
        opening = ORD_TABLE[j]
        if opening > lmax:
            continue
        column = sorted(ell_idx for ell_idx, jj in table if jj == j)
        checker.check(
            f'column j = {j} opens at l = {opening} with Delta = +1',
            column and column[0] == opening and table[(opening, j)] == 1,
        )


def check_m5_prediction(checker: Checker, lmax: Any = 10, jmax: Any = 4) -> None:
    """Check 7: the (5,-1) first-cell flip and the silent (1,2)."""
    levels = level_sweep(lmax, 5)
    table = deviation_table(levels, 5, jmax)
    column1 = sorted(ell_idx for ell_idx, j in table if j == 1)
    checker.check(
        'm = 5: first cell in column 1 is (1,1), Delta = -1',
        column1 and column1[0] == 1 and table[(1, 1)] == -1,
    )
    checker.check('m = 5: no (1, 2) cell (the silent branch)', (1, 2) not in table)
    a_star, c_star = word_chain_data((1,), 5, +1)
    _, u_star = solve_state(a_star, c_star, 1, 5)
    checker.check('m = 5 opening state u* = 3 (1 mod 2, 3 mod 4)', u_star == 3)


# --------------------------------------------------------------- main


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L131: the chain-transport involution (Lemma 1), the '
        'count identity, the 12-cell deviation table on l <= 22, '
        'j <= 8 derived through mixed congruences, the boundary and '
        'support laws, and the m = 5 first-cell sign flip.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()
    checker.check(
        'ord table 1, 2, 2, 4, 8, 16, 32, 64 (j = 1..8)',
        all(ord2j(3, j) == ORD_TABLE[j] for j in ORD_TABLE),
    )
    check_words(checker, lmax=8 if quick else 12)
    check_levels(checker, lmax=14 if quick else 22)
    check_m5_prediction(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
