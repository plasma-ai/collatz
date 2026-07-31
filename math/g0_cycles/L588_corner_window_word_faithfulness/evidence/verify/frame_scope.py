#!/usr/bin/env python3
"""Attack L588's frame scopes and the historical unqualified first-descent sentence (the current card carries the x > X_w frame qualifier; this leg preserves the old x = 1 boundary attack as a control)."""

from __future__ import annotations

import argparse


X_WORD = 8_320_000_000_000_000_000_000
WINDOW_MIN = 11_235_001_691_093_021_257_303
X_STAR = 17_233_559_145_553_948_757_361
J_STAR = 137_528_045_312


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 expects a positive integer")
    return (n & -n).bit_length() - 1


def prefix(x: int, steps: int) -> list[tuple[int, int, int, int]]:
    """Return (x_j,c_j,rho_j,3^j) from the literal odd-map recurrence."""
    rows: list[tuple[int, int, int, int]] = []
    y, c, rho, power3 = x, 0, 0, 1
    for _j in range(1, steps + 1):
        old_c = c
        z = 3 * y + 1
        a = v2(z)
        y = z >> a
        c += a
        rho = 3 * rho + (1 << old_c)
        power3 *= 3
        rows.append((y, c, rho, power3))
    return rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--control",
        choices=["nonstrict-descent"],
        help="replace x_j < x by x_j <= x in the attacked consequence",
    )
    args = parser.parse_args()
    failures: list[str] = []

    identity_checks = 0
    ascent_checks = 0
    framed_checks = 0
    word_frame_checks = 0

    samples = list(range(1, 401, 2)) + [
        X_WORD + 1,
        WINDOW_MIN,
        WINDOW_MIN + 2,
        X_STAR,
    ]
    for x in samples:
        running_min = x
        for j, (y, c, rho, power3) in enumerate(prefix(x, 80), start=1):
            if (1 << c) * y != power3 * x + rho:
                failures.append(f"crossing identity failed at x={x},j={j}")
                break
            identity_checks += 1
            if (1 << c) < power3:
                ascent_checks += 1
                if not y > x:
                    failures.append(f"word ascent failed at x={x},j={j}")
                    break
            if running_min > X_WORD:
                framed_checks += 1
                if (y < x) != ((1 << c) > power3):
                    failures.append(f"framed equivalence failed at x={x},j={j}")
                    break
            running_min = min(running_min, y)

    # The word-only sufficient condition is checked independently of the orbit
    # predicate used to formulate it.  If all prior integer inequalities hold,
    # the literal orbit prefix must stay strictly above the chosen floor.
    for x in [WINDOW_MIN, WINDOW_MIN + 2, X_STAR]:
        rows = [(x, 0, 0, 1)] + prefix(x, 40)
        for floor in [1, 1_000, X_WORD]:
            word_ok = True
            actual_min = x
            for i in range(40):
                y_i, c_i, _rho_i, power3_i = rows[i]
                word_ok = word_ok and x * power3_i > floor * (1 << c_i)
                actual_min = min(actual_min, y_i)
                if word_ok:
                    word_frame_checks += 1
                    if not actual_min > floor:
                        failures.append(
                            f"word-frame implication failed at x={x},floor={floor},i={i}"
                        )
                        break

    # Consequence-surface attack against the HISTORICAL unqualified sentence
    # (the current card qualifies the consequence to x > X_w; x = 1 sits
    # outside that frame and this leg documents why the qualifier is needed).
    x = 1
    first_word: int | None = None
    first_integer: int | None = None
    rows = prefix(x, 12)
    for j, (y, c, _rho, power3) in enumerate(rows, start=1):
        if first_word is None and (1 << c) > power3:
            first_word = j
        integer_descent = y <= x if args.control == "nonstrict-descent" else y < x
        if first_integer is None and integer_descent:
            first_integer = j

    exact_fixed_orbit = all(y == 1 for y, _c, _rho, _p3 in rows)
    counterexample = (
        exact_fixed_orbit
        and first_word == 1
        and first_word < J_STAR
        and first_integer is None
    )
    if not counterexample:
        failures.append("the exact x=1 strict-descent counterexample disappeared")

    # Scope control: the known x=165 disagreement is below the frame and hence
    # does not attack clause (ii) or clause (iv)'s corner window.
    row165 = prefix(165, 17)[-1]
    y17, c17, _rho17, power317 = row165
    if not (165 < X_WORD and y17 == 167 and c17 == 27 and (1 << c17) > power317):
        failures.append("the below-floor x=165 scope witness was not reproduced")

    print(f"CONTROL={args.control or 'none'}")
    print(
        "X1_WITNESS="
        f"x=1 first_word={first_word} first_strict_integer={first_integer} "
        f"fixed_orbit={exact_fixed_orbit}"
    )
    print(
        "SCOPE_COUNTS="
        f"identity={identity_checks} ascent={ascent_checks} "
        f"framed={framed_checks} word_frame={word_frame_checks}"
    )
    print(f"X165_SCOPE=x17={y17} c17={c17} below_floor={165 < X_WORD}")
    print(f"FAILURES={len(failures)}")
    for failure in failures:
        print(f"FAIL={failure}")
    print(f"VERDICT={'PASS' if not failures else 'FAIL'}")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
