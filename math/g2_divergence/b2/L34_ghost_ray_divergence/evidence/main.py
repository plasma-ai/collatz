#!/usr/bin/env python3
"""Evidence for L34 (ghost-ray divergence).

What this checks
----------------
1. The two rational-power certificates behind the counting constants:
   (5/4)^9 >= e^2 (so 1/ln(5/4) <= 4.5) and (9/8)^17 >= e^2 (so
   1/ln(9/8) <= 8.5), both against the rational bound e <= 2.71828183
   by exact integer cross-multiplication, plus the expansion
   certificate 3^12 > 2^19 for the counterexample word.
2. The main ghost ray d_{i+1} = ceil(3 d_i / 2) from d_0 = 4: the
   recorded prefix 4, 6, 9, 14, 21, 32, 48, 72, strict monotone
   growth, the rate d_m >= 4 (5/4)^m (exact rationals), and per-step
   Ax2 error |2 d_{i+1} - 3 d_i| <= 1.
3. Part (a) budgets by exact counting over a sweep of N: ghost count
   <= 9 N^(1/2) (squared comparison), hence Ax1 within C0 = 10 and
   Ax3 within C2 = 12 (ghost part + Lemma-M integer error 3).
4. Part (d), u = (1, 1, 0) instance: intermediate block values exceed
   block starts (so only block starts <= N contribute), block-start
   growth >= 9/8 (exact), per-step Ax2 error <= 1, and the counts
   <= 51 N^(1/2) + 3 and <= 60 N^(1/2) budgets over a sweep of N.
5. Part (d) negative control (the repaired clause's counterexample):
   the u = 0^7 1^12 ray from e_0 = 4 has EXACTLY 3,689 points of size
   <= 10^4 (blocks enumerated to the horizon 2^7 N, past which no
   point can dip to <= N), breaching the uniform part-(a) Ax1 budget
   10 N^(1/2) = 1,000 -- the refuted uniform form fails, the
   u-dependent repair is required.
6. Divergence of the general u-ray mechanics for the counterexample
   word: block starts strictly increase and pass any bound (checked
   to 10^6), within-block minimum >= start / 2^(p-a).
7. The dip bounds behind part (d)'s non-uniformity argument, exact on
   the counterexample word: the block-minimum recurrence
   m_(t+1) <= r (m_t + 1) + 1 (r = 3^a 2^(-p)) and the drift bound
   m_t <= (4 + K_u) r^t with K_u = (r + 1)/(r - 1), both by integer
   cross-multiplication.

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.05 s (--quick), ~0.3 s (default = full; the cost is the
counterexample enumeration at N = 10^5 and wider budget sweeps).
"""

import sys

from tools import Checker, evidence_parser

# rational upper bound e <= E_NUM / E_DEN, used by both certificates
E_NUM, E_DEN = 271828183, 10 ** 8


def ghost_step(e, letter):
    """One u-ray step: ceil(3e/2) on 1, ceil(e/2) on 0."""
    return (3 * e + 1) // 2 if letter == 1 else (e + 1) // 2


def ray_count_le(word, N, e0=4):
    """Exact number of u-ray points of size <= N, enumerating blocks
    out to the horizon start <= 2^(p-a) N (past it, the within-block
    minimum start / 2^(p-a) already exceeds N). Block starts strictly
    increase for the genuine ceiling construction with 3^a > 2^p; a
    non-increasing start -- the signature of a corrupted step rule
    (e.g. ceil -> floor, which stalls at 0) -- fails fast instead of
    looping forever."""
    p, a = len(word), sum(word)
    horizon = 2 ** (p - a) * N
    e = e0
    count = 1 if e0 <= N else 0
    prev = 0
    while e <= horizon:
        if e <= prev:
            raise SystemExit('ray_count_le: block start failed to '
                             'increase -- corrupted step rule')
        prev = e
        for letter in word:
            e = ghost_step(e, letter)
            if e <= N:
                count += 1
    return count


def main():
    arguments = evidence_parser(
        'Verify the load-bearing computations of L34: the rational-power '
        'certificates, the main ghost ray budgets for (C0, C1, C2) = '
        '(10, 1, 12), the u = (1, 1, 0) instance at (60, 1, 60), and the '
        'u = 0^7 1^12 counterexample that refutes the original uniform '
        'form of part (d).').parse_args()
    checker = Checker()

    # -- leg 1: rational-power certificates
    checker.check('(5/4)^9 >= e^2 (so 1/ln(5/4) <= 4.5), e <= 2.71828183',
                  5 ** 9 * E_DEN ** 2 >= 4 ** 9 * E_NUM ** 2)
    checker.check('(9/8)^17 >= e^2 (so 1/ln(9/8) <= 8.5)',
                  9 ** 17 * E_DEN ** 2 >= 8 ** 17 * E_NUM ** 2)
    checker.check('3^12 > 2^19 (the counterexample word expands)',
                  3 ** 12 > 2 ** 19)

    # -- leg 2: the main ghost ray
    d_len = 200 if arguments.quick else 2000
    d = [4]
    for _ in range(d_len):
        d.append(ghost_step(d[-1], 1))
    checker.check('recorded prefix 4, 6, 9, 14, 21, 32, 48, 72',
                  d[:8] == [4, 6, 9, 14, 21, 32, 48, 72])
    checker.check(f'strict growth d_(i+1) > d_i for {d_len} steps',
                  all(d[i + 1] > d[i] for i in range(d_len)))
    checker.check(f'rate d_m >= 4 (5/4)^m for m <= {d_len} (exact rationals)',
                  all(d[m] * 4 ** m >= 4 * 5 ** m for m in range(d_len + 1)))
    checker.check('Ax2 on the ray: |2 d_(i+1) - 3 d_i| <= 1 every step',
                  all(abs(2 * d[i + 1] - 3 * d[i]) <= 1 for i in range(d_len)))

    # -- leg 3: part (a) budgets
    sweep = [1, 2, 3, 4, 10, 100, 10 ** 4]
    if not arguments.quick:
        sweep += [10 ** 6, 10 ** 9, 10 ** 12]
    budgets_ok = True
    for N in sweep:
        ghosts = sum(1 for x in d if x <= N)
        # the ray is monotone, so the finite prefix decides the count
        budgets_ok = (budgets_ok and d[-1] > N
                      and ghosts ** 2 <= 81 * N            # <= 9 sqrt(N)
                      and (ghosts + 3) ** 2 <= 144 * N)    # Ax3 total <= 12
    checker.check('ghost count <= 9 N^(1/2) and count + 3 <= 12 N^(1/2) '
                  f'for N in {sweep}', budgets_ok)

    # -- leg 4: the u = (1, 1, 0) instance
    u110 = (1, 1, 0)
    blocks = 60 if arguments.quick else 400
    starts, e = [4], 4
    ax2_ok, inner_ok = True, True
    for _ in range(blocks):
        b = e
        e1 = ghost_step(b, 1)
        e2 = ghost_step(e1, 1)
        e3 = ghost_step(e2, 0)
        ax2_ok = (ax2_ok and abs(2 * e1 - 3 * b) <= 1
                  and abs(2 * e2 - 3 * e1) <= 1 and abs(2 * e3 - e2) <= 1)
        inner_ok = inner_ok and e1 > b and e2 > b
        e = e3
        starts.append(e)
    checker.check(f'(1,1,0) intermediates exceed block starts, {blocks} blocks',
                  inner_ok)
    checker.check('(1,1,0) block starts grow by >= 9/8 (exact)',
                  all(8 * starts[t + 1] >= 9 * starts[t]
                      for t in range(blocks)))
    checker.check('(1,1,0) Ax2 per-step error <= 1/2 (|2e\' - me| <= 1)',
                  ax2_ok)
    sweep_110 = [4, 100, 10 ** 4] + ([] if arguments.quick else [10 ** 6])
    ok_110 = True
    for N in sweep_110:
        c = ray_count_le(u110, N)
        ok_110 = (ok_110 and (c - 3) ** 2 <= 2601 * N     # <= 51 sqrt(N) + 3
                  and c ** 2 <= 3600 * N                  # <= 60 sqrt(N)
                  and (c + 3) ** 2 <= 3600 * N)           # Ax3 total <= 60
    checker.check('(1,1,0) counts within 51 N^(1/2) + 3 and the (60, 60) '
                  f'budgets for N in {sweep_110}', ok_110)

    # -- leg 5: the counterexample (negative control for uniform (d))
    u_bad = (0,) * 7 + (1,) * 12
    c4 = ray_count_le(u_bad, 10 ** 4)
    checker.check('u = 0^7 1^12: exactly 3,689 ray points <= 10^4',
                  c4 == 3689)
    checker.check('3,689 > 1,000 = 10 (10^4)^(1/2): uniform (10, 1, 12) '
                  'budget breached', c4 ** 2 > 100 * 10 ** 4)
    if not arguments.quick:
        c5 = ray_count_le(u_bad, 10 ** 5)
        checker.check('breach persists at N = 10^5 (count > 10 N^(1/2))',
                      c5 ** 2 > 100 * 10 ** 5)

    # -- leg 6: divergence mechanics of the counterexample ray
    p, a = len(u_bad), sum(u_bad)
    e, b_prev, mono_ok, min_ok = 4, 0, True, True
    mins = []
    while e <= 10 ** 6:
        b = e
        mono_ok = mono_ok and b > b_prev
        if not mono_ok:
            break                       # fail fast, never loop forever
        block_min = b
        for letter in u_bad:
            e = ghost_step(e, letter)
            block_min = min(block_min, e)
        min_ok = min_ok and block_min * 2 ** (p - a) >= b
        mins.append(block_min)
        b_prev = b
    checker.check('0^7 1^12 block starts strictly increase past 10^6',
                  mono_ok)
    checker.check('within-block minimum >= start / 2^(p-a) (exact)', min_ok)

    # -- leg 7: the dip bounds behind part (d)'s non-uniformity argument
    # (zeros-first word, so the block minimum is the value after the
    # zero run); r = 3^a / 2^p, K_u = (r + 1)/(r - 1), all exact
    r_num, r_den = 3 ** a, 2 ** p
    checker.check('dip recurrence m_(t+1) <= r (m_t + 1) + 1 (exact)',
                  all(mins[t + 1] * r_den
                      <= r_num * (mins[t] + 1) + r_den
                      for t in range(len(mins) - 1)))
    # m_t <= (4 + K_u) r^t <=> m_t 2^(pt) (3^a - 2^p) <= 3^(at) (5 3^a - 3 2^p)
    checker.check('dip drift m_t <= (4 + K_u) r^t (exact)',
                  all(mins[t] * r_den ** t * (r_num - r_den)
                      <= r_num ** t * (5 * r_num - 3 * r_den)
                      for t in range(len(mins))))

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
