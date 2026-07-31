#!/usr/bin/env python3
"""Bounded audit of L593's frozen first-attainer evidence coverage.

The frozen probe constructs ``first_arg[i]`` only when ``Q[i] > 0``. At
zero clearance, equality of two clipped formulas cannot certify which future
anchor first attains the un-clipped maximum. This script exhibits that blind
spot on one actual orbit role while confirming that the frozen analyzer reports
no failure for the seed.
"""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


def load(path: Path):
    spec = importlib.util.spec_from_file_location("l593_frozen_probe", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--author-file", required=True, type=Path)
    parser.add_argument("--seed", type=int, default=259)
    parser.add_argument("--step-cap", type=int, default=10_000)
    parser.add_argument("--tail-steps", type=int, default=16)
    args = parser.parse_args()
    if args.seed < 1 or args.step_cap < 1 or args.tail_steps < 1:
        raise ValueError("bounds and seed must be positive")

    p = load(args.author_file)
    failures, _, _ = p.analyze(
        args.seed, args.step_cap, args.tail_steps, "all"
    )
    xs, _ = p.orbit(args.seed, args.step_cap, args.tail_steps)
    depths = [p.v2(x + 1) for x in xs]
    scores = [3 * depths[k] - 2 * k for k in range(len(xs))]
    anchors = [
        k
        for k in range(len(xs))
        if depths[k] >= 1 and (k == 0 or depths[k - 1] == 0)
    ]
    anchor_scores = [scores[k] for k in anchors]
    suffix = p.suffix_max(anchor_scores)
    pd = [anchor_scores[i] >= suffix[i] for i in range(len(anchors))]
    next_pd = [None] * len(anchors)
    nxt = None
    for i in range(len(anchors) - 1, -1, -1):
        next_pd[i] = nxt
        if pd[i]:
            nxt = i

    i = 0
    e = anchors[i] + depths[anchors[i]]
    vals = [
        anchor_scores[j] + 2 * e for j in range(i + 1, len(anchors))
    ]
    q = max([0] + vals)
    first_arg = None
    if q > 0:  # exactly the frozen probe's guard
        first_arg = next(
            j
            for j in range(i + 1, len(anchors))
            if anchor_scores[j] + 2 * e == q
        )
    true_first = next(
        j
        for j in range(i + 1, len(anchors))
        if anchor_scores[j] == max(anchor_scores[i + 1 :])
    )
    immediate = i + 1
    wrong_clipped = max(
        0,
        3 * depths[anchors[immediate]]
        - 2 * (anchors[immediate] - e),
    )
    blind = (
        not failures
        and q == 0
        and first_arg is None
        and true_first == next_pd[i]
        and immediate != true_first
        and wrong_clipped == q
    )
    print(
        f"seed={args.seed} role_anchor_time={anchors[i]} Q={q} "
        f"immediate_anchor_index={immediate} true_first_attainer={true_first} "
        f"true_first_time={anchors[true_first]}"
    )
    print(
        f"immediate_score={anchor_scores[immediate]} "
        f"future_max_score={anchor_scores[true_first]} "
        f"wrong_clipped_formula={wrong_clipped} "
        f"frozen_first_arg={first_arg} frozen_failures={failures}"
    )
    if blind:
        print("RESULT RED frozen checker accepts an unchecked Q=0 attainer role")
        return 1
    print("RESULT GREEN no advertised coverage blind spot")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
