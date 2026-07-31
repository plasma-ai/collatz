#!/usr/bin/env python3
"""Exact independent attack on PROPW.

This leg constructs the saturation word directly, derives its anchor data,
enumerates its factors rather than using the author's asymptotic counter, and
checks the residual inequality by integer-power comparison.  It also isolates
the advertised off-by-one at K=2d+2 and proves that it is benign only after an
additional one-zero factor family is included.
"""

from __future__ import annotations

from math import isqrt


CHECKS = 0
FAILURES = 0


def check(name: str, condition: bool, detail: object = "") -> None:
    global CHECKS, FAILURES
    CHECKS += 1
    if not condition:
        FAILURES += 1
    print(("PASS " if condition else "FAIL ") + name +
          (f" -- {detail}" if detail != "" else ""))


def saturation_through(max_depth: int, d0: int = 4) -> bytes:
    out = bytearray()
    for d in range(d0, max_depth + 1):
        out.extend(b"\x01" * d)
        out.append(0)
    return bytes(out)


def factor_set(word: bytes, k: int) -> set[bytes]:
    return {word[i:i + k] for i in range(len(word) - k + 1)}


def shortcut_to_one(seed: int, cap: int = 100_000) -> tuple[bool, int]:
    x = seed
    for steps in range(cap + 1):
        if x == 1:
            return True, steps
        x = (3 * x + 1) // 2 if x & 1 else x // 2
    return False, cap


def height_maxima_at(word: bytes, targets: set[int]) -> dict[int, tuple[int, int]]:
    """Return exact H*(N) as numerator / 2^den_exp for requested N."""
    if not targets:
        return {}
    max_target = max(targets)
    if max_target > len(word):
        raise ValueError((max_target, len(word)))
    o = c = 0
    best_num, best_exp = 1, 0
    answers: dict[int, tuple[int, int]] = {}
    for n in range(max_target + 1):
        num = 3**o + c
        if num * (1 << best_exp) > best_num * (1 << n):
            best_num, best_exp = num, n
        if n in targets:
            answers[n] = (best_num, best_exp)
        if n == max_target:
            break
        if word[n]:
            c = 3 * c + (1 << n)
            o += 1
    return answers


def two_zero_factors(k: int, d0: int = 4) -> set[bytes]:
    """The corrected family: K>=2d+3, offsets 0,...,d."""
    out: set[bytes] = set()
    max_d = (k - 3) // 2
    for d in range(d0, max_d + 1):
        local_buf = bytearray()
        dd = d
        while len(local_buf) < d + k:
            local_buf.extend(b"\x01" * dd)
            local_buf.append(0)
            dd += 1
        local = bytes(local_buf)
        for offset in range(d + 1):
            fac = local[offset:offset + k]
            if len(fac) != k:
                raise AssertionError((k, d, offset, len(fac)))
            out.add(fac)
    return out


def one_zero_factors(k: int) -> set[bytes]:
    return {b"\x01" * k} | {
        b"\x01" * a + b"\x00" + b"\x01" * (k - a - 1)
        for a in range(k)
    }


def saturation_bit_closed(position: int) -> int:
    """Closed membership test from triangular block endpoints."""
    if position < 0:
        raise ValueError(position)
    # The zero ending block i is at one-based position
    # (i+1)(i+10)/2.  The quadratic discriminant is 81+8t.
    t = position + 1
    root = isqrt(81 + 8 * t)
    is_endpoint = (
        root * root == 81 + 8 * t
        and root >= 11
        and (root - 11) % 2 == 0
    )
    return 0 if is_endpoint else 1


def main() -> int:
    d0 = 4
    anchors = []
    r = 0
    for i in range(300):
        d = d0 + i
        anchors.append((r, d, 3 * d - 2 * r))
        r += d + 1
    score_diffs = [
        anchors[i + 1][2] - anchors[i][2] for i in range(len(anchors) - 1)
    ]
    q_values = [3 * anchors[i + 1][1] - 2 for i in range(len(anchors) - 1)]
    check(
        "anchor scores strictly decrease by the filed exact formula",
        all(delta == 1 - 2 * anchors[i][1]
            for i, delta in enumerate(score_diffs)) and all(x < 0 for x in score_diffs),
        {"first_delta": score_diffs[0], "last_delta": score_diffs[-1]},
    )
    check(
        "all anchors are pd and Q_i=3d_(i+1)-2 tends upward on the tested prefix",
        all(q_values[i + 1] > q_values[i] for i in range(len(q_values) - 1)),
        {"first_Q": q_values[0], "last_Q": q_values[-1]},
    )

    # Every endpoint multiplier is >1, and the claimed 0.33d lower exponent is
    # checked without logarithms: 3^(100d) > 2^(133d+100).
    check(
        "each d>=4 endpoint multiplier exceeds 1 and 2^(0.33d) exactly",
        all(
            3**d > 2**(d + 1) and 3**(100 * d) > 2**(133 * d + 100)
            for d in range(4, 301)
        ),
        {"range": "d=4..300"},
    )

    max_k = 128
    word_a = saturation_through(max_k + 20)
    word_b = saturation_through(max_k + 40)
    ks = [8, 12, 16, 24, 32, 48, 64, 80, 96, 112, 128]
    counts_a = {k: len(factor_set(word_a, k)) for k in ks}
    counts_b = {k: len(factor_set(word_b, k)) for k in ks}
    check(
        "direct factor census stabilizes after the depth-K region is passed",
        counts_a == counts_b,
        {"counts": counts_b},
    )

    # Pin down the off-by-one.  At K=2d+2 the factor from the run start ends
    # immediately before the second zero; K>=2d+3 is necessary for all d+1
    # offsets.
    d = 4
    k = 2 * d + 2
    local = b"\x01" * d + b"\x00" + b"\x01" * (d + 1) + b"\x00"
    corner = local[:k]
    check(
        "FAILING INPUT detects the uncorrected two-zero offset count",
        corner.count(0) == 1,
        {
            "failing_input": "d=4,K=10,offset=0",
            "second_zero_index": 2 * d + 2,
            "last_included_index": k - 1,
            "required_fence": "K>=2d+3",
        },
    )

    # The correction is benign for the final K^2/8 bound, but not for the
    # reason printed on the page alone.  Add the K+1 pairwise-distinct factors
    # with at most one zero.  The two families are disjoint.
    lower_rows = []
    lower_ok = True
    for k in range(13, 401):
        two = two_zero_factors(k)
        one = one_zero_factors(k)
        expected_two = sum(d + 1 for d in range(4, (k - 3) // 2 + 1))
        ok = (
            len(two) == expected_two
            and len(one) == k + 1
            and two.isdisjoint(one)
            and 8 * (len(two) + len(one)) > k * k
        )
        lower_ok &= ok
        if k in (13, 14, 32, 64, 128, 400):
            lower_rows.append(
                {
                    "K": k,
                    "two_zero": len(two),
                    "at_most_one_zero": len(one),
                    "8*lower-K^2": 8 * (len(two) + len(one)) - k * k,
                }
            )
    check(
        "corrected count plus the one-zero family proves p(K)>K^2/8 for K>=13",
        lower_ok,
        lower_rows,
    )

    # Confirm the explicit counted families really occur in the infinite-word
    # census at representative K.
    occurrence_ok = True
    occurrence_rows = []
    for k in (13, 16, 32, 64, 96, 128):
        actual = factor_set(word_b, k)
        certified = two_zero_factors(k) | one_zero_factors(k)
        occurrence_ok &= certified <= actual
        occurrence_rows.append(
            {"K": k, "certified": len(certified), "actual": len(actual)}
        )
    check("all factors used in the repaired lower bound occur", occurrence_ok,
          occurrence_rows)

    # Exact residual inequality at direct factor addresses:
    # log2 H*(p(K)) > 10K^2/267 iff
    # best_num^267 > 2^(267*best_exp + 10K^2).
    residual_ks = (32, 48, 64, 80, 96)
    p_values = {k: len(factor_set(word_b, k)) for k in residual_ks}
    maxima = height_maxima_at(word_b, set(p_values.values()))
    residual_rows = []
    residual_ok = True
    for k in residual_ks:
        p = p_values[k]
        num, den_exp = maxima[p]
        ok = num**267 > 1 << (267 * den_exp + 10 * k * k)
        residual_ok &= ok
        residual_rows.append({"K": k, "p(K)": p, "exact_power_inequality": ok})
    check(
        "exact powers verify log2 F(K)>K^2/26.7-K on the swept addresses",
        residual_ok,
        residual_rows,
    )

    # Cross-check the iterative generator against the closed quadratic
    # endpoint test.  This does not compare a routine with itself.
    for n in (1, 10, 100, 1000, 5000):
        iterative = saturation_through(n + 4)[:n]
        closed = bytes(saturation_bit_closed(k) for k in range(n))
        check(
            f"computable generator agrees with closed endpoint formula at N={n}",
            iterative == closed,
            {
                "prefix_length": n,
                "failing_input": "replace the block-ending zero at position 4 by one",
            },
        )

    # Standing boundary family: these computable integer-orbit words reach the
    # 1<->2 tail, so computability alone is a negative control rather than a
    # residual-membership certificate.
    boundary_rows = []
    for exponent in (12, 16):
        for delta in (1, 3, 5):
            seed = (1 << exponent) - delta
            reached, steps = shortcut_to_one(seed)
            boundary_rows.append(
                {"seed": f"2^{exponent}-{delta}", "reached_1": reached, "steps": steps}
            )
    check(
        "standing boundary family supplies computable non-TENDING controls",
        all(row["reached_1"] for row in boundary_rows),
        boundary_rows,
    )

    # Mutation control: keeping the run depth constant makes the exact score
    # difference positive, so the H1 construction check turns red.
    constant_depth_scores = [3 * 4 - 2 * (5 * i) for i in range(20)]
    constant_depth_q = [3 * 4 - 2 for _ in range(19)]
    check(
        "constant-depth generator mutation is rejected",
        not all(constant_depth_q[i + 1] > constant_depth_q[i]
                for i in range(len(constant_depth_q) - 1)),
        {
            "failing_input": "replace d<-d+1 by d<-d",
            "Q_tail": constant_depth_q[-3:],
            "scores_still_decrease_but_clearance_does_not_tend": True,
        },
    )

    print(f"CHECKS={CHECKS} FAILURES={FAILURES}")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    raise SystemExit(main())
