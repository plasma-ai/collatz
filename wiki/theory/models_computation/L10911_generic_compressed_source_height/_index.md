---
name: theory/models_computation/L10911_generic_compressed_source_height
title: "Generic compressed source-height bound"
desc: "The source y0=1 under ceil(3y/2) refutes a generic grouped-height bound even with every positive integral endpoint and full nonunit prices."
tags: []
sources: []
id: L10911
statement: |
  For the one positive ordinary source y_0=1 with
  2y_(j+1)=3y_j+epsilon_j, epsilon_j=y_j mod2, use the exact boundary-run
  primitive tuple and logarithmic switch bins defined in Conventions.
  There exists C>=1, independent of the prefix length, such that every
  switched prefix completed to the end of its last constant run obeys
  M<=C 16^n H^2 P^(3/2).
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T05:20:00Z
updated: 2026-10-29T05:20:33Z
---

# Generic compressed source-height bound

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10911_generic_compressed_source_height/_refutation|_refutation]]: The source y0=1 under ceil(3y/2) refutes a generic grouped-height bound even with every positive integral endpoint and full nonunit prices.

***

Here p=3,q=2,R=1. At a completed prefix of length B let f,l be
its first and last run lengths and r its switch count. Put

```text
U=(y_0+epsilon_0)/2^f, V=(y_B+epsilon_(B-1))/3^l,
A=3^(B-l)U, D=2^(B-f)V, M=max(A,D), P=U_*V_*,
k=ceil(log2(B+1)).
```

For each nonempty bin [ak,(a+1)k) of switch positions with first alpha
and last beta put X=2^(alpha-f)3^(B-l-beta) and
C_bin=sum_(i in bin)(epsilon_i-epsilon_(i-1))2^(i-alpha)3^(beta-i).
Then D=A+sum C_bin X. Set n=1+number of bins and
H=max(1,|C_bin|). No coefficient or endpoint price is omitted.
This auxiliary total map is not a native Collatz orbit or a Mahler
Z-number assertion.

## Roadmap

The stated generic bound is refuted. The fixed native 243/128 claim
[[theory/models_computation/L10908_compressed_native_source_height/_index|L10908]]
remains open. A successful proof of that claim must use more than
positivity, integral endpoints and the generic coefficient construction.

## Verification

Author-recorded, tier 0. No independent examination or Lean proof is claimed. The [complete argument](_refutation.md) records its exact scope. The [[research/models_computation/source_sensitive_nonvanishing/evidence/_index|shared evidence]] retains the finite inputs and checks. From the repository root run `uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py`. Finite sources at different lengths are not one infinite ordinary source.
