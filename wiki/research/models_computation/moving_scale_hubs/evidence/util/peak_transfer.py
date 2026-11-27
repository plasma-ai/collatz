"""Complete capped peak moments and native first-dip amplification tests."""

from __future__ import annotations

from collections import Counter

from .block_transport import SCALE, root_floor
from .climbers import require


class Peaks:
    def __init__(self, H, q=3, c=1):
        self.H, self.q, self.c = H, q, c
        self.memo = {}

    def step(self, x):
        return (self.q * x + self.c) // 2 if x & 1 else x // 2

    def peak(self, n):
        path, seen, x = [], {}, n
        while x < self.H and x not in self.memo and x not in seen:
            seen[x] = len(path)
            path.append(x)
            x = self.step(x)
        if x >= self.H:
            v = self.H
        elif x in self.memo:
            v = self.memo[x]
        else:
            v = max(path[seen[x] :])
        for x in reversed(path):
            v = max(v, x)
            self.memo[x] = v
        return min(v, self.H)


def first_dip(peaks, R, L):
    mass = Counter()
    kinds = Counter()
    before = excess = 0
    positive_sources = []
    level_events = Counter()
    for n in range(L, R):
        seen, x, high = set(), n, n
        while L <= x < peaks.H and x not in seen:
            seen.add(x)
            x = peaks.step(x)
            high = min(peaks.H, max(high, x))
        before += root_floor(high, 4)
        if x < L:
            require(L // 2 <= x < L, 'native first dip lands in upper half')
            mass[x] += 1
            d = max(root_floor(peaks.peak(x), 4) - root_floor(high, 4), 0)
            excess += d
            if peaks.peak(x) > high:
                level_events[high] += 1
                level_events[peaks.peak(x)] -= 1
            if d and len(positive_sources) < 10:
                positive_sources.append([n, x, high, peaks.peak(x)])
            require(peaks.peak(n) == max(high, peaks.peak(x)), 'full future peak')
            kinds['dip'] += 1
        else:
            require(peaks.peak(n) == high, 'complete nondip peak')
            kinds['exit' if x >= peaks.H else 'cycle'] += 1
    core = sum(root_floor(peaks.peak(n), 4) for n in range(1, L))
    total = sum(root_floor(peaks.peak(n), 4) for n in range(1, R))
    require(core + before + excess == total, 'exact first-dip peak identity')
    tail = sum(
        max(root_floor(peaks.peak(v), 4) - root_floor(L, 4), 0)
        for v in range(L // 2, L)
    )
    for v in range(L // 2, L):
        if peaks.peak(v) > L:
            level_events[L] -= R // L
            level_events[peaks.peak(v)] += R // L
    balance = 0
    level_failure = None
    area = 0
    linear_failure = None
    quarter_area = quarter_error = 0
    quarter_failure = None
    quarter_certified = True
    previous_y = L
    for y, change in sorted(level_events.items()):
        area += balance * (y - previous_y)
        quarter_area += balance * (root_floor(y, 4) - root_floor(previous_y, 4))
        quarter_error += abs(balance)
        if area > 0 and linear_failure is None:
            linear_failure = [y, area]
        if quarter_area > quarter_error and quarter_failure is None:
            quarter_failure = [y, quarter_area, quarter_error]
        quarter_certified = quarter_certified and quarter_area + quarter_error <= 0
        balance += change
        if balance > 0 and level_failure is None:
            level_failure = [y, balance]
        previous_y = y
    # Each difference has error <1 in the scale; conservative enclosure.
    left_lo = excess - (R - L)
    right_hi = (R // L) * (tail + L // 2)
    return dict(
        R=R,
        L=L,
        scale=SCALE,
        classes=dict(kinds),
        total=total,
        core=core,
        before=before,
        excess=excess,
        upper_half_tail=tail,
        flat_factor=R // L,
        largest_weight=max(mass.values(), default=0),
        largest_entry=max(mass, key=mass.get, default=None),
        flat_weight_false=max(mass.values(), default=0) > R // L,
        peak_amplification_false=left_lo > right_hi,
        pointwise_level_failure=level_failure,
        capped_linear_failure=linear_failure,
        capped_quarter_failure=quarter_failure,
        capped_quarter_nonpositive_certified=quarter_certified,
        excess_approx=excess / SCALE,
        proposed_upper_approx=(R // L) * tail / SCALE,
        positive_sources=positive_sources,
    )


def cohort(k, q=3, c=1, all_dips=False):
    R, H = 1 << k, 1 << (3 * k)
    peaks = Peaks(H, q, c)
    values = [peaks.peak(n) for n in range(1, R)]
    lower = sum(root_floor(v, 4) for v in values)
    upper = lower + R - 1
    # This is a finite exact ceiling test, not an asymptotic law.
    below_three_halves = upper**2 < R**3 * SCALE**2
    below_eleven_eighths = upper**8 < R**11 * SCALE**8
    dips = [
        first_dip(peaks, R, 1 << ell) for ell in (range(1, k) if all_dips else [k // 2])
    ]
    return dict(
        q=q,
        c=c,
        k=k,
        R=R,
        H=H,
        sources=len(values),
        exits=values.count(H),
        states=len(peaks.memo),
        peak_moment=[lower, upper],
        scale=SCALE,
        peak_moment_approx=lower / SCALE,
        below_three_halves=below_three_halves,
        below_eleven_eighths=below_eleven_eighths,
        maximal_value=max(values),
        dips=dips,
    )
