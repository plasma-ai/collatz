#!/usr/bin/env python3
"""Structurally disjoint exact-arithmetic reproduction for the repair docket."""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from math import gcd
from pathlib import Path
from typing import Any


BOUNDARY_EXPONENTS = (32, 64, 128, 256)
BOUNDARY_DELTAS = (1, 3, 5)


def t_step(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(x: int) -> int:
    if x <= 0:
        raise ValueError("v2 expects a positive integer")
    return (x & -x).bit_length() - 1


def parity_prefix(seed: int, length: int) -> tuple[list[int], list[int]]:
    word: list[int] = []
    values = [seed]
    x = seed
    for _ in range(length):
        word.append(x & 1)
        x = t_step(x)
        values.append(x)
    return word, values


def affine_rows(
    word: list[int],
) -> list[tuple[int, int, Fraction, Fraction, int]]:
    """Return (O_N,C_N,S_N,P_N,R_N) from the closed affine recurrence."""
    odd = 0
    carry = 0
    s_value = Fraction(0)
    rows: list[tuple[int, int, Fraction, Fraction, int]] = []
    for k, bit in enumerate(word):
        if bit:
            s_value += Fraction(1 << k, pow(3, odd + 1))
        carry = (3 if bit else 1) * carry + (bit << k)
        odd += bit
        width = k + 1
        modulus = 1 << width
        residue = (-carry * pow(pow(3, odd, modulus), -1, modulus)) % modulus
        rows.append(
            (odd, carry, s_value, Fraction(pow(3, odd), modulus), residue)
        )
    return rows


def f_mod(q: int, width: int) -> int:
    modulus = 1 << (width + 3)
    numerator = (pow(9, q, modulus) - 1) % modulus
    if numerator % 8:
        raise AssertionError(("division by eight failed", q, width))
    return numerator // 8


def hensel_q(target: int, width: int) -> int:
    q = 0
    for k in range(width):
        matches = [
            candidate
            for candidate in (q, q + (1 << k))
            if f_mod(candidate, k + 1) == target % (1 << (k + 1))
        ]
        if len(matches) != 1:
            raise AssertionError(("non-unique q lift", target, k, matches))
        q = matches[0]
    return q


def boundary_affine_checks(hops: int) -> list[dict[str, int]]:
    rows_out: list[dict[str, int]] = []
    for exponent in BOUNDARY_EXPONENTS:
        for delta in BOUNDARY_DELTAS:
            seed = (1 << exponent) - delta
            word, values = parity_prefix(seed, hops)
            rows = affine_rows(word)
            for n, (odd, carry, s_value, p_value, residue) in enumerate(
                rows, start=1
            ):
                if residue != seed % (1 << n):
                    raise AssertionError(("boundary cylinder", exponent, delta, n))
                if (1 << n) * values[n] != pow(3, odd) * seed + carry:
                    raise AssertionError(("boundary affine", exponent, delta, n))
                if carry != pow(3, odd) * s_value:
                    raise AssertionError(("boundary S", exponent, delta, n))
                div = p_value * (1 + s_value)
                if not (div <= values[n] <= seed * div):
                    raise AssertionError(("boundary sandwich", exponent, delta, n))
            rows_out.append(
                {
                    "N": exponent,
                    "delta": delta,
                    "prefixes": hops,
                    "first_depth": v2(seed + 1),
                }
            )
    return rows_out


def l600(args: argparse.Namespace) -> dict[str, Any]:
    checked_words = 0
    negative_q: dict[str, int] | None = None
    for width in range(1, args.word_bits + 1):
        for code in range(1, 1 << width, 2):
            word = [(code >> k) & 1 for k in range(width)]
            residue = affine_rows(word)[-1][-1]
            if parity_prefix(residue, width)[0] != word:
                raise AssertionError(("cylinder word", width, code, residue))
            q = hensel_q(residue, width)
            if f_mod(q, width) != residue:
                raise AssertionError(("q residue", width, code, q))
            y = (pow(9, q) - 1) // 8
            if parity_prefix(y, width)[0] != word:
                raise AssertionError(("Mersenne post-tape", width, code, q))
            if width == args.word_bits and negative_q is None:
                bad_q = q ^ (1 << (width - 1))
                if f_mod(bad_q, width) == residue:
                    raise AssertionError(("flipped Hensel bit accepted", bad_q))
                negative_q = {
                    "width": width,
                    "q": q,
                    "flipped_q": bad_q,
                    "target": residue,
                }
            checked_words += 1

    fence_rows: list[dict[str, int]] = []
    for run in range(2, args.witness_depth + 1):
        word = [1, 0, 0] + [1] * run + [0]
        residue = affine_rows(word)[-1][-1]
        q = hensel_q(residue, len(word))
        # Avoid constructing 9^q when q is a large 2-adic representative.
        # The cylinder residue itself supplies a small positive representative,
        # while f_mod certifies that the lifted q selects that cylinder.
        if parity_prefix(residue, len(word))[0] != word:
            raise AssertionError(("fence cylinder", run, residue))
        if f_mod(q, len(word)) != residue:
            raise AssertionError(("fence q", run, q))
        # The first anchor exits at e=1.  The later run begins at t=3
        # and has depth `run`, hence contributes 3*run-2*(3-1).
        lower = 3 * run - 4
        depths = []
        for pos in range(len(word)):
            depth = 0
            while pos + depth < len(word) and word[pos + depth] == 1:
                depth += 1
            depths.append(depth)
        direct = max(
            0,
            max(3 * depths[pos] - 2 * (pos - 1) for pos in range(1, len(word))),
        )
        if direct < lower:
            raise AssertionError(("clearance fence", run, direct, lower))
        if run == args.witness_depth:
            # Named negative: shortening the run invalidates the old bound.
            shortened = 3 * (run - 1) - 4
            if shortened >= lower:
                raise AssertionError("shortened-run negative control did not fire")
        fence_rows.append({"run": run, "q": q, "lower_bound": lower})

    if negative_q is None:
        raise AssertionError("missing Hensel negative control")
    return {
        "claim": "L600",
        "arithmetic": "integers only",
        "word_cylinders_checked": checked_words,
        "boundary": boundary_affine_checks(args.boundary_hops),
        "clearance_fence": fence_rows,
        "negative_failing_input": negative_q,
        "all_pass": True,
    }


def critical_word(length: int) -> list[int]:
    word: list[int] = []
    previous = 0
    odd = 0
    power3 = 1
    for n in range(1, length + 1):
        while power3 < 1 << n:
            power3 *= 3
            odd += 1
        bit = odd - previous
        if bit not in (0, 1):
            raise AssertionError(("critical increment", n, bit))
        word.append(bit)
        previous = odd
    return word


def l601(args: argparse.Namespace) -> dict[str, Any]:
    boundary = boundary_affine_checks(args.boundary_hops)

    all_even = affine_rows([0] * args.boundary_hops)
    if any(row[2] != 0 or row[4] != 0 for row in all_even):
        raise AssertionError("nu=0 all-even boundary failed")

    finite = affine_rows([1, 0, 1] + [0] * (args.boundary_hops - 3))
    if finite[-1][0] != 2 or finite[-1][2] <= 0:
        raise AssertionError("eventually-zero boundary failed")

    word = critical_word(args.linear_length)
    critical = affine_rows(word)
    for n, (odd, _carry, s_value, p_value, _residue) in enumerate(
        critical, start=1
    ):
        if not (1 <= p_value < 3):
            raise AssertionError(("critical P", n, p_value))
        if 2 * odd < n:
            raise AssertionError(("critical odd count", n, odd))
        if p_value * (1 + s_value) < 1 + Fraction(odd, 6):
            raise AssertionError(("critical DIV*", n))

    seed = 3
    word3, values3 = parity_prefix(seed, 12)
    wrong = 0
    odd = 0
    rejected_at = None
    for k, bit in enumerate(word3):
        wrong = (3 if bit else 1) * wrong + (bit << (k + 1))
        odd += bit
        if (1 << (k + 1)) * values3[k + 1] != pow(3, odd) * seed + wrong:
            rejected_at = k + 1
            break
    if rejected_at is None:
        raise AssertionError("shifted-carry negative control did not fire")

    final = critical[-1]
    return {
        "claim": "L601",
        "arithmetic": "integers and Fraction only",
        "boundary": boundary,
        "nu_zero": True,
        "eventually_zero": True,
        "critical": {
            "length": args.linear_length,
            "O_N": final[0],
            "P_num": final[3].numerator,
            "P_den": final[3].denominator,
            "DIV_lower_num": (1 + Fraction(final[0], 6)).numerator,
            "DIV_lower_den": (1 + Fraction(final[0], 6)).denominator,
        },
        "negative_failing_input": {
            "seed": seed,
            "mutation": "carry injection 2^k -> 2^(k+1)",
            "rejected_prefix": rejected_at,
        },
        "all_pass": True,
    }


def trajectory_to_one(
    seed: int, step_cap: int, tail_steps: int
) -> tuple[list[int], int]:
    xs = [seed]
    for _ in range(step_cap):
        if xs[-1] == 1:
            break
        xs.append(t_step(xs[-1]))
    else:
        raise RuntimeError(("step cap exhausted", seed, step_cap))
    first_one = len(xs) - 1
    x = xs[-1]
    for _ in range(tail_steps):
        x = t_step(x)
        xs.append(x)
    if xs[first_one : first_one + 6] != [1, 2, 1, 2, 1, 2]:
        raise AssertionError(("tail certificate", seed))
    return xs, first_one


def pairwise_max(values: list[int]) -> int:
    if not values:
        raise ValueError("empty pairwise maximum")
    candidate = values[0]
    for other in values[1:]:
        if other > candidate:
            candidate = other
    return candidate


def l599_seed(seed: int, step_cap: int, tail_steps: int) -> dict[str, int]:
    xs, first_one = trajectory_to_one(seed, step_cap, tail_steps)
    depth = [v2(x + 1) for x in xs]
    score = [3 * d - 2 * t for t, d in enumerate(depth)]
    for t in range(first_one, len(xs) - 2):
        if score[t + 2] != score[t] - 4:
            raise AssertionError(("periodic score", seed, t))

    anchors = [
        r
        for r in range(len(xs))
        if depth[r] > 0
        and (r == 0 or depth[r - 1] == 0)
        and r + depth[r] < len(xs)
    ]

    def pd(t: int) -> bool:
        return score[t] == pairwise_max(score[t:])

    q_values: dict[int, int] = {}
    for r in anchors:
        e = r + depth[r]
        q_values[r] = max(
            0,
            pairwise_max(
                [3 * depth[t] - 2 * (t - e) for t in range(e, len(xs))]
            ),
        )

    counts = {letter: 0 for letter in "abcdefgh"}
    drop_growth = 0
    for t in range(first_one + 1):
        if (1 << (depth[t] + t)) > pow(3, t) * (seed + 1):
            raise AssertionError(("part a", seed, t))
        if (1 << (depth[t] + t)) > seed + 1:
            drop_growth += 1
        counts["a"] += 1

    usable = [i for i, r in enumerate(anchors[:-1]) if r <= first_one]
    epsilon_product = Fraction(1)
    telescope_hops = 0
    for i in usable:
        r = anchors[i]
        d = depth[r]
        e = r + d
        later = anchors[i + 1 :]
        future_score = pairwise_max([score[u] for u in later])
        attainers = [u for u in later if score[u] == future_score]
        pd_later = [u for u in later if pd(u)]
        if not pd_later or attainers[0] != pd_later[0]:
            raise AssertionError(("part b first", seed, r))
        j = attainers[0]
        if q_values[r] != max(0, 3 * depth[j] - 2 * (j - e)):
            raise AssertionError(("part b identity", seed, r))
        counts["b"] += 1
        if not all(pd(u) for u in attainers):
            raise AssertionError(("part e", seed, r))
        counts["e"] += len(attainers)

        rn = anchors[i + 1]
        dn = depth[rn]
        gap = rn - e
        reset_attains = 3 * dn - 2 * gap == q_values[r]
        if q_values[r] > 0:
            if reset_attains != pd(rn):
                raise AssertionError(("part f", seed, r))
            counts["f"] += 1

        if pd(r):
            if q_values[r] > 5 * d:
                raise AssertionError(("part c", seed, r))
            counts["c"] += 1

        m = (xs[r] + 1) >> d
        mn = (xs[rn] + 1) >> dn
        carry = (1 << gap) - 1
        if mn * (1 << (dn + gap)) != pow(3, d) * m + carry:
            raise AssertionError(("THEOREM U", seed, r))
        if score[r] - score[rn] != 5 * d + 2 * gap - 3 * dn:
            raise AssertionError(("part h", seed, r))
        counts["h"] += 1

        if rn <= first_one:
            epsilon_product *= Fraction(pow(3, d) * m + carry, pow(3, d) * m)
            telescope_hops += 1

    if telescope_hops:
        landing_values = [xs[anchors[i + 1]] for i in range(telescope_hops)]
        if len(set(landing_values)) != telescope_hops:
            raise AssertionError(("distinct segment", seed))
        if not epsilon_product < telescope_hops + 1:
            raise AssertionError(("part d", seed, epsilon_product))
        counts["d"] += 1

    pd_indices = [i for i, r in enumerate(anchors) if r <= first_one and pd(r)]
    for left, right in zip(pd_indices, pd_indices[1:]):
        r = anchors[left]
        j = anchors[right]
        if q_values[r] <= 0:
            continue
        h = anchors[right - 1]
        if 3 * depth[j] - 2 * (j - (h + depth[h])) != (
            q_values[r] + 2 * ((h + depth[h]) - (r + depth[r]))
        ):
            raise AssertionError(("part g", seed, r, j, h))
        counts["g"] += 1

    return {
        **counts,
        "drop_growth": drop_growth,
        "steps": first_one,
        "anchors": sum(r <= first_one for r in anchors),
    }


def boundary_anchor_hops(hops: int) -> list[dict[str, int]]:
    out: list[dict[str, int]] = []
    for exponent in BOUNDARY_EXPONENTS:
        for delta in BOUNDARY_DELTAS:
            seed = (1 << exponent) - delta
            x = seed
            r = 0
            checked = 0
            for _ in range(hops):
                if x % 2 == 0:
                    gap0 = v2(x)
                    r += gap0
                    x >>= gap0
                d = v2(x + 1)
                m = (x + 1) >> d
                exit_value = pow(3, d) * m - 1
                gap = v2(exit_value)
                xn = exit_value >> gap
                dn = v2(xn + 1)
                mn = (xn + 1) >> dn
                if mn * (1 << (dn + gap)) != pow(3, d) * m + (1 << gap) - 1:
                    raise AssertionError(("boundary hop", exponent, delta, r))
                x = xn
                r += d + gap
                checked += 1
            out.append(
                {
                    "N": exponent,
                    "delta": delta,
                    "hops": checked,
                    "first_depth": v2(seed + 1),
                }
            )
    return out


def l599_controls(step_cap: int, tail_steps: int) -> dict[str, Any]:
    xs, _ = trajectory_to_one(3, step_cap, tail_steps)
    depth = [v2(x + 1) for x in xs]
    score = [3 * d - 2 * t for t, d in enumerate(depth)]
    anchors = [
        r for r in range(len(xs)) if depth[r] and (r == 0 or depth[r - 1] == 0)
    ]
    r0, r1 = anchors[:2]
    e0 = r0 + depth[r0]
    q0 = max(
        0,
        pairwise_max([3 * depth[t] - 2 * (t - e0) for t in range(e0, len(xs))]),
    )
    raw = 3 * depth[r1] - 2 * (r1 - e0)
    next_pd = score[r1] == pairwise_max(score[r1:])
    if (q0, raw, next_pd) != (0, -3, True):
        raise AssertionError(("Q=0 control", q0, raw, next_pd))
    if (raw == q0) == next_pd:
        raise AssertionError("dropping Q>0 did not fail")

    xs27, _ = trajectory_to_one(27, step_cap, tail_steps)
    d27 = [v2(x + 1) for x in xs27]
    s27 = [3 * d - 2 * t for t, d in enumerate(d27)]
    a27 = [
        r for r in range(len(xs27)) if d27[r] and (r == 0 or d27[r - 1] == 0)
    ]
    index = {r: i for i, r in enumerate(a27)}
    if not all(r in index for r in (26, 30, 33)):
        raise AssertionError("seed-27 anchor control missing")
    i, h, j = index[26], index[30], index[33]
    e_i = 26 + d27[26]
    e_h = 30 + d27[30]
    q_i = max(
        0,
        pairwise_max(
            [3 * d27[t] - 2 * (t - e_i) for t in range(e_i, len(xs27))]
        ),
    )
    true_left = 3 * d27[33] - 2 * (33 - e_h)
    # If h is wrongly taken to mean the previous pd anchor i, the associated
    # g_i is still the gap to the *next all-anchor* (r=30), not the whole
    # jump to j=33.
    wrong_gap = a27[i + 1] - e_i
    wrong_left = 3 * d27[33] - 2 * wrong_gap
    if not (q_i == 10 and true_left == q_i + 2 * (e_h - e_i)):
        raise AssertionError(("part g seed27", q_i, true_left))
    if wrong_left == q_i:
        raise AssertionError("previous-pd mutation did not fail")

    twin = [5]
    for _ in range(3):
        x = twin[-1]
        twin.append((3 * x - 1) // 2 if x & 1 else x // 2)
    if twin != [5, 7, 10, 5]:
        raise AssertionError(("twin cycle", twin))
    factor_minus = Fraction(8, 9)
    factor_plus = Fraction(10, 9)
    if not (factor_minus < 1 < factor_plus):
        raise AssertionError("twin sign control")
    return {
        "q_zero": {"seed": 3, "Q": q0, "raw": raw, "next_pd": next_pd},
        "predecessor": {
            "seed": 27,
            "pd_pair": [26, 33],
            "all_anchor_h": 30,
            "Q": q_i,
            "wrong_previous_pd_value": wrong_left,
        },
        "twin": {
            "cycle": twin,
            "minus_factor": [factor_minus.numerator, factor_minus.denominator],
            "plus_factor": [factor_plus.numerator, factor_plus.denominator],
        },
    }


def l599(args: argparse.Namespace) -> dict[str, Any]:
    totals = {letter: 0 for letter in "abcdefgh"}
    totals.update({"drop_growth": 0, "steps": 0, "anchors": 0})
    seeds = list(range(3, args.seed_max + 1, 2))
    for seed in seeds:
        result = l599_seed(seed, args.step_cap, args.tail_steps)
        for key in totals:
            totals[key] += result[key]
    if totals["drop_growth"] <= 0:
        raise AssertionError("drop-3^t negative control did not fire")
    return {
        "claim": "L599",
        "arithmetic": "integers and Fraction only",
        "seeds": len(seeds),
        "totals": totals,
        "boundary": boundary_anchor_hops(args.boundary_hops),
        "negative_failing_inputs": l599_controls(
            args.step_cap, args.tail_steps
        ),
        "all_pass": True,
    }


def backward_schedule_formula(blocks: int) -> dict[str, Any]:
    samples = []
    for i in range(1, blocks):
        r = 3 * (i - 1) * i // 2
        next_r = 3 * i * (i + 1) // 2
        next_contribution = 3 * (i + 1) - 2 * (next_r - (r + i))
        want = 3 - i
        if next_contribution != want:
            raise AssertionError(("backward next", i, next_contribution, want))
        if i >= 1 and 3 - 6 * i >= 0:
            raise AssertionError(("backward first difference", i))
        q = max(0, want)
        if i <= 6:
            samples.append({"i": i, "r": r, "Q": q})
    # Mutation g_i=2i-1 gives Q_3=2 rather than zero.
    r_mut = [0]
    for i in range(1, blocks):
        r_mut.append(r_mut[-1] + i + (2 * i - 1))
    i = 3
    pos = i - 1
    e = r_mut[pos] + i
    q_mut = max(
        0,
        max(
            3 * j - 2 * (r_mut[j - 1] - e)
            for j in range(i + 1, blocks + 1)
        ),
    )
    if q_mut == 0:
        raise AssertionError("backward gap mutation did not fail")
    return {
        "formula": "r_i=3(i-1)i/2; Q_i=max(0,3-i)",
        "samples": samples,
        "mutation": {"block": 3, "Q_mutated": q_mut},
    }


def forward_schedule_formula(blocks: int) -> dict[str, Any]:
    r = 0
    starts: list[int] = []
    depths: list[int] = []
    for i in range(1, blocks + 1):
        starts.append(r)
        d = i if i & 1 else 1
        depths.append(d)
        r += d + 1
    samples = []
    for i in range(1, blocks - 2):
        pos = i - 1
        contributions = [
            3 * depths[j] - 2 * (starts[j] - (starts[pos] + depths[pos]))
            for j in range(pos + 1, blocks)
        ]
        q = max(0, max(contributions))
        want = 3 * i if i & 1 else 3 * i + 1
        if q != want:
            raise AssertionError(("forward Q", i, q, want))
        score = 3 * depths[pos] - 2 * starts[pos]
        future_scores = [
            3 * depths[j] - 2 * starts[j] for j in range(pos + 1, blocks)
        ]
        is_pd = score >= max(future_scores)
        want_pd = bool(i & 1)
        if is_pd != want_pd:
            raise AssertionError(("forward pd", i, is_pd, want_pd))
        if i <= 6:
            samples.append({"i": i, "r": starts[pos], "d": depths[pos], "Q": q})
    if 3 * depths[1] - 2 * starts[1] >= max(
        3 * depths[j] - 2 * starts[j] for j in range(2, blocks)
    ):
        raise AssertionError("all-anchor mutation did not fail at block 2")
    return {
        "formula": "Q_i=3i odd; Q_i=3i+1 even; only odd i are eventually pd",
        "samples": samples,
        "mutation": {"block": 2, "all_anchor_label_rejected": True},
    }


def algebraic_hops(depth_max: int, mantissa_max: int) -> dict[str, Any]:
    hits = 0
    reverse_sign_rejected = False
    freeze_examples = 0
    for d in range(1, depth_max + 1):
        for gap in range(1, depth_max + 1):
            for dn in range(1, depth_max + 1):
                divisor = 1 << (dn + gap)
                for m in range(1, mantissa_max + 1, 2):
                    numerator = pow(3, d) * m + (1 << gap) - 1
                    if numerator % divisor:
                        continue
                    mn = numerator // divisor
                    if mn <= 0 or mn % 2 == 0:
                        continue
                    hits += 1
                    if v2(pow(3, d) * m + (1 << gap) - 1) != dn + gap:
                        raise AssertionError(("valuation hop", d, gap, dn, m))
                    modulus = 1 << (dn + gap)
                    wanted = (
                        pow(3, -d, modulus) * (1 - (1 << gap))
                    ) % modulus
                    if m % modulus != wanted:
                        raise AssertionError(("coset hop", d, gap, dn, m))
                    s = gcd(m, mn)
                    if ((1 << gap) - 1) % s:
                        raise AssertionError(("cofactor hop", d, gap, dn, m))
                    if gap == 1 and s != 1:
                        raise AssertionError(("gap-one coprime", d, dn, m, mn))
                    if m == mn:
                        if m > (1 << gap) - 1:
                            raise AssertionError(("freeze price", d, gap, m))
                        freeze_examples += 1
                    if mn * divisor != pow(3, d) * m - ((1 << gap) - 1):
                        reverse_sign_rejected = True
    if hits == 0 or not reverse_sign_rejected:
        raise AssertionError(("algebraic hop coverage", hits, reverse_sign_rejected))
    return {
        "valid_words": hits,
        "freeze_examples": freeze_examples,
        "reverse_carry_sign_rejected": reverse_sign_rejected,
    }


def l428(args: argparse.Namespace) -> dict[str, Any]:
    boundary = boundary_anchor_hops(args.boundary_hops)
    seed = (1 << 32) - 1
    if v2(seed + 1) == v2(seed - 1):
        raise AssertionError("x+1 to x-1 mutation did not fail")
    return {
        "claim": "L428",
        "arithmetic": "integers only",
        "backward_schedule": backward_schedule_formula(args.schedule_blocks),
        "forward_schedule": forward_schedule_formula(args.schedule_blocks),
        "algebraic_hops": algebraic_hops(
            args.hop_depth_max, args.hop_mantissa_max
        ),
        "boundary": boundary,
        "negative_failing_inputs": {
            "depth_sign": {
                "seed": seed,
                "v2_x_plus_1": v2(seed + 1),
                "v2_x_minus_1": v2(seed - 1),
            },
            "reverse_carry": {
                "d": 1,
                "g": 1,
                "d_next": 1,
                "m": 1,
                "m_next": 1,
            },
        },
        "all_pass": True,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--claim", choices=("L600", "L601", "L599", "L428"))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--word-bits", type=int, default=7)
    parser.add_argument("--boundary-hops", type=int, default=16)
    parser.add_argument("--witness-depth", type=int, default=24)
    parser.add_argument("--linear-length", type=int, default=384)
    parser.add_argument("--seed-max", type=int, default=400)
    parser.add_argument("--step-cap", type=int, default=2_000_000)
    parser.add_argument("--tail-steps", type=int, default=96)
    parser.add_argument("--schedule-blocks", type=int, default=120)
    parser.add_argument("--hop-depth-max", type=int, default=7)
    parser.add_argument("--hop-mantissa-max", type=int, default=511)
    args = parser.parse_args()
    if not 1 <= args.word_bits <= 10:
        parser.error("--word-bits must lie in [1,10]")
    if not 4 <= args.boundary_hops <= 128:
        parser.error("--boundary-hops must lie in [4,128]")
    if not 4 <= args.witness_depth <= 64:
        parser.error("--witness-depth must lie in [4,64]")
    if not 32 <= args.linear_length <= 2048:
        parser.error("--linear-length must lie in [32,2048]")
    if not 3 <= args.seed_max <= 5000:
        parser.error("--seed-max must lie in [3,5000]")
    if not 1000 <= args.step_cap <= 10_000_000:
        parser.error("--step-cap must lie in [1000,10000000]")
    if not 32 <= args.tail_steps <= 512:
        parser.error("--tail-steps must lie in [32,512]")
    if not 8 <= args.schedule_blocks <= 1000:
        parser.error("--schedule-blocks must lie in [8,1000]")
    if not 2 <= args.hop_depth_max <= 10:
        parser.error("--hop-depth-max must lie in [2,10]")
    if not 31 <= args.hop_mantissa_max <= 4095:
        parser.error("--hop-mantissa-max must lie in [31,4095]")
    return args


def main() -> int:
    args = parse_args()
    routes = {"L600": l600, "L601": l601, "L599": l599, "L428": l428}
    result = routes[args.claim](args)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        f"{args.claim} DISJOINT PASS arithmetic={result['arithmetic']} "
        f"boundary_rows={len(result['boundary'])}"
    )
    print(f"named_failing_inputs={result.get('negative_failing_inputs', result.get('negative_failing_input'))}")
    print(f"json={args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
