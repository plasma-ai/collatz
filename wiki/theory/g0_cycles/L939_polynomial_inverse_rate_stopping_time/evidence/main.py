"""Finite decompositions and exponent identities for L939.

From the repository root run uv run --no-sync python followed by this path.
Default and --quick agree. Follow every odd start below 400000 to one under
U, failing on a repeated value or the step cap, and record its odd stopping
time tau. Check that the largest tau on F={1,3,...,199999} is 141, attained
first at 156159 (part (a) uses only its finiteness). For every odd start
outside F below 400000, take the last orbit value n outside F at time m and
check that U(n) lies in F, that n is not one, that tau(start)=m+1+tau(U(n))
and that tau(start)<=m+1+141, the decomposition (1) of the proof. For every
odd start below 400000 and every orbit value n at most 2001 other than one,
reached at time m, check tau(start)=m+tau(n)>=m, the identity behind the
ancestor bound of part (b). Check the parameter choice of part (c) for
sample K with exact rationals, and the exponent identity and threshold of
part (d) with 60-digit mpmath arithmetic. No output files, external data,
cached success or unguarded floating point. Expected runtime: a few
seconds. The unbounded conclusions use the proof.
"""

from __future__ import annotations

from fractions import Fraction

import mpmath

from tools import Checker, evidence_parser

F_MAX = 199999


def odd_step(n: int) -> int:
    """Return U(n) for a positive odd integer n."""
    if n < 1 or n % 2 != 1:
        raise ValueError('The input is not a positive odd integer')
    value = 3*n + 1
    return value >> ((value & -value).bit_length() - 1)


def orbit_to_one(start: int, cap: int) -> list[int]:
    """Return the U-orbit of start up to and including its first one."""
    path, seen, n = [start], {start}, start
    while n != 1:
        n = odd_step(n)
        if len(path) > cap or n in seen:
            raise ValueError('The start did not reach one within the cap')
        seen.add(n)
        path.append(n)
    return path


def main() -> int:
    """Run the finite checks of L939."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    limit, cap = 400000, 100000

    # stopping times of every odd start below the limit
    tau: dict[int, int] = {}
    paths: dict[int, list[int]] = {}
    for start in range(1, limit, 2):
        path = orbit_to_one(start, cap)
        paths[start] = path
        tau[start] = len(path) - 1
    checks.check('every odd start below 400000 reaches one', len(tau) == 200000)

    # the largest stopping time on F, with its first witness
    tau_f = max(tau[x] for x in range(1, F_MAX + 1, 2))
    witness = min(x for x in range(1, F_MAX + 1, 2) if tau[x] == tau_f)
    checks.check('the largest odd stopping time on F is 141, first at 156159',
                 tau_f == 141 and witness == 156159, f'{tau_f} at {witness}')

    # decomposition (1) at the last value outside F
    decomposition_failures = starts = 0
    for start in range(F_MAX + 2, limit, 2):
        path = paths[start]
        m = max(j for j, value in enumerate(path) if value > F_MAX)
        n = path[m]
        after = odd_step(n)
        starts += 1
        if not (n != 1 and after <= F_MAX and all(v <= F_MAX for v in path[m + 1:])
                and tau[start] == m + 1 + len(orbit_to_one(after, cap)) - 1
                and tau[start] <= m + 1 + tau_f):
            decomposition_failures += 1
    checks.check('decomposition (1) holds for all 100000 odd starts outside F below 400000',
                 starts == 100000 and decomposition_failures == 0,
                 str(decomposition_failures))

    # the identity tau(z)=m+tau(n) behind part (b)
    pair_failures = pairs = 0
    for start in range(1, limit, 2):
        for m, value in enumerate(paths[start]):
            if value != 1 and value <= 2001:
                pairs += 1
                if tau[start] != m + tau[value] or tau[start] < m:
                    pair_failures += 1
    checks.check('tau(z)=m+tau(n) for every orbit visit to a root 1<n<=2001 from z<400000',
                 pairs > 0 and pair_failures == 0, f'{pair_failures} of {pairs}')

    # part (c): the parameter choice gives (u-1)/K>u/600000
    interval_failures = 0
    for K in (Fraction(1, 2), Fraction(3), Fraction(25), Fraction(1000), Fraction(599999)):
        u = Fraction(600000) / (600000 - K) + Fraction(1, 10**7)
        if not (u > 1 and (u - 1) / K > u / 600000):
            interval_failures += 1
    checks.check('for sample K<600000, u just above 600000/(600000-K) gives (u-1)/K>u/600000',
                 interval_failures == 0, str(interval_failures))

    # part (d): the exponent identity and the threshold at sigma_*
    mpmath.mp.dps = 60
    ln2, ln3 = mpmath.log(2), mpmath.log(3)
    p = ln2 / (ln3 + mpmath.mpf(1) / 600000)
    sigma = -mpmath.log(1 - p) / ln2
    alpha = 1 + (p * mpmath.log(p) + (1 - p) * mpmath.log(1 - p)) / (p * ln3)
    beta = mpmath.log(3 * p * (mpmath.mpf(2) / 3) ** sigma) / ln3
    gap = beta - alpha - sigma / (600000 * ln3)
    checks.check('beta_*-alpha_*=sigma_*/(600000 ln 3) to 50 digits',
                 abs(gap) < mpmath.mpf(10) ** -50, str(mpmath.nstr(gap, 5)))
    threshold_failures = 0
    for fraction in (mpmath.mpf('0.5'), mpmath.mpf('0.99'), mpmath.mpf('0.999999')):
        epsilon = fraction * alpha
        d = (beta - epsilon) * ln3
        if not (sigma > 1 and d > sigma / 600000 and sigma / d < 600000):
            threshold_failures += 1
    checks.check('for sample epsilon<alpha_*, d=(beta_*-epsilon)ln 3 exceeds sigma_*/600000',
                 threshold_failures == 0, str(threshold_failures))
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
