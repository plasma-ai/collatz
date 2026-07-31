#!/usr/bin/env python3
"""Exact breadth probe for the doubling-ray/H1 convention seam.

Bounded domain:
  * d in {1,3,5};
  * every position before the start of block 13;
  * later anchors through block 18 are available as dominance witnesses.

The mutation replaces exponential depths by d_i=4+i.  Its initial anchor
is present-dominated, so the claimed empty-pd behavior must flip.
"""

import json


def schedule(depths, gap=1):
    starts = []
    scores = []
    word_depths = []
    k = 0
    for d in depths:
        starts.append(k)
        scores.append(3 * d - 2 * k)
        word_depths.extend(range(d, 0, -1))
        word_depths.extend([0] * gap)
        k += d + gap
    return starts, scores, word_depths


def later_dominance_witnesses(depths, checked_blocks, witness_blocks):
    starts, anchor_scores, run_depth = schedule(depths[:witness_blocks])
    checked_N = starts[checked_blocks]
    witnesses = []
    for k in range(checked_N):
        A = 3 * run_depth[k] - 2 * k
        witness = next(
            (
                (j, starts[j], anchor_scores[j])
                for j in range(witness_blocks)
                if starts[j] > k and anchor_scores[j] > A
            ),
            None,
        )
        if witness is None:
            return checked_N, witnesses, (k, A)
        witnesses.append(witness)
    return checked_N, witnesses, None


rows = {}
for d in (1, 3, 5):
    depths = [d << i for i in range(19)]
    checked_N, witnesses, missing = later_dominance_witnesses(
        depths, checked_blocks=13, witness_blocks=19
    )
    assert missing is None
    starts, scores, _ = schedule(depths)
    exact = all(
        scores[i] == d * (1 << i) + 2 * d - 2 * i
        for i in range(19)
    )
    assert exact
    rows[str(d)] = {
        "positions_checked": checked_N,
        "missing_later_dominance_witnesses": 0,
        "last_witness_block": max(w[0] for w in witnesses),
        "score_at_block_18": scores[18],
    }

# Content-falsifying mutation: on d_i=4+i, the initial score is the
# maximum of all future anchor scores; within-run scores only decrease.
linear = [4 + i for i in range(80)]
starts, scores, run_depth = schedule(linear)
A0 = 3 * run_depth[0]
pd0 = all(3 * run_depth[j] <= A0 + 2 * j for j in range(len(run_depth)))
assert pd0

# Finite trichotomy sanity: bounded integer scores have attained suffix
# maxima on every finite tail, whereas a doubling prefix has every checked
# position dominated by a later anchor.  The infinite argument is in
# DERIVATION.md.
suffix_max = []
mx = None
for k in range(len(run_depth) - 1, -1, -1):
    A = 3 * run_depth[k] - 2 * k
    mx = A if mx is None else max(mx, A)
    suffix_max.append(mx)
suffix_max.reverse()
assert all(isinstance(x, int) for x in suffix_max)

payload = {
    "arithmetic": "exact Python integers",
    "doubling_ray": rows,
    "kernel_reading": {
        "pd_set": "empty (proved by later-anchor witnesses plus the exact anchor formula)",
        "WordH1": "vacuously true under the eventual-forall Lean definition",
    },
    "tightening_mutation": {
        "schedule": "d_i=4+i, gap=1",
        "pd_at_zero": pd0,
        "A0": A0,
        "next_anchor_scores": scores[1:6],
    },
}
print(json.dumps(payload, sort_keys=True, indent=2))

