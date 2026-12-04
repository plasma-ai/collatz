"""Exact first tests of endpoint-controlled terminal block lengths.

The large numerical exclusion is conditional on every positive unit integer
below 2**71 reaching 1. This script does not verify that external premise.
"""

from __future__ import annotations

from fractions import Fraction as F

from .coincidence import PHASES, affine, cycle, graph, slopes, split
from .common import require


def ln_interval(n: int, terms: int = 220) -> tuple[F, F]:
    """Enclose the logarithm using exact rational arithmetic."""
    t = F(n - 1, n + 1)
    partial = 2 * sum((t ** (2 * j + 1) / F(2 * j + 1) for j in range(terms)), F(0))
    tail = 2 * t ** (2 * terms + 1) / ((2 * terms + 1) * (1 - t * t))
    return (partial, partial + tail)


LN2 = ln_interval(2)
LN3 = ln_interval(3)
TERMINAL_CORES = sorted({split(y + a)[0] for y in (1, 2) for a in PHASES})
S = sorted({d for c in TERMINAL_CORES for d in range(1, c + 1) if c % d == 0})


def w(n: int) -> int:
    """Compute the endpoint valuation weight."""
    _, u, v = split(n)
    return u + 2 * v


require(
    max(w(y + a) for y in (1, 2) for a in PHASES) == 6,
    'max((w(y + a) for y in (1, 2) for a in PHASES)) == 6',
)


def floor_log3(n: int) -> int:
    """Compute the floor logarithm by integer division."""
    e = 0
    while n >= 3:
        n //= 3
        e += 1
    return e


def terminal_block_cap(
    q: int, lower: int, maximum: int, log2_ratio_upper: int
) -> tuple[int, int]:
    """Bound terminal-block clocks from the endpoint excess."""
    alpha = (LN3[1] + F(q, 3 * lower)) / LN2[0]
    require(alpha < 2, 'alpha < 2')
    excess_cap = 7 + floor_log3((maximum + 136 * q) ** 2)
    cap = (alpha * excess_cap + 2 * log2_ratio_upper) / (2 - alpha)
    return (cap.numerator // cap.denominator, excess_cap)


def row_count(k: int, lower: int = 2**71) -> int:
    """Count the declared integer anchor and core families exactly."""
    maximum = 2**k
    count = 0
    for a in PHASES:
        hi, lo = (maximum + a, lower + a)
        for s in S:
            t = s
            while t <= hi:
                emax = hi.bit_length() - t.bit_length()
                if t << emax > hi:
                    emax -= 1
                emin = 0 if t >= lo else lo.bit_length() - t.bit_length()
                if t << emin < lo:
                    emin += 1
                count += max(0, emax - emin + 1)
                t *= 3
    return count


def scale_bound(k: int) -> dict[str, int]:
    """Combine boundary count and block length at one bit scale."""
    block, excess = terminal_block_cap(1, 2**71, 2**k, k - 71)
    rows = row_count(k)
    return {
        'k': k,
        'boundary_count_upper': rows,
        'block_length_upper': block,
        'block_excess_upper': excess,
        'source_length_upper': rows * block,
    }


def length_floor() -> dict[str, object]:
    """Re-derive the conditional cycle-length floor without cached inputs."""
    alpha_lo, alpha_hi = (LN3[0] / LN2[1], LN3[1] / LN2[0])
    lo, hi = (alpha_lo, alpha_hi)
    p0, p1, q0, q1 = (0, 1, 1, 0)
    conv = []
    while True:
        a = int(lo)
        require(a == int(hi), 'a == int(hi)')
        p, q = (a * p1 + p0, a * q1 + q0)
        diff = (p * LN2[0] - q * LN3[1], p * LN2[1] - q * LN3[0])
        require(diff[1] < 0 or diff[0] > 0, 'diff[1] < 0 or diff[0] > 0')
        err = diff if diff[0] > 0 else (-diff[1], -diff[0])
        conv.append((p, q, err, diff))
        if q > 10**30:
            break
        lo, hi = (1 / (hi - a), 1 / (lo - a))
        p0, p1, q0, q1 = (p1, p, q1, q)
    for i, (p, q, err, diff) in enumerate(conv[:-1]):
        qnext = conv[i + 1][1]
        if err[0] > F(qnext - 1, 3 * 2**71):
            continue
        need = max(q, int(3 * 2**71 * err[0]) + 1)
        if need >= qnext:
            continue
        require(
            int(3 * 2**71 * err[0]) == int(3 * 2**71 * err[1]),
            'int(3 * 2 ** 71 * err[0]) == int(3 * 2 ** 71 * err[1])',
        )
        require(
            int(alpha_lo * need) == int(alpha_hi * need),
            'int(alpha_lo * need) == int(alpha_hi * need)',
        )
        result = {
            'K_min': need,
            'N_min': int(alpha_lo * need) + 1,
            'via': [p, q],
            'sign': 1 if diff[0] > 0 else -1,
        }
        require(
            result['K_min'] == 65470613321 and result['N_min'] == 103768467014,
            "result['K_min'] == 65470613321 and result['N_min'] == 103768467014",
        )
        return result
    raise AssertionError('insufficient certified convergents')


def verify_block(
    q: int,
    X: list[int],
    start_i: int,
    old: tuple[int, F],
    new: tuple[int, F],
    n: int,
    m: int,
    output_start: int,
) -> dict[str, object]:
    """Verify all native rows, both affine coefficients and endpoint excess."""
    a, rho = old
    b, sigma = new
    source_start = X[start_i]
    source_path = [X[(start_i + i) % len(X)] for i in range(n + 1)]
    out = [output_start]
    for _ in range(m):
        t = out[-1]
        out.append((3 * t + q) // 2 if t % 2 else t // 2)
    require(all(t in (q, 2 * q) for t in out), 'all((t in (q, 2 * q) for t in out))')
    require(
        rho * (source_start + a * q) - a * q == out[0],
        'rho * (source_start + a * q) - a * q == out[0]',
    )
    require(
        sigma * (source_path[-1] + b * q) - b * q == out[-1],
        'sigma * (source_path[-1] + b * q) - b * q == out[-1]',
    )
    A, B, xe = affine(q, source_start, n)
    C, D, ze = affine(q, output_start, m)
    require(
        xe == source_path[-1] and ze == out[-1],
        'xe == source_path[-1] and ze == out[-1]',
    )
    require(C * rho == sigma * A, 'C * rho == sigma * A')
    require(
        C * q * a * (rho - 1) + D == sigma * B + q * b * (sigma - 1),
        'C * q * a * (rho - 1) + D == sigma * B + q * b * (sigma - 1)',
    )
    k = sum(x % 2 for x in source_path[:-1])
    h = sum(z % 2 for z in out[:-1])
    _, u, v = slopes(rho)
    _, U, V = slopes(sigma)
    delta_phi = -(U - u) - 2 * (V - v)
    require(2 * k - n == delta_phi + 2 * h - m, '2 * k - n == delta_phi + 2 * h - m')
    delta_H = w(source_path[-1] + b * q) - w(source_start + a * q)
    delta_theta = (
        w(out[-1] + b * q)
        - (out[-1] == 2 * q)
        - (w(out[0] + a * q) - (out[0] == 2 * q))
    )
    require(2 * k - n == delta_H - delta_theta, '2 * k - n == delta_H - delta_theta')
    lower, maximum = (min(X), max(X))
    require(lower > q, 'lower > q')
    cap, ecap = terminal_block_cap(q, lower, maximum, maximum.bit_length())
    require(n <= cap and 2 * k - n <= ecap, 'n <= cap and 2 * k - n <= ecap')
    return {
        'source_clocks': n,
        'output_clocks': m,
        'source_excess': 2 * k - n,
        'delta_phi': delta_phi,
        'terminal_excess': 2 * h - m,
        'source_row': source_start,
        'output_row': output_start,
        'source_end': source_path[-1],
        'output_end': out[-1],
        'old_anchor': a,
        'old_slope': str(rho),
        'new_anchor': b,
        'new_slope': str(sigma),
        'delta_H': delta_H,
        'delta_theta': delta_theta,
        'block_cap': cap,
        'excess_cap': ecap,
    }


def controls() -> list[dict[str, object]]:
    """Check terminal-block compatibility on the named offset controls."""
    reports = []
    for q, start in ((5, 187), (71, 3985), (149, 667), (1753, 6431)):
        X = cycle(q, start)
        result = graph(q, X, [q, 2 * q], 'numerator_divides_D')
        blocks = []
        witness = result['witness']
        if witness:
            for edge in witness['path']:
                if edge['kind'] != 'transport':
                    continue
                old = result['states'][edge['source_state']]
                new = result['states'][edge['target_state']]
                blocks.append(
                    verify_block(
                        q,
                        X,
                        old['i'],
                        (-old['v'] // q, F(old['rho'])),
                        (-new['v'] // q, F(new['rho'])),
                        edge['input'],
                        edge['output'],
                        [q, 2 * q][old['j']],
                    )
                )
        reports.append(
            {
                'q': q,
                'source_start': start,
                'terminal_walk_found': bool(witness),
                'source_type': [len(X), sum(x % 2 for x in X)],
                'blocks': blocks,
            }
        )
    return reports


def unit_prefix() -> dict[str, object]:
    """Check the exact unit counterexample to intermediate chart coverage."""
    X = [1822]
    for _ in range(19):
        x = X[-1]
        X.append((3 * x + 1) // 2 if x % 2 else x // 2)
    old, new = (F(1, 27), F(1, 12))
    A, B, end = affine(1, X[0], 19)
    C, D, zend = affine(1, 2, 21)
    require(
        end == 23 and zend == 1 and (C * old == new * A),
        'end == 23 and zend == 1 and (C * old == new * A)',
    )
    require(
        C * 68 * (old - 1) + D == new * B + (new - 1),
        'C * 68 * (old - 1) + D == new * B + (new - 1)',
    )
    require(433 in X, '433 in X')
    k = sum(x % 2 for x in X[:-1])
    require(2 * k - 19 == -3, '2 * k - 19 == -3')
    require(
        w(X[-1] + 1) - w(2) - (w(X[0] + 68) - w(70)) == -2,
        'w(X[-1] + 1) - w(2) - (w(X[0] + 68) - w(70)) == -2',
    )
    cap, ecap = terminal_block_cap(1, min(X), max(X), max(X).bit_length())
    require(cap >= 19, '19 <= cap')
    return {
        'source_path': X,
        'source_excess': -3,
        'delta_phi': -2,
        'terminal_excess': -1,
        'block_cap': cap,
        'excess_cap': ecap,
    }


def count_check() -> int:
    """Compare bit-count arithmetic against direct small enumeration."""
    k, lower = (10, 3)
    direct = 0
    for a in PHASES:
        for s in S:
            t = s
            while t <= 2**k + a:
                z = t
                while z <= 2**k + a:
                    direct += lower + a <= z
                    z *= 2
                t *= 3
    require(direct == row_count(k, lower), 'direct == row_count(k, lower)')
    return direct


def run() -> dict[str, object]:
    """Recompute the terminal block-length consequence and controls."""
    count_check()
    floor = length_floor()
    lo, hi = (71, 1000)
    require(
        scale_bound(lo)['source_length_upper'] < floor['N_min'],
        "scale_bound(lo)['source_length_upper'] < floor['N_min']",
    )
    require(
        scale_bound(hi)['source_length_upper'] >= floor['N_min'],
        "scale_bound(hi)['source_length_upper'] >= floor['N_min']",
    )
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if scale_bound(mid)['source_length_upper'] < floor['N_min']:
            lo = mid
        else:
            hi = mid
    report = {
        'conditional_basin_floor': 2**71,
        'cycle_length_floor': floor,
        'last_excluded_k': scale_bound(lo),
        'first_not_excluded_k': scale_bound(hi),
        'sample_scales': [scale_bound(k) for k in (71, 100, 300, 500)],
        'terminal_cores': TERMINAL_CORES,
        'divisor_set': S,
        'unit_coverage_counterexample_block': unit_prefix(),
        'offset_controls': controls(),
    }
    return report
