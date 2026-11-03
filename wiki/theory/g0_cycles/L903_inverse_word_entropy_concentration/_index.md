---
name: theory/g0_cycles/L903_inverse_word_entropy_concentration
desc: |
  At positive roots congruent to -1 modulo 3^m, the complete weighted
  inverse-word law has bounded entropy and exponentially concentrated
  all-one prefixes. Uniform finite-horizon branching gain therefore
  fails; the roots vary with the horizon.
tags: []
sources: []
id: L903
statement: |
  Let 0<b<1/2, p=1-b, sigma=-log_2(b), rho=(3/4)^sigma,
  and B(b)=1+rho/(2(sigma-1)(1-rho)). For an integer m>=0 and
  a positive odd integer n congruent to -1 modulo 3^m, let
  Pi_(m,n,b) be the probability
  law on all length-m exponent words a_i>=1 for which successive
  R_a(x)=(2^a x-1)/3 are integers, assigning each word probability
  proportional to b^(a_1+...+a_m-m). All its intermediate values
  are positive odd integers. For every integer 0<=t<=m, the probability that
  a_1=...=a_(m-t)=1 is at least
  1-rho^(t+1)/(2(sigma-1)(1-rho)). For b<b'<1/2 and
  D=a_1+...+a_m-m, its exponential moment satisfies
  E[(b'/b)^D]<=B(b'). Its Shannon entropy, using natural logarithms,
  is at most log B(b)+log(1/b) log B(b')/log(b'/b), independently
  of m and n in the specified class. In particular n_m=2*3^m-1
  is an actual positive family with bounded total word entropy;
  for every fixed k the probability of a_1=...=a_k=1 tends to one.
status: proved
tier: 0
lean: Collatz.L903.claim
depends_on: []
created: 2026-10-21T07:13:58Z
updated: 2026-10-21T07:13:58Z
---

# theory/g0_cycles/L903_inverse_word_entropy_concentration

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L903_inverse_word_entropy_concentration/_proof|_proof]]: A first-arrival series at the negative fixed point has an explicit
exponential tail. Exact ternary matching transfers its whole word
law and exponential deficit moment to positive integer roots.

[[theory/g0_cycles/L903_inverse_word_entropy_concentration/evidence/_index|evidence/]]: Complete geometric exponent sums through four ternary levels
check the first-arrival bounds and tilted moments. Separate
bounded word controls verify the actual positive/negative match.

***

**Scope.** Every inverse exponent is retained, with its full geometric
weight and actual integrality condition. The conclusion concerns the
law normalized by its complete mass. It neither truncates large
exponents nor assumes that ternary digits are independent. The roots
grow with the horizon; this is not a counterexample to a bound with a
separate constant for each fixed root.

**Standing.** Proved by Plasma AI at author tier 0, without independent
verification. The proof uses the negative fixed point as a control and
transfers its entire finite-horizon exponent law to positive integers.
No negative point is asserted to lie in the positive domain. The
declaration named in the `lean:` field, `Collatz.L903.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the card stays author-recorded (tier 0).

**Significance.** The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/inverse_branching|inverse
branching attempt]] considers a nonlinear gain from dispersion of actual
inverse paths. This theorem refutes a uniform positive entropy rate, or
a uniform fixed-block dispersion credit, for the finite-horizon laws.
It does not identify those laws with a Green-weighted law or refute an
amortized fixed-root estimate.

**How to verify.** Read the [proof](_proof.md). The local
[[theory/g0_cycles/L903_inverse_word_entropy_concentration/evidence/_index|evidence]]
checks the complete geometric sums at small ternary levels and literal
positive/negative path matching. The infinite entropy bound rests on
the first-arrival argument, not the finite checks.

## Roadmap

The stated concentration and entropy bounds are proved at author
standing. A bound that charges the growing root height, or uses the
complete Green terminal weight, remains a different obligation.
