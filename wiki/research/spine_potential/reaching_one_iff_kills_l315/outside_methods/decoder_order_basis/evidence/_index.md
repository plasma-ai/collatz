---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_order_basis/evidence
title: Evidence for the literal decoder order-basis transfer
desc: |
  Exact rational basis checks, two denominator-clearing choices,
  full primitive contents, certified natural pd controls, and
  original-seed reset heights with their evaluated integers.
tags: []
sources: []
created: 2026-10-21T21:22:44Z
updated: 2026-10-21T21:22:44Z
---

# Evidence for the literal decoder order-basis transfer

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_order_basis/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_order_basis/evidence/main.py|main.py]]: ...

***

These are deterministic author checks by Plasma AI, supporting the
construction and scoped supplier failures in the
[research account](../_index.md). They confer no independent tier.
From the repository root run:

~~~sh
uv run --no-sync python wiki/research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_order_basis/evidence/main.py
~~~

The driver uses Python integers, exact rational arithmetic and the shared
Checker. It uses one thread, takes several seconds, and has no external data
or numerical-library dependency. The standard quick option runs the same
small complete check. Optimized Python retains every obligation.

The input at assets/controls.json records the finite coverage and the
literal seed-3 order-8 columns. The driver regenerates those columns from
the actual parity word, including both discrepancy denominators, the true
contents of both entire columns, degree corrections, determinant, weighted
heights and evaluated integers. Changing the clearing denominator from its
minimal value to the full available power of 3 must produce the same
primitive basis.

Every binary word of lengths 1 through 8 is realized by an explicitly
constructed positive natural integer before checking its recurrence. This
checks 510 words and 3586 transitions for each of the two clearing choices.
It certifies their finite parity prefixes, not their pd predicates.

The separate natural controls are 0, 1, 2, 3, 7, 27 and 151, with basis
checks through order 32. Their trajectories are followed until an exact
repeated state certifies a periodic tail; exhaustion is failure. At any
tested time, the pd certificate compares the remaining transient segment
and the first later occurrence of every cycle phase. Repeating a phase
preserves its depth and increases elapsed time, so it cannot invalidate
the inequality. Every reported pd time is therefore certified against its
whole future. The reset identities are checked at every pd odd-run start
among the stored states, both inside the block and just after its first
zero coefficient.

Six members, depths 1 through 6, of the explicit family in the account
are checked separately, including their full trajectories to 1 and the
depth-one equality boundary. The general family and the failure at
arbitrarily large depth follow from the algebraic proof, not from these
six examples. Likewise the universal reset failure follows from the
prefix identity and unit coefficients, not from the finite anchor checks.

For targeted failure tests the driver accepts a replacement input path
and an orbit ceiling. A changed endpoint coefficient must fail the literal
witness check; a ceiling too small to reach a repeated state must fail the
future certificate. A successful finite run supplies no whole-H1 height
bound, no infinite nonperiodic natural orbit, and no exclusion of all
signed approximation constructions.
