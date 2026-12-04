---
name: theory/g2_divergence/L4881_signed_quiet_mass_separation/evidence
title: "Literal formal bridge and finite ordinary-prefix evidence"
desc: "Literal formal bridge and finite ordinary-prefix evidence, its exact domain and finite limitations."
tags: []
sources: []
created: 2026-10-28T01:00:00Z
updated: 2026-12-04T04:00:12Z
---

# Literal formal bridge and finite ordinary-prefix evidence

[[theory/g2_divergence/L4881_signed_quiet_mass_separation/_index|..]]

[[theory/g2_divergence/L4881_signed_quiet_mass_separation/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g2_divergence/L4881_signed_quiet_mass_separation/evidence/main.py`.
Full and quick modes use the same finite domain. The checks use exact
integers and rational fractions, tools.Checker, and explicit exceptions
that remain active under python -O. They need no optional dependency
or private input and write no cached success artifact.

The checker computes the twelve-step return and B self-loop, constructs
all blocks j=16 through 60, and checks every bridge's endpoint and interior
multiplier bounds. It checks all carry states and finite depth scores,
and exact bridge masses at j=16,20,30,40,60. The finite depth scores do
not substitute for the complete infinite-envelope argument in the proof.

The three exact originals in assets/originals.json realize the finite
words ending at j=16,18,21. Direct iteration checks every prescribed input
parity, every companion carry, the whole displayed original floor and the
399,1262,2725-bit original sizes. Their inputs are retained literally;
no search or cached success output is consumed. These are varying originals,
not an occurrence theorem for the formal infinite word.

`assets/README.md` and `util/README.md` describe the files in those
folders.
