---
name: theory/spine_potential/L10498_ge_periodic_product_content
title: "Exact content of the periodic-root product"
desc: "Exact shared-prefix valuations of a positive periodic-root product, with its failed uniform height comparison."
tags: []
sources: []
id: L10498
statement: |
  Let p=243,q=128,R=115, k>=1, and for w in {0,1}^k define
  A_w=sum_(j<k) w_j p^(k-1-j) q^j, D_k=(p^k-q^k)/R,
  G_k(Y)=product_w(D_k Y+A_w). If a positive ordinary integer source
  y follows one actual binary word for k steps in q y'=p y+R epsilon,
  then v2(G_k(y))=7(2^k-1)+v2((y_k-y)/R), where v2 is extended to
  rationals in the usual way. Also 0<G_k(y)<[D_k(y+1)]^(2^k).
  For k>=2, D_k>=371>128, so this uniform upper bound exceeds the
  prefix-guaranteed content q^(2^k-1) even before paying the source.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T16:55:00Z
updated: 2026-10-28T17:02:14Z
---

# Exact content of the periodic-root product

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10498_ge_periodic_product_content/_proof|_proof]]: Exact shared-prefix valuations of a positive periodic-root product, with its failed uniform height comparison.

***

**Standing.** Author-recorded, tier 0. The complete [proof](_proof.md) has no independent verification or Lean warrant.

The [[research/spine_potential/ge_bin_source_forms/_index|source-form argument]] explains the role of this statement.

## Roadmap

The literal product has exact shared-prefix content, not independent content for every root. A source-dependent nonlinear repair would need a different paid height/content estimate.

## How to verify

Read the proof and its exact hypotheses. The [[research/spine_potential/ge_bin_source_forms/evidence/_index|shared evidence]] checks finite identities, controls and retained witnesses; it does not prove a universal form supplier. From the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/ge_bin_source_forms/evidence/main.py
~~~
