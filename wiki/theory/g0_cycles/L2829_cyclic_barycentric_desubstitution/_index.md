---
name: theory/g0_cycles/L2829_cyclic_barycentric_desubstitution
desc: "A cyclic weight-mass criterion constructs a literal shorter word, with full conductor bounds and a decorated inverse; coverage remains conditional."
tags: []
sources: []
id: L2829
statement: |
  Let w=(e_i) be a primitive positive-exponent word of counts
  (K,A)=(rt,rR), r>=2, with 2^R>3^t. For indices modulo K put
  H_(i,j)=sum_(a=0)^(jt-1) e_(i+a)-jR, 0<=j<r, and
  W_i=sum_j 2^H_(i,j)=O_i*2^s_i, where O_i is positive odd and
  s_i is an integer. Suppose every O_i equals O. Then
  f_i=e_i+s_(i+1)-s_i is a positive, t-periodic exponent sequence
  with clock R on t positions. For any positive rational literal
  source x_i at positive forcing d, the barycentres
  y_i=sum_j 2^H_(i,j)*x_(i+jt)/W_i satisfy y_(i+t)=y_i and
  2^f_i*y_(i+1)=3*y_i+d. At odd integer forcing d with integral
  source phases, each reduced denominator of y_i divides
  gcd(O,2^R-3^t), with full prime powers. Thus coprimality makes
  the entire target a positive odd integer cycle. Equivalently at
  unit forcing its conductor divides gcd(2^R-3^t,q(w)*O).
  Retaining w and the distinguished source phase gives an explicit
  inverse from y_i to x_i. If log_2(3)<R/t<2 and the target is
  integral, it is nonconstant and has actual primitive period at
  most t<K. For the displayed barycentre, literal one-step rows
  require O_i to be constant. When r=2, constancy is impossible
  for a primitive source having an equal-count half cut.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T01:49:30Z
---

# theory/g0_cycles/L2829_cyclic_barycentric_desubstitution

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2829_cyclic_barycentric_desubstitution/_proof|_proof]]: Cyclic clock weights, literal barycentric rows, full denominator cancellation, inverse recovery and the equal-half obstruction.

***

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean warrant is claimed.

The word f is constructed from the source clocks. Its carry membership
is a conclusion under the stated hypotheses, rather than a separately
supplied target. The criterion is not asserted for all ordinary sources.
The [[research/g0_cycles/nonaffine_words/native_traces/folds|trace tests and failures]]
give its precise place in the period-descent argument.

**Verification.** The [[theory/g0_cycles/L2829_cyclic_barycentric_desubstitution/_proof|proof]]
contains the full argument. Run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/native_traces/evidence/trace_folds.py`
for exact examples, countercontrols and finite construction tests.

## Roadmap

The conditional construction is complete at author standing. Source
coverage, including an alternative on the equal-half and coprime-count
branches, remains open. This is not a proof of L526.
