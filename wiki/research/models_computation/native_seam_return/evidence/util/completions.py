"""Fixed-count decoder semantics and complete terminal-block recovery tests."""

import json
from fractions import Fraction as F

from .checks import require
from .decoder import peel
from .domains import v2, word_labels, word_point
from .fixtures import CONTROLS, cycle_data, odd_step, order2
from .repairs import bits_from_exponents, follow_bits


def decoder_semantics(aa, m, c):
    x, S, D = word_point(aa, m, c)
    v = v2(x + c)
    y = (x + c) / (1 << v)
    target = (S + D) // (1 << v)
    require(S + D == target * (1 << v), "completions: S + D == target * (1 << v)")
    decoded, failure = peel(target, len(aa), sum(aa), m)
    z = y
    actual = []
    for _ in aa:
        z, a = odd_step(z, m, c)
        actual.append(a)
    closes = z == y and sum(actual) == sum(aa)
    require(
        (decoded is not None) == closes, "completions: (decoded is not None) == closes"
    )
    if decoded is not None:
        require(decoded == actual, "completions: decoded == actual")
    xs, _, _ = word_labels(aa, m, c)
    for i, a in enumerate(aa):
        rotated = aa[i:] + aa[:i]
        _, Sr, _ = word_point(rotated, m, c)
        following = aa[i + 1 :] + aa[: i + 1]
        _, Sn, _ = word_point(following, m, c)
        require((1 << a) * Sn == m * Sr + D, "completions: (1 << a) * Sn == m * Sr + D")
        require(c * Sr == D * xs[i], "completions: c * Sr == D * xs[i]")
    return {
        "source_word": aa,
        "source": str(x),
        "neighbor": str(y),
        "native_n_step_word": actual,
        "native_n_step_endpoint": str(z),
        "decoded": decoded,
        "failure": failure,
    }


def interpolate(aa, m, c, r):
    """Close W_star followed by r exponent-two steps, with exact full height."""
    x, _S, D = word_point(aa, m, c)
    v = v2(x + c)
    n, E = (len(aa), sum(aa))
    Q = 1 << E - aa[-1]
    W = aa[:-2] + [aa[-2] + aa[-1], v]
    base, N, D0 = word_point(W, m, c)
    require(
        c * N == D * x + c * ((1 << E) - Q),
        "completions: c * N == D * x + c * ((1 << E) - Q)",
    )
    fixed = F(c, 4 - m)
    ar = W + [2] * r
    theta, _Nr, Dr = word_point(ar, m, c)
    require(
        Dr == (1 << E + v + 2 * r) - m ** (n + r),
        "completions: Dr == (1 << E + v + 2 * r) - m ** (n + r)",
    )
    require(
        theta - fixed == F(m**r * D0, Dr) * (base - fixed),
        "completions: theta - fixed == F(m ** r * D0, Dr) * (base - fixed)",
    )
    labels = []
    cursor = theta
    for a in ar:
        labels.append(cursor)
        cursor, actual_a = odd_step(cursor, m, c)
        require(actual_a == a, "completions: actual_a == a")
    require(cursor == theta, "completions: cursor == theta")
    source_labels, _, _ = word_labels(aa, m, c)
    whole = max(m * t + c for t in labels)
    old_whole = max(m * t + c for t in source_labels)
    if m == 3 and c == 1:
        delta = N - D0
        require(
            theta == 1 + F(3**r * delta, Dr),
            "completions: theta == 1 + F(3 ** r * delta, Dr)",
        )
        require(
            (theta.denominator == 1) == (delta % Dr == 0),
            "completions: (theta.denominator == 1) == (delta % Dr == 0)",
        )
        if min(source_labels) > 1:
            require(whole < old_whole, "completions: whole < old_whole")
    return {
        "r": r,
        "word": ar,
        "point": str(theta),
        "positive": min(labels) > 0,
        "integral": theta.denominator == 1,
        "whole": str(whole),
        "source_whole": str(old_whole),
        "height_down": whole < old_whole,
    }


def three_completion(aa):
    x, _S, D = word_point(aa, 3, 1)
    n, E = (len(aa), sum(aa))
    v = v2(x + 1)
    q = E - aa[-1]
    Q = 1 << q
    W = aa[:-2] + [aa[-2] + aa[-1], v]
    theta, N, D0 = word_point(W, 3, 1)
    delta = N - D0
    hits, divisors = ([], [])
    r = 0
    Dr = D0
    if delta == 0:
        hits = ["all r: fixed point 1"]
    else:
        while Dr <= abs(delta):
            divisors.append({"r": r, "denominator": Dr, "remainder": delta % Dr})
            if delta % Dr == 0:
                hits.append(interpolate(aa, 3, 1, r))
            Dr = 4 * Dr + 3 ** (n + r)
            r += 1
        require(
            Dr == (1 << E + v + 2 * r) - 3 ** (n + r),
            "completions: Dr == (1 << E + v + 2 * r) - 3 ** (n + r)",
        )
    result = {
        "word": aa,
        "source": str(x),
        "base_point": str(theta),
        "delta": delta,
        "first_denominator": D0,
        "integral_completions": hits,
        "divisors_tested": divisors,
        "first_excluded_r": r,
    }
    if v >= q:
        result["native_domain"] = "ineligible: v >= q"
        return result
    rho = (x + 1) / (1 << v) - F(Q, D * (1 << v))
    if rho == 1:
        result["native_domain"] = "constant shadow neighbor 1"
        return result
    w = v2(rho - 1)
    require(w >= 1, "completions: w >= 1")
    terminal_run = (w - 1) // 2
    b = order2(D)
    beta_min = max(E, E + w - q + v + 1)
    beta = (beta_min + b - 1) // b * b
    s = F((1 << beta) - 1, D)
    require(s.denominator == 1, "completions: s.denominator == 1")
    z = x + Q * s
    endpoint, peak = follow_bits(z, bits_from_exponents(W), 3, 1)
    require(
        endpoint == rho + F(Q * 3**n * (1 << beta - E), D * (1 << v)),
        "completions: endpoint == rho + F(Q * 3 ** n * (1 << beta - E), D * (1 << v))",
    )
    require(v2(endpoint - 1) == w, "completions: v2(endpoint - 1) == w")
    y = endpoint
    actual_run = 0
    for i in range(terminal_run + 1):
        ynext, a = odd_step(y, 3, 1)
        require(
            (a == 2) == (i < terminal_run),
            "completions: (a == 2) == (i < terminal_run)",
        )
        if a == 2:
            actual_run += 1
            y = ynext
    for rr in range(terminal_run + 2):
        modulus = 1 << aa[-1] + v + 2 * rr + 1
        rhs = 1 + (1 << aa[-1]) * ((1 << v) - x - 1)
        difference = 3**n * s - rhs
        residue_ok = difference == 0 or v2(difference) >= modulus.bit_length() - 1
        require(
            residue_ok == (rr <= terminal_run),
            "completions: residue_ok == (rr <= terminal_run)",
        )
        if residue_ok:
            end2, peak2 = follow_bits(z, bits_from_exponents(W + [2] * rr), 3, 1)
            require(
                end2 == 1 + F(3**rr, 4**rr) * (endpoint - 1),
                "completions: end2 == 1 + F(3 ** rr, 4 ** rr) * (endpoint - 1)",
            )
            require(
                peak2 == max(peak, 3 * endpoint + 1) if rr else peak2 == peak,
                "completions: peak2 == max(peak, 3 * endpoint + 1) if rr else peak2 == peak",
            )
    result.update(
        {
            "native_shadow_neighbor": str(rho),
            "v2_shadow_minus_one": w,
            "eventual_canonical_terminal_run": actual_run,
            "beta_checked": beta,
        }
    )
    return result


def main():
    semantics, interpolation, completion = ([], [], [])
    for name, labels, m, c, _ in CONTROLS:
        _, aa = cycle_data(labels, m, c)
        for j in range(len(aa)):
            aw = aa[j:] + aa[:j]
            row = decoder_semantics(aw, m, c)
            row.update({"control": name, "seam": j})
            semantics.append(row)
            for r in range(5):
                row = interpolate(aw, m, c, r)
                row.update({"control": name, "seam": j})
                interpolation.append(row)
            if m == 3 and c == 1:
                row = three_completion(aw)
                row.update({"control": name, "seam": j})
                completion.append(row)
    witnesses = [[1, 2, 1, 2, 3, 2], [1, 2, 1, 1, 1, 5, 2]]
    for aa in witnesses:
        semantics.append(decoder_semantics(aa, 3, 1))
        completion.append(three_completion(aa))
    print(
        json.dumps(
            {
                "decoder_semantics": semantics,
                "terminal_interpolation_controls": interpolation,
                "complete_three_families": completion,
            },
            indent=2,
        )
    )
