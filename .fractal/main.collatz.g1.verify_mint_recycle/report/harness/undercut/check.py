#!/usr/bin/env python3
"""Exact, direct-predicate audit of the UNDERCUT clause-(D) scope and tight case.

This checker deliberately does not import the author's orbit classes.  It
evaluates every future-score and every suffix-minimum predicate directly on
the finite pre-1 orbit, then uses an exact tail bound for the 1,2 cycle.
"""

from __future__ import annotations

import argparse


def v2(n: int) -> int:
    assert n > 0
    return (n & -n).bit_length() - 1


def shortcut(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit_to_one(seed: int, cap: int = 100_000) -> list[int]:
    xs = [seed]
    while xs[-1] != 1:
        if len(xs) >= cap:
            raise RuntimeError(f"seed {seed} exceeded the explicit cap {cap}")
        xs.append(shortcut(xs[-1]))
    return xs


def direct_witness(negative_control: str | None) -> dict[str, object]:
    seed = 447
    xs = orbit_to_one(seed)
    a = [v2(x + 1) for x in xs]
    score = [3 * a[k] - 2 * k for k in range(len(xs))]

    # The first occurrence of 1 controls the infinite 1,2 tail: subsequent
    # odd-tail scores are lower by four on every return, and intervening even
    # scores are lower still.  Hence direct comparison through this endpoint
    # is comparison with the entire infinite future.
    def is_pd(k: int) -> bool:
        return all(score[k] >= score[j] for j in range(k, len(xs)))

    candidates = [
        k for k, x in enumerate(xs) if x > 1 and (x & 1) and is_pd(k)
    ]
    phi = {k: xs[k] ** 24 * 2 ** (15 * a[k]) for k in candidates}
    peak = max(phi.values())
    K = next(k for k in candidates if phi[k] == peak)
    window = [k for k in candidates if k <= K]
    anchors = [
        k
        for k in window
        if all(phi[k] <= phi[j] for j in window if j >= k)
    ]
    expected_anchors = [4, 9, 15, 23]
    if negative_control == "anchor":
        expected_anchors = [4, 9, 15, 22]
    assert anchors == expected_anchors, (seed, anchors, expected_anchors)

    p = 15
    pprime = anchors[anchors.index(p) + 1]
    h = a[p]
    assert h == 3 and xs[p] == 2423 and K >= p + h - 1

    runs = [
        k for k in range(len(xs)) if a[k] >= 1 and (k == 0 or a[k - 1] == 0)
    ]
    source_run = next(r for r in runs if r <= p < r + a[r])
    D_s = a[source_run]
    e_s = source_run + D_s

    def clearance(e: int) -> int:
        return max(
            [0]
            + [3 * a[j] - 2 * (j - e) for j in range(e + 1, len(xs))]
        )

    Q_s = clearance(e_s)
    future = [
        (3 * a[j] - 2 * (j - p), j)
        for j in range(p + h, len(xs))
        if xs[j] & 1
    ]
    C_p = max(value for value, _ in future)
    kstar = next(j for value, j in future if value == C_p)
    assert (source_run, D_s, e_s, Q_s, C_p, kstar) == (14, 4, 18, 14, 8, 23)
    assert h == (Q_s + 4) // 5 and C_p == Q_s - 2 * h
    assert pprime == kstar

    r_t = kstar
    assert r_t in runs
    D_t = a[r_t]
    e_t = r_t + D_t
    Q_t = clearance(e_t)
    h_t = (Q_t + 4) // 5
    J_t = D_t - h_t
    assert (xs[r_t], D_t, e_t, Q_t, h_t, J_t) == (767, 8, 31, 1, 1, 7)
    assert Q_t > 0 and xs[r_t] >= 13

    # delta_13 = log2((13^24*2^39)/(40^24)) is strictly positive.
    delta_num = 13**24 * 2**39
    delta_den = 40**24
    if negative_control == "delta":
        assert delta_num < delta_den, (delta_num, delta_den)
    else:
        assert delta_num > delta_den, (delta_num, delta_den)

    # Clause (D), read using only the hypotheses repeated locally in (D),
    # would require this comparison.  On the cascade p'=r_t its left ratio
    # is 1, while the right ratio is >1.
    claimed_integer_inequality = (
        phi[r_t] * delta_den**J_t >= phi[pprime] * delta_num**J_t
    )
    assert not claimed_integer_inequality

    # But p' was introduced in (B) as a target satisfying the same deep
    # hypotheses.  This witness fails that inherited K-adequacy condition, so
    # it is an ambiguity witness rather than a counterexample on that reading.
    target_adequate = (
        a[pprime] >= 2
        and xs[pprime] >= 13
        and K >= pprime + a[pprime] - 1
    )
    assert not target_adequate

    # The advertised equality case is outside the stated terrain as well:
    # x_r=13 forces D=v2(14)=1, while Q>0 forces ceil(Q/5)>=1, so J<=0.
    assert v2(13 + 1) == 1
    tight_case_admissible = any(
        1 - ((Q + 4) // 5) == 1 for Q in range(1, 6)
    )
    if negative_control == "tight":
        assert tight_case_admissible
    else:
        assert not tight_case_admissible

    return {
        "seed": seed,
        "orbit_steps_to_1": len(xs) - 1,
        "K": K,
        "anchors": anchors,
        "p": p,
        "pprime": pprime,
        "kstar": kstar,
        "x_rt": xs[r_t],
        "D_t": D_t,
        "Q_t": Q_t,
        "h_t": h_t,
        "J_t": J_t,
        "delta_num": delta_num,
        "delta_den": delta_den,
        "claimed_integer_inequality": claimed_integer_inequality,
        "target_deep_adequate": target_adequate,
        "advertised_tight_case_admissible": tight_case_admissible,
    }


def boundary_step_laws(negative_control: str | None) -> int:
    checked = 0
    for N in (16, 32, 64):
        for c in (1, 3, 5):
            seed = 2**N - c
            x = seed
            for step in range(64):
                xp = shortcut(x)
                if negative_control == "boundary" and (N, c, step) == (16, 3, 0):
                    xp += 1
                if x & 1:
                    assert 2 * (xp + 1) == 3 * (x + 1), (N, c, step, x, xp)
                else:
                    assert 2 * (xp + 1) == x + 2, (N, c, step, x, xp)
                x = xp
                checked += 1
    return checked


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--negative-control", choices=("anchor", "delta", "tight", "boundary")
    )
    args = parser.parse_args()
    record = direct_witness(args.negative_control)
    boundary_checks = boundary_step_laws(args.negative_control)
    print("UNDERCUT TIGHT-CASE AND SCOPE CHECK PASS")
    print(record)
    print(f"boundary step-law checks = {boundary_checks}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
