#!/usr/bin/env python3
"""Subject B: direct integer-side injectivity, sign purity, and calibration.

This leg never uses a 2-adic conjugacy implementation.  It tests the exact
valuation invariant on ordinary integers, including a high-valuation family
well outside the author's bounded-pair regime, and checks the general odd-c
calibration fence by its first sign-class crossing.
"""

from __future__ import annotations

import argparse

from common import CheckFailure, require, sign, step, v2_nonzero


def first_disagreement(u: int, v: int, c: int, cap: int) -> int | None:
    x, y = u, v
    for j in range(cap + 1):
        if (x & 1) != (y & 1):
            return j
        x, y = step(x, c), step(y, c)
    return None


def exhaustive_injectivity(pair_bound: int) -> int:
    checked = 0
    for c in (1, -1):
        for u in range(-pair_bound, pair_bound + 1):
            for v in range(u + 1, pair_bound + 1):
                e = v2_nonzero(v - u)
                d = first_disagreement(u, v, c, e)
                require(
                    d is not None and d <= e,
                    f"injectivity invariant failed c={c}, u={u}, v={v}, E={e}",
                )
                checked += 1
    # A strict inequality is the planted mutation; (0,2) has D=nu_2(2)=1.
    for c in (1, -1):
        e = v2_nonzero(2)
        d = first_disagreement(0, 2, c, e)
        require(d == e, "strict-bound mutation lacks equality witness")
        require(not (d < e), "strict D < nu_2 mutation survived")
    return checked


def structured_high_valuation(max_e: int) -> int:
    checked = 0
    for c in (1, -1):
        for e in range(1, max_e + 1):
            scale = 1 << e
            for u in (-17, 0, 23, scale + 5):
                for t in (-3, -1, 1, 3):
                    v = u + t * scale
                    d = first_disagreement(u, v, c, e)
                    require(
                        d == e,
                        f"deep valuation witness failed c={c}, E={e}, u={u}, t={t}",
                    )
                    checked += 1
    return checked


def sign_purity_symbolic_and_sweep(bound: int) -> int:
    # The four extremal inequalities are the symbolic core.
    for c in (1, -1):
        require(step(2, c) >= 1, "positive even extremum crosses")
        require(step(1, c) >= 1, "positive odd extremum crosses")
        require(step(-2, c) <= -1, "negative even extremum crosses")
        require(step(-1, c) <= -1, "negative odd extremum crosses")
        require(step(0, c) == 0, "zero not fixed")
        for n in range(-bound, bound + 1):
            require(sign(step(n, c)) == sign(n), f"sign purity c={c}, n={n}")
    return 2 * (2 * bound + 1)


def calibration() -> int:
    checked = 0
    for magnitude in (3, 5, 7):
        for c in (magnitude, -magnitude):
            crossings: list[tuple[int, int]] = []
            # Search is explicitly bounded; |n|=1 must already witness.
            for radius in range(1, magnitude + 3):
                for n in (-radius, radius):
                    image = step(n, c)
                    if sign(image) != sign(n):
                        crossings.append((n, image))
                if crossings:
                    break
            require(crossings, f"no calibration crossing for c={c}")
            expected_seed = -1 if c > 0 else 1
            require(
                crossings[0][0] == expected_seed,
                f"first crossing seed wrong for c={c}: {crossings}",
            )
            landing = crossings[0][1]
            if magnitude == 3:
                require(landing == 0, f"|c|=3 did not land on zero: c={c}")
                # Planted false claim: the sign is strictly reversed already.
                require(
                    sign(landing) != -sign(expected_seed),
                    "|c|=3 strict-crossing mutation survived",
                )
            else:
                require(
                    sign(landing) == -sign(expected_seed),
                    f"|c|={magnitude} did not cross strictly: c={c}",
                )
            checked += 1
    return checked


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pair-bound", type=int, required=True)
    parser.add_argument("--structured-max-e", type=int, required=True)
    parser.add_argument("--sign-bound", type=int, required=True)
    args = parser.parse_args()
    require(args.pair_bound >= 1, "pair bound must be positive")
    require(args.structured_max_e >= 1, "valuation bound must be positive")
    require(args.sign_bound >= 2, "sign bound too small")
    try:
        pairs = exhaustive_injectivity(args.pair_bound)
        deep = structured_high_valuation(args.structured_max_e)
        signs = sign_purity_symbolic_and_sweep(args.sign_bound)
        fences = calibration()
    except CheckFailure as exc:
        print(f"SUBJECT_B_INTEGER_STRUCTURE_FAIL {exc}")
        return 1
    print(
        f"SUBJECT_B_INTEGER_COUNTS pairs={pairs} deep={deep} "
        f"sign_points={signs} calibration_cases={fences}"
    )
    print(
        "SUBJECT_B_INTEGER_STRUCTURE_PASS "
        f"pair_box=[-{args.pair_bound},{args.pair_bound}] "
        f"valuation_E={args.structured_max_e}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
