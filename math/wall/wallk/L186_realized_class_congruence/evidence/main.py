#!/usr/bin/env python3
"""Evidence for L186 (realized class congruence).

What this checks
----------------
1. Congruence and two-way rho: every INTO-1 odd chain (both signs)
   under the census caps satisfies rho == c 2^E (mod 3^r), the
   margin identity 2^E - 3^r v_0 = c rho, and the identity-form
   rho c (2^E - 3^r v_0) agrees with the word-formula rho.
2. Disjointness: 2^E and -2^E are distinct mod 3^r for every (r, E)
   in the census range.
3. Minima census: per-class minima mu_c(r, E) over the census; on
   every class realized by both signs the minima differ (full caps
   r <= 4, E <= 20: 43 shared classes, 43/43 differ, 27
   one-sign-only; quick caps recompute and assert the invariant).
4. Headline minima: mu_+(2, 4) = 7 vs mu_-(2, 4) = 11,
   mu_+(3, 10) = 79 vs mu_-(3, 10) = 29, mu_+(2, 10) = 7 vs
   mu_-(2, 10) = 11.
5. Shift compatibility: 2^(3^(r-1)) == -1 mod 3^r for r = 1..6, so
   the class constraint at (c, E) coincides with the one at
   (-c, E + 3^(r-1)).
6. Door exhibit (labeled: evidence for the DOOR's question, not for
   the claim): on every in-range pair, mu_c(r, E) =
   mu_{-c}(r, E + 3^(r-1)); full caps give 60/60 pairs (effective
   r <= 3 -- at r = 4 the shift 27 exits E <= 20, and that fence is
   checked, stated loud).

Runtimes: --quick (r <= 3, E <= 14) ~0.1 s; full (r <= 4, E <= 20)
~0.1 s. Exact integer arithmetic throughout; exit 0 = all checks pass.
"""

import sys

from tools import Checker, evidence_parser


def v2(n):
    return (n & -n).bit_length() - 1


def chain_from(v0, r, c=1):
    """Replay r Syracuse-block steps from odd v0; return (word, values)."""
    word, values, v = [], [v0], v0
    for _ in range(r):
        s = 3 * v + c
        e = v2(s)
        word.append(e)
        v = s >> e
        values.append(v)
    return word, values


def rho_of(word):
    r = len(word)
    total, ecum = 0, 0
    for i in range(r):
        total += 3 ** (r - 1 - i) * (1 << ecum)
        ecum += word[i]
    return total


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


def check_congruence(checker, r_max, e_max):
    for c in (1, -1):
        n = bad_cong = bad_margin = bad_two_way = 0
        for word, v0 in census(r_max, e_max, c):
            r, e_tot, rho = len(word), sum(word), rho_of(word)
            n += 1
            if (rho - c * (1 << e_tot)) % 3 ** r != 0:
                bad_cong += 1
            if (1 << e_tot) - 3 ** r * v0 != c * rho:
                bad_margin += 1
            if c * ((1 << e_tot) - 3 ** r * v0) != rho:
                bad_two_way += 1
        checker.check(
            'congruence rho == c 2^E mod 3^r, margin identity, two-way '
            'rho, c = %+d (r <= %d, E <= %d)' % (c, r_max, e_max),
            n > 0 and bad_cong == bad_margin == bad_two_way == 0,
            '%d chains, %d/%d/%d violations' % (n, bad_cong, bad_margin,
                                                bad_two_way))


def check_disjointness(checker, r_max, e_max):
    bad = 0
    for r in range(1, r_max + 1):
        for e_tot in range(r, e_max + 1):
            if pow(2, e_tot, 3 ** r) == (-pow(2, e_tot, 3 ** r)) % 3 ** r:
                bad += 1
    checker.check('2^E and -2^E distinct mod 3^r on the census range '
                  '(r <= %d, E <= %d)' % (r_max, e_max), bad == 0,
                  '%d collisions' % bad)


def minima(r_max, e_max, c):
    mu = {}
    for word, _v0 in census(r_max, e_max, c):
        key = (len(word), sum(word))
        rho = rho_of(word)
        if key not in mu or rho < mu[key]:
            mu[key] = rho
    return mu


def check_minima_census(checker, r_max, e_max, full):
    mu = {c: minima(r_max, e_max, c) for c in (1, -1)}
    shared = sorted(set(mu[1]) & set(mu[-1]))
    one_sign = sorted(set(mu[1]) ^ set(mu[-1]))
    differ = sum(1 for key in shared if mu[1][key] != mu[-1][key])
    ok = len(shared) > 0 and differ == len(shared)
    detail = ('%d shared classes, %d differ, %d one-sign-only'
              % (len(shared), differ, len(one_sign)))
    if full:
        ok = ok and len(shared) == 43 and len(one_sign) == 27
    checker.check('shared-class minima all differ (r <= %d, E <= %d)'
                  % (r_max, e_max), ok, detail)
    return mu


def check_headline_minima(checker, mu):
    expected = {(1, (2, 4)): 7, (-1, (2, 4)): 11,
                (1, (3, 10)): 79, (-1, (3, 10)): 29,
                (1, (2, 10)): 7, (-1, (2, 10)): 11}
    ok = all(mu[c].get(key) == want for (c, key), want in expected.items())
    checker.check('headline minima mu_+/mu_- at (2, 4), (3, 10), (2, 10)',
                  ok, ', '.join('mu_%+d%s = %s' % (c, key, mu[c].get(key))
                                for (c, key) in expected))


def check_shift_compat(checker):
    ok = all(pow(2, 3 ** (r - 1), 3 ** r) == 3 ** r - 1 for r in range(1, 7))
    checker.check('2^(3^(r-1)) == -1 mod 3^r for r = 1..6', ok,
                  'the sign flip is congruence-compatible with the shift '
                  'E -> E + 3^(r-1)')


def check_shift_table(checker, mu, r_max, e_max, full):
    pairs = agree = 0
    r4_in_range = 0
    for c in (1, -1):
        for (r, e_tot), value in sorted(mu[c].items()):
            shift = 3 ** (r - 1)
            other = mu[-c].get((r, e_tot + shift))
            if e_tot + shift <= e_max and other is not None:
                pairs += 1
                if r == 4:
                    r4_in_range += 1
                if value == other:
                    agree += 1
    ok = pairs > 0 and agree == pairs
    detail = '%d/%d pairs agree' % (agree, pairs)
    if full:
        ok = ok and pairs == 60
    checker.check('DOOR exhibit: mu_c(r, E) = mu_{-c}(r, E + 3^(r-1)) on '
                  'every in-range pair (r <= %d, E <= %d)' % (r_max, e_max),
                  ok, detail)
    if full:
        checker.check('DOOR fence: no r = 4 pair is in range (shift 27 '
                      'exits E <= 20)', r4_in_range == 0,
                      '%d r = 4 pairs' % r4_in_range)


def main():
    arguments = evidence_parser(
        'Verify L186: the realized-class congruence and margin identity '
        'on a both-sign census, residue-class disjointness, the '
        'forced-apart per-class minima, the headline minima, and the '
        'door\'s shift-table exhibit with its fence.'
    ).parse_args()
    checker = Checker()
    full = not arguments.quick
    r_max, e_max = (4, 20) if full else (3, 14)
    check_congruence(checker, r_max, e_max)
    check_disjointness(checker, r_max, e_max)
    mu = check_minima_census(checker, r_max, e_max, full)
    check_headline_minima(checker, mu)
    check_shift_compat(checker)
    check_shift_table(checker, mu, r_max, e_max, full)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
