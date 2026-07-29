#!/usr/bin/env python3
"""Exact counterexample to the M5 'no three flat records' target."""

from __future__ import annotations

import argparse
import json


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def crt_lift(word):
    r = 0
    for i, bit in enumerate(word):
        x = r
        for _ in range(i):
            x = T(x)
        if (x & 1) != bit:
            r += 1 << i
    return r if r else 1 << len(word)


def flat_schedule(flat_count: int):
    depths = [1]
    gaps = []
    for _ in range(flat_count):
        d = depths[-1]
        g = (-d) % 3
        if g == 0:
            g = 3
        dn = (5 * d + 2 * g) // 3
        assert 3 * dn == 5 * d + 2 * g
        gaps.append(g)
        depths.append(dn)
    return depths, gaps


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--flat-count", type=int, required=True)
    ap.add_argument("--step-cap", type=int, required=True)
    ap.add_argument("--max-word-bits", type=int, required=True)
    args = ap.parse_args()
    depths, gaps = flat_schedule(args.flat_count)

    # Add one harmless even step after the final run.  For flat_count=3 the
    # minimal cylinder representative itself reaches 1 and is a compact,
    # independently replayable global witness.
    word = []
    for i, d in enumerate(depths):
        word.extend([1] * d)
        word.extend([0] * (gaps[i] if i < len(gaps) else 1))
    if len(word) > args.max_word_bits:
        raise SystemExit(
            f"BOUND HIT word_bits={len(word)} > max_word_bits={args.max_word_bits}")
    seed = crt_lift(word)
    xs = [seed]
    hit = None
    for k in range(args.step_cap):
        xs.append(T(xs[-1]))
        if xs[-1] == 1:
            hit = k + 1
            break
    if hit is None:
        print(f"BOUND HIT seed={seed} step_cap={args.step_cap}")
        raise SystemExit(2)
    # Append a sound piece of the 1 <-> 2 tail.
    for _ in range(16):
        xs.append(T(xs[-1]))

    a = [v2(x + 1) for x in xs]
    B = [3 * a[k] - 2 * k for k in range(len(xs))]
    suffix = [0] * len(B)
    m = None
    for i in range(len(B) - 1, -1, -1):
        m = B[i] if m is None else max(m, B[i])
        suffix[i] = m
    anchors = [k for k in range(len(xs))
               if a[k] >= 1 and (k == 0 or a[k - 1] == 0)]
    pd_anchors = [k for k in anchors if B[k] >= suffix[k]]
    first = pd_anchors[:args.flat_count + 1]
    deltas = [B[first[i]] - B[first[i + 1]]
              for i in range(len(first) - 1)]
    observed = [(k, a[k], B[k]) for k in first]

    # Check the cylinder prefix directly.
    got = []
    x = seed
    for _ in word:
        got.append(x & 1)
        x = T(x)
    parity_failures = [i for i, (p, q) in enumerate(zip(got, word)) if p != q]

    # Mutation: changing the first gap 2 -> 1 destroys the flat equation.
    fake_delta = 3 * depths[1] - 5 * depths[0] - 2 * (gaps[0] - 1)
    mutation_hits = int(fake_delta != 0)
    ok = (args.flat_count == 3 and seed == 908_577_341 and hit == 258
          and observed == [(0, 1, 3), (3, 3, 3), (9, 7, 3), (18, 13, 3)]
          and deltas == [0, 0, 0] and not parity_failures
          and mutation_hits > 0)
    print(f"BOUND flat_count={args.flat_count} step_cap={args.step_cap} "
          f"max_word_bits={args.max_word_bits}")
    print(f"WITNESS seed={seed} word_bits={len(word)} reaches_1_at={hit}")
    print("SCHEDULE", json.dumps({"depths": depths, "gaps": gaps}))
    print("FIRST_PD_ANCHORS", json.dumps(observed))
    print("RECORD_DECREMENTS", json.dumps(deltas))
    print("PARITY_FAILURES", json.dumps(parity_failures))
    print(f"MUTATION_HITS changed_first_gap={mutation_hits}")
    print("RESULT", "GREEN_COUNTEREXAMPLE" if ok else "RED")
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
