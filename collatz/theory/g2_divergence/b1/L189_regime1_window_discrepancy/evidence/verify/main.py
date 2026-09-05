#!/usr/bin/env python3
"""V10 original attack harness for L189 (Regime-I theorem).

Attack legs (all exact integer arithmetic, no floats):

A. FRESH-REGION corridor sweep: the integer certificate
   (num(B_p) * 4947 * x_0)^6 > p^5 * (1000 * den(B_p))^6 at every
   prefix of every odd x_0 in (99999, 200000) -- five orders beyond
   the author's two orbits and strictly above the prior verifier's
   swept region (<= 99999). A single violating prefix refutes (2b).

B. BAND-PERSISTENCE attack (new shape): for every odd x_0 <= 60000
   and W in {0, 1}, the longest prefix run p with R_j <= 6^W for all
   j < p must satisfy run < p*(x_0, W) -- part (1) says the band is
   contradictory at every p >= p*, so a distinct-valued run reaching
   p* is a refutation. Track the max run/p* ratio observed (how close
   real orbits come to the certified kill).

C. LONG-FLIGHT seeds: corridor certificate on the full rides of
   record climbers (odd parts): 27, 703, 26623, 626331, 837799,
   8400511, 63728127, 670617279.

D. Independent p* recomputation by pure bisection on the integer
   predicate (different code path from the evidence's Newton iroot):
   confirm p*(1,0)=7, p*(1,1)=59, p*(27,2)=26207, p*(703,3)=11243492.

Exit 0 iff no refutation found.
"""

import sys

CLIMBERS = (27, 703, 26623, 626331, 837799, 8400511, 63728127, 670617279)


def ride(x0, cap=100000):
    """Syracuse ride from odd x0 to first arrival at 1 (or cap).
    Returns list of (three_pow_j, two_pow_ej) numerator/denominator
    pairs for R_j at each prefix j = 0..p, plus the block count."""
    x = x0
    vals = [x0]
    vs = []
    while x != 1 and len(vs) < cap:
        y = 3 * x + 1
        v = (y & -y).bit_length() - 1
        x = y >> v
        vs.append(v)
        vals.append(x)
    return vals, vs


def corridor_and_band(x0, vs, w_list=(0, 1)):
    """One pass over the prefixes of x0's ride:
    - corridor certificate at every p >= 1 (returns first violation or None)
    - longest initial band run for each W in w_list (R_j <= 6^W for all
      j < p; run = largest such p reachable on this ride)
    Uses raw integers: R_j = 3^j / 2^{e_j}; B_p tracked as (n3, n2).
    """
    n3, n2 = 1, 1          # current max B as 3^a / 2^b (a=j at argmax)
    r3, r2 = 1, 1          # current R_j numerator/denominator
    runs = {w: 0 for w in w_list}
    alive = {w: True for w in w_list}
    x6 = x0 ** 6
    viol = None
    p = 0
    for v in vs:
        # R_{p} -> R_{p+1} happens after the certificate at prefix p+1;
        # first certify prefix p+1 using B over j <= p (R_0..R_p).
        p += 1
        # band runs: R_{p-1} (= r3/r2 BEFORE update) must be <= 6^w
        for w in w_list:
            if alive[w]:
                if r3 <= 6 ** w * r2:
                    runs[w] = p
                else:
                    alive[w] = False
        # update R: R_p = 3^p / 2^{e_p}
        r3 *= 3
        r2 <<= v
        # update running max B_{p+1} = max(B_p, R_p)? NO: B_p = max_{j<p} R_j.
        # At prefix p we need B_p over j = 0..p-1, i.e. values R_0..R_{p-1}.
        # r3/r2 currently holds R_p (not yet in the max). The max over
        # R_0..R_{p-1} was updated in the previous iteration; do it now
        # for R_{p-1}: we track pending previous R in (prev3, prev2).
        # -- implemented below via explicit pending update instead.
        yield_ = None  # placeholder to keep structure flat
        del yield_
        # certificate for B_p (max over R_0..R_{p-1})
        lhs = (n3 * 4947) ** 6 * x6
        rhs = p ** 5 * (1000 * n2) ** 6
        if lhs <= rhs:
            viol = (x0, p, n3, n2)
            break
        # fold R_p into the max for the NEXT prefix (B_{p+1})
        if r3 * n2 > n3 * r2:
            n3, n2 = r3, r2
    return viol, runs


def p_star_bisect(x0, w):
    """Least p >= 1 with p^5 * 1000^6 > (4947 x0 6^w)^6, by bisection."""
    target = (4947 * x0 * 6 ** w) ** 6
    lo, hi = 1, 1
    while hi ** 5 * 1000 ** 6 <= target:
        hi *= 2
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** 5 * 1000 ** 6 > target:
            hi = mid
        else:
            lo = mid + 1
    return lo


def main():
    fails = []

    # Leg D first (fast): independent p* recomputation
    expect = {(1, 0): 7, (1, 1): 59, (27, 2): 26207, (703, 3): 11243492}
    for (x0, w), e in expect.items():
        got = p_star_bisect(x0, w)
        status = 'ok' if got == e else 'FAIL'
        print(f'[{status}] p*({x0},{w}) bisection = {got} (expect {e})')
        if got != e:
            fails.append(f'p*({x0},{w}) = {got} != {e}')

    # Leg B + A combined pass, region 1: odd x0 <= 60000 (band runs +
    # corridor); region 2: odd x0 in (99999, 200000) corridor only.
    worst = 0.0
    worst_case = None
    n_prefix = 0
    for x0 in range(1, 60001, 2):
        vals, vs = ride(x0)
        if vals[-1] != 1:
            print(f'[note] x0={x0} did not reach 1 within cap')
        viol, runs = corridor_and_band(x0, vs)
        n_prefix += len(vs)
        if viol:
            fails.append(f'CORRIDOR VIOLATION at x0={viol[0]} p={viol[1]}')
            print(f'[FAIL] corridor violation: {viol}')
            break
        for w, run in runs.items():
            ps = p_star_bisect(x0, w)
            if run >= ps:
                fails.append(f'BAND RUN >= p* at x0={x0} W={w}: '
                             f'run={run} p*={ps}')
                print(f'[FAIL] band persistence: x0={x0} W={w} '
                      f'run={run} >= p*={ps}')
            ratio = run / ps
            if ratio > worst:
                worst, worst_case = ratio, (x0, w, run, ps)
    print(f'[ok] band-persistence: no run reached p* on odd x0 <= 60000; '
          f'worst run/p* = {worst:.4f} at (x0,W,run,p*) = {worst_case}')

    for x0 in range(100001, 200000, 2):
        vals, vs = ride(x0)
        viol, _ = corridor_and_band(x0, vs, w_list=())
        n_prefix += len(vs)
        if viol:
            fails.append(f'CORRIDOR VIOLATION at x0={viol[0]} p={viol[1]}')
            print(f'[FAIL] corridor violation: {viol}')
            break
    print(f'[ok] fresh-region corridor sweep done '
          f'({n_prefix} prefix certificates total)')

    # Leg C: long-flight climbers
    for x0 in CLIMBERS:
        vals, vs = ride(x0, cap=3000)
        reached = vals[-1] == 1
        viol, _ = corridor_and_band(x0, vs, w_list=())
        if viol:
            fails.append(f'CORRIDOR VIOLATION climber x0={x0} p={viol[1]}')
        print(f'[{"FAIL" if viol else "ok"}] climber {x0}: {len(vs)} blocks'
              f'{" (reached 1)" if reached else ""}, corridor holds')

    if fails:
        print('REFUTATION CANDIDATES FOUND:')
        for f in fails:
            print(' -', f)
        return 1
    print('ALL ATTACK LEGS FAILED TO REFUTE (corridor + band persistence '
          '+ climbers + p* second route)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
