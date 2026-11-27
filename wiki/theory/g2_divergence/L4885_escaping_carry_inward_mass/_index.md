---
name: theory/g2_divergence/L4885_escaping_carry_inward_mass
title: "Escaping zero-defect carry requires infinite inward correction"
desc: "An exact signed product separates the inward correction needed for zero completion defect from an all-clock absolute mass bound."
tags: []
sources: []
id: L4885
statement: |
  For shortcut 3x+1 and an odd ordinary n>=3, take X_t=T^(t+1)(n),
  Y_t=T^t((n-1)/2), let a,p,q,c have the L4873 definitions.
  Suppose both originals diverge, |a_t|<=K eventually for a fixed integer K>=0,
  |c_t|->infinity, and Delta=(3/2)(Lambda(n)-2Lambda((n-1)/2))=0,
  where Lambda is the completed normalized value of L4880.
  Put f_t=X_t mod 2, e_t=Y_t mod 2, and
  J_t=q_t(1-f_t)-p_t(1-e_t). Then, on any sufficiently late tail,
  sum_t max(0,-J_t/c_t)=infinity, and hence sum_t 1/|c_t|=infinity.
  The exact finite identity behind this conclusion is
  (E_N/G_N)/(E_T/G_T)=product_(T<=t<N)(1+J_t/c_t),
  where E_t=c_t/q_t and G_(t+1)/G_t=3^f_t/2, G_0=1.
status: proved
tier: 0
depends_on: [L4873, L4880]
created: 2026-10-28T03:35:00Z
updated: 2026-10-28T03:46:07Z
---

# Escaping zero-defect carry requires infinite inward correction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4885_escaping_carry_inward_mass/_proof|_proof]]: A positive product tending to zero must spend infinite inward correction; ordinary controls delimit proposed source budgets.

[[theory/g2_divergence/L4885_escaping_carry_inward_mass/evidence/_index|evidence/]]: Exact signed products and ordinary inward-event controls.

***

**Standing.** Author-recorded, tier 0. This is a necessary condition,
not a proof of a finite inward budget or of completion equality.

**Dependency roles.**
[[theory/g2_divergence/L4873_half_source_valuation_locking/_index|The native recurrence]]
gives the exact signed factor.
[[theory/g2_divergence/L4880_completed_signed_quiet_returns/_index|Ordinary completion]]
gives \(E_t/G_t\to\Delta\) for the two divergent originals.

## Roadmap

The [proof](_proof.md) and [exact finite evidence](evidence/_index.md)
retain both carry signs. Under the phase premise, the
[[theory/g2_divergence/L4884_returning_carry_h2_transport/_index|returning-carry theorem]]
forces the escape hypothesis on a least bad bounded-lag pair. Zero
completion defect remains a separate input. A cumulative original-source
bound on the listed inward events would exclude that zero-defect escape;
it is open. Individual inward events occur after all source bits are fixed.

## How to verify

Run `uv run --no-sync python -O wiki/theory/g2_divergence/L4885_escaping_carry_inward_mass/evidence/main.py`.
Finite replay checks identities and explicit controls; the infinite
conclusion follows from the product argument, not from a finite sum.
