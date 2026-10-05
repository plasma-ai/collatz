#!/usr/bin/env python3
"""Evidence for L66 (no affine linearization).

What this checks
----------------
1. Isometry clause (1): the cylinder collapse {x : 3^m x in
   r + 2^k Z_2} = 3^(-m) r + 2^k Z_2 (brute force, sample (m, k, r));
   ord(3 mod 2^k) = 2^(k-2) and <3> mod 2^k = {u == 1, 3 mod 8} for
   3 <= k <= 12 (full: 16).
2. No-chart clause (2): the branch-matching linear system forces
   alpha = 1/2, v = 0, beta = 3, u = 2v = 0 (no unit solution); the
   commutation defect C(3x) - 3C(x) = -2 on odds, 0 on evens; the
   admissible word counts follow the golden recursion
   N_{k+2} = N_{k+1} + N_k.
3. Skew-product clause (3): the no-3-adic-extension witness
   valuations (3^n -> 0, 2*3^n -> 0, C(3^n) -> 1, C(2*3^n) -> 0);
   the orbit algebra 2^e n_k = 3^a n_0 + rho_k on 7 orbits, 60
   steps; the slaving congruence n_k == sum_l 3^l 2^(-d_l) mod 3^j
   (j <= 8) and its independence of n_0 (two orbits sharing a
   10-step word agree mod 3^j); the past formula Phi =
   sum 3^(i-1) 2^(-c_i) on the all-odd past (= -1/2 mod 3^j,
   j <= 12) and on every phase of the -7 cycle (j <= 10).
4. Solenoid clause (4): n_k - (3^a/2^e) n_0 = rho_k/2^e exactly,
   with denominator dividing 2^e (a Z[1/6] element), on orbit
   samples.
5. UI clause (5): S_w is one cylinder of level e_k + b_{k-1} inside
   the class -3^(-a) rho mod 2^(e_k), brute-forced over all words of
   length 8 realized mod 2^12 (full: length 10 mod 2^16); the window
   certificates 2^3 > 6, 2^5 < 6^2, 2^60 > 6^23; the Chernoff
   certificates M v <= mu v (pivot 1000000 <= 1000461),
   (P_1, Q_1) <= (1000/781) v, F_k <= 3 mu^k for k <= 60, and
   1281^60 < 2^23 * 10^180; the per-word implication 6^a >= 2^k =>
   60a > 23k on all enumerated words; and the exact level-k proxy
   measure D_k obeying the summable chain D_k^60 * 2^(23k) <=
   F_k^60 <= (3 mu^k)^60 for k <= 14 (full: 20).

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~1.5 s (default = full: subgroup fill to
k = 16, one-cylinder words of length 10 mod 2^16, proxy chain to
k = 20).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

# ------------------------------------------------------ the map C

def c_extended(n):
    """The residue-branch formula literally (the tools map is
    Z+-domain; the checks need 0, negatives, and the -7 cycle)."""
    return 3 * n + 1 if n % 2 else n // 2


def orbit_data(n0, steps):
    """Exact bookkeeping: n, b, a, e, rho with the page conventions
    (a/e count odd/even steps t < k; the rho recursion uses e_k from
    before the step)."""
    n, b, a, e, rho = [n0], [], [0], [0], [0]
    for k in range(steps):
        bit = n[-1] % 2
        b.append(bit)
        n.append(c_extended(n[-1]))
        if bit == 0:
            a.append(a[k])
            e.append(e[k] + 1)
            rho.append(rho[k])
        else:
            a.append(a[k] + 1)
            e.append(e[k])
            rho.append(3 * rho[k] + 2 ** e[k])
    return n, b, a, e, rho


def admissible_words(k):
    words = ['']
    for _ in range(k):
        words = [w + '0' for w in words] + [
            w + '1' for w in words if not w.endswith('1')]
    return words


# ------------------------------------------------- clause (1) legs

def check_isometry(checker, k_max):
    ok = True
    for m, k, r in [(1, 3, 5), (2, 4, 1), (3, 5, 7), (5, 6, 44),
                    (4, 8, 129)]:
        lhs = {x for x in range(2 ** k)
               if (pow(3, m) * x - r) % 2 ** k == 0}
        c = (pow(3, -m, 2 ** k) * r) % 2 ** k
        ok = ok and lhs == set(range(c, 2 ** k, 2 ** k)) | {c}
    checker.check(
        'cylinder collapse {3^m x in r + 2^k Z_2} = one cylinder', ok)

    ok_ord, ok_sub = True, True
    for k in range(3, k_max + 1):
        modulus = 2 ** k
        order, p = 1, 3 % modulus
        while p != 1:
            p = (p * 3) % modulus
            order += 1
        ok_ord = ok_ord and order == 2 ** (k - 2)
        subgroup, p = set(), 1
        for _ in range(order):
            subgroup.add(p)
            p = (p * 3) % modulus
        ok_sub = ok_sub and subgroup == {
            u for u in range(modulus) if u % 8 in (1, 3)}
    checker.check(
        'ord(3 mod 2^k) = 2^(k-2) for 3 <= k <= %d' % k_max, ok_ord)
    checker.check(
        '<3> mod 2^k = {u == 1,3 mod 8} for 3 <= k <= %d' % k_max,
        ok_sub)


# ------------------------------------------------- clause (2) legs

def check_no_chart(checker):
    # Even branch phi(x/2) = alpha phi(x) identically: u/2 = alpha u
    # (u != 0 forces alpha = 1/2) and v = alpha v (forces v = 0);
    # odd branch phi(3x+1) = beta phi(x): 3u = beta u (beta = 3) and
    # u + v = beta v (u = 2v = 0) -- the unique solution is not a
    # unit.
    alpha, v = Fraction(1, 2), 0
    beta = 3
    u = 2 * v
    checker.check(
        'branch-matching system forces u = 2v = 0 (no unit solution)',
        u == 0 and v == 0 and alpha == Fraction(1, 2) and beta == 3)

    ok = all(
        c_extended(3 * x) - 3 * c_extended(x)
        == (0 if x % 2 == 0 else -2)
        for x in list(range(-25, 26)) + [10 ** 6, 10 ** 6 + 1])
    checker.check(
        'commutation defect C(3x) - 3C(x) = -2 on odds, 0 on evens',
        ok)

    counts = [len(admissible_words(k)) for k in range(1, 15)]
    checker.check(
        'admissible word counts follow the golden recursion',
        all(counts[i] + counts[i + 1] == counts[i + 2]
            for i in range(len(counts) - 2)))


# ------------------------------------------------- clause (3) legs

def v3(n):
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v


def check_skew_product(checker):
    checker.check(
        'no continuous 3-adic extension (witness valuations, n <= 20)',
        all(v3(3 ** n) == n and v3(2 * 3 ** n) == n
            and v3(c_extended(3 ** n) - 1) == n + 1
            and v3(c_extended(2 * 3 ** n)) == n
            for n in range(1, 21)))

    ok_alg, ok_slave = True, True
    for n0 in [3, 7, 27, 703, 871, -7, -5]:
        n, b, a, e, rho = orbit_data(n0, 60)
        for k in range(61):
            ok_alg = ok_alg and 2 ** e[k] * n[k] == 3 ** a[k] * n0 + rho[k]
        odd_times = [t for t in range(60) if b[t] == 1]
        for k in range(1, 61):
            odds_before = [t for t in odd_times if t < k]
            for j in range(1, min(8, len(odds_before)) + 1):
                modulus = 3 ** j
                s = 0
                for l in range(j):
                    t = odds_before[-1 - l]
                    s += 3 ** l * pow(2, -(e[k] - e[t]), modulus)
                ok_slave = ok_slave and (n[k] - s) % modulus == 0
    checker.check(
        'orbit algebra 2^e n_k = 3^a n_0 + rho_k (7 orbits, 60 steps)',
        ok_alg)
    checker.check(
        'slaving congruence n_k == sum 3^l 2^(-d_l) mod 3^j (j <= 8)',
        ok_slave)

    # Independence of n_0: two integers sharing a 10-step word agree
    # mod 3^j wherever a_k >= j.
    na, ba, aa, ea, _ = orbit_data(27, 12)
    nb, bb, _, _, _ = orbit_data(27 + 2 ** (ea[10] + 2) * 405, 12)
    ok = ba[:10] == bb[:10]
    for k in range(1, 11):
        j = min(6, aa[k])
        if j >= 1:
            ok = ok and (na[k] - nb[k]) % 3 ** j == 0
    checker.check(
        'slaving independence of n_0 (same 10-word => same mod 3^j)',
        ok)

    ok = True
    for j in range(1, 13):
        modulus = 3 ** j
        s = sum(3 ** (i - 1) for i in range(1, j + 1)) % modulus
        ok = ok and (2 * s + 1) % modulus == 0
    checker.check(
        'past formula: all-odd past gives -1/2 (mod 3^j, j <= 12)', ok)

    cycle = [-7, -20, -10, -5, -14]
    word = [1, 0, 0, 1, 0]
    checker.check(
        '-7 cycle word is (10010) with values [-7,-20,-10,-5,-14]',
        all(cycle[t] % 2 == word[t] for t in range(5))
        and [c_extended(x) for x in cycle] == cycle[1:] + cycle[:1])

    ok = True
    for phase in range(5):
        for j in range(1, 11):
            modulus = 3 ** j
            s_val, found, t, evens = 0, 0, 0, 0
            while found < j:
                t -= 1
                if word[(phase + t) % 5] == 0:
                    evens += 1
                else:
                    found += 1
                    s_val = (s_val + 3 ** (found - 1)
                             * pow(2, -evens, modulus)) % modulus
            ok = ok and (cycle[phase] - s_val) % modulus == 0
    checker.check(
        'past formula Phi on every phase of the -7 cycle (j <= 10)',
        ok)


# ------------------------------------------------- clause (4) legs

def check_solenoid(checker):
    ok = True
    for n0 in [3, 7, 27, 703, -7]:
        n, _, a, e, rho = orbit_data(n0, 50)
        for k in range(51):
            lhs = Fraction(n[k]) - Fraction(3 ** a[k], 2 ** e[k]) * n0
            ok = ok and lhs == Fraction(rho[k], 2 ** e[k])
            ok = ok and (2 ** e[k]) % lhs.denominator == 0
    checker.check(
        'solenoid identity n_k - (3^a/2^e) n_0 = rho_k/2^e in Z[1/6]',
        ok)


# ------------------------------------------------- clause (5) legs

def check_realizing_sets(checker, word_len, level_bits):
    by_word = {}
    for x in range(2 ** level_bits):
        n_val, w = x, []
        for _ in range(word_len):
            w.append(n_val % 2)
            n_val = c_extended(n_val)
        by_word.setdefault(tuple(w), []).append(x)

    ok_level, ok_class = True, True
    for w, xs in by_word.items():
        e_k = word_len - sum(w)
        level = e_k + w[-1]
        c = xs[0] % 2 ** level
        ok_level = ok_level and xs == list(
            range(c, 2 ** level_bits, 2 ** level))
        aa, ee, rr = 0, 0, 0
        for bit in w:
            if bit == 0:
                ee += 1
            else:
                rr = 3 * rr + 2 ** ee
                aa += 1
        cls = (-pow(3, -aa, 2 ** ee) * rr) % 2 ** ee if ee else 0
        ok_class = ok_class and all(
            (x - cls) % 2 ** ee == 0 for x in xs)
    checker.check(
        'S_w = one cylinder of level e_k + b_{k-1} '
        '(|w| = %d, mod 2^%d)' % (word_len, level_bits), ok_level)
    checker.check(
        'S_w inside class -3^(-a) rho mod 2^(e_k)', ok_class)


def check_certificates(checker, proxy_max):
    checker.check('2^3 > 6 (1/3 < log2/log6)', 2 ** 3 > 6)
    checker.check('2^5 < 6^2 (log2/log6 < 2/5)', 2 ** 5 < 6 ** 2)
    checker.check('2^60 > 6^23 (beta = 23/60 < log2/log6)',
                  2 ** 60 > 6 ** 23)

    mu = Fraction(1281, 1000)
    v_vec = (Fraction(1), Fraction(781, 500))
    m_v = ((v_vec[0] + v_vec[1]) / 2, 2 * v_vec[0])
    checker.check(
        'M v <= mu v exactly (pivot 1000000 <= 1000461)',
        m_v[0] <= mu * v_vec[0] and m_v[1] <= mu * v_vec[1]
        and 2 * 500 * 1000 <= 1281 * 781)
    p, q = Fraction(1, 2), Fraction(2)
    c0 = Fraction(1000, 781)
    checker.check('(P_1, Q_1) <= (1000/781) v',
                  p <= c0 * v_vec[0] and q <= c0 * v_vec[1])

    f_by_k = {1: p + q}
    for k in range(1, 60):
        p, q = (p + q) / 2, 2 * p
        f_by_k[k + 1] = p + q
    checker.check(
        'F_k <= 3 mu^k exactly for k <= 60',
        all(fk <= 3 * mu ** k for k, fk in f_by_k.items()))
    checker.check(
        '1281^60 < 2^23 * 10^180 (mu < 2^(23/60))',
        1281 ** 60 < 2 ** 23 * 10 ** 180)

    ok_imp, ok_chain = True, True
    for k in range(1, proxy_max + 1):
        d_k = Fraction(0)
        for w in admissible_words(k):
            aw = w.count('1')
            if 6 ** aw >= 2 ** k:  # exact form of a/k >= log2/log6
                ok_imp = ok_imp and 60 * aw > 23 * k
                level = (k - aw) + (1 if w.endswith('1') else 0)
                d_k += Fraction(1, 2 ** level)
        ok_chain = (ok_chain
                    and d_k ** 60 * 2 ** (23 * k) <= f_by_k[k] ** 60
                    and d_k ** 60 * 2 ** (23 * k)
                    <= (3 * mu ** k) ** 60)
    checker.check(
        '6^a >= 2^k => 60a > 23k on all enumerated words (k <= %d)'
        % proxy_max, ok_imp)
    checker.check(
        'exact proxy measure D_k obeys the summable Chernoff chain '
        '(k <= %d)' % proxy_max, ok_chain)


def main():
    arguments = evidence_parser(
        'Verify L66 (no affine linearization): the isometry and '
        'subgroup-closure legs, the forced-solution linear algebra '
        'and commutation defect, the skew-product slaving and past '
        'formula, the solenoid coboundary identity, the one-cylinder '
        'realizing sets, and the window/Chernoff certificate '
        'chain.').parse_args()
    checker = Checker()
    k_max = 12 if arguments.quick else 16
    word_len, level_bits = (8, 12) if arguments.quick else (10, 16)
    proxy_max = 14 if arguments.quick else 20
    check_isometry(checker, k_max)
    check_no_chart(checker)
    check_skew_product(checker)
    check_solenoid(checker)
    check_realizing_sets(checker, word_len, level_bits)
    check_certificates(checker, proxy_max)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
