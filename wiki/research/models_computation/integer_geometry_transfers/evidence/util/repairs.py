"""Test repairs of the two original mechanisms, not additional routes."""

from fractions import Fraction as F
from itertools import product
from .folding import (
    block_periodic,
    classify,
    decode_cycle,
    eval_on_integer,
    mask,
    mod,
    orbit,
    parity,
    step,
    terminal_indices,
    transform,
)


def collect():
    out = {}
    folds = []
    for k in range(2, 22):
        n = 1 if k % 2 == 0 else 4 if k % 4 == 3 else 8
        prefix, cycle = orbit(n)
        p = [parity(x) for x in prefix]
        b = [parity(x) for x in cycle]

        def at(i):
            return p[i] if i < len(p) else b[(i - len(p)) % len(b)]

        tail = [sum((b[(i + j) % len(b)] for j in range(k))) % 2 for i in range(len(b))]
        y = decode_cycle(tail)
        for i in reversed(range(len(p))):
            bit = sum((at(i + j) for j in range(k))) % 2
            y = (2 * y - 1) / 3 if bit else 2 * y
        expected = (
            (F(0) if k % 4 == 0 else F(-1))
            if k % 2 == 0
            else F(1, 3)
            if k % 4 == 3
            else F(7, 3)
        )
        if not y == expected:
            raise AssertionError("Exact check failed: y == expected")
        folds.append([k, n, str(y)])
    out["xor_family"] = folds
    chart = classify(4, 26)
    rule = next((r for r in chart["survivors"] if r not in chart["projection_masks"]))
    image27 = eval_on_integer(rule, *terminal_indices(27, 4))
    if not (image27 <= 0 or image27.denominator != 1):
        raise AssertionError(
            "Exact check failed: image27 <= 0 or image27.denominator != 1"
        )
    out["incomplete_chart"] = {
        "rule": rule,
        "images_1_through_26": [
            str(eval_on_integer(rule, *terminal_indices(n, 4))) for n in range(1, 27)
        ],
        "image_27": str(image27),
        "survivors_before_27": len(chart["survivors"]),
    }
    tested = 0
    for k in (2, 3, 4):
        result = classify(k)
        if not result["survivors"] == sorted(result["projection_masks"]):
            raise AssertionError(
                "Exact check failed: result['survivors'] == sorted(result['projection_masks'])"
            )
        candidate_masks = set(result["projection_masks"])
        candidate_masks.add(mask(k, lambda w: sum(w) % 2))
        for projection in result["projection_masks"]:
            candidate_masks.update((projection ^ 1 << i for i in range(1 << k)))
        for r in candidate_masks:
            for n in (1, 3, 7, 9, 19, 27):
                if not transform(r, k, n) == eval_on_integer(
                    r, *terminal_indices(n, k)
                ):
                    raise AssertionError(
                        "Exact check failed: transform(r, k, n) == eval_on_integer(r, *terminal_indices(n, k))"
                    )
                if not transform(r, k, step(n)) == step(transform(r, k, n)):
                    raise AssertionError(
                        "Exact check failed: transform(r, k, step(n)) == step(transform(r, k, n))"
                    )
                tested += 1
    out["cross_evaluations"] = tested
    iterate_witnesses = []
    for h in range(1, 17):
        x, y = (5 * 2 ** (h - 1), 8 * 2 ** (h - 1))
        a, b = (F(x), F(y))
        for _ in range(h):
            a, b = (step(a), step(b))
        if not (mod(x, 3) == mod(y, 3) and mod(a, 3) != mod(b, 3)):
            raise AssertionError(
                "Exact check failed: mod(x, 3) == mod(y, 3) and mod(a, 3) != mod(b, 3)"
            )
        if not (a, b) == (8, 4):
            raise AssertionError("Exact check failed: (a, b) == (8, 4)")
        iterate_witnesses.append([h, x, y, str(a), str(b)])
    out["fixed_iterates"] = iterate_witnesses
    iterate_controls = []
    for m, c, n in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17), (3, 1, F(19, 5))]:
        _, cyc = orbit(n, m, c)
        good = []
        for h in range(1, len(cyc) + 1):
            if all(
                (
                    mod(cyc[i], 3) != mod(cyc[j], 3)
                    or mod(cyc[(i + h) % len(cyc)], 3)
                    == mod(cyc[(j + h) % len(cyc)], 3)
                    for i in range(len(cyc))
                    for j in range(len(cyc))
                )
            ):
                good.append(h)
        if not len(cyc) in good:
            raise AssertionError("Exact check failed: len(cyc) in good")
        iterate_controls.append([m, c, str(n), len(cyc), good])
    out["iterate_controls_mod3"] = iterate_controls
    return out
