---
name: theory/spine_potential/L10509_ge_short_modular_lift
title: "A proposed linear-height modular lift from full rank"
desc: "A period with one changed final digit has full augmented rank modulo five but every height-33 kernel form has coefficient sum zero."
tags: []
sources: []
id: L10509
statement: |
  For every s>=1 and binary word e_0,...,e_(3s-1), let
  M=(e_(i+j))_(0<=j<s,0<=i<=2s). If M has rank s modulo 5 and
  the matrix obtained by adding a final row of ones has rank s+1
  modulo 5, there is an integer c in ker M with max_i |c_i|<=2s+1
  and sum_i c_i nonzero modulo 5.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T22:50:00Z
updated: 2026-10-28T23:02:19Z
---

# A proposed linear-height modular lift from full rank

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10509_ge_short_modular_lift/_refutation|_refutation]]: A period with one changed final digit has full augmented rank modulo five but every height-33 kernel form has coefficient sum zero.

***

**Standing.** Author-recorded, tier 0. The [refutation](_refutation.md)
has no independent verification or Lean warrant.

The [[research/spine_potential/ge_bin_source_forms/short_forms|source-conditioned selection argument]]
explains the role and limits of this result in GE_bin, which remains open.

## Roadmap

The stated universal lifting bound is false. Restriction to difference-normal blocks and a joint sign/content supplier remain open, with different hypotheses.

## How to verify

Read the statement and its refutation. The
[[research/spine_potential/ge_bin_source_forms/evidence/_index|shared exact evidence]]
checks retained finite witnesses and algebra, not the infinite exclusion.
From the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/ge_bin_source_forms/evidence/main.py
~~~
