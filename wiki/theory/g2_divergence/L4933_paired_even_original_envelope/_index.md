---
name: theory/g2_divergence/L4933_paired_even_original_envelope
title: "Paired even cuts give an exact original-source envelope"
desc: "Actual even-step alignment retains both affine coordinates and every deposit; a finite future displacement charge forces a lower gain bound, and a cofinal bounded charge transfers divergence and complete depth."
tags: []
sources: []
id: L4933
statement: |
  Let T be the positive ternary shortcut map, d(x)=v2(x+1),
  D(x)=sup_(h>=0)(3d(T^h x)-2h). For fixed positive ordinary originals
  n,m, put P_t=3^(number of odd input steps before t)/2^t and
  Q_s=3^(number of odd source steps before s)/2^s. Let t_0=s_0=0
  and let t_j,s_j be their clocks immediately after the jth native even step.
  Put d_j=t_(j+1)-t_j-1, dprime_j=s_(j+1)-s_j-1,
  e_j=s_j-t_j, delta_j=e_(j+1)-e_j, and
  E_i=sup_(j>=i)(3 delta_j-2(e_j-e_i)). Write X_j=T^(t_j)n+1,
  Y_j=T^(s_j)m+1, P_ij=P_(t_j)/P_(t_i), Q_ij=Q_(s_j)/Q_(s_i).
  The gain ratio is exactly
  Q_(s_j)/P_(t_j)=(3/2)^e_j; affine transport and the complete source
  D are given by the formulas in the proof. If the input has arbitrarily
  late bounded d_j and E_i is finite, then E_i>=0 and
  e_j>=e_i-E_i/2 for every j>=i, with the original-completion comparison
  Y_j/Q_ij <= Y_i+(3/2)^(E_i/2)(X_j/P_ij-X_i).
  If the input diverges and has cofinal paired cuts with bounded input D
  and bounded E_i, the same fixed positive source is divergent H2.
  No existence of an originally cheaper source satisfying this premise is asserted.
  A separate fractional-moment bound allows unbounded negative clock drift:
  under divergent input, Q_(s_j)>=c P_(t_j)^alpha eventually, with
  39/40<alpha<1, gives a direct summable bound for all source deposits.
status: proved
tier: 0
depends_on: ["L4931", "L6000"]
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:09:12Z
---

# Paired even cuts give an exact original-source envelope

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4933_paired_even_original_envelope/_proof|_proof]]: Actual even-step alignment retains both affine coordinates and every deposit; a finite future displacement charge forces a lower gain bound, and a cofinal bounded charge transfers divergence and complete depth.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent review or
formal verification is asserted. Its dependency roles are stated in the proof.

**Dependency roles.** [[theory/g2_divergence/L4931_original_completion_divergence_equivalence/_index|L4931]] supplies bounded input completion and gain divergence; [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]] supplies the distinct-integer count used for the fractional-moment estimate.

## How to verify

Read the proof and run the [[research/g2_original_source_carry/primitive_carry_bank/evidence/_index|retained exact evidence]]
from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/primitive_carry_bank/evidence/main.py
```

The finite checks support the written proof and do not supply an ordinary
infinite trajectory or a missing minimum-conditioned estimate.

## Roadmap

The exact instrument now combines a lower gain bound and full-D transfer
under one finite-E premise. Its premise is still unknown at the complete
minimum. The less restrictive weighted-deposit route retains the entire
future score; arbitrary-H2 acquisition and cofinal sourcewise coverage
remain separate gaps.
