---
name: theory/spine_potential/L10516_ge_pointwise_hankel_height
title: "A pointwise GE-rate bound on the last minimum"
desc: "A pointwise GE-rate bound on the last minimum."
tags: []
sources: []
id: L10516
statement: |
  For every s>=1 and binary word of length 3s, let K be the integer
  kernel of (e_(j+i))_(j<s,i<=2s), and let lambda be its last sup-norm
  successive minimum. If (e_(i+k))_(i<2s,k<=s) has rank s+1, then
  lambda<128^s/sum_(i=0)^(2s) (243/128)^i.
status: refuted
tier: 0
depends_on: [L10515]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:47:11Z
---

# A pointwise GE-rate bound on the last minimum

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10516_ge_pointwise_hankel_height/_refutation|_refutation]]: A pointwise GE-rate bound on the last minimum.

***

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant.

The [refutation](_refutation.md) gives the stated scope.
The [[research/spine_potential/ge_bin_source_forms/hankel_selection|selection argument]] explains its role in GE_bin, which remains open.

**Dependency roles.** L10515 supplies the exact folding minimum and non-excess rank.

[[theory/spine_potential/L10515_periodic_hankel_last_minimum/_index|L10515 supplies that construction]].

## Roadmap

No open deduction remains in this scoped result. The source-conditioned affordable selection problem remains open.

## How to verify

Read the argument and run the shared finite evidence from the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/ge_bin_source_forms/evidence/main.py
~~~

The [[research/spine_potential/ge_bin_source_forms/evidence/_index|evidence scope]] distinguishes exact witnesses from finite algebra controls.
