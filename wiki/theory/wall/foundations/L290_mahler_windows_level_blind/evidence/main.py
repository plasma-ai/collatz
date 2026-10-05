#!/usr/bin/env python3
"""Evidence for L290 (finite Mahler/Fourier windows level-blind and
size-blind).

What this checks
----------------
1. Exact certificates: 6^39 > 2^100 (log2/log6 < 39/100), 2^3 > 6
   (1/3 < log2/log6), 2^5 < 6^2 (log2/log6 < 2/5: nu_7 in-window),
   2^60 > 6^23, and the window ordering 1/3 < 39/100 < 2/5 <
   41/100 < 1/2 as exact rationals.
2. Dictionary (1a): the Terras level-m bijection -- the 2^m odd
   shortcut parity prefixes of the residues mod 2^m are pairwise
   distinct -- exhaustively at every level m <= 8 (quick: 6).
3. Dictionary (1b): for EVERY C-itinerary word w of length 10
   realized mod 2^16, the set of residues whose itinerary starts
   with w is exactly ONE class mod 2^(z(w) + e(w)) (z = #0s,
   e = ending flag) -- brute force over all of Z/2^16
   (quick: length 8 mod 2^12).
4. Dictionary (1c): the psi-recoded prefix words w_r are
   golden-mean with |w_r| = m + #1s <= 2m at every level m <= 6,
   and (level <= 4) the residues whose C-itinerary starts with w_r
   are exactly r mod 2^m.
5. Pair construction (4a)/(4c): every window of length 200 and 201
   of the periodic tail (10010)^infinity has 1-count within 2 of
   2L/5 and frequency inside [39/100, 41/100]; the dilution
   inequalities 2(L0 - 2m - 1)/5 - 2 >= (39/100) L0 and
   2 L0/5 + 2 + m <= (41/100) L0 hold at L0 = 100m + 240 for every
   m <= 8; and the patched sequences w_r 0 (10010)^infinity keep
   every inspected factor in-window (m <= 4, both lengths L0 and
   L0 + 1, first 60 start positions).
6. Exclusion instance (4a): every length-53 window of the
   convergent tail (100)^infinity has 1-frequency strictly below
   39/100 (the trivial-cycle instance 100 * 1 < 39 * 3 checked as
   integers).
7. Y (4b): C(0) = 0, C(1) = 4 = 2^2, C(2^j) = 2^(j-1) for
   j <= 60 -- Y = {0} u {2^j} is C-invariant with unbounded
   positive trace.
8. The -7 witness (5): the C-orbit of -7 closes as the 5-cycle
   (-7, -20, -10, -5, -14) with itinerary (10010), odd-mass exactly
   2/5 inside [39/100, 41/100] and above log2/log6 (2^5 < 6^2),
   and every element negative: empty positive trace.

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.2 s (--quick: bijection m <= 6, one-class words of
length 8 mod 2^12), ~0.25 s (default = full: bijection m <= 8,
one-class words of length 10 mod 2^16).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

# ------------------------------------------------------ the map C

def c_extended(n):
    """The residue-branch formula literally (the tools map is
    Z+-domain; the 2-adic extension applies the same formula, and
    the pair construction needs 0 and the negative cycle)."""
    return 3 * n + 1 if n % 2 else n // 2


def c_itinerary(x, length):
    out = []
    for _ in range(length):
        out.append(x % 2)
        x = c_extended(x)
    return tuple(out)


def shortcut_prefix(r, m):
    """First m shortcut parities of r (depends only on r mod 2^m)."""
    x, out = r, []
    for _ in range(m):
        if x % 2:
            out.append(1)
            x = (3 * x + 1) // 2
        else:
            out.append(0)
            x //= 2
    return tuple(out)


def psi(tpref):
    """Block substitution 0 -> 0, 1 -> 10."""
    return ''.join('10' if t else '0' for t in tpref)


WINDOW_LO, WINDOW_HI = Fraction(39, 100), Fraction(41, 100)


def check_certificates(checker):
    checker.check('6^39 > 2^100 (log2/log6 < 39/100)', 6**39 > 2**100)
    checker.check('2^3 > 6 (1/3 < log2/log6)', 2**3 > 6)
    checker.check('2^5 < 6^2 (log2/log6 < 2/5: nu_7 in-window)',
                  2**5 < 6**2)
    checker.check('2^60 > 6^23 (23/60 < log2/log6)', 2**60 > 6**23)
    checker.check(
        'window ordering 1/3 < 39/100 < 2/5 < 41/100 < 1/2',
        Fraction(1, 3) < WINDOW_LO < Fraction(2, 5) < WINDOW_HI
        < Fraction(1, 2))


def check_terras(checker, m_max):
    ok = all(len({shortcut_prefix(r, m) for r in range(2**m)}) == 2**m
             for m in range(1, m_max + 1))
    checker.check(
        f'Terras bijection: 2^m distinct shortcut prefixes at every '
        f'level m <= {m_max}, exhaustive', ok)


def check_one_class(checker, word_len, level_bits):
    by_word = {}
    for x in range(2**level_bits):
        by_word.setdefault(c_itinerary(x, word_len), []).append(x)
    ok = True
    for w, xs in by_word.items():
        z = w.count(0)
        lvl = z + w[-1]
        ok = ok and lvl <= level_bits
        ok = ok and xs == list(range(xs[0] % 2**lvl, 2**level_bits,
                                     2**lvl))
    checker.check(
        f'(1b) every realized C-itinerary word of length {word_len} '
        f'cuts exactly one class mod 2^(z + e), brute force mod '
        f'2^{level_bits} ({len(by_word)} words)', ok)


def check_prefix_words(checker):
    ok = True
    for m in range(1, 7):
        for r in range(2**m):
            w = psi(shortcut_prefix(r, m))
            ok = (ok and '11' not in w
                  and len(w) == m + w.count('1') and len(w) <= 2 * m)
    checker.check(
        'psi-recoded prefix words w_r are GM with |w_r| = m + ones '
        '<= 2m, m <= 6', ok)
    ok = True
    for m in range(1, 5):
        for r in range(2**m):
            w = psi(shortcut_prefix(r, m))
            hits = [x for x in range(2**12)
                    if c_itinerary(x, len(w)) == tuple(int(b) for b in w)]
            ok = ok and hits == list(range(r, 2**12, 2**m))
    checker.check(
        '(1c) the C-itinerary cylinder of w_r is exactly r mod 2^m, '
        'm <= 4, brute force mod 2^12', ok)


def check_pair_arithmetic(checker):
    tail = '10010' * 200
    ok = all(
        abs(Fraction(tail[i:i + L].count('1')) - Fraction(2 * L, 5)) <= 2
        and WINDOW_LO <= Fraction(tail[i:i + L].count('1'), L) <= WINDOW_HI
        for L in (200, 201) for i in range(500))
    checker.check(
        'periodic tail (10010)^inf: every window of length 200/201 has '
        '1-count within 2 of 2L/5 and in-window frequency', ok)
    ok = True
    for m in range(1, 9):
        L0 = 100 * m + 240
        lo = Fraction(2 * (L0 - 2 * m - 1), 5) - 2
        hi = Fraction(2 * L0, 5) + 2 + m
        ok = ok and lo >= WINDOW_LO * L0 and hi <= WINDOW_HI * L0
    checker.check(
        'dilution inequalities at L0 = 100m + 240, m <= 8 (exact)', ok)
    ok = True
    for m in range(1, 5):
        L0 = 100 * m + 240
        for r in range(2**m):
            s = psi(shortcut_prefix(r, m)) + '0' + '10010' * (
                (2 * L0) // 5 + 2)
            for L in (L0, L0 + 1):
                for i in range(60):
                    f = Fraction(s[i:i + L].count('1'), L)
                    ok = ok and WINDOW_LO <= f <= WINDOW_HI
    checker.check(
        'patched sequences w_r 0 (10010)^inf stay in-window '
        '(m <= 4, L in {L0, L0+1}, 60 start positions)', ok)


def check_exclusion(checker):
    checker.check(
        'trivial-cycle density: 100 * 1 < 39 * 3 as integers',
        100 * 1 < 39 * 3)
    tail = '100' * 40
    ok = all(Fraction(tail[i:i + 53].count('1'), 53) < WINDOW_LO
             for i in range(len(tail) - 53))
    checker.check(
        'convergent tail (100)^inf: every length-53 window has '
        '1-frequency strictly below 39/100', ok)


def check_y(checker):
    ok = (c_extended(0) == 0 and c_extended(1) == 4
          and all(c_extended(2**j) == 2**(j - 1) for j in range(1, 61)))
    checker.check(
        'Y = {0} u {2^j} is C-invariant (C(1) = 4 = 2^2 stays inside), '
        'unbounded positive trace', ok)


def check_witness(checker):
    orbit = [-7]
    for _ in range(4):
        orbit.append(c_extended(orbit[-1]))
    itin = tuple(n % 2 for n in orbit)
    checker.check(
        '-7 cycle closes: orbit (-7, -20, -10, -5, -14), C(-14) = -7',
        orbit == [-7, -20, -10, -5, -14] and c_extended(-14) == -7)
    checker.check(
        '-7 itinerary (10010), odd-mass exactly 2/5 in [39/100, 41/100]',
        itin == (1, 0, 0, 1, 0)
        and WINDOW_LO <= Fraction(2, 5) <= WINDOW_HI)
    checker.check(
        '-7 cycle has empty positive trace (all elements negative)',
        all(n < 0 for n in orbit))


def main():
    arguments = evidence_parser(
        'Verify L290 (finite windows level-blind and size-blind): the '
        'exact certificates, the Terras bijection and one-class '
        'dictionary legs, the psi prefix words, the pair-construction '
        'dilution arithmetic, the exclusion instances, Y-invariance, '
        'and the -7 witness.').parse_args()
    checker = Checker()
    terras_max = 6 if arguments.quick else 8
    word_len, level_bits = (8, 12) if arguments.quick else (10, 16)
    check_certificates(checker)
    check_terras(checker, terras_max)
    check_one_class(checker, word_len, level_bits)
    check_prefix_words(checker)
    check_pair_arithmetic(checker)
    check_exclusion(checker)
    check_y(checker)
    check_witness(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
