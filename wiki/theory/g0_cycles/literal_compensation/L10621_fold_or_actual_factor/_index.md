---
name: theory/g0_cycles/literal_compensation/L10621_fold_or_actual_factor
desc: "An open source-conditioned alternative couples proportional folding with actual-factor closure above the forcing."
tags: []
sources: []
id: L10621
statement: |
  Let b>0 be odd and x a positive odd integer 3x+b cycle with
  primitive odd period K, exponent total A, min(x)>b and gcd(b,x_0)=1.
  Write g=gcd(K,A)>1, k=K/g, a=A/g, D0=2^a-3^k, and
  E=(2^A-3^K)/D0. Suppose b|D0 and gcd(b,E)=1. Then either
  (i) some positive word of counts(k,a) gives an integer 3x+b cycle,
  or (ii) an actual proper cyclic factor u of the source, not a power
  of (2), has D(u)>0 and D(u)|x_(i+len(u))-x_i at its marked phase.
  No assertion is made for gcd(K,A)=1.
status: open
depends_on: []
created: 2026-10-29T03:34:08Z
updated: 2026-10-29T03:40:06Z
---

# theory/g0_cycles/literal_compensation/L10621_fold_or_actual_factor

[[theory/g0_cycles/literal_compensation/_index|..]]

***

**Standing.** Open and author-recorded, without a proof tier or independent whole-statement review.
The assertion is open; finite tests do not establish it. No solution of L526 is claimed.

[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/half_folds/_index|The half-fold sketch states the source-conditioned use and its remaining ordinary-source gap]].
[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/half_folds/evidence/_index|The evidence contract gives the exact inputs, finite domains and replay instructions]].
From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/half_folds/evidence/main.py`.
Checks remain active under optimization; they do not prove an open supply assertion.

The exact consumers of the two alternatives are the cyclic carry
formula and [[theory/g0_cycles/literal_compensation/L10620_actual_factor_closure/_index|L10620's actual-factor closure criterion]].
The broader fold assertion is refuted by
[[theory/g0_cycles/literal_compensation/L10617_above_forcing_fold_assertion/_index|L10617's native125 counterexample, repaired by its actual three-step factor]].
The below-forcing native191 example explains the min(x)>b hypothesis.

The two finite native minimum populations, targeted empty-class search
and source half-block join are described in the linked research and
evidence pages. No checked source satisfying these hypotheses defeats
both alternatives. The qualifying population is small; this is only a
first test. In particular, algebraic cancellation E|C(e) does not
already prove the alternative.

If proved, this assertion would rule out gcd(K,A)>1 for a GLOBALLY
LEAST hypothetical nontrivial ordinary source. Both alternatives
give an ordinary target of smaller primitive period; its reduced
slope is below two, or its word is not (2)^n, so it is nontrivial.
This conditional implication does not exclude all nonminimal sources
by itself and leaves the coprime-total case open. No strictly weaker
keystone classification or independent referee warrant is asserted.

## Roadmap

Prove or refute the stated fold-or-factor implication. The coprime-total ordinary branch also remains open.
