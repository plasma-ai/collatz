"""Exact finite half-descent identities, carries and native controls.

Every orbit tested ends at its first repetition. Symbolic (source, time,
odd-count) inventories test finite half-descent accounting without rounding
fourth roots. Floating sums are diagnostics only. No infinite head-cost bound is asserted.
"""

from collections import Counter, defaultdict
from fractions import Fraction
import json


def need(condition, context):
    if not condition:
        raise ArithmeticError(context)


def step(x, multiplier=3, sign=1):
    return (multiplier * x + sign) // 2 if x % 2 else x // 2


def orbit(n, multiplier=3, sign=1):
    path, seen = [], {}
    x = n
    while x not in seen:
        need(len(path) < 20000, ("path guard", n, multiplier, sign))
        seen[x] = len(path)
        path.append(x)
        x = step(x, multiplier, sign)
    return path, seen[x]


def v(n):
    b, r = n + 1, 0
    while b % 3 == 0:
        b //= 3
        r += 1
    return 2.0**r / (n + 1)**1.25


def half_descent(n, multiplier=3, sign=1):
    """Return a completed first half descent, or the witnessed terminal cycle."""
    path, cycle_start = orbit(n, multiplier, sign)
    odd = 0
    for t, x in enumerate(path):
        if t > 0 and 2 * x <= n:
            return t, x, odd, None
        odd += x % 2
    return None, None, None, path[cycle_start:]


def finite_inventory(n, horizon):
    direct = Counter()
    x, odd = n, 0
    for t in range(horizon + 1):
        direct[(n, t, odd)] += 1
        odd += x % 2
        x = step(x)

    # Each segment uses the actual remaining horizon; the reset endpoint
    # belongs only to the new segment, including when the reset is at H.
    split = Counter()
    a, start_time, prefix_odds = n, 0, 0
    while True:
        x, local_time, local_odds = a, 0, 0
        while True:
            split[(n, start_time + local_time, prefix_odds + local_odds)] += 1
            if start_time + local_time == horizon:
                need(split == direct, ("inventory", n, horizon))
                return
            local_odds += x % 2
            x = step(x)
            local_time += 1
            if 2 * x <= a:
                a = x
                start_time += local_time
                prefix_odds += local_odds
                break


def orbit_checks(n):
    path, cycle_start = orbit(n)
    odd = 0
    E = Fraction(1)
    runs = 0
    previous_odd = False
    # Use 8/5 > log_2 3 to check a rational, weaker run envelope exactly.
    for t, x in enumerate(path):
        need((1 << t) * (x + 1) >= 3**odd * (n + 1), ("plus carry", n, t))
        need(Fraction(x << t, n * 3**odd) == E, ("odd carry", n, t))
        need(E**6 <= 6 * (t + 1), ("distinct carry", n, t))
        if x % 2:
            if not previous_odd:
                runs += 1
            E *= Fraction(3 * x + 1, 3 * x)
        previous_odd = bool(x % 2)
        odd += x % 2

    # Check each completed or initial odd run, with exact low-bit guard.
    i, run_count = 0, 0
    while i < len(path):
        if path[i] % 2 == 0:
            i += 1
            continue
        x = path[i]
        r = ((x + 1) & -(x + 1)).bit_length() - 1
        for j in range(r):
            y = (3**j * (x + 1) >> j) - 1
            need(y % 2 == 1, ("odd run guard", n, i, j))
        y = (3**r * (x + 1) >> r) - 1
        need(y % 2 == 0, ("end odd run", n, i))
        need((y + 1)**5 <= (x + 1)**8, ("run envelope", n, i))
        i += r
        run_count += 1

    # Complete half descents end at a strictly smaller integer, so every
    # fixed original source produces at most floor(log_2 n) reset packets.
    a, j, total_time, total_odds = n, 0, 0, 0
    completed = []
    while True:
        duration, endpoint, odds, cycle = half_descent(a)
        if duration is None:
            need(cycle == [1, 2] or cycle == [2, 1], ("terminal cycle", n, a, cycle))
            break
        lam = Fraction(3**odds, 1 << duration)
        need(lam <= Fraction(endpoint, a) <= Fraction(1, 2), ("reset gain", n, a))
        need(2 * endpoint <= a < 4 * endpoint, ("reset band", n, a))
        need(a.bit_length() - endpoint.bit_length() in (1, 2), ("band delta", n, a))
        completed.append((a, duration, endpoint, odds))
        a = endpoint
        j += 1
        total_time += duration
        total_odds += odds
        need((1 << j) * a <= n, ("source retained", n, j))
        need((3**total_odds << j) <= (1 << total_time), ("cumulative coefficient", n, j))
        need(j <= n.bit_length() - 1, ("reset count", n, j))
    for horizon in sorted(set([0, 1, 2, 8, 22, 55, 100, 375, len(path), len(path) + 7])):
        finite_inventory(n, horizon)
    return {"source": str(n), "distinct_length": len(path),
            "cycle_start": cycle_start, "resets": len(completed),
            "terminal": a, "run_count": run_count,
            "maximum": str(max(path)), "first_reset": completed[0] if completed else None}


def finite_occupation(maximum_source=4096):
    # Truncated original-source measure b_M = sum_j Q^j(v 1_[1,M]).
    # No source above M is represented by this diagnostic array.
    birth = defaultdict(float)
    source_mass = 0.0
    max_steps = 0
    for n in range(1, maximum_source + 1):
        a, weight, j = n, v(n), 0
        source_mass += weight
        while True:
            birth[a] += weight
            d, y, odds, cycle = half_descent(a)
            if d is None:
                break
            lam = Fraction(3**odds, 1 << d)
            need(lam <= Fraction(1, 2), ("finite reset coefficient", n, a))
            need(2 * y <= a < 4 * y, ("finite reset support", n, a))
            weight *= float(lam)**0.25
            a, j = y, j + 1
        max_steps = max(max_steps, j)
    # Compute each segment's entire head, including a terminal cycle tail.
    head = {}
    for a in birth:
        p, cstart = orbit(a)
        stop = next((t for t, x in enumerate(p) if t and 2*x <= a), None)
        gain, subtotal = 1.0, 0.0
        if stop is not None:
            for x in p[:stop]:
                subtotal += gain
                gain *= (1.5 if x % 2 else 0.5)**0.25
        else:
            for x in p[:cstart]:
                subtotal += gain
                gain *= (1.5 if x % 2 else 0.5)**0.25
            cycle_gain, cycle_sum = 1.0, 0.0
            for x in p[cstart:]:
                cycle_sum += cycle_gain
                cycle_gain *= (1.5 if x % 2 else 0.5)**0.25
            need(cycle_gain < 1, ("retained cycle tail", a))
            subtotal += gain * cycle_sum / (1-cycle_gain)
        head[a] = subtotal
    bands = []
    for k in range(maximum_source.bit_length()):
        members = [a for a in birth if 2**k <= a < 2**(k+1)]
        bands.append({"k": k, "birth_mass": sum(birth[a] for a in members),
                      "head_charge": sum(birth[a]*head[a] for a in members)})
    return {"test": "finite_occupation_diagnostics", "maximum_original_source": maximum_source,
            "initial_mass": source_mass, "birth_mass": sum(birth.values()),
            "global_head_charge": sum(birth[a]*head[a] for a in birth),
            "largest_reset_count": max_steps, "bands": bands,
            "scope": "finite source truncation; head and mass sums are floating diagnostics"}


def controls():
    # The half-descent algebra does not make the unfinished minus tail finite.
    d, _, _, cycle = half_descent(5, sign=-1)
    need(d is None and cycle == [5, 7, 10], ("minus terminal", d, cycle))
    multiplier = Fraction(3**sum(x % 2 for x in cycle), 2**len(cycle))
    need(multiplier == Fraction(9, 8) and multiplier > 1, "minus multiplier")
    need(Fraction(5, 2) > Fraction(5, 4)**4, "five odd moment")
    need(Fraction(1, 2) > Fraction(4, 5)**4, "five even moment")
    need(Fraction(5, 4) + Fraction(4, 5) > 2, "five mean")
    # No false cycle-free inference from a first excursion: n=1 returns to 1.
    p, start = orbit(1)
    need(p == [1, 2] and start == 0, "PSE equality boundary")
    # The old complete-even-resolvent defect traverses two of the new heads:
    # original 26 resets at 13, whose actual next odd edge reaches 20.
    need(half_descent(26)[:3] == (1, 13, 0), "x20 first head")
    need(step(13) == 20, "x20 next head")
    x20_ratio4 = Fraction(3, 4) * 4**4 * Fraction(21, 27)**5
    need(x20_ratio4 == Fraction(1075648, 19683) and x20_ratio4 > 1,
         "x20 complete-even-resolvent spike")
    finite_inventory(26, 2)
    # The new l1 contraction does not imply pointwise domination by v.
    # Its even input is exactly the retained x13 spike family.
    spikes = []
    for j in (1, 3, 5, 9):
        a = 3**j - 1
        y = a // 2
        d, endpoint, odds, _ = half_descent(a)
        need((d, endpoint, odds) == (1, y, 0), ("spike reset", j))
        ratio4 = Fraction(2**(4*j), 2) * Fraction(y+1, a+1)**5
        need(ratio4 > 1, ("pointwise price comparison", j))
        spikes.append({"j": j, "endpoint": y, "ratio_fourth": str(ratio4)})
    print(json.dumps({"test": "half_descent_price_spikes", "witnesses": spikes}), flush=True)


def main():
    starts = [1, 2, 3, 13, 20, 27, 31, 703, 63728127, 193750432677795965819]
    starts += [2**r - 1 for r in (8, 16, 32, 64, 96, 128)]
    starts += [3**r - 1 for r in (8, 16, 32, 64)]
    for n in dict.fromkeys(starts):
        print(json.dumps(orbit_checks(n)), flush=True)
    for n in range(1, 129):
        for H in (0, 1, 2, 7, 16, 63):
            finite_inventory(n, H)
    controls()
    print(json.dumps(finite_occupation()), flush=True)
    print(json.dumps({"exact_checks": "passed", "global_head_bound": "open"}), flush=True)


if __name__ == "__main__":
    main()
