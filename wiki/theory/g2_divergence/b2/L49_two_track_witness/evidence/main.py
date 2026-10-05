#!/usr/bin/env python3
"""Evidence for L49 (two-track witness).

What this checks
----------------
1. The relabeling maps, exactly: g(n) = (5n - r)/4 is the n-th
   non-multiple of 5 with |4 g(n) - 5n| <= 4 and g(1) = 1, g(2) = 2;
   h is a parity-preserving bijection onto the non-multiples of 5
   with |4 h(n) - 5n| <= 8 and h(1) = 1, h(2) = 2; phi_G and phi_F
   (m = 3, and m = 7 unless --quick) are parity-preserving order
   isomorphisms partitioning Z+ with |phi_G(n) - 2mn| <= 4m and
   |(2m - 1) phi_F(n) - 2mn| <= 2(2m - 1).
2. Structure of all three systems: both tracks forward-invariant,
   true cycle {1, 2} off the F-track, planted cycle ({5, 10} for
   S_W and S_W', {3, 4} for S_W(m)) disjoint from 1, and the
   bad-set counts #(F cap [1, N]) = floor(N/5) resp.
   #(U_F cap [1, N]) >= (1 - 1/(2m)) N - 4m.
3. The itinerary identity: on every track the k-itinerary of the
   point indexed by n is the genuine Terras parity word of n.
4. Lemma T: the parity-word map on residues mod 2^k is a bijection
   (all 2^k words hit exactly once), k up to 10 (--quick: 8).
5. Ax2 in integer form for all three systems: |2 T(x) - x| <= 2 C1
   when pi(x) = 0, |2 T(x) - 3x| <= 2 C1 when pi(x) = 1, with
   C1 = 4 (S_W), 6 (S_W'), 33 (S_W(3)), 77 (S_W(7), dropped by
   --quick).
6. Ax3 word counts, exhaustive over all 2^k words: S_W and S_W(m)
   within the uniform budget C2 = 2, S_W' within C2 = 8 (observed
   max deviation 3), at N = 10^3 (plus 10^4 by default), k <= 8
   (10 by default).
7. Ax-P: pi(x) = x mod 2 for every point of S_W' and S_W(m).
8. The logarithmic-density certificate at N = 10^4: e^8 >= 2000 by
   integer arithmetic (so ln 2000 <= 8) and H_2000 >= 8 by exact
   rational summation, hence sum_{5n <= 10^4} 1/(5n) >= 8/5.

Exact integer/rational arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~1 s (default = full; the cost is the
exhaustive word counts at N = 10^4 and the m = 7 instance).
"""

import math
import sys
from fractions import Fraction

from tools import Checker, evidence_parser

# rational lower bound e >= E_LOW / E_DEN, for the ln-2000 bracket
E_LOW, E_DEN = 271828182, 10 ** 8

# S_W' block matching: j-th odd/even of [16Q+1, 16Q+16] to the j-th
# odd/even non-multiple of 5 in [20Q+1, 20Q+20]
H_ODD = (1, 3, 7, 9, 11, 13, 17, 19)
H_EVEN = (2, 4, 6, 8, 12, 14, 16, 18)


def t0(n):
    """The genuine shortcut map."""
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def parity_word(n, k):
    """First k T0-parities of n."""
    word = []
    for _ in range(k):
        word.append(n % 2)
        n = t0(n)
    return tuple(word)


def g(n):
    """The n-th non-multiple of 5: n = 4q + r -> 5q + r."""
    q, r = divmod(n - 1, 4)
    return 5 * q + r + 1


def g_inv(x):
    """Inverse of g on non-multiples of 5."""
    q, r = divmod(x, 5)
    return 4 * q + r


def h(n):
    """Parity-preserving block matching onto the non-multiples of 5."""
    big_q, t = divmod(n - 1, 16)
    j = t // 2
    return 20 * big_q + (H_ODD[j] if t % 2 == 0 else H_EVEN[j])


def h_inv(x):
    """Inverse of h on non-multiples of 5."""
    big_q, off = divmod(x - 1, 20)
    off += 1
    if off in H_ODD:
        return 16 * big_q + 2 * H_ODD.index(off) + 1
    return 16 * big_q + 2 * H_EVEN.index(off) + 2


def make_sw(relabel, relabel_inv):
    """S_W (relabel = g) or S_W' (relabel = h): T and pi."""
    def step(x):
        if x % 5 == 0:
            n = x // 5
            return 5 * t0(n), n % 2
        n = relabel_inv(x)
        return relabel(t0(n)), n % 2
    return step


def make_swm(m):
    """S_W(m): T and pi, plus the two track maps for direct checks."""
    def phi_g(n):
        j, b = divmod(n + 1, 2)
        return 4 * m * (j - 1) + (1 if b == 0 else 2)

    def phi_f(n):
        big_q, i = divmod(n - 1, 4 * m - 2)
        return 4 * m * big_q + i + 3

    def step(x):
        big_q, off = divmod(x - 1, 4 * m)
        off += 1
        if off <= 2:
            n = 2 * big_q + off
            return phi_g(t0(n)), n % 2
        n = (4 * m - 2) * big_q + off - 2
        return phi_f(t0(n)), n % 2
    return step, phi_g, phi_f


def itinerary(step, x, k):
    """k-itinerary of x under a (T, pi) step function."""
    word = []
    for _ in range(k):
        x_next, bit = step(x)
        word.append(bit)
        x = x_next
    return tuple(word)


def word_count_deviation(step, big_n, k_max):
    """Max over k <= k_max, w in {0,1}^k of |count(w, N) 2^k - N|,
    scaled: returns max_k max_w |count(w, N) - N 2^-k| * 2^k as an
    integer, per depth k (dict k -> max integer deviation)."""
    counts = {k: {} for k in range(1, k_max + 1)}
    for x in range(1, big_n + 1):
        word = itinerary(step, x, k_max)
        for k in range(1, k_max + 1):
            prefix = word[:k]
            counts[k][prefix] = counts[k].get(prefix, 0) + 1
    deviation = {}
    for k in range(1, k_max + 1):
        worst = 0
        for w_index in range(2 ** k):
            w = tuple((w_index >> b) & 1 for b in range(k))
            c = counts[k].get(w, 0)
            worst = max(worst, abs(c * 2 ** k - big_n))
        deviation[k] = worst
    return deviation


def check_ax2(checker, label, step, c1, x_max):
    """Ax2 in integer form: |2T - x| <= 2 C1 (pi=0), |2T - 3x| <= 2 C1."""
    ok = True
    for x in range(1, x_max + 1):
        t_x, bit = step(x)
        err = abs(2 * t_x - x) if bit == 0 else abs(2 * t_x - 3 * x)
        if err > 2 * c1:
            ok = False
            break
    checker.check(f'{label}: Ax2 integer form within C1 = {c1} '
                  f'for all x <= {x_max}', ok)


def check_ax3(checker, label, step, c2, big_ns, k_max):
    """Ax3 uniform budget: |count(w,N) - N 2^-k| <= c2, exhaustively."""
    for big_n in big_ns:
        deviation = word_count_deviation(step, big_n, k_max)
        worst = max(Fraction(deviation[k], 2 ** k) for k in deviation)
        checker.check(f'{label}: max Ax3 deviation over k <= {k_max}, '
                      f'all words, N = {big_n} is <= {c2} '
                      f'(observed {worst})',
                      all(deviation[k] <= c2 * 2 ** k for k in deviation))


def main():
    arguments = evidence_parser(
        'Verify the load-bearing computations of L49: the relabeling '
        'maps g, h, phi_G, phi_F with their displacement bounds, track '
        'invariance and cycles, the itinerary-equals-parity-word '
        'identity, the Terras bijection, Ax2/Ax3 budgets for S_W at '
        '(1, 4, 2), S_W-prime at (1, 6, 8), and S_W(m) at (1, 11m, 2), '
        'Ax-P, the bad-set counts, and the logarithmic-density '
        'certificate.').parse_args()
    checker = Checker()

    n_sweep = 10 ** 3 if arguments.quick else 10 ** 5
    ax3_ns = [10 ** 3] if arguments.quick else [10 ** 3, 10 ** 4]
    k_max = 8 if arguments.quick else 10

    # -- leg 1: the relabeling maps, exactly
    non_mult, x_probe = [], 0
    while len(non_mult) < n_sweep:
        x_probe += 1
        if x_probe % 5 != 0:
            non_mult.append(x_probe)
    checker.check(f'g(n) enumerates the non-multiples of 5 in order, '
                  f'n <= {n_sweep}',
                  all(g(n) == non_mult[n - 1]
                      for n in range(1, n_sweep + 1)))
    checker.check('g(1) = 1, g(2) = 2, and g_inv inverts g',
                  g(1) == 1 and g(2) == 2 and
                  all(g_inv(g(n)) == n for n in range(1, n_sweep + 1)))
    checker.check(f'|4 g(n) - 5n| <= 4 for n <= {n_sweep}',
                  all(abs(4 * g(n) - 5 * n) <= 4
                      for n in range(1, n_sweep + 1)))
    checker.check(f'h is a parity-preserving bijection onto the '
                  f'non-multiples of 5, n <= {n_sweep}',
                  sorted(h(n) for n in range(1, n_sweep + 1))
                  == non_mult[:n_sweep] and
                  all(h(n) % 2 == n % 2 for n in range(1, n_sweep + 1)))
    checker.check('h(1) = 1, h(2) = 2, and h_inv inverts h',
                  h(1) == 1 and h(2) == 2 and
                  all(h_inv(h(n)) == n for n in range(1, n_sweep + 1)))
    checker.check(f'|4 h(n) - 5n| <= 8 for n <= {n_sweep}',
                  all(abs(4 * h(n) - 5 * n) <= 8
                      for n in range(1, n_sweep + 1)))

    # -- leg 2: structure -- invariance, cycles, bad-set counts
    sw = make_sw(g, g_inv)
    swp = make_sw(h, h_inv)
    checker.check('S_W cycles: T(1) = 2, T(2) = 1 (true), '
                  'T(5) = 10, T(10) = 5 (planted, 1 not in it)',
                  sw(1)[0] == 2 and sw(2)[0] == 1 and
                  sw(5)[0] == 10 and sw(10)[0] == 5)
    checker.check('S_W-prime cycles: same four transitions',
                  swp(1)[0] == 2 and swp(2)[0] == 1 and
                  swp(5)[0] == 10 and swp(10)[0] == 5)
    checker.check(f'S_W and S_W-prime tracks forward-invariant, '
                  f'x <= {n_sweep}',
                  all((sw(x)[0] % 5 == 0) == (x % 5 == 0) and
                      (swp(x)[0] % 5 == 0) == (x % 5 == 0)
                      for x in range(1, n_sweep + 1)))
    checker.check('#(F cap [1, N]) = floor(N/5) at N in '
                  '{10^3, 10^4} (the part-(a) count)',
                  all(sum(1 for x in range(1, big_n + 1) if x % 5 == 0)
                      == big_n // 5 for big_n in (10 ** 3, 10 ** 4)))

    # -- leg 3: itinerary identity (both relabelings)
    n_it, k_it = (200, 10) if arguments.quick else (2000, 12)
    checker.check(f'itineraries = genuine parity words on both tracks '
                  f'of S_W, n <= {n_it}, k = {k_it}',
                  all(itinerary(sw, 5 * n, k_it) == parity_word(n, k_it)
                      and itinerary(sw, g(n), k_it) == parity_word(n, k_it)
                      for n in range(1, n_it + 1)))
    checker.check(f'same for S_W-prime (via h), n <= {n_it}, k = {k_it}',
                  all(itinerary(swp, h(n), k_it) == parity_word(n, k_it)
                      for n in range(1, n_it + 1)))

    # -- leg 4: Lemma T -- parity words biject with residues mod 2^k
    checker.check(f'parity-word map is a bijection on Z/2^k for '
                  f'k <= {k_max}',
                  all(len({parity_word(n, k)
                           for n in range(1, 2 ** k + 1)}) == 2 ** k
                      for k in range(1, k_max + 1)))

    # -- leg 5: Ax2 budgets
    check_ax2(checker, 'S_W', sw, 4, n_sweep)
    check_ax2(checker, 'S_W-prime', swp, 6, n_sweep)

    # -- leg 6: Ax3 budgets (exhaustive words)
    check_ax3(checker, 'S_W (C2 = 2 uniform)', sw, 2, ax3_ns, k_max)
    check_ax3(checker, 'S_W-prime (C2 = 8 stated)', swp, 8, ax3_ns, k_max)
    check_ax3(checker, 'S_W-prime (observed <= 3)', swp, 3, ax3_ns, k_max)

    # -- leg 7: Ax-P for S_W-prime
    checker.check(f'Ax-P on S_W-prime: pi(x) = x mod 2 for x <= {n_sweep}',
                  all(swp(x)[1] == x % 2 for x in range(1, n_sweep + 1)))

    # -- leg 8: the S_W(m) family, end-to-end
    for m in ((3,) if arguments.quick else (3, 7)):
        swm, phi_g, phi_f = make_swm(m)
        images_g = [phi_g(n) for n in range(1, n_sweep + 1)]
        images_f = [phi_f(n) for n in range(1, n_sweep + 1)]
        checker.check(f'S_W({m}): phi_G, phi_F strictly increasing, '
                      f'parity-preserving, images disjoint by track '
                      f'residue, n <= {n_sweep}',
                      all(a < b for a, b in zip(images_g, images_g[1:]))
                      and all(a < b for a, b in
                              zip(images_f, images_f[1:]))
                      and all(phi_g(n) % 2 == n % 2 and
                              phi_f(n) % 2 == n % 2
                              for n in range(1, n_sweep + 1))
                      and all((x - 1) % (4 * m) + 1 <= 2
                              for x in images_g)
                      and all((x - 1) % (4 * m) + 1 > 2
                              for x in images_f))
        checker.check(f'S_W({m}): the two images partition an initial '
                      f'segment of Z+',
                      sorted(images_g + images_f)[:n_sweep]
                      == list(range(1, n_sweep + 1)))
        checker.check(f'S_W({m}): |phi_G(n) - 2mn| <= 4m and '
                      f'|(2m-1) phi_F(n) - 2mn| <= 2(2m-1), '
                      f'n <= {n_sweep}',
                      all(abs(phi_g(n) - 2 * m * n) <= 4 * m and
                          abs((2 * m - 1) * phi_f(n) - 2 * m * n)
                          <= 2 * (2 * m - 1)
                          for n in range(1, n_sweep + 1)))
        checker.check(f'S_W({m}) cycles: T(1) = 2, T(2) = 1 (true); '
                      f'T(3) = 4, T(4) = 3 (planted, 1 not in it)',
                      swm(1)[0] == 2 and swm(2)[0] == 1 and
                      swm(3)[0] == 4 and swm(4)[0] == 3)
        checker.check(f'S_W({m}): tracks forward-invariant, '
                      f'x <= {n_sweep}',
                      all(((swm(x)[0] - 1) % (4 * m) + 1 <= 2)
                          == ((x - 1) % (4 * m) + 1 <= 2)
                          for x in range(1, n_sweep + 1)))
        checker.check(f'Ax-P on S_W({m}): pi(x) = x mod 2, '
                      f'x <= {n_sweep}',
                      all(swm(x)[1] == x % 2
                          for x in range(1, n_sweep + 1)))
        check_ax2(checker, f'S_W({m})', swm, 11 * m, n_sweep)
        check_ax3(checker, f'S_W({m}) (C2 = 2 uniform)', swm, 2,
                  ax3_ns, k_max)
        big_n = 10 ** 4
        u_f_count = sum(1 for x in range(1, big_n + 1)
                        if (x - 1) % (4 * m) + 1 > 2)
        checker.check(f'S_W({m}): #(U_F cap [1, 10^4]) >= '
                      f'(1 - 1/(2m)) 10^4 - 4m (bad-set floor)',
                      2 * m * u_f_count >= (2 * m - 1) * big_n
                      - 2 * m * 4 * m)

    # -- leg 9: logarithmic-density certificate at N = 10^4
    e_series = sum(Fraction(1, math.factorial(j)) for j in range(13))
    checker.check('e >= E_LOW/E_DEN certified: the truncated factorial '
                  'series sum_{j<=12} 1/j! (a lower bound of e) '
                  'dominates the pinned rational',
                  e_series >= Fraction(E_LOW, E_DEN))
    checker.check('e^8 >= 2000 with e >= 2.71828182 (integers), '
                  'so ln 2000 <= 8',
                  E_LOW ** 8 >= 2000 * E_DEN ** 8)
    h_2000 = sum(Fraction(1, j) for j in range(1, 2001))
    checker.check('H_2000 >= 8 by exact rational summation, hence '
                  'sum_{5n <= 10^4} 1/(5n) = H_2000 / 5 >= 8/5 '
                  '>= (ln 10^4 - ln 5)/5',
                  h_2000 >= 8)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
