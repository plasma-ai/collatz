"""Exact first tests for the positive pole-gap transport argument.

These check finite identities and explicit controls. They do not supply
one infinite divergent integer orbit or a universal smaller source.
No assertions are used; run the same checks with Python -O.
"""

from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import json
from math import lcm


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def step(x, multiplier=3, offset=1):
    return (multiplier * x + offset) // 2 if x & 1 else x // 2


def real_step(x, bit):
    return (3 * x + 1) / 2 if bit else x / 2


def depth(x):
    z = x + 1
    return (z & -z).bit_length() - 1


def gap_step(a, delta, input_bit, output_bit):
    aa = a * Q(3**output_bit, 3**input_bit)
    dd = (3**output_bit * delta + (1 - output_bit)
          - aa * (1 - input_bit)) / 2
    return aa, dd


def constants(M, e):
    def first_power(base, target):
        power, value = 0, Q(1)
        while value <= target:
            power += 1
            value *= base
        return power

    h = first_power(Q(5, 4), M / e)
    r = first_power(Q(3, 2), M / e)
    k = first_power(Q(3), 6 * M / e)
    A = h + k + (k + 1) * r
    return {"h": h, "r": r, "k": k, "A": A, "B": A + r + 2}


def check_positive_phases():
    M, e = Q(1), Q(1, 8)
    bound = constants(M, e)
    calls, largest, witness = 0, 0, None

    @lru_cache(maxsize=100000)
    def longest(a, delta, remaining):
        nonlocal calls
        calls += 1
        require(remaining > 0, "positive phase exceeded the proved bound")
        answer = (0, "")
        for bit in (0, 1):
            aa, dd = gap_step(a, delta, bit, 1)
            if e <= dd <= M:
                length, word = longest(aa, dd, remaining - 1)
                if length + 1 > answer[0]:
                    answer = (length + 1, str(bit) + word)
        return answer

    initial_states = 0
    for exponent in range(-12, 13):
        power = Q(3**exponent) if exponent >= 0 else Q(1, 3**(-exponent))
        for factor in (Q(1, 8), Q(1, 2), Q(2)):
            a = factor * power
            for delta in (Q(1, 8), Q(1, 4), Q(1, 2), Q(3, 4), Q(1)):
                length, word = longest(a, delta, bound["A"] + 2)
                require(length <= bound["A"], "wrong positive-phase length")
                initial_states += 1
                if length > largest:
                    largest = length
                    witness = {"a": str(a), "delta": str(delta), "word": word}
    return {"initial_states": initial_states, "recursive_states": calls,
            "M": str(M), "epsilon": str(e), "bound": bound,
            "longest_positive_phase": largest, "witness": witness}


def check_actual_identities():
    checked = 0
    for x in range(1, 33):
        for y in range(1, 33):
            for a in (Q(1, 81), Q(1, 2), Q(3), Q(243)):
                delta = y + 1 - a * (x + 1)
                aa, dd = gap_step(a, delta, x % 2, y % 2)
                require(step(y) + 1 == aa * (step(x) + 1) + dd,
                        "shifted identity failed on an ordinary pair")
                checked += 1
    cousin_cases = []
    for multiplier, offset in ((3, -1), (5, 1)):
        x, y, a = 3, 1, Q(1, 2)
        xx, yy = step(x, multiplier, offset), step(y, multiplier, offset)
        dd = yy + 1 - a * (xx + 1)
        require(dd == Q(-1, 2), "cousin failed to break zero-gap odd transport")
        cousin_cases.append({"map": f"{multiplier}x{offset:+d}",
                             "input": [x, xx], "output": [y, yy],
                             "initial_gap": "0", "next_gap": str(dd)})
    return {"ordinary_branch_pairs": checked, "cousin_controls": cousin_cases}


def check_small_gap_family():
    fixtures = []
    for N in (2, 4, 8, 16, 32, 64, 128):
        n, m = 2**(3*N), 2**N - 1
        x, y, a, delta = n, m, Q(1, 4**N), -Q(1, 4**N)
        require(0 < m < n and depth(m) == N, "wrong paid finite fixture")
        for t in range(N + 1):
            require(y + 1 == a * (x + 1) + delta, "gap family relation failed")
            require(delta == -a == -Q(3**t, 4**N), "wrong gap family state")
            require(abs(delta) <= 1, "finite gap escaped its fixed upper bound")
            require(depth(x) == 0, "power-of-two prefix became odd too early")
            if t < N:
                require(x % 2 == 0 and y % 2 == 1, "wrong actual gap family words")
                a, delta = gap_step(a, delta, 0, 1)
                x, y = step(x), step(y)
        # This exact complete orbit is a power-of-two tail and the 1,2 cycle.
        xx, score = n, 0
        for t in range(3*N + 4):
            score = max(score, 3 * depth(xx) - 2*t)
            xx = step(xx)
        require(score == 0, "power-of-two source is not depth-zero pd")
        for factor in (1, 2, 16):
            x, y = n, m
            a = factor * Q(m+1, n+1)
            delta = m+1-a*(n+1)
            require(delta <= 0, "scaled fixture has a positive initial gap")
            first_negative = None
            for t in range(N):
                a, delta = gap_step(a, delta, 0, 1)
                x, y = step(x), step(y)
                require(delta < 0 and y+1 == a*(x+1)+delta,
                        "scaled negative phase failed")
                if first_negative is None:
                    first_negative = abs(delta)
            require(abs(delta) >= Q(3, 2)**(N-1) * first_negative,
                    "scale-free growth obstruction failed")
        fixtures.append({"N": N, "source_bits": n.bit_length(),
                         "D_input": score, "output_initial_depth": N,
                         "gap_lower_bound": f"4^(-{N})"})
    return fixtures


def check_paid_long_zero_phase():
    fixtures = []
    for length in (3, 8, 32, 128, 256):
        n, m = 3*2**(length-1)-2, 2**length-1
        require(0 < m < n and m == Q(2*n+1, 3), "unpaid positive-gap source")
        x, y, a, delta = n, m, Q(2, 3), Q(2, 3)
        iw = "0" + "1"*(length-2) + "0"
        zeros = 0
        for time in range(length+1):
            require(y+1 == a*(x+1)+delta, "long common interval identity failed")
            require(delta in (Q(2, 3), Q(0), Q(-3)), "long interval left its fixed gap list")
            zeros += delta == 0
            if time < length:
                require(x % 2 == int(iw[time]) and y % 2 == 1,
                        "wrong literal long common interval")
                a, delta = gap_step(a, delta, int(iw[time]), 1)
                x, y = step(x), step(y)
        require(a == 6 and delta == -3 and zeros == length-1,
                "wrong terminal negative phase")
        fixtures.append({"output_run_length": length, "input_word": f"0 1^{length-2} 0",
                         "common_one_interval": length-2, "gap_ratio": "9/2"})
    return fixtures


def cutoff(y):
    left, right, H = (y + 1)**3, 1, 0
    while left > right:
        left *= 27
        right *= 32
        H += 1
    return H


def full_finite_D(x):
    t, result, seen = 0, 0, set()
    while x not in seen:
        seen.add(x)
        result = max(result, 3 * depth(x) - 2*t)
        x = step(x)
        t += 1
        require(t <= 10000, "ordinary complete-depth fixture did not close")
    return result, t


def check_shadow_and_reset():
    lo, hi = Q(13083875, 129140163), Q(40337, 391473)
    lo, hi = (435 * lo - 68) / 17, (435 * hi - 68) / 17
    n, m = 1173343695007, 938243579647
    require(Q(435*n - 77, 544) == m and 0 < m < n,
            "wrong paid q17 original source")
    output = m
    for _ in range(3):
        require(output % 2 == 1, "unpaid initial output word")
        output = step(output)
    for bit in "11111011111011001100":
        bit = int(bit)
        require(output % 2 == bit, "shadow test does not use the literal output")
        output = step(output)
        lo, hi = real_step(lo, bit), real_step(hi, bit)
    require((lo, hi) == (Q(-142, 153), Q(-2212, 3043)),
            "wrong exact shadow crossing interval")
    require(Q(11, 153) * Q(3, 2)**7 > 1,
            "seven future odd bits do not clear the pole")

    x, y = 274336102864867, 14443985081846
    require(output == y, "output cut lost its original paid source")
    original_x, input_clock, input_ones = n, 0, 0
    while original_x != x:
        require(input_clock < 1000, "input cut is absent from the original source")
        input_ones += original_x % 2
        original_x = step(original_x)
        input_clock += 1
    original_y, output_ones = m, 0
    for _ in range(23):
        output_ones += original_y % 2
        original_y = step(original_y)
    require(original_y == y, "wrong output cut clock")
    a, b = Q(145, 2754), Q(-1831, 2754)
    global_ratio = Q(3**output_ones, 2**23)/Q(3**input_ones, 2**input_clock)
    require(a == Q(435, 544)*global_ratio, "full original multiplier was not retained")
    require(y == a*x + b, "wrong actual one-point reset fixture")
    old_delta = b + 1 - a
    a, b = a + Q(1, x), b - 1
    delta = b + 1 - a
    require(y == a*x + b and delta == -Q(988, 1377) - Q(1, x),
            "one-point reset failed to retain its actual output")
    initial = {"x": x, "y": y, "old_gap": str(old_delta),
               "original_input_clock": input_clock, "original_output_clock": 23,
               "new_gap": str(delta), "H_output": cutoff(y),
               "input_depth": depth(x), "complete_input_D": full_finite_D(x)[0]}
    M, e = Q(1), Q(1, 100)
    bounds = constants(M, e)
    states, iw, ow = [], "", ""
    for time in range(1000):
        require(y + 1 == a * (x + 1) + delta, "reset continuation identity failed")
        allowed = delta == 0 or e <= abs(delta) <= M
        if not allowed:
            first_failure = {"time": time, "gap": str(delta),
                             "reason": "gap below epsilon" if abs(delta) < e
                             else "gap above M"}
            break
        states.append({"time": time, "gap": str(delta)})
        ix, iy = x % 2, y % 2
        iw += str(ix)
        ow += str(iy)
        a, delta = gap_step(a, delta, ix, iy)
        x, y = step(x), step(y)
    else:
        raise RuntimeError("fixed-window first test did not decide")
    require(iw.startswith("110") and ow.startswith("011"),
            "same-output reset did not replay the known repair")
    require(any(Q(s["gap"]) > 0 for s in states)
            and any(Q(s["gap"]) < 0 for s in states),
            "positive-gap test never exercised both signs")
    return {"shadow_after_20": [str(lo), str(hi)],
            "reset": initial, "strip": {"M": str(M), "epsilon": str(e),
                                         "constants": bounds},
            "accepted_states": states, "input_word": iw, "output_word": ow,
            "first_strip_failure": first_failure}


def check_optimal_one_point_reset():
    """Optimize over every positive reset slope, not just the displayed one."""
    x0, y0 = 274336102864867, 14443985081846
    x, y, exponent, time = x0, y0, 0, 0
    seen, rows = {}, []
    while (x, y, exponent) not in seen:
        seen[(x, y, exponent)] = time
        factor = Q(3**exponent) if exponent >= 0 else Q(1, 3**(-exponent))
        rows.append((time, factor * (x + 1), Q(y + 1)))
        exponent += y % 2 - x % 2
        x, y = step(x), step(y)
        time += 1
        require(time < 10000, "fixed-pair coefficient rows did not become periodic")
    require(time < cutoff(y0), "row period did not close before the exact D horizon")
    period_start = seen[(x, y, exponent)]
    require(time-period_start == 2, "fixed-pair rows did not enter the asserted two-cycle")
    require(x in (1, 2) and y in (1, 2), "fixed-pair recurrence did not reach the 1,2 cycles")
    M, pair = Q(0), None
    for ti, pi, qi in rows:
        for tj, pj, qj in rows:
            bound = (qi * pj - qj * pi) / (pi + pj)
            if bound > M:
                M, pair = bound, [ti, tj]
    # All interval endpoints intersect exactly at this least radius.
    lo = max((q-M)/p for _, p, q in rows)
    hi = min((q+M)/p for _, p, q in rows)
    require(0 < lo <= hi, "unconstrained minimax radius has no positive slope")
    c = (lo + hi) / 2
    require(max(abs(q-c*p) for _, p, q in rows) == M,
            "minimax radius was not attained")
    constrained = {}
    for initial_upper in (Q(0), Q(1)):
        cmin = (y0+1-initial_upper)/(x0+1)
        MM = max(M, max(cmin*p-q for _, p, q in rows))
        ll = max(cmin, max((q-MM)/p for _, p, q in rows))
        hh = min((q+MM)/p for _, p, q in rows)
        require(ll <= hh, "initial-gap-constrained minimax radius has no slope")
        constrained[str(initial_upper)] = {"minimum_M": str(MM),
                                          "integer_lower_bound": MM.numerator // MM.denominator}
    require(M > 1024, "fixture did not rule out the tested enlarged bounded strip")
    # A five-time certificate also tests the repair which scales M and e
    # together. On intervals between these breakpoints, max/min of nonzero
    # absolute gaps is a ratio of two fixed affine functions, hence monotone.
    selected_times = sorted({0, *pair, len(rows)-2, len(rows)-1})
    selected = [row for row in rows if row[0] in selected_times]
    cmin = Q(y0+1, x0+1)  # A nonpositive reset gap at the shallow anchor.
    candidates = {cmin}
    for _, p, q in selected:
        candidates.add(q/p)
    for _, pi, qi in selected:
        for _, pj, qj in selected:
            candidates.add((qi+qj)/(pi+pj))
            if pi != pj:
                candidates.add((qi-qj)/(pi-pj))
    best_ratio = max(p for _, p, _ in selected)/min(p for _, p, _ in selected)
    best_c = "infinity (limit)"
    for candidate in candidates:
        if candidate < cmin:
            continue
        values = [abs(q-candidate*p) for _, p, q in selected]
        nonzero = [v for v in values if v]
        require(nonzero, "all certificate gaps unexpectedly vanished")
        ratio = max(nonzero)/min(nonzero)
        if ratio < best_ratio:
            best_ratio, best_c = ratio, str(candidate)
    require(best_ratio >= 1, "invalid scale-free gap ratio")
    # Compute the full optimum using integer rows in the inner loop. This
    # avoids millions of unnecessary rational reductions.
    common_denominator = lcm(*(p.denominator for _, p, _ in rows))
    integer_rows = [(int(p*common_denominator), int(q)) for _, p, q in rows]
    umin = cmin/common_denominator
    full_candidates = {umin}
    for P, Q0 in integer_rows:
        full_candidates.add(Q(Q0, P))
    for i, (Pi, Qi) in enumerate(integer_rows):
        for Pj, Qj in integer_rows[i+1:]:
            full_candidates.add(Q(Qi+Qj, Pi+Pj))
            if Pi != Pj:
                full_candidates.add(Q(Qi-Qj, Pi-Pj))
    full_ratio = Q(max(P for P, _ in integer_rows), min(P for P, _ in integer_rows))
    full_u = None
    tested_candidates = 0
    # Strong initial rows prune losing candidates without changing the result.
    selected_indices = selected_times
    ordered_rows = [integer_rows[i] for i in selected_indices]
    ordered_rows.extend(row for i, row in enumerate(integer_rows) if i not in selected_indices)
    for u in full_candidates:
        if u < umin:
            continue
        tested_candidates += 1
        num, den = u.numerator, u.denominator
        minimum, maximum = None, 0
        for P, Q0 in ordered_rows:
            value = abs(Q0*den - num*P)
            if value:
                minimum = value if minimum is None else min(minimum, value)
                maximum = max(maximum, value)
                if maximum*full_ratio.denominator >= minimum*full_ratio.numerator:
                    break
        else:
            ratio = Q(maximum, minimum) if minimum is not None else Q(1)
            if ratio < full_ratio:
                full_ratio, full_u = ratio, u
    require(full_u is not None, "fixture's ratio infimum is only at infinite slope")
    full_c = common_denominator * full_u
    full_values = [abs(q-full_c*p) for _, p, q in rows]
    e = min(value for value in full_values if value)
    MM = max(full_values)
    require(MM/e == full_ratio and y0+1-full_c*(x0+1) <= 0,
            "full scale-free optimum not attained by the reported reset")
    require(full_ratio == Q(8138961802523, 266553),
            "the recorded full finite gap-ratio optimum changed")
    window_B = constants(MM, e)["B"]
    window_H = cutoff(y0)
    window_N = window_H + 2 + 2*(window_H+window_B)//3 + 2*window_B + 1
    return {"rows_before_repeat": len(rows), "period_start": period_start,
            "period_length": time-period_start, "H_output": cutoff(y0),
            "minimum_M": str(M), "integer_lower_bound": M.numerator // M.denominator,
            "extremal_times": pair, "optimal_slope": str(c),
            "initial_gap_at_optimum": str(y0+1-c*(x0+1)),
            "initial_gap_constrained": constrained,
            "scaled_strip_certificate": {
                "times": selected_times, "minimum_ratio_on_certificate": str(best_ratio),
                "integer_lower_bound": best_ratio.numerator // best_ratio.denominator,
                "minimizing_slope": best_c,
                "constraint": "initial gap <= 0; exact zero gaps omitted from minimum"},
            "full_scaled_strip_optimum": {
                "candidate_slopes_tested": tested_candidates,
                "ratio": str(full_ratio), "ratio_ceiling": -(-full_ratio.numerator//full_ratio.denominator),
                "slope": str(full_c), "epsilon": str(e), "M": str(MM),
                "initial_gap": str(y0+1-full_c*(x0+1)),
                "B": window_B, "sufficient_window_N": window_N,
                "window_is_paid": window_N >= len(rows),
                "reason": "all later exact coefficient rows repeat with period two"},
            "scope": "all positive single reset slopes on this one ordinary pair"}


def affine_numerators(word):
    A, C, E, denominator = 1, 0, 0, 1
    for bit in word:
        bit = int(bit)
        A *= 3**bit
        C = 3**bit * C + bit * denominator
        E = 3**bit * E + (1-bit) * denominator
        denominator *= 2
    require(E == C + denominator - A, "wrong shifted full-prefix carry")
    return A, C, E, denominator


def literal_lift(word, lift=1):
    A, C, E, modulus = affine_numerators(word)
    n = (-C * pow(A, -1, modulus)) % modulus + lift*modulus
    x = n
    for bit in word:
        require(x % 2 == int(bit), "wrong ordinary finite tape lift")
        x = step(x)
    require(modulus * x == A*n + C, "wrong full original-prefix identity")
    require(Q(x + 1, 1) * modulus / A == n + 1 + Q(E, A),
            "wrong normalized shifted deposit")
    return n, x, Q(E, A)


def finite_depths(word):
    ds = [0] * (len(word) + 1)
    envelopes = [0] * (len(word) + 1)
    for i in range(len(word) - 1, -1, -1):
        ds[i] = ds[i+1] + 1 if word[i] == "1" else 0
        envelopes[i] = max(3 * ds[i], envelopes[i+1] - 2)
    return ds, envelopes


def check_small_normalized_reset_budget():
    stages = tuple(range(68, 71))
    X = "".join("1"*(21*u) + "0" + "1"*(35*u-1)
                + "0"*(32*u-1) + "1" for u in stages)
    Y = "".join("1"*(56*u) + "0"*(32*u) for u in stages)
    require(len(X) == len(Y), "formal control lengths differ")
    difference, reset_count = 0, 0
    for bx, by in zip(X, Y):
        difference += int(bx) - int(by)
        require(difference in (0, -1), "wrong prefix count discrepancy")
        reset_count += bx != by
    require(difference == 0, "stage endpoints have different multipliers")
    nx, xx, sx = literal_lift(X, lift=2)
    ny, yy, sy = literal_lift(Y)
    require(0 < ny < nx, "finite normalized-reset control lost its smaller output source")
    require(sx < 30 and sy < 10, "reciprocal-bank bound failed on exact prefix")
    # The infinite bound follows from the written per-stage geometric sum.
    require(2 * 2**(88*68) < 3**(56*68), "wrong stage ratio q<1/2")
    dx, Dx = finite_depths(X)
    dy, Dy = finite_depths(Y)
    time, anchors = 0, []
    for u in stages[:-1]:
        anchor = time + 56*u
        require(dx[anchor] == 0 and Dx[anchor] == 0,
                "formal shallow anchor fails on retained future stages")
        require(Dy[anchor] >= 104*u + 168,
                "formal output lower envelope fails")
        anchors.append({"u": u, "time": anchor,
                        "input_finite_D": Dx[anchor],
                        "output_finite_D": Dy[anchor]})
        time += 88*u
    # A single mismatch shows why endpoint resets are not edge identities.
    mismatch = X.index("0")
    x, y = nx, ny
    for i in range(mismatch):
        x, y = step(x), step(y)
    require(x % 2 == 0 and y % 2 == 1, "wrong reset mismatch")
    a = Q(y+1, x+1)
    aa, dd = gap_step(a, Q(0), 0, 1)
    new_a = Q(step(y)+1, step(x)+1)
    require(dd == -3*a/2 and new_a != aa,
            "pointwise pole reset became a transition identity")
    # Avoid huge decimal sources; the exact words generate them on rerun.
    return {"stages": list(stages), "literal_steps_per_source": len(X),
            "source_bits": [nx.bit_length(), ny.bit_length()],
            "original_smaller_output": True,
            "terminal_bits": [xx.bit_length(), yy.bit_length()],
            "mismatches": reset_count, "anchors": anchors,
            "shifted_deposit_bounds": {"input": 30, "output": 10},
            "total_log_variation_upper_bound": f"40/2^{len(X)}",
            "scope": "finite ordinary lifts; infinite H2/H1 witness is formal"}


def check_terminal_charge():
    """A large normalized terminal charge can coexist with a fixed gap strip."""
    U = "111111111111111010000100110001101111110"
    V = "111111111111110001111011001100011011000"
    fixtures = []
    for r in (2, 4, 8, 16, 32, 64):
        power3, power2 = 3**r, 2**r
        residue3 = -pow(2**25, -1, power3) % power3
        residue2 = -75754 * pow(3**26, -1, power2) % power2
        R0 = residue3 + power3 * ((residue2-residue3)*pow(power3, -1, power2) % power2)
        modulus = power3*power2
        for lift in range(3):
            R = R0 + modulus*lift
            N = 32767 + 2**40*R
            require((power2*(N+1)) % power3 == 0, "unpaid original ternary division")
            n = power2*(N+1)//power3 - 1
            if n % 12 == 3:
                break
        else:
            raise RuntimeError("source class was not paid by the three CRT lifts")
        m = (n-1)//2
        require(0 < m < n, "unpaid original half companion")
        x, y, A, B = n, m, Q(1), Q(1)
        input_mass = Q(0)
        for bx, by in zip("1"*r+U, "1"*r+V):
            require(x % 2 == int(bx) and y % 2 == int(by), "wrong full original root prefix")
            require(A >= 1, "root original input clock contracted")
            input_mass += 1/A
            A *= Q(3**int(bx), 2)
            B *= Q(3**int(by), 2)
            x, y = step(x), step(y)
        slope = B/(2*A)
        delta = y+1-slope*(x+1)
        D_start = 2*Q(y+1)/B-Q(x+1)/A
        require(slope == Q(1, 6) and delta == Q(-1, 3), "wrong entrance gap")
        require(A*D_start == -2, "wrong normalized entrance defect")
        W, E_input = Q(0), Q(0)
        positive_gaps = []
        for j in range(r):
            require(y % 2 == 0 and A >= 1, "root halving tail or NC guard failed")
            ex, ey = x % 2, y % 2
            input_mass += 1/A
            W += 1/B
            if ex == 0:
                E_input += 1/A
            A *= Q(3**ex, 2)
            B *= Q(1, 2)
            slope, delta = gap_step(slope, delta, ex, ey)
            x, y = step(x), step(y)
            require(y+1 == slope*(x+1)+delta, "root gap lost its exact identity")
            require(Q(1, 3) <= delta < 1 and slope <= Q(1, 18),
                    "positive root excursion left the fixed gap strip")
            positive_gaps.append(delta)
        D_end = 2*Q(y+1)/B-Q(x+1)/A
        require(D_end == 2*delta/B and 2*W == E_input + D_end-D_start,
                "terminal defect was not fully charged")
        require(input_mass < 5 and A >= 1, "whole original root mass or terminal NC failed")
        fixtures.append({"r": r, "source_bits": n.bit_length(),
                         "entrance_gap": "-1/3", "positive_gap_lower_bound": "1/3",
                         "positive_gap_upper_bound": "1", "strip_ratio": 3,
                         "terminal_defect": str(D_end), "output_even_charge": str(W),
                         "input_mass_below": 5})
    x, y, A, B = 7, 3, Q(1), Q(1)
    for _ in range(6):
        require(A >= 1 and x >= 7, "threshold control lost its original NC prefix")
        ex, ey = x % 2, y % 2
        A *= Q(3**ex, 2)
        B *= Q(3**ey, 2)
        x, y = step(x), step(y)
    delta = y+1-B*(x+1)/(2*A)
    require(A >= 1 and x >= 7 and delta == Q(7, 6),
            "ordinary NC prefix did not refute the free gap<=1 assertion")
    return {"families": fixtures,
            "threshold_control": {"n": 7, "m": 3, "time": 6,
                                  "x": x, "y": y, "A": str(A), "delta": str(delta)}}


def main():
    result = {"actual_identities": check_actual_identities(),
              "positive_phases": check_positive_phases(),
              "gap_floor_control": check_small_gap_family(),
              "paid_long_common_interval": check_paid_long_zero_phase(),
              "shadow_and_reset": check_shadow_and_reset(),
              "optimal_one_point_reset": check_optimal_one_point_reset(),
              "normalized_reset_control": check_small_normalized_reset_budget(),
              "terminal_charge": check_terminal_charge()}
    output = Path(__file__).resolve().parents[1] / "output" / "positive_gap_transport.json"
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"output": str(output),
                      "ordinary_branch_pairs": result["actual_identities"]["ordinary_branch_pairs"],
                      "positive_phase_initial_states": result["positive_phases"]["initial_states"],
                      "positive_phase_recursive_states": result["positive_phases"]["recursive_states"],
                      "maximum_positive_phase": result["positive_phases"]["longest_positive_phase"],
                      "small_gap_fixtures": len(result["gap_floor_control"]),
                      "reset_first_strip_failure": result["shadow_and_reset"]["first_strip_failure"],
                      "best_single_reset_gap_lower_bound": result["optimal_one_point_reset"]["integer_lower_bound"],
                      "best_scaled_strip_ratio_lower_bound": result["optimal_one_point_reset"]["scaled_strip_certificate"]["integer_lower_bound"],
                      "best_full_scaled_strip_ratio_ceiling": result["optimal_one_point_reset"]["full_scaled_strip_optimum"]["ratio_ceiling"],
                      "finite_lift_steps": result["normalized_reset_control"]["literal_steps_per_source"]},
                     indent=2))


if __name__ == "__main__":
    main()
