---
name: theory/models_computation/L11234_recurrence_jump_source_survival/evidence
title: "Exact recurrence-jump and source-price checks"
desc: "Exhaustive small binary ranks, complete native row prices and the larger-alphabet height control."
tags: []
sources: []
created: 2026-10-29T09:00:00Z
updated: 2026-10-29T09:02:59Z
---

# Exact recurrence-jump and source-price checks

[[theory/models_computation/L11234_recurrence_jump_source_survival/_index|..]]

[[theory/models_computation/L11234_recurrence_jump_source_survival/evidence/main.py|main.py]]: ...

[[theory/models_computation/L11234_recurrence_jump_source_survival/evidence/rows.json|rows.json]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/models_computation/L11234_recurrence_jump_source_survival/evidence/main.py`.
The runtime is a few seconds. Arithmetic uses Python integers and
fractions and the installed python-flint package. All inputs are in the
entry point and [rows.json](rows.json); no external data is read.

For J=1,...,5 the entry point computes recurrence order by exact rank
feasibility, independently of the jump inequality. It enumerates all
1364 binary words of length 2J+1 with first sign fixed positive, of
which 904 have a jump to J+1. For every eligible word and every
0<=K<=J it checks the two additional quotient directions by exact
rank. These tests use rational endpoints at b_0=213 and check the
algebraic theorem, not native integrality.

The six retained integer rows use three full binary words, at jump
indices 8, 16 and 24. At each horizon an entire rational spanning set
of integer kernel rows is retained too: 60 rows in total, each with
weighted height at most 64^K. Exact rank and annihilation certify the
spanning property without relying on a particular lattice reducer.
Their source is the least positive native CRT
source for the full word. The entry point checks every endpoint,
annihilation, positive rational tails, every terminal evaluation, the
exact original-source affine form, denominators, primitive gcd and
valuation, and the complete ordinary/complementary inverse lift. Their
changing sources test the identities and costs; they do not supply one
infinite original. It also checks the stated maximal-minor gcd witness.

The larger-alphabet control is generated at the unchanged source t_0=10.
Its finite replay checks the hypotheses used in the written all-K height
lower bound. Exhaustive finite ranks and sampled integer rows do not
prove the conditional uniform height supplier.
