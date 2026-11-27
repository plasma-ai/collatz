---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/interacting_words
title: "Exact evidence for interacting source words and paired returns"
desc: "Replays the constant-fiber decoder, native quarter phase obstruction, two expanding paired returns, and finite recharge certificates with full source guards."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:05:15Z
---

# Exact evidence for interacting source words and paired returns

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/interacting_words/main.py|main.py]]: ...

***

This shared author evidence supports
[[theory/models_computation/source_elimination/L5292_exact_constant_fiber_decoder/_index|L5292's exact constant-fiber decoder]],
[[theory/models_computation/source_elimination/L5293_native_quarter_seed_phase_obstruction/_index|L5293's native all-clock quarter obstruction]],
and
[[theory/models_computation/source_elimination/L5294_expanding_paired_return_recharge/_index|L5294's two expanding returns and recharge construction]].
It awards no verification tier and does not assert a universal source supplier.

## Run and arithmetic model

From the repository root, using the prepared Python environment:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/interacting_words/main.py
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/interacting_words/main.py
```

Both commands run every finite check. There is no reduced mode. Computation
uses exact Python integers, the standard library, the repository's
`tools.Checker` and `evidence_parser`, and the local `util/` modules. Every
failed obligation produces a nonzero exit even with optimization enabled.
The full run takes a few seconds and uses memory well below 1 GiB.

The driver reads `assets/witnesses.json` relative to itself. That file retains
exact word and integer certificates, not saved success output or an input
hash. The code reconstructs every required trajectory and affine identity.
Disposable replay data goes only to ignored `output/replay.json` and is not
an input or a substitute for rerunning the evidence. Import bytecode writing
is disabled by the driver.

## Checked clauses

The decoder is compared with all binary words of lengths one through eight,
covering 262 exact constant fibers. The empty-word boundary is checked
separately. At length 28 and constant 422849469, every desired odd count from
zero through 28 is decoded, giving exactly support {9,10,11,12}. General
uniqueness and the O(L²) arithmetic-operation count are proved in L5292,
not inferred from this calibration.

The retained length-28 pair is also reconstructed by two early odd-count
births and 25 signed adjacent swaps. A decreasing-debt greedy rule stalls
with debt 4378130; an exact 32-swap repair uses five increasing moves.
Each swap weight and the final native quarter-source meeting are replayed,
with the original rank held fixed. Intermediate edited words are formal
algebra, not asserted native orbit segments.

For R=32896 the driver checks the canonical source and quarter-source
guards, seven-letter seed, and complete terminal traces through clocks 96
and 115. It verifies that these are the first entries into the shifted
terminal cycle and that their phases differ. L5293 supplies the
deterministic argument converting these finite certificates into an
all-clock exclusion. The check separately verifies the incoming-fiber
ranks through clock seven, direct rank 13174 payment at clock eight,
clock-six normalization to rank 824 meeting at clock twelve, the unequal
clock 37/56 meeting at shifted 183, and the changed-constant source 2 repair.
Every rank certificate is replayed as a literal canonical source path.

For each of the two retained 22-letter return pairs, the driver recomputes
both physical constants and native residue guards, replays a positive
example, and checks all 21 proper nonempty prefixes for the two prohibited
symbolic identities. It does not rerun a discovery census or claim minimal
return length. It then checks all 29 states of the R=191439588352 fixture,
both its source paths, every odd-head normalization, and every direct
incoming-fiber rank on the displayed word.

For fixed block-one repetition and for a switch from block one to block
two, exact retained witnesses use r=1,2,3,5. All their words are replayed;
the budgets are respectively decremented by 22 and switched from 33→11
to 22r. The arbitrary-r positive-integer construction is proved in L5294;
the finite examples do not establish an infinite switching orbit.

## Native controls

The checker replays the complete 3x−1 cycles through 5 and 17 and the
5x+1 cycles through 13 and 17. Their shifted forms use a=n−1 and a=3n+1
respectively; the quinary lattice a≡1 mod3 and all binary guards are
checked. At m=3 the corresponding paired controls (3m−2,m) and (5m−2,m)
reach disjoint native cycles. Eighteen signed affine checks calibrate
adjacent swaps and odd-count births on the main map and both controls.
These controls show why the algebra alone is not a convergence proof.

The evidence is author-maintained. No independent verification record or
Lean proof is supplied by these executions.
