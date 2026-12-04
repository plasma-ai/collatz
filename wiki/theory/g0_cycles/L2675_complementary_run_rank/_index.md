---
name: theory/g0_cycles/L2675_complementary_run_rank
desc: "Complementary whole-pair shifts can both increase maximum despite positive literal closure and full polynomial certificates."
tags: []
sources: []
id: L2675
statement: |
  Let e be a positive odd integer 3x+b cycle with b>0 odd, primitive
  period K, cyclic blocks 11 2^t with t>=2, and anchor e_0=2.
  For each nonempty proper subset S of its one-pairs, form v_S by
  lowering the two corresponding prefix heights by one; form v_Sc
  using the complementary pairs. Put f_i=e_i+z_(i+1)-z_i with z the
  indicator of second-one positions, G=Y^K-2^sum(e), and P=R_f.
  Suppose P is invertible modulo G over Q, both targets are positive
  odd integer cycles, and each degree<K quotient F=R_v/P modulo G
  has all coefficient denominators and the denominator of F(-2)/5
  prime to D=2^sum(e)-3^K. Then at least one target has strictly
  smaller original primitive rank than the source.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T14:01:42Z
---

# theory/g0_cycles/L2675_complementary_run_rank

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2675_complementary_run_rank/_refutation|_refutation]]: Tails two, three and four give two fully admitted complementary targets with larger original rank.

***

**Standing.** Author-recorded counterexample, tier 0. No independent
review or Lean warrant is claimed. See [_refutation.md](_refutation.md).
Here R_w(Y)=sum_i 2^S_i Y^(K-1-i), and all indices are zero-based.

The virtual recipe and coefficient conditions are stated explicitly;
the refutation verifies them and every actual source and target row
directly. [[theory/g0_cycles/L2668_virtual_filter_descent/_index|The virtual-filter theorem]]
provides the surrounding integrality method, but its rank theorem
requires nonnegative coefficients and is not the statement refuted here.

[[theory/g0_cycles/L2674_positive_inverse_run_descent/_index|The positive-inverse inequalities repair the rank step conditionally]].
The [[research/g0_cycles/trace_integrality/joint_run_shifts/_index|joint-run research]]
retains full-admitted successes and the open ordinary-source supplier.
The exact witnesses and checker are in the
[[research/g0_cycles/trace_integrality/joint_run_shifts/evidence/_index|shared evidence owner]].

## Roadmap

The stated implication is refuted at changed forcing. No ordinary-source
countercycle is asserted, and ordinary-only selection remains open.
