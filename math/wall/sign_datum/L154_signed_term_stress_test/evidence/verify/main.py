#!/usr/bin/env python3
"""L154 second route: deep cycle sweep + laws + mirror transport +
planted mutants, with LOUD cap semantics.

Independent cycle enumeration sharing no code with main.py: both eps
and both signs to |x0| <= 400000 (twice the main suite's bound), the
closure law, sign law, margin identity, and step-by-step covariance
exact on every cycle, mirror transport cycle-by-cycle, and two
planted mutants each demanding detection. Exact integers only.
Exit 0 = green; exit 1 = refutation-grade discrepancy; exit 2 = sweep
unresolved (cap hit -- loud, unlike the main suite's silent caps).

Cycle enumeration semantics (stricter than evidence/main.py):
the min-abs member of any T_eps-cycle is odd, and the orbit from it
never drops below |x0| in absolute value before returning.  So we walk
each odd start until |x| < |x0| (not a min-member: discard) or x == x0
(cycle) -- a step cap only guards divergence and MUST never fire; if
it fires we exit 2 instead of silently pinning the inventory.
"""
import sys

STEP_CAP = 100000


def t_step(x, eps):
    return (3 * x + eps) // 2 if x % 2 else x // 2


def find_cycles(bound, eps):
    """dict min_member -> (n, k, odd_positions, members). Loud caps."""
    found = {}
    for a in range(1, bound + 1, 2):
        for x0 in (a, -a):
            x, trail = x0, []
            for _ in range(STEP_CAP):
                trail.append(x)
                x = t_step(x, eps)
                if abs(x) < abs(x0):
                    break
                if x == x0:
                    found[x0] = (len(trail),
                                 sum(1 for v in trail if v % 2),
                                 [i for i, v in enumerate(trail)
                                  if v % 2],
                                 trail)
                    break
            else:
                print(f'UNRESOLVED start x0={x0} eps={eps:+d}: '
                      f'{STEP_CAP} steps without drop or return')
                sys.exit(2)
    return found


def rho_word(n, positions):
    rho = 0
    for j in range(n):
        if j in positions:
            rho = 3 * rho + 2 ** j
    return rho


def check_laws(cycles, eps):
    for x0, (n, k, pos, members) in cycles.items():
        rho = rho_word(n, set(pos))
        D = 2 ** n - 3 ** k
        assert k >= 1, (x0, eps, 'cycle with no odd member')
        assert rho > 0, (x0, eps, 'rho_n <= 0')
        assert x0 * D == eps * rho, (x0, eps, 'closure law fails')
        sgn = lambda t: 1 if t > 0 else -1
        assert sgn(x0) * sgn(D) == eps, (x0, eps, 'sign law fails')
        odd = [v for v in members if v % 2]
        lhs, rhs = 2 ** n, 3 ** k
        for y in odd:
            lhs *= 3 * y
            rhs *= 3 * y + eps
        assert lhs == rhs, (x0, eps, 'margin identity fails')
        # covariance at every step around the cycle
        rho_j, a_j = 0, 0
        x = x0
        for j in range(n):
            assert (2 ** j) * x == 3 ** a_j * x0 + eps * rho_j, \
                (x0, eps, j, 'covariance fails')
            if x % 2:
                rho_j = 3 * rho_j + 2 ** j
                a_j += 1
            x = t_step(x, eps)


def main():
    quick = '--quick' in sys.argv
    bound = 20000 if quick else 400000
    expect = {(1, 1): {1}, (1, -1): {-1, -5, -17},
              (-1, 1): {1, 5, 17}, (-1, -1): {-1}}
    inv = {}
    for eps in (1, -1):
        cycles = find_cycles(bound, eps)
        inv[eps] = cycles
        pos = {m for m in cycles if m > 0}
        neg = {m for m in cycles if m < 0}
        assert pos == expect[(eps, 1)] and neg == expect[(eps, -1)], \
            (eps, sorted(pos), sorted(neg),
             'INVENTORY CHANGED -- refutation-grade')
        check_laws(cycles, eps)
        print(f'[ok] eps={eps:+d}: inventory pinned to |x0| <= {bound}, '
              f'all laws exact on {len(cycles)} cycles')

    # mirror transport: x -> -x maps T_eps cycles onto T_{-eps} cycles
    # with identical (n, odd positions) hence identical (a_j, rho_j)
    for x in range(-2001, 2002):
        assert t_step(-x, -1) == -t_step(x, 1), (x, 'mirror map fails')
    for eps in (1, -1):
        for x0, (n, k, pos, members) in inv[eps].items():
            partner = inv[-eps].get(-x0)
            assert partner is not None, (x0, eps, 'mirror cycle missing')
            n2, k2, pos2, members2 = partner
            assert (n, k, pos) == (n2, k2, pos2), \
                (x0, eps, 'mirror word differs')
            assert members2 == [-v for v in members], \
                (x0, eps, 'mirror members differ')
    print('[ok] mirror transport exact, words (a_j, rho_j) identical')

    # planted mutant 1: eps -> -eps in the product must break
    for eps in (1, -1):
        for x0, (n, k, pos, members) in inv[eps].items():
            odd = [v for v in members if v % 2]
            lhs, rhs = 2 ** n, 3 ** k
            for y in odd:
                lhs *= 3 * y
                rhs *= 3 * y - eps
            assert lhs != rhs, (x0, eps, 'MUTANT 1 UNDETECTED: '
                                'margin identity vacuous')
    print('[ok] mutant 1 (eps flip in product) detected on every cycle')

    # planted mutant 2: rho' = 3 rho - 2^j on the eps = -1 side must
    # break covariance on actual orbits with at least one odd step
    starts = [7, 27, 97, 12345, 2 ** 40 + 1]
    for x0 in starts:
        x, rho_m, a_j, broke = x0, 0, 0, False
        for j in range(64):
            if (2 ** j) * x != 3 ** a_j * x0 + (-1) * rho_m and a_j > 0:
                broke = True
                break
            if x % 2:
                rho_m = 3 * rho_m - 2 ** j
                a_j += 1
            x = t_step(x, -1)
        assert broke, (x0, 'MUTANT 2 UNDETECTED: shared rho not '
                       'load-bearing on this orbit')
    print('[ok] mutant 2 (rho recursion flip) breaks covariance on '
          'every sampled orbit')

    # genuine covariance control (unmutated) on the same orbits
    for x0 in starts:
        x, rho_j, a_j = x0, 0, 0
        for j in range(64):
            assert (2 ** j) * x == 3 ** a_j * x0 + (-1) * rho_j, \
                (x0, j, 'true covariance fails at eps=-1')
            if x % 2:
                rho_j = 3 * rho_j + 2 ** j
                a_j += 1
            x = t_step(x, -1)
    print('[ok] true covariance exact on sampled eps=-1 orbits')
    print(f'ATTACK FAILED (claim survived): cycle laws, bound {bound}')


if __name__ == '__main__':
    main()
