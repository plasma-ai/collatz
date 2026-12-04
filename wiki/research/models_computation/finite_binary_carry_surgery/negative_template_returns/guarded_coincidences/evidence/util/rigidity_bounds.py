"""Rational interval certificates for the local logarithmic bounds.

The V=2**71 statements are conditional on the externally supplied basin floor.
No convergence computation or transcendence theorem is imported by this test.
"""

from __future__ import annotations

from collections.abc import Callable
from fractions import Fraction as F

from .common import require


def log_interval(n: int, terms: int = 220) -> tuple[F, F]:
    """Enclose a logarithm by its rational series and explicit tail."""
    t = F(n - 1, n + 1)
    partial = 2 * sum((t ** (2 * j + 1) / F(2 * j + 1) for j in range(terms)), F(0))
    tail = 2 * t ** (2 * terms + 1) / ((2 * terms + 1) * (1 - t * t))
    return (partial, partial + tail)


L2 = log_interval(2)
L3 = log_interval(3)
alpha = (L3[0] / L2[1], L3[1] / L2[0])


def cf_cert() -> list[tuple[int, int, tuple[F, F], tuple[F, F]]]:
    """Certify continued-fraction coefficients from rational intervals."""
    lo, hi = alpha
    pm2, pm1, qm2, qm1 = (0, 1, 1, 0)
    ans = []
    while True:
        a = int(lo)
        if a != int(hi):
            break
        p = a * pm1 + pm2
        q = a * qm1 + qm2
        diff = (p * L2[0] - q * L3[1], p * L2[1] - q * L3[0])
        require(diff[1] < 0 or diff[0] > 0, 'diff[1] < 0 or diff[0] > 0')
        require(
            not ans or abs(p * ans[-1][1] - q * ans[-1][0]) == 1,
            'not ans or abs(p * ans[-1][1] - q * ans[-1][0]) == 1',
        )
        err = diff if diff[0] > 0 else (-diff[1], -diff[0])
        ans.append((p, q, err, diff))
        if q > 10**40:
            break
        lo, hi = (1 / (hi - a), 1 / (lo - a))
        pm2, pm1, qm2, qm1 = (pm1, p, qm1, q)
    return ans


CONV = cf_cert()


def relaxed_lambda(L: int) -> tuple[int, int, tuple[F, F]]:
    """Return the best-approximation lower interval at the exponent cap."""
    best = None
    for p, q, err, _diff in CONV:
        if q > L:
            break
        best = (p, q, err)
    require(best is not None, 'best is not None')
    return best


V = 2**71


def pass_necessary(k: int, S: int) -> bool:
    """Test the certified necessary switch inequality."""
    _p, _q, (lo, hi) = relaxed_lambda(2 * S * (k + 1))
    rhs = F(270 * S, V + 1)
    require(not lo <= rhs <= hi, 'not lo <= rhs <= hi')
    return hi < rhs


def threshold(func: Callable[[int], bool], lo: int, hi: int) -> int:
    """Find the first passing value of the monotone necessary test."""
    require(not func(lo) and func(hi), 'not func(lo) and func(hi)')
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if func(mid):
            hi = mid
        else:
            lo = mid
    require(not func(hi - 1) and func(hi), 'not func(hi - 1) and func(hi)')
    return hi


def cycle_length() -> dict[str, object]:
    """Exclude every lower convergent denominator interval."""
    for i, (p, q, err, diff) in enumerate(CONV[:-1]):
        qnext = CONV[i + 1][1]
        if err[0] > F(qnext - 1, 3 * V):
            continue
        need = max(q, int(3 * V * err[0]) + 1)
        if need < qnext:
            require(
                int(3 * V * err[0]) == int(3 * V * err[1]),
                'int(3 * V * err[0]) == int(3 * V * err[1])',
            )
            nlo = alpha[0] * need
            nhi = alpha[1] * need
            require(int(nlo) == int(nhi), 'int(nlo) == int(nhi)')
            return {
                'K_min': need,
                'N_min': int(nlo) + 1,
                'via': [p, q],
                'sign': 1 if diff[0] > 0 else -1,
            }
    raise AssertionError('insufficient convergents')


def terminal_cores() -> dict[str, list[int]]:
    """Check the terminal core catalogue and missing unit-row chart."""
    P = [1, 5, 7, 10, 17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]

    def core(n: int) -> int:
        """Remove the factors two and three."""
        while n % 2 == 0:
            n //= 2
        while n % 3 == 0:
            n //= 3
        return n

    cores = sorted({core(z + a) for z in (1, 2) for a in P})
    divs = sorted({d for c in cores for d in range(1, c + 1) if c % d == 0})
    bad = [core(433 + a) for a in P]
    require(not set(bad) & set(divs), 'not set(bad) & set(divs)')
    return {'cores': cores, 'divisors': divs, 'row433_cores': bad}


def run() -> dict[str, object]:
    """Recompute all certified rigidity thresholds."""
    single = threshold(lambda k: pass_necessary(k, 1), 71, 10**30)
    cascade = {
        str(k): threshold(lambda S, k=k: pass_necessary(k, S), 1, 10**20)
        for k in [100, 1000, 10**6]
    }
    lb = cycle_length()
    require(alpha[0] > F(19, 12), 'alpha[0] > F(19, 12)')

    def rowcap(k: int) -> F:
        """Bound the number of candidate terminal rows conservatively."""
        return 180 * (k + 9) * (F(12 * k, 19) + 6)

    row_threshold = threshold(lambda k: rowcap(k) >= lb['N_min'], 1, 10**6)
    out = {
        'log_series_terms': 220,
        'certified_convergents': [[p, q] for p, q, _, _ in CONV],
        'conditional_basin_floor': V,
        'single_threshold_k': single,
        'cascade_thresholds': cascade,
        'cycle_length': lb,
        'terminal_cores': terminal_cores(),
        'conditional_row_covered_threshold_k_conservative': row_threshold,
        'note': 'Terminal row bound only applies if every source phase has a permitted boundary chart.',
    }
    return out
