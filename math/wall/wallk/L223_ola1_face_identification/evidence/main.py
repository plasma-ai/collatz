#!/usr/bin/env python3
"""Evidence for L223 (face identification).

What this checks
----------------
1. P2 periodicity, exact: the tower v_2(3^(2^j) - 1) = j + 2 for
   j = 1..12 and ord_{2^k}(3) = 2^(k-2) for k = 3..14.
2. P3 periodicity, exact: ord_{3^j}(2) = 2*3^(j-1) for j = 1..9.
3. Suffix margin identity 3^m v_t + c rho_t = 2^(S_t), with rho_t
   odd, at every step of every census chain, both signs.
4. Annotation formula v_2(v_t + 1) = v_2(2^(S_t) + D_t),
   D_t = 3^m - c rho_t even, at every step.
5. Face theorem via the k = 8 table: at every step the table path
   (min when S_t != d < 8, tie when S_t = d < 8, flag when d = 8)
   agrees with the true v_2(v_t + 1), escalations recomputed
   exactly; full caps give min-path 5369, tie-path 0 (the tie fence,
   checked loud), flag-path 1.
6. Window lemma on realized suffixes: rho_t mod 2^k from the letter
   window plus m mod 2^(k-2) matches the direct rho_t, k in
   {6, 10} (full caps: 10740 suffix checks).
7. Window lemma on free words (word-level scope): 496 deterministic
   words at k in {6, 10}, including 8 with m >= 2^(k-2) where the
   periodic index wraps.
8. Depth uniformity: the identical table object serves the shallow
   and deep census bands (full: r <= 4 with 1357 steps, r >= 7 with
   1731 steps), with the transfer table regenerated from scratch on
   every run.
9. Sign at the index: 8192/8192 table cells have
   T(a, u) != T(a, -u) (the forced one-bit skeleton), and the
   realized counterfactual count -- steps whose table read differs
   under the flipped sign at fixed word data (full: 5289/5370).
10. The k = 8 table artifact is written to output/ with a semantics
    header and round-trips.

Census caps: full r <= 8, E <= 20 (1073 chains: 475 at c = +1, 598
at c = -1; 5370 steps); --quick r <= 6, E <= 16 (uniformity bands
shrink to r <= 3 / r >= 5). Runtimes: --quick ~0.1 s; full ~0.1 s.
Exact integer arithmetic throughout; exit 0 = all checks pass.
"""

import hashlib
import itertools
import json
import os
import sys

from tools import Checker, evidence_parser

K = 8


def v2(n):
    return (n & -n).bit_length() - 1


def mult_order(g, mod):
    a, k = g % mod, 1
    while a != 1:
        a = (a * g) % mod
        k += 1
    return k


def rho_of(word):
    r = len(word)
    total, ecum = 0, 0
    for i in range(r):
        total += 3 ** (r - 1 - i) * (1 << ecum)
        ecum += word[i]
    return total


def census(r_max, e_max, c):
    """All INTO-1 odd chains under caps, built backward from 1;
    returns (word, values) with values[0] = v_0, values[-1] = 1."""
    chains = []

    def extend(word_rev, v, e_used):
        r = len(word_rev)
        if r:
            word = list(reversed(word_rev))
            values, x = [v], v
            for e in word:
                x = (3 * x + c) >> e
                values.append(x)
            chains.append((word, values))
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


def steps(chains_by_sign):
    """Yield (c, word, values, t, m, suffix rho, suffix S) per step."""
    for c, chains in chains_by_sign.items():
        for word, values in chains:
            r = len(word)
            for t in range(r):
                suffix = word[t:]
                yield (c, word, values, t, r - t, rho_of(suffix),
                       sum(suffix))


def check_periodicity(checker):
    tower = all(v2(3 ** (1 << j) - 1) == j + 2 for j in range(1, 13))
    orders = (mult_order(3, 2) == 1 and mult_order(3, 4) == 2
              and all(mult_order(3, 1 << k) == 1 << (k - 2)
                      for k in range(3, 15)))
    checker.check('P2 exact: v_2(3^(2^j) - 1) = j + 2 (j = 1..12) and '
                  'ord_{2^k}(3) = 2^(k-2) (k = 3..14)', tower and orders,
                  'the table index m mod 2^(k-2) is well-defined')
    checker.check('P3 exact: ord_{3^j}(2) = 2*3^(j-1) (j = 1..9)',
                  all(mult_order(2, 3 ** j) == 2 * 3 ** (j - 1)
                      for j in range(1, 10)),
                  '2 is a primitive root mod 3^j')


def check_identity_annotation(checker, chains_by_sign):
    n = bad_id = bad_odd = bad_ann = 0
    for c, _word, values, t, m, rho_t, s_t in steps(chains_by_sign):
        n += 1
        if 3 ** m * values[t] + c * rho_t != 1 << s_t:
            bad_id += 1
        if rho_t % 2 == 0:
            bad_odd += 1
        d_t = 3 ** m - c * rho_t
        if d_t % 2 != 0 or v2(values[t] + 1) != v2((1 << s_t) + d_t):
            bad_ann += 1
    checker.check('suffix margin identity 3^m v_t + c rho_t = 2^(S_t), '
                  'rho_t odd, every step both signs',
                  n > 0 and bad_id == bad_odd == 0,
                  '%d steps, %d/%d violations' % (n, bad_id, bad_odd))
    checker.check('annotation formula v_2(v_t + 1) = v_2(2^(S_t) + D_t), '
                  'D_t even, every step', bad_ann == 0,
                  '%d steps checked' % n)


def build_table(k):
    """T_k[a][u] = v_2((3^a - u) mod 2^k) for a in Z/2^(k-2), u odd in
    Z/2^k; the value k is the LOUD flag meaning >= k (escalate)."""
    table = {}
    for a in range(1 << (k - 2)):
        pa = pow(3, a, 1 << k)
        row = {}
        for u in range(1, 1 << k, 2):
            d = (pa - u) % (1 << k)
            row[u] = k if d == 0 else v2(d)
        table[a] = row
    return table


def lookup(table, k, m, cu):
    return table[m % (1 << (k - 2))][cu % (1 << k)]


def check_face_theorem(checker, chains_by_sign, table, full):
    n_min = n_tie = n_flag = bad = 0
    for c, _word, values, t, m, rho_t, s_t in steps(chains_by_sign):
        truth = v2(values[t] + 1)
        d = lookup(table, K, m, c * rho_t)
        exact = v2((1 << s_t) + (3 ** m - c * rho_t))
        if d == K:
            n_flag += 1
            if v2(3 ** m - c * rho_t) < K or truth != exact:
                bad += 1
        elif s_t != d:
            n_min += 1
            if truth != min(s_t, d):
                bad += 1
        else:
            n_tie += 1
            if truth <= d or truth != exact:
                bad += 1
    ok = n_min > 0 and bad == 0
    detail = ('min-path %d, tie-path %d, flag-path %d, %d disagreements'
              % (n_min, n_tie, n_flag, bad))
    if full:
        ok = ok and (n_min, n_tie, n_flag) == (5369, 0, 1)
    checker.check('face theorem via the k = 8 table: every path agrees '
                  'with true v_2(v_t + 1), escalations exact', ok, detail)
    if full:
        checker.check('FENCE: the tie path S_t = d is unexercised under '
                      'the caps (proved, not sampled)', n_tie == 0,
                      '%d tie steps' % n_tie)


def rho_mod_from_window(word, k):
    """rho(word) mod 2^k from only the letters with cumulative exponent
    prefix < k, plus m mod 2^(k-2)."""
    m, p2, mod = len(word), 1 << (k - 2), 1 << k
    acc, cum = 0, 0
    for i, e in enumerate(word):
        if cum >= k:
            break
        acc = (acc + pow(3, (m - 1 - i) % p2, mod) * (1 << cum)) % mod
        cum += e
    return acc


def check_window_realized(checker, chains_by_sign, full):
    n = bad = 0
    for _c, word, _values, t, _m, rho_t, _s_t in steps(chains_by_sign):
        for k in (6, 10):
            n += 1
            if rho_mod_from_window(word[t:], k) != rho_t % (1 << k):
                bad += 1
    ok = n > 0 and bad == 0
    if full:
        ok = ok and n == 10740
    checker.check('window lemma on realized suffixes, k in {6, 10}', ok,
                  '%d suffix checks, %d violations' % (n, bad))


def check_window_free(checker):
    n = n_wrap = bad = 0
    words = [tuple([1] * 300), tuple([2] * 40 + [1] * 260),
             tuple((i % 3) + 1 for i in range(300)),
             tuple([5] * 17), tuple([1, 7] * 60)]
    words += list(itertools.product((1, 2, 3), repeat=5))
    for k in (6, 10):
        p2 = 1 << (k - 2)
        for word in words:
            n += 1
            if len(word) >= p2:
                n_wrap += 1
            if rho_mod_from_window(list(word), k) != rho_of(word) % (1 << k):
                bad += 1
    checker.check('window lemma on free words (word-level scope), incl. '
                  'index wrap past 2^(k-2)',
                  n == 496 and n_wrap == 8 and bad == 0,
                  '%d free words, %d wraps, %d violations' % (n, n_wrap,
                                                              bad))


def table_interior_sha(table):
    ser = json.dumps({a: table[a] for a in sorted(table)}, sort_keys=True)
    return hashlib.sha256(ser.encode()).hexdigest()[:16]


def check_uniformity(checker, chains_by_sign, table, full):
    lo, hi = (4, 7) if full else (3, 5)
    counts = {'shallow': 0, 'deep': 0}
    bad = 0
    for c, word, values, t, m, rho_t, s_t in steps(chains_by_sign):
        r = len(word)
        band = 'shallow' if r <= lo else ('deep' if r >= hi else None)
        if band is None:
            continue
        counts[band] += 1
        truth = v2(values[t] + 1)
        d = lookup(table, K, m, c * rho_t)
        if d < K and s_t != d:
            if truth != min(s_t, d):
                bad += 1
        elif truth != v2((1 << s_t) + (3 ** m - c * rho_t)):
            bad += 1
    ok = counts['shallow'] > 0 and counts['deep'] > 0 and bad == 0
    if full:
        ok = ok and counts == {'shallow': 1357, 'deep': 1731}
    checker.check('depth uniformity: one table object serves the r <= %d '
                  'and r >= %d bands (no depth parameter)' % (lo, hi), ok,
                  'shallow %d steps, deep %d steps, %d disagreements'
                  % (counts['shallow'], counts['deep'], bad))


def check_sign_at_index(checker, chains_by_sign, table, full):
    diff = total = 0
    for a in table:
        for u in table[a]:
            total += 1
            if table[a][u] != table[a][(-u) % (1 << K)]:
                diff += 1
    checker.check('forced one-bit skeleton: every table cell sign-differs '
                  '(elementary 2-adic force)',
                  diff == total == 8192, '%d/%d cells' % (diff, total))
    n_contrast = n_steps = 0
    for c, _word, _values, _t, m, rho_t, _s_t in steps(chains_by_sign):
        n_steps += 1
        d_own = lookup(table, K, m, c * rho_t)
        d_flip = lookup(table, K, m, -c * rho_t)
        if d_own != d_flip and d_own < K and d_flip < K:
            n_contrast += 1
    ok = 0 < n_contrast < n_steps
    detail = '%d/%d steps read differently under the flip' % (n_contrast,
                                                              n_steps)
    if full:
        ok = ok and (n_contrast, n_steps) == (5289, 5370)
    checker.check('realized counterfactual: the sign enters only as the '
                  'index sign c rho', ok, detail)


def write_artifact(checker, table):
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           'output')
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, 'transfer_table_k8.json')
    artifact = {
        '_semantics': {
            'object': 'transfer table T_k(a, u) = v_2((3^a - u) mod 2^k)'
                      '; the value k is the LOUD flag meaning >= k '
                      '(escalate k)',
            'k': K, 'P2': 1 << (K - 2),
            'index': '(a, u) = (m mod 2^(k-2), c*rho mod 2^k); m = '
                     'remaining odd steps, rho = suffix rho (orbit '
                     'order), c = the sign',
            'face_theorem': 'on realized INTO-1 chains, v_2(v_t + 1) = '
                            'min(S_t, T) when S_t != T < k; ties and '
                            'flags escalate exactly (L223)',
            'caps': 'table exact for all a, odd u; face theorem '
                    'machine-checked r <= 8, E <= 20 both signs',
            'generation': 'python3 main.py (build_table(k) for any '
                          'k >= 3)',
            'interior_sha256_16': table_interior_sha(table),
        },
        'table': {str(a): {str(u): table[a][u] for u in sorted(table[a])}
                  for a in sorted(table)},
    }
    with open(path, 'w') as handle:
        json.dump(artifact, handle, sort_keys=True, indent=1)
    with open(path) as handle:
        loaded = json.load(handle)
    ok = (loaded['table'] == artifact['table']
          and len(loaded['table']) == 1 << (K - 2))
    checker.check('k = 8 table artifact written to output/ with '
                  'semantics header and round-trips', ok,
                  '%d rows x %d cells' % (1 << (K - 2), 1 << (K - 1)))


def main():
    arguments = evidence_parser(
        'Verify L223: exact periodicities, the suffix margin identity '
        'and annotation formula, the face theorem via the k = 8 '
        'transfer table, the window lemma (realized and free words), '
        'depth uniformity, and the sign-at-the-index counts.'
    ).parse_args()
    checker = Checker()
    full = not arguments.quick
    r_max, e_max = (8, 20) if full else (6, 16)
    chains_by_sign = {c: census(r_max, e_max, c) for c in (1, -1)}
    counts = {c: len(chains_by_sign[c]) for c in (1, -1)}
    ok = counts[1] > 0 and counts[-1] > 0
    if full:
        ok = ok and counts == {1: 475, -1: 598}
    checker.check('census enumerated (r <= %d, E <= %d)' % (r_max, e_max),
                  ok, 'c = +1: %d chains, c = -1: %d chains'
                  % (counts[1], counts[-1]))
    check_periodicity(checker)
    check_identity_annotation(checker, chains_by_sign)
    table = build_table(K)
    check_face_theorem(checker, chains_by_sign, table, full)
    check_window_realized(checker, chains_by_sign, full)
    check_window_free(checker)
    check_uniformity(checker, chains_by_sign, table, full)
    check_sign_at_index(checker, chains_by_sign, table, full)
    write_artifact(checker, table)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
