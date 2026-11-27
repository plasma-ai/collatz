"""Exact finite reduction for all positive sources and horizons through 64."""

from math import isqrt

from .checks import need


def run(quick=False):
    horizon = 32 if quick else 64
    threshold = isqrt(3 ** (horizon - 1) // 2 ** (horizon - 1)) + 1
    need(2 ** (horizon - 1) * threshold**2 >= 3 ** (horizon - 1),
         "analytic large-source cutoff")
    need(2 ** (horizon - 1) * (threshold - 1)**2 < 3 ** (horizon - 1),
         "least analytic cutoff")
    if not quick:
        need(threshold == 352270, "full cutoff is 352270 for m+1")

    powers = [3**j for j in range(horizon * (horizon - 1) // 2 + 1)]
    direct = 0
    prefixes = 0
    for m in range(1, threshold - 1):
        x = m
        p = q = 1
        odd = area = 0
        for h in range(1, horizon + 1):
            # The state here is at time h-1, so the first dip may be at h.
            if p < q:
                break
            prefixes += 1
            area += odd
            time_area = h * (h - 1) // 2
            if 2 ** (h - 1) * (m + 1)**2 < 3 ** (h - 1):
                direct += 1
                need(powers[area] <= 2**time_area * (m + 1)**h,
                     (m, h, area, "coefficient area"))
            if x & 1:
                x = (3 * x + 1) // 2
                p *= 3
                odd += 1
            else:
                x //= 2
            q *= 2

    if not quick:
        need(prefixes == 1217799, "full eligible-prefix coverage")
        need(direct == 4011, "full nontrivial integer-comparison coverage")
    print({"universal_horizon": horizon, "scanned_sources": threshold - 2,
           "analytic_for_m_at_least": threshold - 1,
           "eligible_prefixes": prefixes, "integer_comparisons": direct})
