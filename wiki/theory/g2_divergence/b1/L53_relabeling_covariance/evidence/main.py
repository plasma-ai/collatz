#!/usr/bin/env python3
"""Evidence for L53 (relabeling covariance of counting floors).

What this checks
----------------
The lemma is three exact inequalities; every one is exercised here
on concrete instances, in exact integer/rational arithmetic:

1. Distortion certificates, exhaustively for n <= M, for the two
   ledger relabelings: g(n) = n + (n - 1)//4 (the order isomorphism
   onto the non-multiples of 5): strictly increasing, g(n) >= n,
   and |4 g(n) - 5 n| <= 4 (i.e. lambda = 5/4, Delta = 1);
   f(n) = 5 n: strictly increasing, f(n) >= n, |f(n) - 5 n| = 0
   (lambda = 5, Delta = 0).
2. Step 1 (exact pullback), exhaustively for integer N <= phi(M):
   #(phi(S) cap [1, N]) = #(S cap [1, L(N)]) with
   L(N) = #(phi(Z+) cap [1, N]), for S = the squares. (Both sides
   are step functions jumping only at integers, so integer N covers
   all real N.)
3. Step 2 (interval bound), exhaustively for integer N in
   [threshold, N_max]: L(N) >= N/(2 lambda), by cross-multiplied
   integers.
4. The hypothesis floor for the sample set S = squares, q = 1,
   c = 1/2, theta = 1/2: #(S cap [1, x]) >= (1/2) x^(1/2) for all
   real x >= 1 reduces to 4 k^2 >= (k + 1)^2 - 1 for every count
   value k >= 1 (between consecutive squares the count is k and the
   right endpoint sup is (k+1)^2); checked for k <= K.
5. End-to-end conclusion at arrival-point resolution: for all real
   N in [2 lambda (q + Delta + 1), N_max],
   #(phi(S) cap [1, N]) >= (1/2) (2 lambda)^(-1/2) (N/phi(1))^(1/2).
   The count is a step function jumping at the sorted arrivals
   phi(k^2); the right side is increasing; so on each
   inter-arrival interval it suffices (after squaring, in exact
   integers) that 8 lam_num phi(1) i^2 >= lam_den N_sup at the
   interval supremum. Both relabelings are exercised.

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~1 s (default = full).
"""

import sys

from tools import Checker, evidence_parser


def g_iso(n):
    """The n-th positive integer not divisible by 5."""
    return n + (n - 1) // 4


def f_dil(n):
    """The dilation by 5."""
    return 5 * n


# (phi, name, lam_num, lam_den, delta) -- |lam_den phi(n) - lam_num n|
# <= lam_den delta certifies |phi(n) - lambda n| <= Delta.
RELABELINGS = [
    (g_iso, 'g (iso onto non-multiples of 5)', 5, 4, 1),
    (f_dil, 'f (dilation by 5)', 5, 1, 0),
]


def check_distortion(checker, phi, name, lam_num, lam_den, delta, m_max):
    ok = all(phi(n) < phi(n + 1) and phi(n) >= n
             and abs(lam_den * phi(n) - lam_num * n) <= lam_den * delta
             for n in range(1, m_max + 1))
    checker.check(f'{name}: strictly increasing, phi(n) >= n, '
                  f'|phi(n) - (lam) n| <= {delta}, n <= {m_max}', ok)


def check_pullback_and_interval(checker, phi, name, lam_num, lam_den,
                                delta, m_max):
    q = 1
    values = [phi(n) for n in range(1, m_max + 1)]
    in_phi = set(values)
    squares = {k * k for k in range(1, m_max + 1) if k * k <= m_max}
    phi_squares = {phi(k * k) for k in range(1, m_max + 1)
                   if k * k <= m_max}
    n_top = values[-1]
    ok_pull, ok_interval = True, True
    count_phi_s, l_of_n = 0, 0
    threshold_num = 2 * lam_num * (q + delta + 1)  # over lam_den
    for n_val in range(1, n_top + 1):
        if n_val in phi_squares:
            count_phi_s += 1
        if n_val in in_phi:
            l_of_n += 1
        if count_phi_s != len([s for s in squares if s <= l_of_n]):
            ok_pull = False
            break
        # Step 2 for N >= 2 lambda (q + Delta + 1):
        # L(N) >= N/(2 lambda) <=> 2 lam_num L(N) >= lam_den N.
        if (lam_den * n_val >= threshold_num
                and 2 * lam_num * l_of_n < lam_den * n_val):
            ok_interval = False
            break
    checker.check(f'{name}: exact pullback identity, all integer '
                  f'N <= {n_top}', ok_pull)
    checker.check(f'{name}: L(N) >= N/(2 lambda) above threshold, '
                  f'all integer N <= {n_top}', ok_interval)


def check_hypothesis_floor(checker, k_max):
    ok = all(4 * k * k >= (k + 1) ** 2 - 1 for k in range(1, k_max + 1))
    checker.check(f'hypothesis floor: squares with q = 1, c = 1/2, '
                  f'theta = 1/2, all real x (count values k <= {k_max})',
                  ok)


def check_conclusion(checker, phi, name, lam_num, lam_den, delta, m_max):
    """Conclusion for all real N in [2 lambda (q + Delta + 1), N_max]:
    count >= (1/2)(2 lambda)^(-1/2)(N/phi(1))^(1/2), squared to
    8 lam_num phi(1) count^2 >= lam_den N at interval suprema."""
    q = 1
    arrivals = sorted(phi(k * k) for k in range(1, m_max + 1)
                      if k * k <= m_max)
    n_top = phi(m_max)
    thr_num = 2 * lam_num * (q + delta + 1)  # threshold over lam_den
    ok = True
    for i in range(len(arrivals)):
        n_sup = arrivals[i + 1] if i + 1 < len(arrivals) else n_top
        if lam_den * n_sup < thr_num:
            continue  # interval entirely below the threshold
        # count on [arrivals[i], n_sup) is i + 1
        if 8 * lam_num * phi(q) * (i + 1) ** 2 < lam_den * n_sup:
            ok = False
            break
    checker.check(f'{name}: transferred floor for all real N in '
                  f'[threshold, {n_top}]', ok)


def main():
    arguments = evidence_parser(
        'Verify L53: the relabeling-covariance chain on concrete '
        'instances (distortion certificates, exact pullback, interval '
        'bound, end-to-end transferred floor for the squares under '
        'two ledger relabelings). The lemma is self-contained; no '
        'dynamics enters.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()

    m_max = 2_000 if quick else 50_000
    k_max = 10_000 if quick else 1_000_000

    for phi, name, ln, ld, dl in RELABELINGS:
        check_distortion(checker, phi, name, ln, ld, dl, m_max)
        check_pullback_and_interval(checker, phi, name, ln, ld, dl,
                                    m_max)
        check_conclusion(checker, phi, name, ln, ld, dl, m_max)
    check_hypothesis_floor(checker, k_max)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
