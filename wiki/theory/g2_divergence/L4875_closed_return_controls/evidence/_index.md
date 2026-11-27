---
name: theory/g2_divergence/L4875_closed_return_controls/evidence
title: "Closed-return evidence scope"
desc: "Deterministic exact words and original residues, a certified periodic pair tail, and finite checks of the delay family's fixed transitions."
tags: []
sources: []
created: 2026-10-27T21:15:00Z
updated: 2026-10-27T21:29:11Z
---

# Closed-return evidence scope

[[theory/g2_divergence/L4875_closed_return_controls/_index|..]]

[[theory/g2_divergence/L4875_closed_return_controls/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g2_divergence/L4875_closed_return_controls/evidence/main.py`.
Quick and full modes use the same domain. The entry point uses
`tools.Checker`; explicit inner failures survive `python -O`.

The ordinary control is reconstructed from the 106-bit input word.
The utility checks the rational first-integer clearing, both complete
prefixes, every displayed original input value, and the actual return.
It follows the ordinary pair to a repeated triple, verifies the
transient and period, and computes complete envelopes using that tail.
No cached successful run or unproved general termination bound is used.

For the delay family, the three exact transitions, their 25-state union,
run lengths, prefix multipliers and original guards are checked.
Finite ordinary representatives are replayed for k=0,1,10,100. The
all-k conclusion is the algebraic repetition argument in the proof;
the four samples do not prove it. No infinite ordinary realization of
arbitrarily chosen repeat counts is tested or asserted.
