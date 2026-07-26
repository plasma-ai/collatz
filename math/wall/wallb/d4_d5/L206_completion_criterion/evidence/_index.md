---
name: wall/wallb/d4_d5/L206_completion_criterion/evidence
desc: |
  Machine evidence for L206: the 144-cell completion chart with
  three independent legs per cell (criterion membership, minimal-E
  witness with full forward replay under the stated cap, full-period
  scans on FAIL cells), the Lemma B/C identity batteries, the
  Theorem D inputs (non-Wieferich window, -1-in-<2> table, Wieferich
  exemplar sanity), pair-data cross-checks, and the canonical
  checker gate imported at runtime from L167's landed evidence.
tags: []
sources: []
created: 2026-07-24T03:00:00Z
updated: 2026-07-24T02:31:54Z
---

# wall/wallb/d4_d5/L206_completion_criterion/evidence

[[wall/wallb/d4_d5/L206_completion_criterion/_index|..]]

[[wall/wallb/d4_d5/L206_completion_criterion/evidence/main.py|main.py]]:
Re-establishes the 144-cell completion chart (q in {3, 5, 7, 9, 11, 13, 17, 25,
27} x r <= 8 x both signs) with three independent legs per cell -- criterion
membership, Pohlig-Hellman minimal-E congruence certificates with full forward
replays within the cap, and exhaustive full-period scans on FAIL cells -- plus
the statement counts 87 + 49 + 8, the Theorem D inputs, cross-checks against
committed pair data, and the byte-stable artifacts (written by full runs only).
`--quick` r <= 4, ~0.1 s; full ~0.3 s.

***

`main.py` re-establishes the chart from scratch: exact integer
arithmetic only, deterministic, exit 0 = green. Default mode runs the
full 144-cell chart (q in {3, 5, 7, 9, 11, 13, 17, 25, 27} x r <= 8 x
both signs) and asserts the statement's counts (87 replayed + 49
congruence-certified + 8 FAIL cells), the fence values, and the
largest FAIL-cell period 3*7^7 = 2470629; `--quick` restricts to
r <= 4 (72 cells). Byte-stable artifacts land in `output/` (the
capped-cell E_min list included) on FULL runs only -- a `--quick`
run skips the write so it never truncates the committed full
chart -- and carry zero evidentiary weight; the run is the warrant.

The canonical-checker gate imports the L167 checker from its landed
evidence home at runtime (custody: cited, never copied), re-proves
its log2(3) enclosure witnesses, and exercises its Farkas
cancellation on a known-answer kill with an armed negative control.

Runtimes (this machine): ~0.1 s `--quick`, ~0.3 s default full.
