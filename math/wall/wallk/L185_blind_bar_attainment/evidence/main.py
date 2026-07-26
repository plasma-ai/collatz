#!/usr/bin/env python3
"""Evidence for L185 (blind bar attainment).

What this checks
----------------
1. LTE exactness: nu_3(2^(3^(r-1)) + 1) = r exactly, r = 1..6.
2. Witness family replay (c = +1): for each r the formula
   j = (3^(r-1) + 1)/2, t + 1 = (2^(3^(r-1)) + 1)/3^r,
   v_0 = 2^r (t+1) - 1 yields a chain into 1 with word
   (1, ..., 1, 2j), rho = 3^r - 2^r exactly, E = (r-1) + 2j, and
   the margin identity 2^E - 3^r v_0 = rho; full mode replays
   r = 1..6 (r = 6 lives at the 2^249 scale), --quick stops at 5.
3. Known minima: the minimal witnesses at r = 1..4 are
   v_0 = 1, 3, 151, 26512143.
4. The r = 4 chain passes through 26512143, 39768215, 59652323,
   89478485, 1 and peaks above 10^7.
5. Census: every INTO-1 odd chain (both signs) with r and E under
   caps satisfies rho >= 3^r - 2^r, with equality iff the word has
   an all-ones prefix, and each chain satisfies its margin
   identity; caps (r, E) = (4, 16) full, (3, 12) quick.
6. Unbounded E at fixed r: the two smallest completion exponents
   in the arithmetic progression 2j - 1 == 3^(r-1) mod 2*3^(r-1)
   give two bar-attaining chains with distinct E, at r = 2 and 3.
7. The (2, 10) obstruction: bar-attainment there needs
   9v = 1019, which is 2 mod 9; the realized class minima are
   mu_+ = 7 (v_0 = 113, word (2, 8)) and mu_- = 11 (v_0 = 115,
   word (3, 7)).
8. General-q instances: the same mechanism attains the bar
   (q^r - 2^r)/(q - 2) at q = 9, r = 2 (v_0 = 101, word (1, 12),
   rho = 11) and q = 17, r = 2 (E = 33, v_0 = 29722957, rho = 19).
9. The c = -1 all-ones loop at 1 gives g(r; -1) = 0 for r = 1..6.

Runtimes: --quick ~0.1 s; full ~0.4 s.
Exact integer arithmetic throughout; exit 0 = all checks pass.
"""

import sys

from tools import Checker, evidence_parser


def v2(n):
    return (n & -n).bit_length() - 1


def v3(n):
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k


def chain_from(v0, r, q=3, c=1):
    """Replay r Syracuse-block steps from odd v0; return (word, values)."""
    word, values, v = [], [v0], v0
    for _ in range(r):
        s = q * v + c
        e = v2(s)
        word.append(e)
        v = s >> e
        values.append(v)
    return word, values


def rho_of(word, q=3):
    r = len(word)
    total, ecum = 0, 0
    for i in range(r):
        total += q ** (r - 1 - i) * (1 << ecum)
        ecum += word[i]
    return total


def check_family(checker, r_max):
    for r in range(1, r_max + 1):
        n = 3 ** (r - 1)
        big = (1 << n) + 1
        checker.check('LTE exactness: nu_3(2^(3^%d) + 1) = %d' % (r - 1, r),
                      v3(big) == r, 'nu_3 = %d' % v3(big))
        j = (n + 1) // 2
        t1 = big // 3 ** r
        v0 = (1 << r) * t1 - 1
        word, values = chain_from(v0, r)
        bar = 3 ** r - 2 ** r
        ok = (values[-1] == 1 and word == [1] * (r - 1) + [2 * j]
              and rho_of(word) == bar
              and (1 << (r - 1 + 2 * j)) - 3 ** r * v0 == bar)
        checker.check('witness family at r = %d attains the bar' % r, ok,
                      'v_0 has %d bits' % v0.bit_length())
    minima = [1, 3, 151, 26512143]
    for r, v0 in enumerate(minima, start=1):
        n = 3 ** (r - 1)
        formula = (1 << r) * (((1 << n) + 1) // 3 ** r) - 1
        checker.check('minimal witness at r = %d is %d' % (r, v0),
                      formula == v0, 'formula gives %d' % formula)
    word, values = chain_from(26512143, 4)
    checker.check('r = 4 chain values and peak > 10^7',
                  values == [26512143, 39768215, 59652323, 89478485, 1]
                  and max(values) > 10 ** 7, 'peak %d' % max(values))


def census(r_max, e_max, c):
    """All INTO-1 odd chains (v_r = 1) under caps, built backward."""
    chains = []

    def extend(word_rev, v, e_used):
        r = len(word_rev)
        if r:
            chains.append((list(reversed(word_rev)), v))
        if r == r_max:
            return
        for e in range(1, e_max - e_used + 1):
            num = (v << e) - c
            if num % 3 == 0:
                p = num // 3
                if p > 0 and p % 2 == 1:
                    extend(word_rev + [e], p, e_used + e)

    extend([], 1, 0)
    return chains


def check_census(checker, r_max, e_max):
    for c in (1, -1):
        n = bad_bar = bad_eq = bad_margin = 0
        for word, v0 in census(r_max, e_max, c):
            r, rho = len(word), rho_of(word)
            bar = 3 ** r - 2 ** r
            n += 1
            if rho < bar:
                bad_bar += 1
            if (rho == bar) != (word[:r - 1] == [1] * (r - 1)):
                bad_eq += 1
            if (1 << sum(word)) - 3 ** r * v0 != c * rho:
                bad_margin += 1
        checker.check(
            'census c = %+d (r <= %d, E <= %d): bar, equality case, '
            'margin identity' % (c, r_max, e_max),
            n > 0 and bad_bar == bad_eq == bad_margin == 0,
            '%d chains, %d/%d/%d violations' % (n, bad_bar, bad_eq,
                                                bad_margin))


def check_distinct_e(checker):
    for r in (2, 3):
        n = 3 ** (r - 1)
        es = []
        for x in (n, n + 2 * n):  # two smallest AP members 2j - 1
            t1 = ((1 << x) + 1) // 3 ** r
            v0 = (1 << r) * t1 - 1
            word, values = chain_from(v0, r)
            assert values[-1] == 1 and rho_of(word) == 3 ** r - 2 ** r
            es.append(sum(word))
        checker.check('two bar-attaining chains at r = %d with '
                      'distinct E' % r, es[0] != es[1],
                      'E = %d and %d' % (es[0], es[1]))


def check_2_10(checker):
    checker.check('(2, 10) bar-attainment obstruction: 1019 == 2 mod 9',
                  (2 ** 10 - 5) % 9 == 2, '1019 %% 9 = %d' % (1019 % 9))
    mins = {}
    for c in (1, -1):
        best = None
        for e0 in range(1, 10):
            word = [e0, 10 - e0]
            rho = rho_of(word)
            num = (1 << 10) - c * rho
            if num % 9 == 0:
                v0 = num // 9
                if v0 > 0 and v0 % 2 == 1 and chain_from(v0, 2, c=c)[0] == word:
                    if best is None or rho < best[0]:
                        best = (rho, v0, word)
        mins[c] = best
    checker.check('mu_+(2, 10) = 7 via v_0 = 113, word (2, 8)',
                  mins[1] == (7, 113, [2, 8]), str(mins[1]))
    checker.check('mu_-(2, 10) = 11 via v_0 = 115, word (3, 7)',
                  mins[-1] == (11, 115, [3, 7]), str(mins[-1]))


def check_general_q(checker):
    for q, v0_expect, e_expect in ((9, 101, 13), (17, 29722957, 33)):
        m = q * q
        bar = (m - 4) // (q - 2)
        e = next(e for e in range(2, 600) if pow(2, e, m) == bar % m)
        v0 = ((1 << e) - bar) // m
        word, values = chain_from(v0, 2, q=q, c=1)
        checker.check(
            'q = %d, r = 2 bar attainment (v_0 = %d, E = %d)' % (q, v0, e),
            e == e_expect and v0 == v0_expect and values[-1] == 1
            and rho_of(word, q=q) == bar and sum(word) == e,
            'rho = %d = bar' % rho_of(word, q=q))


def check_minus_loop(checker):
    ok = True
    for r in range(1, 7):
        word, values = chain_from(1, r, c=-1)
        ok = ok and word == [1] * r and values[-1] == 1 \
            and rho_of(word) == 3 ** r - 2 ** r
    checker.check('c = -1 all-ones loop: g(r; -1) = 0 for r = 1..6', ok,
                  'rho = 3^r - 2^r on the loop at every r')


def main():
    arguments = evidence_parser(
        'Verify L185: LTE exactness, the bar-attaining witness family, '
        'known minima, the both-sign census, unbounded E, the (2, 10) '
        'obstruction, general-q instances, and the minus loop.'
    ).parse_args()
    checker = Checker()
    r_family = 5 if arguments.quick else 6
    r_max, e_max = (3, 12) if arguments.quick else (4, 16)
    check_family(checker, r_family)
    check_census(checker, r_max, e_max)
    check_distinct_e(checker)
    check_2_10(checker)
    check_general_q(checker)
    check_minus_loop(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
