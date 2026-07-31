#!/usr/bin/env python3
"""Independent attack on theorem (D), including conditional-vacuity cases."""

from __future__ import annotations

import argparse
from itertools import product

from exact_common import (
    activation,
    cond3_fails,
    convergents,
    determinant_data,
    g_holds,
    independently_certified_digits,
    w_holds,
)


def abstract_bookkeeping(use_minimum: bool, drop_cp: bool) -> int:
    """Exhaust nested A >= G >= W >= C set systems on four positions."""

    checked = 0
    for states in product(range(5), repeat=4):
        # 0: outside A, 1: A\\G, 2: G\\W, 3: W\\C, 4: C.
        active = {i for i, state in enumerate(states) if state >= 1}
        good = {i for i, state in enumerate(states) if state >= 2}
        window = {i for i, state in enumerate(states) if state >= 3}
        coprime = {i for i, state in enumerate(states) if state >= 4}
        # G is upward-monotone only along active positions.
        if any(
            i in good and k in active and k > i and k not in good
            for i in range(4)
            for k in range(4)
        ):
            continue
        extremal = (min(active) if use_minimum else max(active)) if active else None
        hr = extremal is not None and extremal in good
        wr = (not hr) or bool(window)
        cp = True if drop_cp else ((not window) or bool(coprime))
        if (hr and wr and cp) != bool(coprime):
            raise AssertionError(
                "conditional bookkeeping diverges: "
                f"A={active} G={good} W={window} C={coprime}"
            )
        if (hr and wr) != bool(window):
            raise AssertionError(
                f"DE_b bookkeeping diverges: A={active} G={good} W={window}"
            )
        checked += 1
    return checked


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mutate-max-to-min", action="store_true")
    parser.add_argument("--mutate-drop-cp", action="store_true")
    args = parser.parse_args()

    abstract_cases = abstract_bookkeeping(
        use_minimum=args.mutate_max_to_min,
        drop_cp=args.mutate_drop_cp,
    )
    digits, _ = independently_certified_digits()
    p, q = convergents(digits)

    monotonic_pairs = 0
    levels = 0
    finite_coprime = True
    cond3_count = 0
    for j in range(8, 118):
        active = [r for r in range(3, j - 1) if activation(p, r) >= 0]
        good = [r for r in active if g_holds(q, r, j)]
        for r in good:
            for s in active:
                if s > r:
                    monotonic_pairs += 1
                    if not g_holds(q, s, j):
                        raise AssertionError(f"G monotonicity fails at {(r, s, j)}")
        extremal = (
            min(active) if args.mutate_max_to_min else max(active)
        ) if active else None
        hr = extremal is not None and g_holds(q, extremal, j)
        if hr != bool(good):
            raise AssertionError(f"HR/extremal-G equivalence fails at j={j}")

        window = [r for r in good if w_holds(p, q, r, j)]
        # A single independently recomputed witness decides nonemptiness.  Do
        # not materialize H_d for remote depths with astronomical d.
        coprime = []
        for r in reversed(window):
            determinant = abs(p[r] * q[j] - p[j] * q[r])
            if determinant > 5000:
                continue
            if determinant_data(p, q, r, j)[2] == 1:
                coprime.append(r)
                break
        wr = (not hr) or bool(window)
        cp = True if args.mutate_drop_cp else ((not window) or bool(coprime))
        if (hr and wr and cp) != bool(coprime):
            raise AssertionError(f"theorem (D) fails at j={j}")
        if (hr and wr) != bool(window):
            raise AssertionError(f"DE_b two-clause equivalence fails at j={j}")
        finite_coprime &= bool(coprime)
        cond3_count += int(cond3_fails(q, j))
        levels += 1

    if not finite_coprime or levels != 110 or cond3_count != 68:
        raise AssertionError(
            f"finite premise moved: levels={levels} all_C={finite_coprime} "
            f"cond3={cond3_count}"
        )

    # After all levels 8..117 are certified, both possible truth values of the
    # infinite tail make DE_sel(8) and D(118) agree.
    for tail in (False, True):
        de_sel_8 = finite_coprime and tail
        demand_118 = tail
        if de_sel_8 != demand_118:
            raise AssertionError("post-certificate quantifier split is invalid")

    print(
        "PASS theorem_D "
        f"abstract_nested_cases={abstract_cases} levels={levels} "
        f"G_monotonic_pairs={monotonic_pairs}"
    )
    print("PASS DE_b_drop_CP_equivalence levels=110")
    print("PASS post_certificate DE_sel_8_iff_D_118 tail_truth_values=2")


if __name__ == "__main__":
    main()
