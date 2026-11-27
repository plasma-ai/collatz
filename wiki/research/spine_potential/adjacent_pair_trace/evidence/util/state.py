"""Finite exact checks of the pair-state derivation against original orbits.

The analytic moment/compression proof is in the parent pair_kernel page.
No source theorem, floating-point calculation, or convergence assumption.
"""

from collections import Counter
from fractions import Fraction
from functools import lru_cache


def step(x, multiplier=3, offset=1):
    return (multiplier * x + offset) // 2 if x % 2 else x // 2


def state(x, y, a, b, multiplier=3):
    d = a - b
    intercept = x - multiplier**d * y if d >= 0 else multiplier**(-d) * x - y
    return d, intercept


def transition(s, q, multiplier=3, offset=1):
    d, intercept = s
    if intercept % 2 == 0:
        numerator = intercept if q == 0 else (
            multiplier * intercept
            + offset * (multiplier**max(-d, 0) - multiplier**max(d, 0))
        )
        target_d = d
    elif d > 0:
        target_d = d + 1 if q else d - 1
        numerator = multiplier * intercept + offset if q else intercept - offset * multiplier**(d - 1)
    elif d == 0:
        target_d = 1 if q else -1
        numerator = multiplier * intercept + offset if q else multiplier * intercept - offset
    else:
        target_d = d + 1 if q else d - 1
        numerator = intercept + offset * multiplier**(-d - 1) if q else multiplier * intercept - offset
    if numerator % 2:
        raise AssertionError("nonintegral transition")
    return target_d, numerator // 2


def orbit_pair(n, t, offset):
    x, y, a, b = n, n + 1, 0, 0
    for _ in range(t):
        a += x % 2
        b += y % 2
        x = step(x, offset=offset)
        y = step(y, offset=offset)
    return x, y, a, b


def fair_counts(t, offset):
    counts = Counter({(0, -1): 1})
    for _ in range(t):
        new = Counter()
        for s, count in counts.items():
            new[transition(s, 0, offset=offset)] += count
            new[transition(s, 1, offset=offset)] += count
        counts = new
    return counts


def direct_laws(k, horizon, offset):
    total = 1 << k
    particles = [[n, n + 1, 0, 0, False, False, True] for n in range(total, 2 * total)]
    mu, e, removed = {}, {}, {}
    for t in range(horizon + 1):
        counts = Counter()
        signed = Counter()
        for x, y, a, b, hx, hy, active in particles:
            if active:
                s = state(x, y, a, b)
                counts[s] += 1
                signed[s] += 1 if x % 2 else -1
        mu[t] = {s: Fraction(count, total) for s, count in counts.items()}
        e[t] = {s: Fraction(count, 2 * total) for s, count in signed.items() if count}
        if t == horizon:
            break
        killed = Counter()
        for row in particles:
            x, y, a, b, hx, hy, active = row
            a += x % 2
            b += y % 2
            x = step(x, offset=offset)
            y = step(y, offset=offset)
            hx, hy = hx or x == 1, hy or y == 1
            new_active = active and x != y and not (hx and hy)
            s = state(x, y, a, b)
            if active and not new_active and s != (0, 0):
                killed[s] += 1
            row[:] = [x, y, a, b, hx, hy, new_active]
        removed[t + 1] = {s: Fraction(count, total) for s, count in killed.items()}
    return mu, e, removed


def transfer_check(k, horizon, offset):
    mu, e, removed = direct_laws(k, horizon, offset)

    @lru_cache(None)
    def survival(s, length):
        if s == (0, 0):
            return Fraction(0)
        if length == 0:
            return Fraction(1)
        return (survival(transition(s, 0, offset=offset), length - 1)
                + survival(transition(s, 1, offset=offset), length - 1)) / 2

    prefix = fair_counts(k, offset)
    prefix.pop((0, 0), None)
    lam = {s: Fraction(count, 1 << k) - mu[k].get(s, 0) for s, count in prefix.items()}
    if any(value < 0 for value in lam.values()):
        raise AssertionError("prefix domination failed")
    baseline = survival((0, -1), horizon)
    initial_removed = sum(value * survival(s, horizon - k) for s, value in lam.items())
    signed = Fraction(0)
    boundary = Fraction(0)
    abs_budget = Fraction(0)
    for t in range(k, horizon):
        length = horizon - 1 - t
        signed += sum(value * (
            survival(transition(s, 1, offset=offset), length)
            - survival(transition(s, 0, offset=offset), length)
        ) for s, value in e[t].items())
        boundary += sum(value * survival(s, length) for s, value in removed[t + 1].items())
        abs_budget += sum(abs(value) for value in e[t].values())
    actual = sum(mu[horizon].values(), Fraction(0))
    rhs = baseline - initial_removed + signed - boundary
    if actual != rhs or actual > baseline + abs_budget:
        raise AssertionError(("signed transfer failed", k, horizon, offset, actual, rhs))
    return {"k": k, "horizon": horizon, "offset": offset, "actual": str(actual),
            "baseline": str(baseline), "initial_removed": str(initial_removed),
            "signed_defect": str(signed), "boundary_flux": str(boundary),
            "absolute_budget": str(abs_budget), "kernel_cache": survival.cache_info().currsize}


def main():
    transitions = 0
    for multiplier, offset in [(3, 1), (3, -1), (5, 1)]:
        for x in range(1, 33):
            for y in range(1, 33):
                for a in range(4):
                    for b in range(4):
                        before = state(x, y, a, b, multiplier)
                        direct = state(step(x, multiplier, offset), step(y, multiplier, offset),
                                       a + x % 2, b + y % 2, multiplier)
                        if transition(before, x % 2, multiplier, offset) != direct:
                            raise AssertionError((multiplier, offset, x, y, a, b))
                        transitions += 1
    prefix_rows = []
    for k in range(1, 11):
        total = 1 << k
        plus = {}
        for offset in [1, -1]:
            observed = Counter()
            for n in range(total, 2 * total):
                values = orbit_pair(n, k, offset)
                observed[state(*values)] += 1
                if offset == 1:
                    plus[n] = values
            if observed != fair_counts(k, offset):
                raise AssertionError(("prefix law", k, offset))
        for n, (x, y, a, b) in plus.items():
            xm, ym, am, bm = orbit_pair(3 * total - n - 1, k, -1)
            d, intercept = state(x, y, a, b)
            if (xm, ym, am, bm) != (3**(b + 1) - y, 3**(a + 1) - x, b, a):
                raise AssertionError(("reflection endpoints", k, n))
            if state(xm, ym, am, bm) != (-d, intercept):
                raise AssertionError(("reflection state", k, n))
            if xm % 2 != (1 - x + intercept) % 2:
                raise AssertionError(("reflection parity", k, n))
        singleton = [values for values in plus.values() if state(*values) == (k, -1)]
        if singleton != [(2 * 3**k - 1, 2, k, 0)]:
            raise AssertionError(("singleton reset obstruction", k))
        prefix_rows.append({"k": k, "states": len(fair_counts(k, 1)), "starts": total})
    transfers = [transfer_check(k, horizon, offset)
                 for k, horizon in [(4, 12), (6, 16)] for offset in [1, -1]]
    output = {"transition_cases": transitions, "prefix_rows": prefix_rows, "transfer_checks": transfers}
    return output
