"""Exact finite covers for affine powers; no asymptotic inference.

The parameter j is always one ordinary integer.  A node is its whole
congruence class, not a fresh parameter at each cut.  Modular replay is
valid because every shortcut consumes one dyadic digit.  All arithmetic is
integer arithmetic.  Exit blocks are excluded from the P5 time.
"""

import json
import time
from collections import Counter


def need(p, why):
    if not p:
        raise ArithmeticError(why)


def v2(x):
    need(x != 0, "valuation of nonzero integer")
    return (x & -x).bit_length() - 1


def affine_residue(C, B, E, Q, j, bits):
    e = v2(Q)
    modulus = 1 << (bits + e)
    numerator = (C * pow(B, j, modulus) - E) % modulus
    need(numerator % (1 << e) == 0, "two-primary denominator")
    return ((numerator >> e) * pow(Q >> e, -1, 1 << bits)) % (1 << bits)


def replay(C, B, E, Q, j, cap=512, sign=1, multiplier=3):
    bits = 64
    while bits <= cap + 8:
        y = affine_residue(C, B, E, Q, j, bits)
        precision = bits
        elapsed = 0
        word = []
        if y % 16 not in (4, 8, 12):
            return dict(time=0, word="", initial_depth=v2(y) if y else bits,
                        next_depth=v2(y) if y else bits, resolved=True)
        initial = v2(y)
        while precision >= 8 and elapsed < cap:
            d = v2(y)
            need(d in (2, 3), "literal departure depth")
            precision -= d + 1
            y = ((multiplier**d * y + sign * (1 << d)) >> (d + 1)) % (1 << precision)
            if y % 16 not in (4, 8, 12):
                return dict(time=elapsed, word="".join(map(str, word)),
                            initial_depth=initial, next_depth=v2(y) if y else precision,
                            resolved=True)
            elapsed += d + 1
            word.append(d)
        if elapsed >= cap:
            return dict(time=elapsed, word="".join(map(str, word)),
                        initial_depth=initial, resolved=False)
        bits = min(bits * 2, cap + 8) if bits < cap + 8 else cap + 9
    return dict(time=elapsed, word="".join(map(str, word)), resolved=False)


def cover(C, B, E, Q, jmax, parameter_base, parameter_step, threshold_slope,
          label, cap=512):
    """Cover all 0<=j<=jmax; test tau < slope*(base+step*j).

    With B=1 mod4, LTE makes j->(C B^j-E)/Q an isometry of
    scale 2^s. A time-T literal prefix is one class modulo 2^max(T-s,0),
    or empty. Every extension is enumerated explicitly, so no derivative
    approximation or distribution assertion is used.
    """
    need(B % 4 == 1 and C > 0 and Q > 0, "LTE hypotheses")
    e = v2(Q)
    s = v2(C) + v2(B - 1) - e
    need(s >= 0, "integral parameter scale")
    qstop = max(1, jmax.bit_length())
    # The final prefix can overshoot the stopping precision by at most 3.
    Tmax = s + qstop + 3
    bits = Tmax + 5
    modulus = 1 << bits
    bigmod = modulus << e
    invQ = pow(Q >> e, -1, modulus)
    power_lifts = []
    bp = B % bigmod
    for q in range(qstop + 5):
        row = [1]
        for u in range(1, 16):
            row.append(row[-1] * bp % bigmod)
        power_lifts.append(row)
        bp = bp * bp % bigmod

    def residue(P):
        num = (P - E) % bigmod
        need(num % (1 << e) == 0, "integral root residue")
        return ((num >> e) * invQ) % modulus

    def parameter(j):
        return parameter_base + parameter_step * j

    # Small parameters could meet the target before the stopping precision.
    small = []
    js = 0
    while js <= jmax and threshold_slope * parameter(js) <= Tmax:
        rr = replay(C, B, E, Q, js, cap)
        small.append((js, rr))
        js += 1

    stack = [(0, 0, 0, C % bigmod, 1, 0)]  # T,q,j,C B^j,3^O,E_word
    visited = leaves = lifts = 0
    all_leaves = set()
    best = (-1, None, None)
    failures = []
    unresolved = []
    hist = Counter()
    started = time.monotonic()
    for j, rr in small:
        if not rr["resolved"]:
            unresolved.append(dict(j=j, parameter=parameter(j), replay=rr))
        elif rr["time"] >= threshold_slope * parameter(j):
            failures.append(dict(j=j, parameter=parameter(j), replay=rr))
    while stack:
        T, q, j, P, A, carry = stack.pop()
        visited += 1
        if q >= qstop:
            need(j not in all_leaves, "disjoint parameter cylinders")
            all_leaves.add(j)
            leaves += 1
            rr = replay(C, B, E, Q, j, cap)
            hist[rr["time"]] += 1
            if rr["time"] > best[0]:
                best = (rr["time"], parameter(j), rr["word"])
            if not rr["resolved"]:
                unresolved.append(dict(j=j, parameter=parameter(j), replay=rr))
            elif rr["time"] >= threshold_slope * parameter(j):
                failures.append(dict(j=j, parameter=parameter(j), replay=rr))
            continue
        for d in (2, 3):
            TT = T + d + 1
            qq = max(TT - s, 0)
            AA = (A * 3**d) % modulus
            cc = (carry * 3**d + (1 << (T + d))) % modulus
            mask = (1 << TT) - 1
            found = 0
            for u in range(1 << (qq - q)):
                jj = j + (u << q)
                if jj > jmax:
                    break
                PP = P * power_lifts[q][u] % bigmod
                z = residue(PP)
                lifts += 1
                if (AA * z + cc) & mask:
                    continue
                found += 1
                stack.append((TT, qq, jj, PP, AA, cc))
            need(found <= 1, "scaled-isometry uniqueness")
    output = dict(label=label, jmax=jmax,
                  parameter_range=[parameter(0), parameter(jmax)],
                  isometry_scale=s, stopping_parameter_bits=qstop,
                  prefix_time_ceiling=Tmax, small_parameters_checked=len(small),
                  nodes=visited, lift_checks=lifts, leaves=leaves,
                  longest=dict(time=best[0], parameter=best[1], word=best[2]),
                  leaf_time_histogram=dict(sorted(hist.items())),
                  failures=failures, unresolved=unresolved,
                  elapsed_seconds=time.monotonic() - started)
    print(json.dumps(output), flush=True)
    return output, all_leaves


def power_cover(limit):
    need(limit >= 6, "admissible interval")
    return cover(7 * 3**20, 3**30, 7, 22, (limit - 6) // 10,
                 6, 10, 4, "Z_a")


def word_data(word):
    T = O = E = 0
    for d in word:
        E = 3**d * E + (1 << (T + d))
        T += d + 1
        O += d
    return T, O, E


def periodic_cover(word, n0, C, limit):
    t, o, E = word_data(word)
    A, Q = 3**o, 3**o - 2**t
    need((C * pow(A, n0, Q) - E) % Q == 0, "fixture integrality")
    h, cur = 1, A % Q
    while cur != 1:
        h += 1
        cur = cur * A % Q
        need(h <= Q, "finite unit-group order")
    if pow(A, h, 4) != 1:
        h *= 2
    nbase = (n0 - 1) % h + 1
    need((C * pow(A, nbase, Q) - E) % Q == 0, "whole parameter progression")
    out, leaves = cover(C * A**nbase, A**h, E, Q, (limit - nbase) // h,
                        nbase, h, t, f"period {''.join(map(str,word))}, C={C}")
    return out, leaves


def small_test():
    out, leaves = power_cover(10000)
    s, qstop = out["isometry_scale"], out["stopping_parameter_bits"]
    for j in range(1000):
        rr = replay(7 * 3**20, 3**30, 7, 22, j)
        # Membership among final cylinders means its literal departure word
        # crosses the stopping precision, possibly with an exiting endpoint.
        z = 7 * (3**(30*j+20) - 1) // 22
        T = 0
        while (z & 15) in (4, 8, 12) and T < s + qstop:
            d = v2(z)
            z = (3**d * z + (1 << d)) >> (d + 1)
            T += d + 1
        need((j in leaves) == (T >= s + qstop), "exhaustive cylinder comparison")
        # Full integer replay, independent of finite-precision consumption.
        z = 7 * (3**(30*j+20) - 1) // 22
        exact_time = 0
        while (z & 15) in (4, 8, 12):
            d = v2(z)
            y = (3**d * z + (1 << d)) >> (d + 1)
            if (y & 15) not in (4, 8, 12):
                break
            exact_time += d + 1
            z = y
        need(rr["resolved"] and rr["time"] == exact_time, "ordinary integer replay")
    print(json.dumps(dict(small_exhaustive_parameters=1000, passed=True)), flush=True)
