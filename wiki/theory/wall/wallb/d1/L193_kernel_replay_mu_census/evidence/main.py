"""Machine evidence for L193 (scoped-C2 kernel replay + the full
mu_c(r, E) census).

Self-contained: the INTO-1 chain machinery (backward divisibility
cascade, forward re-verification, chain numerator) is re-derived
here from the definitions; nothing is imported from any other
claim's evidence. Exact integer arithmetic in every verdict path.

Legs:

A1  LTE exactness nu_3(2^(3^(r-1)) + 1) = r for r <= 6, by direct
    3-adic valuation of the integer.
A2  attainment-witness family, forward-replayed at r <= 6: t + 1 =
    (2^(3^(r-1)) + 1)/3^r exactly, v_0 = 2^r (t+1) - 1, forced word
    (1, ..., 1, 2j) with j = (3^(r-1) + 1)/2, chain numerator
    rho = bar_3(r) = 3^r - 2^r, margin identity 2^E - 3^r v_0 = rho
    exact (c = +1, E = r + 3^(r-1)).
A3  the family's v_0 at r = 1..4 equals the known bar-attaining
    minima 1, 3, 151, 26512143; the r = 4 chain peaks at 89478485,
    beyond both historical enumeration fences (10^7 and 2 * 10^6).
A4  second bar-chains at the next AP exponent for r <= 4: the
    exponents E with 2^E == bar_3(r) (mod 3^r) form an AP of common
    difference ord(2 mod 3^r) = 2 * 3^(r-1); the word
    (1, ..., 1, 2j + 2 * 3^(r-1)) realizes the bar there.
A5  q = 9 instance 101 -> 455 -> 1, word (1, 12), rho = bar_9(2) =
    (9^2 - 2^2)/7 = 11, margin identity at E = 13.
A6  q = 17 instance re-derived from the completion congruence: the
    minimal s >= 1 with 2^s == 154 (mod 289) and 8 | s is s = 32
    (8 = ord(2 mod 17) forces 8 | s; the mod-289 congruence is
    2^(s+1) == 19 (mod 289) halved); v_0 = 29722957, word (1, 32),
    rho = bar_17(2) = 19, margin identity at E = 33.
B1  the census: backward divisibility cascade over all words
    (compositions of E into r positive letters), r <= 4, both signs
    c = +-1, E <= 20 full / E <= 14 quick; every realized chain is
    forward re-verified (forced letters v_2(3 v_i + c) reproduce
    the word, terminal value 1) and carries the margin identity
    and the C2'a residue invariant rho == c 2^E (mod 3^r) —
    consumed bookkeeping, checked never re-derived.
B2  census counts: 43 both-sign (r, E) classes, mu_+ != mu_- on
    all 43, plus 27 one-sign-only (113 realized (r, E, c) classes);
    quick mode (E <= 14): 25 / 25 / 21 (71 classes).
B3  headline cells: mu_+(2,4) = 7 vs mu_-(2,4) = 11, mu_+(2,10) = 7
    vs mu_-(2,10) = 11, mu_+(3,10) = 79 vs mu_-(3,10) = 29.
B4  the (2,10) c = +1 class is bar-empty: rho = bar_3(2) = 5 needs
    9 v_0 = 2^10 - 5 = 1019 == 2 (mod 9), insolvable; the realized
    minimum is 113 -> 85 -> 1, word (2, 8), rho = 7.
B5  the W1-tight read of that corner: entry germ d = v_2(113 + 1)
    = 1 and rho = 7 = bar_3(2) + 2^1 bar_3(1) exactly — the
    entry-germ floor attained.

The census table's independent second route (forward scan over odd
v_0, the completeness bound v_0 <= 2^E) lives in
evidence/verify/main.py and re-derives both routes itself.

Runtime: --quick < 1 s (E <= 14 census); full < 5 s (E <= 20).
Exit 0 = all checks pass.
"""

import sys

from tools import Checker, evidence_parser, v2

arguments = evidence_parser(
    'Verify L193 (kernel replay + mu census): LTE exactness, the '
    'attainment family at r <= 6, known minima and the r = 4 peak, '
    'second bar-chains, q = 9 / q = 17 instances, and the full '
    'per-class minimum census with C2\'a bookkeeping.'
).parse_args()
checker = Checker()

E_MAX = 14 if arguments.quick else 20
R_MAX = 4
KNOWN_MINIMA = [1, 3, 151, 26512143]
COUNTS = (25, 25, 21, 71) if arguments.quick else (43, 43, 27, 113)


def check(label, ok):
    checker.check(label, ok)


def nu3(n):
    r = 0
    while n % 3 == 0:
        n //= 3
        r += 1
    return r


def bar(q, r):
    """bar_q(r) = (q^r - 2^r)/(q - 2), the all-ones chain numerator."""
    return (q ** r - 2 ** r) // (q - 2)


def forward_chain(v0, r, c, q=3):
    """Run r forced odd steps of the q-chain from v0: q v + c =
    2^e v' with v' odd (e = v_2(q v + c)). Returns (word, values)."""
    word, values = [], [v0]
    v = v0
    for _ in range(r):
        m = q * v + c
        e = v2(m)
        v = m >> e
        word.append(e)
        values.append(v)
    return tuple(word), values


def rho_of(word, r, q=3):
    """Chain numerator rho = sum_i q^(r-1-i) 2^(s_i), s_i the
    partial letter sums (s_0 = 0)."""
    total, s = 0, 0
    for i, e in enumerate(word):
        total += q ** (r - 1 - i) * (1 << s)
        s += e
    return total


def backward_v0(word, c):
    """Backward divisibility cascade from v_r = 1: v_i =
    (2^(e_i) v_(i+1) - c)/3, demanding integrality, positivity and
    oddness at every rung. None if the word is unrealizable."""
    v = 1
    for e in reversed(word):
        num = (1 << e) * v - c
        if num % 3:
            return None
        v = num // 3
        if v <= 0 or v % 2 == 0:
            return None
    return v


def compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for first in range(1, total - parts + 2):
        for rest in compositions(total - first, parts - 1):
            yield (first,) + rest


def leg_family():
    check('A1 LTE exactness: nu_3(2^(3^(r-1)) + 1) = r for r <= 6',
          all(nu3(2 ** (3 ** (r - 1)) + 1) == r for r in range(1, 7)))
    family_v0 = []
    for r in range(1, 7):
        j = (3 ** (r - 1) + 1) // 2
        word = (1,) * (r - 1) + (2 * j,)
        big = 2 ** (3 ** (r - 1)) + 1
        check(f'A2 r = {r}: (2^(3^(r-1)) + 1)/3^r exact',
              big % 3 ** r == 0)
        v0 = 2 ** r * (big // 3 ** r) - 1
        family_v0.append(v0)
        got_word, values = forward_chain(v0, r, +1)
        E = sum(word)
        check(f'A2 r = {r}: forced word (1, ..., 1, {2 * j}), terminal 1, '
              f'rho = bar_3({r}) = {bar(3, r)}, margin identity at E = {E}',
              got_word == word and values[-1] == 1
              and E == r + 3 ** (r - 1)
              and rho_of(word, r) == bar(3, r)
              and 2 ** E - 3 ** r * v0 == bar(3, r))
    check('A3 family minima at r = 1..4 are 1, 3, 151, 26512143',
          family_v0[:4] == KNOWN_MINIMA)
    _, values4 = forward_chain(KNOWN_MINIMA[3], 4, +1)
    check('A3 the r = 4 chain peaks at 89478485, beyond both historical '
          'fences 10^7 and 2*10^6',
          max(values4) == 89478485 and 89478485 > 10 ** 7 > 2 * 10 ** 6)
    for r in range(1, 5):
        order = 1
        while pow(2, order, 3 ** r) != 1:
            order += 1
        check(f'A4 r = {r}: ord(2 mod 3^{r}) = 2 * 3^(r-1)',
              order == 2 * 3 ** (r - 1))
        j = (3 ** (r - 1) + 1) // 2
        word2 = (1,) * (r - 1) + (2 * j + 2 * 3 ** (r - 1),)
        E2 = sum(word2)
        v0b = backward_v0(word2, +1)
        got_word, values = forward_chain(v0b, r, +1)
        check(f'A4 r = {r}: second bar-chain at the next AP exponent '
              f'E = {E2}: realized, rho = bar_3({r}), margin exact',
              v0b is not None and got_word == word2 and values[-1] == 1
              and rho_of(word2, r) == bar(3, r)
              and 2 ** E2 - 3 ** r * v0b == bar(3, r)
              and E2 == r + 3 ** (r - 1) + order)


def leg_higher_kernels():
    word, values = forward_chain(101, 2, +1, q=9)
    check('A5 q = 9: 101 -> 455 -> 1, word (1, 12), rho = bar_9(2) = 11, '
          'margin identity at E = 13',
          word == (1, 12) and values == [101, 455, 1]
          and rho_of(word, 2, q=9) == bar(9, 2) == 11
          and 2 ** 13 - 81 * 101 == 11)
    s = 8
    while pow(2, s, 289) != 154:
        s += 8
    check('A6 q = 17: minimal s with 2^s == 154 (mod 289) and 8 | s is '
          's = 32 (ord(2 mod 17) = 8 forces 8 | s)',
          s == 32 and all(pow(2, k, 17) != 1 for k in range(1, 8))
          and pow(2, 8, 17) == 1
          and pow(2, 33, 289) == 19 and (19 * 145 - 154) % 289 == 0)
    v1 = (2 ** 32 - 1) // 17
    v0 = (2 * v1 - 1) // 17
    word, values = forward_chain(v0, 2, +1, q=17)
    check('A6 q = 17: v_0 = 29722957, word (1, 32), rho = bar_17(2) = 19, '
          'margin identity at E = 33',
          (2 ** 32 - 1) % 17 == 0 and (2 * v1 - 1) % 17 == 0
          and v0 == 29722957 and word == (1, 32) and values[-1] == 1
          and rho_of(word, 2, q=17) == bar(17, 2) == 19
          and 2 ** 33 - 289 * v0 == 19)


def build_census(e_max):
    """Backward cascade census; every realized chain forward
    re-verified with the margin identity and C2'a. Returns the
    per-class minimum table and the invariant flags."""
    table = {}
    all_forward = all_margin = all_c2a = True
    for r in range(1, R_MAX + 1):
        for E in range(1, e_max + 1):
            for c in (1, -1):
                best = None
                for word in compositions(E, r):
                    v0 = backward_v0(word, c)
                    if v0 is None:
                        continue
                    got_word, values = forward_chain(v0, r, c)
                    all_forward &= got_word == word and values[-1] == 1
                    rho = rho_of(word, r)
                    all_margin &= 2 ** E - 3 ** r * v0 == c * rho
                    all_c2a &= rho % 3 ** r == (c * 2 ** E) % 3 ** r
                    if best is None or rho < best[0]:
                        best = (rho, word, v0)
                if best:
                    table[(r, E, c)] = best
    return table, all_forward, all_margin, all_c2a


def leg_census():
    table, all_forward, all_margin, all_c2a = build_census(E_MAX)
    check('B1 every realized chain forward re-verifies (forced letters '
          'reproduce the word, terminal value 1)', all_forward)
    check('B1 margin identity 2^E - 3^r v_0 = c rho exact on every '
          'realized chain', all_margin)
    check("B1 C2'a residue invariant rho == c 2^E (mod 3^r) on every "
          'realized chain (consumed bookkeeping)', all_c2a)
    both = [(r, E) for r in range(1, R_MAX + 1)
            for E in range(1, E_MAX + 1)
            if (r, E, 1) in table and (r, E, -1) in table]
    diff = [k for k in both
            if table[(k[0], k[1], 1)][0] != table[(k[0], k[1], -1)][0]]
    one_only = sum(1 for r in range(1, R_MAX + 1)
                   for E in range(1, E_MAX + 1)
                   if ((r, E, 1) in table) != ((r, E, -1) in table))
    check(f'B2 census counts at E <= {E_MAX}: {COUNTS[0]} both-sign '
          f'classes, mu_+ != mu_- on all, {COUNTS[2]} one-sign-only, '
          f'{COUNTS[3]} realized (r, E, c) classes',
          (len(both), len(diff), one_only, len(table)) == COUNTS)
    check('B3 headline cells: mu_+(2,4) = 7, mu_-(2,4) = 11, '
          'mu_+(2,10) = 7, mu_-(2,10) = 11, mu_+(3,10) = 79, '
          'mu_-(3,10) = 29',
          (table[(2, 4, 1)][0], table[(2, 4, -1)][0],
           table[(2, 10, 1)][0], table[(2, 10, -1)][0],
           table[(3, 10, 1)][0], table[(3, 10, -1)][0])
          == (7, 11, 7, 11, 79, 29))
    check('B4 (2,10) c = +1 is bar-empty: 9 v_0 = 1019 == 2 (mod 9) '
          'insolvable, and no realized chain attains rho = 5',
          (2 ** 10 - bar(3, 2)) % 9 == 2 and table[(2, 10, 1)][0] > 5)
    rho, word, v0 = table[(2, 10, 1)]
    _, values = forward_chain(v0, 2, +1)
    check('B4 the realized minimum is 113 -> 85 -> 1, word (2, 8)',
          v0 == 113 and word == (2, 8) and values == [113, 85, 1])
    check('B5 W1-tight: entry germ d = v_2(113 + 1) = 1 and '
          'rho = 7 = bar_3(2) + 2^1 bar_3(1) exactly',
          v2(113 + 1) == 1 and rho == 7 == bar(3, 2) + 2 * bar(3, 1))


def main():
    leg_family()
    leg_higher_kernels()
    leg_census()
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
