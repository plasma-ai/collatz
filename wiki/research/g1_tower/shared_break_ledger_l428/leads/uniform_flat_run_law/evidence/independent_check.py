#!/usr/bin/env python3
"""Independent replay of the explicit flat-record witness (no CRT code)."""

import argparse
import json


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(n):
    return (n & -n).bit_length() - 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--step-cap", type=int, required=True)
    args = ap.parse_args()
    x = args.seed
    xs = [x]
    for _ in range(args.step_cap):
        x = T(x)
        xs.append(x)
        if x == 1:
            break
    else:
        raise SystemExit("BOUND HIT")
    hit = len(xs) - 1
    for _ in range(20):
        xs.append(T(xs[-1]))
    dep = [v2(x + 1) for x in xs]
    score = [3 * dep[k] - 2 * k for k in range(len(xs))]
    later_max = [0] * len(score)
    top = None
    for k in range(len(score) - 1, -1, -1):
        top = score[k] if top is None else max(top, score[k])
        later_max[k] = top
    anchors = [k for k in range(len(xs))
               if dep[k] > 0 and (k == 0 or dep[k - 1] == 0)]
    pd = [(k, dep[k], score[k]) for k in anchors
          if score[k] == later_max[k]]
    first = pd[:4]
    deltas = [first[i][2] - first[i + 1][2] for i in range(3)]
    ok = hit == 258 and first == [(0, 1, 3), (3, 3, 3),
                                  (9, 7, 3), (18, 13, 3)] \
        and deltas == [0, 0, 0]
    print(f"BOUND seed={args.seed} step_cap={args.step_cap}")
    print(f"REACHES_1_AT {hit}")
    print("FIRST_PD_ANCHORS", json.dumps(first))
    print("DELTAS", json.dumps(deltas))
    print("RESULT", "GREEN" if ok else "RED")
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
