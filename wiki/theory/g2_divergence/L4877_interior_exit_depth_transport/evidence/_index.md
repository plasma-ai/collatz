---
name: theory/g2_divergence/L4877_interior_exit_depth_transport/evidence
title: "Interior-exit evidence scope"
desc: "Exact all-sign entry and exit checks on nine complete ordinary histories, last-interruption bounds, complete envelopes, and finite valuation controls."
tags: []
sources: []
created: 2026-10-27T23:20:00Z
updated: 2026-10-27T23:27:30Z
---

# Interior-exit evidence scope

[[theory/g2_divergence/L4877_interior_exit_depth_transport/_index|..]]

[[theory/g2_divergence/L4877_interior_exit_depth_transport/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g2_divergence/L4877_interior_exit_depth_transport/evidence/main.py`.
Full and quick modes use the same domain. Runtime is a few seconds or
less. The shared `tools.Checker` and explicit inner failures remain
active under optimized Python. All arithmetic is integral or exact rational.

The local utility reuses the deterministic constructors and ordinary
pair iterator at
`wiki/theory/g2_divergence/L4874_half_source_normalized_price/evidence/util/checks.py`.
It does not run that owner's pruned beam search or assume its open price.
The inputs are 27, 23547, 111, 167 and the five complete guarded words
of feedback lengths 64, 128, 256, 512 and 1024. Their 14,156 stored
pair states include 1,021 positive-length interior entries, 524 at
negative lag. Each history is followed to a repeated full triple and
fails if its stated cap is exhausted. The tail certifies the complete
future envelopes, rather than a truncated maximum.

The checks replay the entry-center table, exit carry and final covering
run, measure the stated per-run J and interior H, and test the complete
envelope inequality. Separate controls retain the free-endpoint odd unit
101 at depth 12; the exact ordinary depth-14 source
1542479689823427444731 and its whole guarded word; the negative-lag
multiplier and benign common-run controls on 167; unit-minus-one exits
for j=1 through 256; and the native long bursts at q=2,3,19,64.
The length-256 guarded original also retains the exact interior entry
at clock 219 with c=2^8*(-1703883753) and its whole original floor.

These finite domains can detect incorrect entry centers, signs, clocks,
or a falsely truncated envelope. The general transport theorem and
all-length unit-exit identity rest on the written proof. No universal
carry bound or ordinary infinite occurrence is checked or asserted.
