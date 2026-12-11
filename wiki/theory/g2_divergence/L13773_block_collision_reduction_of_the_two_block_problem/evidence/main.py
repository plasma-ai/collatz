#!/usr/bin/env python3
"""Exact integer and Fraction checks for L13773.

Notation, as on the card. S(M) = M + floor(M/8) = (9 M - e)/8 with e = M mod 8;
D_k = 9^k - 8^k; A(u) = sum_(h < k) 9^(k-1-h) 8^h u_h for a word u of length k;
for a word w of length 2k - 1 the block values are A_j = A(w_j ... w_(j+k-1)),
0 <= j < k. A collision of w is a nonzero b in {-8, ..., 8}^k with
sum_j b_j A_j = 0 mod D_k; J(b) = sum_j b_j 8^(k-1-j) 9^j and
H(b) = sum_j |b_j|. F_k: every binary word of length 2k - 1 has a collision
with |J| >= 9 H. L_k = (64/9)^k/72 + 1 and U_k = 8^(2k)/(64 D_k).

Checks, by clause of the statement:
  0. The dictionary with L9960: for odd x >= 1, the number of leading blocks
     110, 101 of the shortcut parity word (each block and the next start odd)
     equals the number of leading octal digits in {0, 1} of M = (x + 7)/2, with
     110 <-> 1 and 101 <-> 0.
  1. Block algebra used by every clause: 0 <= A(u) <= D_k on binary words, the
     iteration 8^k X_k = 9^k X_0 - A(digits) on integer orbits of either sign,
     and the truncated digit sums sigma_i with X_i - sigma_i =
     (9/8)^i (X_0 - sigma_0).
  2. Clause (a): J(b) != 0 on every nonzero b of the difference box, J
     injective on {0, ..., 8}^k, D_k < 9^k, a collision for every binary word
     and every word over {0, ..., 7} of length 3, and the collision
     enumeration compared with the pairs of box points of equal residue.
  3. Clause (d): the number of binary words of length 2k - 1 with no collision
     of |J| >= 9 H is 2, 4, 0, 0, 0, 0 for k = 1, ..., 6, every collision of
     every word being enumerated until one with |J| >= 9 H appears; the
     minimum over binary words of the maximum of |J|/H is 1, 8, 64, 359/3,
     10715/13 for k = 1, ..., 5, from the complete list of collisions.
  4. Negative control, which must fail the property: over the digits
     {0, ..., 7} at k = 3 the word 20630, followed by the integer 32754, has
     no collision with |J| >= 9 H (its largest |J|/H is 5/9); the full run
     counts 348 such words among the 32768.
  5. The steps of the proof of clause (b), on orbits with any octal digits:
     for every integer 8 <= X < U_k and every collision b of the word of its
     first 2k - 1 digits, with m = sum b_j A_j / D_k, F_0 = sum b_j X_j,
     F_k = sum b_j X_(j+k) and d the largest digit of the word: the block
     identity 8^k (F_k - m) = 9^k (F_0 - m), the equalities F_0 = F_k = m,
     the expansion F_k - sum b_j sigma_(j+k) = (9/8)^k (X - sigma_0) B(9/8),
     the common interval of width d H that holds m and sum b_j sigma_(j+k),
     and |J| (9/8)^k (X - sigma_0) <= d 8^(k-1) H. A control just above U_k
     finds collisions with F_0 != m, so the equalities are not automatic.
  6. Clause (c): (9/8) L_k < U_k for 2 <= k <= 300 and not for k = 1; the
     orbit facts used; and a direct search confirming Q_k (no integer in
     (L_k, U_k) with 2k - 1 leading binary digits) for each k checked in 3.
  7. Clause (e): the inequalities 9^18 > 8^19 and 9^24 > 2^76 behind the
     constants 19 and 22, the bound T <= 22 at the thresholds U_j, and for each
     k with F_k checked the bound 2k - 2 + T <= 19 k - 2 on the number of
     leading binary digits of every integer 2 <= X < U_k.

Input domain: quick mode runs clause (d) for k <= 5 (ratios for k <= 4), step
5 for k = 3, 4, and the single control word; the default full mode adds k = 6
(ratio at k = 5), step 5 at k = 5, and the count over all 32768 words of the
control. Arithmetic: Python integers and fractions.Fraction only; no floating
point enters any comparison. Dependencies: the repository environment
(tools.Checker, tools.evidence_parser). Runtime: a few seconds in quick mode,
under a minute in full mode.

What no check reaches. Clause (b) has no instance: for k <= 6 no integer in
(L_k, U_k) follows a binary word for 2k - 1 steps (step 6), so step 5 tests
the steps of its proof on orbits with larger digits, where the same steps give
the bound with d in place of 1. Clauses (c) and (e) are implications for every
k; the run checks their arithmetic and their conclusions for the k of step 3.
No F_k with k >= 7 is checked.
"""

from __future__ import annotations

import sys
import time
from fractions import Fraction as F
from itertools import product

from tools import Checker, evidence_parser

CONTROL_WORD = (2, 0, 6, 3, 0)
CONTROL_START = 32754
CONTROL_ORBIT = (32754, 36848, 41454, 46635, 52464, 59022)

FAIL_COUNTS = {1: 2, 2: 4, 3: 0, 4: 0, 5: 0, 6: 0}
WORST_RATIOS = {1: F(1), 2: F(8), 3: F(64), 4: F(359, 3), 5: F(10715, 13)}
CONTROL_FAILURES = 348


def block_value(word: tuple[int, ...]) -> int:
    """Return A(u) = sum_h 9^(k-1-h) 8^h u_h."""
    k = len(word)
    return sum(9 ** (k - 1 - h) * 8**h * word[h] for h in range(k))


def modulus_of(k: int) -> int:
    """Return D_k = 9^k - 8^k."""
    return 9**k - 8**k


def weights(k: int) -> list[int]:
    """Return the weights 8^(k-1-j) 9^j of J."""
    return [8 ** (k - 1 - j) * 9**j for j in range(k)]


def window_blocks(word: tuple[int, ...], k: int) -> list[int]:
    """Return the block values A_0, ..., A_(k-1) of a word of length 2k - 1."""
    return [block_value(word[j : j + k]) for j in range(k)]


def dot(left: tuple[int, ...] | list[int], right: tuple[int, ...] | list[int]) -> int:
    """Return the integer inner product of two vectors of equal length."""
    return sum(x * y for x, y in zip(left, right, strict=True))


def height(b: tuple[int, ...]) -> int:
    """Return H(b) = sum_j |b_j|."""
    return sum(abs(x) for x in b)


def follow(start: int, steps: int) -> tuple[list[int], list[int]]:
    """Return X_0, ..., X_steps and the digits X_i mod 8 for i < steps."""
    values, digits = [start], []
    for _ in range(steps):
        digits.append(values[-1] % 8)
        values.append(values[-1] + values[-1] // 8)
    return values, digits


def digit_sums(digits: list[int]) -> list[F]:
    """Return sigma_i = (1/9) sum_t (8/9)^t w_(i+t) over the rest of the word.

    The list has one entry for each i from 0 to the length of the word; the
    last is the empty sum, the exact fraction 0.
    """
    n = len(digits)
    return [
        sum((F(8, 9) ** t * digits[i + t] for t in range(n - i)), F(0)) / 9
        for i in range(n + 1)
    ]


def binary_run(start: int, cap: int) -> int:
    """Return the number of leading digits in {0, 1}, counted up to cap."""
    count, value = 0, start
    while count < cap and value % 8 <= 1:
        value += value // 8
        count += 1
    return count


def collisions(k: int, blocks: list[int], modulus: int):
    """Yield every nonzero b in {-8, ..., 8}^k with sum_j b_j A_j = 0 mod D_k.

    The last min(k // 2, 2) coordinates are tabulated by residue; the leading
    coordinates are enumerated and matched against the table, so the generator
    is complete and can be stopped early.
    """
    reduced = [a % modulus for a in blocks]
    tail_len = min(k // 2, 2)
    head_len = k - tail_len
    table: dict[int, list[tuple[int, ...]]] = {}
    for tail in product(range(-8, 9), repeat=tail_len):
        table.setdefault(dot(tail, reduced[head_len:]) % modulus, []).append(tail)
    for head in product(range(-8, 9), repeat=head_len):
        need = -dot(head, reduced[:head_len]) % modulus
        for tail in table.get(need, ()):
            b = head + tail
            if any(b):
                yield b


def strong_collision(k: int, word: tuple[int, ...]) -> tuple[int, ...] | None:
    """Return a collision with |J| >= 9 H, or None when the word has none."""
    wts = weights(k)
    for b in collisions(k, window_blocks(word, k), modulus_of(k)):
        if abs(dot(b, wts)) >= 9 * height(b):
            return b
    return None


def best_ratio(k: int, word: tuple[int, ...]) -> F:
    """Return the maximum of |J(b)|/H(b) over every collision of the word."""
    wts = weights(k)
    num, den = -1, 1
    for b in collisions(k, window_blocks(word, k), modulus_of(k)):
        j_abs, h = abs(dot(b, wts)), height(b)
        if j_abs * den > num * h:
            num, den = j_abs, h
    return F(num, den)


def text(word: tuple[int, ...]) -> str:
    """Return a word as a string of digits."""
    return ''.join(str(x) for x in word)


def lower_edge(k: int) -> F:
    """Return L_k = (64/9)^k/72 + 1."""
    return F(64, 9) ** k / 72 + 1


def upper_edge(k: int) -> F:
    """Return U_k = 8^(2k)/(64 D_k)."""
    return F(8 ** (2 * k), 64 * modulus_of(k))


def interval_integers(k: int) -> range:
    """Return the integers X with L_k < X < U_k."""
    low = lower_edge(k)
    first = low.numerator // low.denominator + 1
    high = upper_edge(k)
    last = -(-high.numerator // high.denominator) - 1
    return range(first, last + 1)


def below_upper_edge(k: int, first: int) -> range:
    """Return the integers X with first <= X < U_k."""
    high = upper_edge(k)
    return range(first, -(-high.numerator // high.denominator))


def check_l9960_dictionary(quick: bool) -> tuple[bool, str]:
    """Compare leading blocks 110, 101 of x with leading binary digits of M."""
    cap = 6
    for x in range(1, (1 << 13) if quick else (1 << 15), 2):
        value, blocks = x, []
        while len(blocks) < cap:
            y1 = (3 * value + 1) // 2 if value % 2 else value // 2
            y2 = (3 * y1 + 1) // 2 if y1 % 2 else y1 // 2
            y3 = (3 * y2 + 1) // 2 if y2 % 2 else y2 // 2
            parities = (value % 2, y1 % 2, y2 % 2)
            if parities not in ((1, 1, 0), (1, 0, 1)) or y3 % 2 == 0:
                break
            blocks.append(1 if parities == (1, 1, 0) else 0)
            value = y3
        m = (x + 7) // 2
        values, digits = follow(m, cap)
        run = binary_run(m, cap)
        if run != len(blocks) or digits[:run] != blocks:
            return False, f'x = {x}: blocks {blocks}, digits {digits}'
        if 2 * values[run] - 7 != value:
            return False, f'x = {x}: endpoint mismatch'
    if any(binary_run(m, 1) for m in range(2, 8)):
        return False, 'an integer in 2..7 has a binary digit'
    if binary_run(0, 50) != 50 or binary_run(1, 50) != 50:
        return False, 'the fixed points 0 and 1 are not binary'
    return True, ''


def check_block_algebra() -> tuple[bool, str]:
    """Check the range of A, the block iteration and the truncated digit sums."""
    for k in range(1, 11):
        d_k = modulus_of(k)
        if block_value((1,) * k) != d_k or block_value((0,) * k) != 0:
            return False, f'k = {k}: constant blocks'
        if any(not 0 <= block_value(u) <= d_k for u in product((0, 1), repeat=k)):
            return False, f'k = {k}: a binary block value leaves [0, D_k]'
    for start in range(-300, 3000):
        values, digits = follow(start, 9)
        if any(8 * values[i + 1] != 9 * values[i] - digits[i] for i in range(9)):
            return False, f'X = {start}: one step'
        for k in range(1, 10):
            if 8**k * values[k] != 9**k * start - block_value(tuple(digits[:k])):
                return False, f'X = {start}, k = {k}: block iteration'
    lam = F(9, 8)
    for start in range(8, 400):
        for k in (1, 2, 3, 4):
            n = 2 * k - 1
            values, digits = follow(start, n)
            sigma = digit_sums(digits)
            top = max(digits)
            if any(not isinstance(s, F) for s in sigma):
                return False, f'X = {start}, k = {k}: sigma is not exact'
            if any(not 0 <= s <= top for s in sigma) or sigma[n] != 0:
                return False, f'X = {start}, k = {k}: range of sigma'
            if top and any(s >= top for s in sigma):
                return False, f'X = {start}, k = {k}: sigma reaches the top digit'
            if any(
                values[i] - sigma[i] != lam**i * (start - sigma[0])
                for i in range(n + 1)
            ):
                return False, f'X = {start}, k = {k}: geometric part'
    return True, ''


def check_clause_a(quick: bool) -> tuple[bool, str]:
    """Check that J never vanishes, is injective on the box, and collisions exist."""
    for k in range(1, 4 if quick else 5):
        wts = weights(k)
        for b in product(range(-8, 9), repeat=k):
            if not any(b):
                continue
            first = next(j for j in range(k) if b[j])
            j_val = dot(b, wts)
            if j_val == 0 or j_val % 9**first:
                return False, f'k = {k}, b = {b}: J vanishes or loses 9^j'
            if (j_val // 9**first - b[first] * 8 ** (k - 1 - first)) % 9:
                return False, f'k = {k}, b = {b}: residue of J/9^j modulo 9'
    for k in range(1, 5 if quick else 6):
        wts = weights(k)
        if len({dot(c, wts) for c in product(range(9), repeat=k)}) != 9**k:
            return False, f'k = {k}: J is not injective on the box'
    if any(not 0 < modulus_of(k) < 9**k for k in range(1, 61)):
        return False, 'D_k is not below 9^k'
    for k in range(1, 5 if quick else 6):
        for word in product((0, 1), repeat=2 * k - 1):
            found = next(collisions(k, window_blocks(word, k), modulus_of(k)), None)
            if found is None:
                return False, f'k = {k}: no collision for {text(word)}'
    for word in product(range(8), repeat=3):
        if next(collisions(2, window_blocks(word, 2), modulus_of(2)), None) is None:
            return False, f'k = 2: no collision for {text(word)}'
    # the enumeration against the definition by pairs of box points
    for k in (1, 2, 3):
        d_k = modulus_of(k)
        for word in product((0, 1), repeat=2 * k - 1):
            blocks = window_blocks(word, k)
            classes: dict[int, list[tuple[int, ...]]] = {}
            for c in product(range(9), repeat=k):
                classes.setdefault(dot(c, blocks) % d_k, []).append(c)
            from_pairs = {
                tuple(x - y for x, y in zip(c, c2, strict=True))
                for members in classes.values()
                for c in members
                for c2 in members
                if c != c2
            }
            if from_pairs != set(collisions(k, blocks, d_k)):
                return False, f'k = {k}: enumeration differs for {text(word)}'
    return True, ''


def check_clause_d(quick: bool) -> tuple[bool, str, list[int]]:
    """Decide F_k on every binary word and pin the worst ratios."""
    holds = []
    for k in range(1, 6 if quick else 7):
        failing = [
            text(word)
            for word in product((0, 1), repeat=2 * k - 1)
            if strong_collision(k, word) is None
        ]
        print(
            f'    k = {k}: {len(failing)} of {2 ** (2 * k - 1)} binary words '
            f'have no collision with |J| >= 9 H'
        )
        if len(failing) != FAIL_COUNTS[k]:
            return False, f'k = {k}: {len(failing)} failing words {failing[:8]}', holds
        if k == 2 and failing != ['001', '010', '101', '110']:
            return False, f'k = 2: failing words {failing}', holds
        if not failing:
            holds.append(k)
    for k in range(1, 5 if quick else 6):
        ratios = {
            word: best_ratio(k, word) for word in product((0, 1), repeat=2 * k - 1)
        }
        worst = min(ratios.values())
        witnesses = [text(word) for word, r in ratios.items() if r == worst]
        print(f'    k = {k}: least maximal |J|/H = {worst} at {witnesses[:4]}')
        if worst != WORST_RATIOS[k]:
            return False, f'k = {k}: worst ratio {worst}', holds
        below = sum(1 for r in ratios.values() if r < 9)
        if below != FAIL_COUNTS[k]:
            return False, f'k = {k}: {below} words with every ratio below 9', holds
        if k == 4 and witnesses != ['0110100', '1001011']:
            return False, f'k = 4: witnesses {witnesses}', holds
    return True, '', holds


def check_negative_control(quick: bool) -> tuple[bool, str]:
    """Check that the eight-digit control fails the property F_3."""
    values, digits = follow(CONTROL_START, 5)
    if tuple(values) != CONTROL_ORBIT or tuple(digits) != CONTROL_WORD:
        return False, f'orbit of {CONTROL_START}: {values}, digits {digits}'
    if strong_collision(3, CONTROL_WORD) is not None:
        return False, 'the control word has a collision with |J| >= 9 H'
    ratio = best_ratio(3, CONTROL_WORD)
    if ratio != F(5, 9):
        return False, f'largest |J|/H on the control word is {ratio}'
    if strong_collision(3, (0, 0, 0, 1, 0)) is None:
        return False, 'the detector rejects a binary word that has ratio 64'
    if not quick:
        failing = [
            word
            for word in product(range(8), repeat=5)
            if strong_collision(3, word) is None
        ]
        print(
            f'    k = 3, digits 0..7: {len(failing)} of {8**5} words have no '
            f'collision with |J| >= 9 H'
        )
        if len(failing) != CONTROL_FAILURES or CONTROL_WORD not in failing:
            return False, f'{len(failing)} failing eight-digit words'
        if any(max(word) <= 1 for word in failing):
            return False, 'a binary word fails among the eight-digit words'
    return True, ''


def check_clause_b_steps(quick: bool) -> tuple[bool, str]:
    """Check each step of the proof of clause (b) on orbits with any digits."""
    lam = F(9, 8)
    for k in (3, 4) if quick else (3, 4, 5):
        d_k, wts, n = modulus_of(k), weights(k), 2 * k - 1
        tested = 0
        for start in below_upper_edge(k, 8):
            values, digits = follow(start, n)
            blocks = window_blocks(tuple(digits), k)
            sigma = digit_sums(digits)
            top = max(digits)
            for b in collisions(k, blocks, d_k):
                m, rem = divmod(dot(b, blocks), d_k)
                f_0, f_k = dot(b, values[:k]), dot(b, values[k : 2 * k])
                if rem or 8**k * (f_k - m) != 9**k * (f_0 - m):
                    return False, f'k = {k}, X = {start}, b = {b}: block identity'
                if f_0 != m or f_k != m:
                    return False, f'k = {k}, X = {start}, b = {b}: F_0, F_k, m differ'
                b_lam = sum((x * lam**j for j, x in enumerate(b)), F(0))
                j_val = dot(b, wts)
                if j_val != 8 ** (k - 1) * b_lam:
                    return False, f'k = {k}, b = {b}: J is not 8^(k-1) B(9/8)'
                rest = sum((x * sigma[j + k] for j, x in enumerate(b)), F(0))
                if f_k - rest != lam**k * (start - sigma[0]) * b_lam:
                    return False, f'k = {k}, X = {start}, b = {b}: expansion of F_k'
                plus = sum(x for x in b if x > 0)
                minus = sum(-x for x in b if x < 0)
                if not (-top * minus <= m <= top * plus):
                    return False, f'k = {k}, X = {start}, b = {b}: range of m'
                if not (-top * minus <= rest <= top * plus):
                    return (
                        False,
                        f'k = {k}, X = {start}, b = {b}: range of the digit sums',
                    )
                if abs(j_val) * lam**k * (start - sigma[0]) > top * 8 ** (
                    k - 1
                ) * height(b):
                    return False, f'k = {k}, X = {start}, b = {b}: final bound'
                tested += 1
        print(f'    k = {k}: {tested} collisions on the orbits of 8 <= X < U_k')
        if tested == 0:
            return False, f'k = {k}: no collision was tested'
        # just above U_k the equalities F_0 = m must be able to fail
        high = upper_edge(k)
        first = -(-high.numerator // high.denominator)
        unpinned = 0
        for start in range(first, first + 200):
            values, digits = follow(start, n)
            blocks = window_blocks(tuple(digits), k)
            for b in collisions(k, blocks, d_k):
                m, rem = divmod(dot(b, blocks), d_k)
                f_0, f_k = dot(b, values[:k]), dot(b, values[k : 2 * k])
                if rem or 8**k * (f_k - m) != 9**k * (f_0 - m) or (f_0 - m) % 8**k:
                    return False, f'k = {k}, X = {start}, b = {b}: identity above U_k'
                unpinned += f_0 != m
        if unpinned == 0:
            return False, f'k = {k}: no collision with F_0 != m above U_k'
    return True, ''


def check_clause_c(holds: list[int]) -> tuple[bool, str]:
    """Check the interval inequality, the orbit facts and Q_k by direct search."""
    lam = F(9, 8)
    if lam * lower_edge(1) < upper_edge(1):
        return False, 'the interval inequality holds at k = 1'
    for k in range(2, 301):
        if not lam * lower_edge(k) < upper_edge(k):
            return False, f'k = {k}: (9/8) L_k >= U_k'
        if (lam * lower_edge(k) < upper_edge(k)) != (
            72 * (1 - F(8, 9) ** k) < F(512, 81) ** k
        ):
            return False, f'k = {k}: the reduced inequality disagrees'
        if upper_edge(k) != F(8**k) / (64 * (lam**k - 1)):
            return False, f'k = {k}: the two forms of U_k differ'
    if F(512, 81) ** 3 <= 72:
        return False, '(512/81)^3 <= 72'
    for value in range(8, 20000):
        nxt = value + value // 8
        if nxt < value + 1 or 8 * nxt > 9 * value:
            return False, f'M = {value}: growth of one step'
    if len(interval_integers(1)) != 0 or list(interval_integers(2)) != [2, 3]:
        return False, 'the intervals at k = 1, 2'
    for k in [1, 2, *holds]:
        inside = interval_integers(k)
        if any(binary_run(x, 2 * k - 1) == 2 * k - 1 for x in inside):
            return False, f'k = {k}: an integer of the interval follows a binary word'
        span = f'{inside[0]}..{inside[-1]}' if len(inside) else 'none'
        print(
            f'    k = {k}: integers in (L_k, U_k): {span}; none has '
            f'{2 * k - 1} leading binary digits'
        )
    return True, ''


def check_clause_e(holds: list[int]) -> tuple[bool, str]:
    """Check the constants of clause (e) and its bound where F_k was checked."""
    lam = F(9, 8)
    if not (9**18 > 8**19 and lam**17 > F(64, 9)):
        return False, '(9/8)^17 <= 64/9'
    if not (9**24 > 2**76 and lam**22 > F(1024, 81)):
        return False, '(9/8)^22 <= 1024/81'
    if upper_edge(2) != F(64, 17):
        return False, 'U_2 is not 64/17'
    for k in range(2, 301):
        if not upper_edge(k) > F(64, 9) ** k / 64 or upper_edge(k) <= 2:
            return False, f'k = {k}: lower bound for U_k'
    # T <= 22 at the integers next to each threshold U_(k-1), the worst case
    for k in range(3, 121):
        prev = upper_edge(k - 1)
        base = -(-prev.numerator // prev.denominator)
        for x in range(base, base + 3):
            if not x < upper_edge(k):
                continue
            if not F(64, 9) ** (k - 1) < 64 * x:
                return False, f'k = {k}, X = {x}: (64/9)^(k-1) >= 64 X'
            wait = next(t for t in range(400) if lam**t * (x - 1) > F(64, 9) ** k / 72)
            if wait > 22:
                return False, f'k = {k}, X = {x}: T = {wait}'
    # the bound of (e) for each k at which F_k was checked in this run
    for k in holds:
        longest = 0
        for x in below_upper_edge(k, 2):
            wait = next(t for t in range(400) if lam**t * (x - 1) > F(64, 9) ** k / 72)
            run = binary_run(x, 20 * k)
            longest = max(longest, run)
            if wait > 17 * k or run > 2 * k - 2 + wait:
                return False, f'k = {k}, X = {x}: run {run}, T = {wait}'
        print(
            f'    k = {k}: at most {longest} leading binary digits on '
            f'2 <= X < U_k, against the bound {19 * k - 2}'
        )
    return True, ''


def main(argv: list[str] | None = None) -> int:
    """Run the L13773 checks and return the process exit code."""
    parser = evidence_parser(
        'Check L13773: collisions of overlapping blocks modulo 9^k - 8^k, the '
        'finite property F_k for small k, and the steps of the reduction of '
        'the two-block problem to F_k.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(
        f'L13773 checks [{"quick" if quick else "full"}, exact integers and fractions]'
    )

    ok, detail = check_l9960_dictionary(quick)
    chk.check(
        'Dictionary with L9960: blocks 110, 101 of x against binary digits of (x + 7)/2',
        ok,
        detail,
    )
    ok, detail = check_block_algebra()
    chk.check(
        'Block algebra: range of A on binary words, block iteration, truncated digit sums',
        ok,
        detail,
    )
    ok, detail = check_clause_a(quick)
    chk.check(
        'Clause (a): J never vanishes on the difference box, is injective on the box, '
        'and every word has a collision',
        ok,
        detail,
    )
    ok, detail, holds = check_clause_d(quick)
    chk.check(
        'Clause (d): F_1, F_2 fail on 2 and 4 words, F_k holds for '
        f'3 <= k <= {5 if quick else 6}, worst ratios 1, 8, 64, 359/3'
        f'{"" if quick else ", 10715/13"}',
        ok,
        detail,
    )
    ok, detail = check_negative_control(quick)
    chk.check(
        'Negative control: the eight-digit word 20630 of the integer 32754 fails F_3'
        f'{"" if quick else ", as do 348 of the 32768 words"}',
        ok,
        detail,
    )
    ok, detail = check_clause_b_steps(quick)
    chk.check(
        'Clause (b), steps of the proof: block identity, F_0 = F_k = m, expansion '
        f'and final bound for 8 <= X < U_k, k = 3, 4{"" if quick else ", 5"}',
        ok,
        detail,
    )
    ok, detail = check_clause_c(holds)
    chk.check(
        'Clause (c): (9/8) L_k < U_k for 2 <= k <= 300, orbit growth, and Q_k by '
        'direct search where F_k was checked',
        ok,
        detail,
    )
    ok, detail = check_clause_e(holds)
    chk.check(
        'Clause (e): constants 19 and 22, and the run bound 2k - 2 + T on 2 <= X < U_k',
        ok,
        detail,
    )

    print(f'L13773 elapsed: {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
