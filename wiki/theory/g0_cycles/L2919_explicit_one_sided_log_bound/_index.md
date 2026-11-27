---
name: theory/g0_cycles/L2919_explicit_one_sided_log_bound
desc: "An explicit one-sided logarithm bound from three symmetric polynomial factors, with elementary denominators and an integer sign transfer."
tags: []
sources: []
id: L2919
statement: |
  Let n,c be integers with n>=2^65536, 0<c<n/2, and
  Lambda=c log(4/3)-n log(9/8)>0. Then
  Lambda>(37/42) exp(-12288) n^(-14/3).
  All constants and the threshold are explicit. The proof uses
  elementary factorial bounds and symmetric rational integrals;
  it assumes no external effective logarithm estimate.
status: proved
tier: 0
lean: Collatz.L2919.claim
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-11-06T20:43:05Z
---

# theory/g0_cycles/L2919_explicit_one_sided_log_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2919_explicit_one_sided_log_bound/_proof|_proof]]: Exact denominator clearing, positive residues, explicit real integral estimates and a one-sided integer transfer.

[[theory/g0_cycles/L2919_explicit_one_sided_log_bound/evidence/_index|evidence/]]: Exact rational analytic certificates, elementary least-common-multiple guards and symmetric partial-fraction tests.

[[theory/g0_cycles/L2919_explicit_one_sided_log_bound/lcm|lcm]]: Elementary factorial and prime-power proof of an explicit least-common-multiple bound.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) includes
the finite denominator argument, a least-common-multiple estimate,
explicit integral bounds, and the sign transfer to a nonzero integer.
The [exact evidence](evidence/_index.md) checks the rational analytic
certificates and small algebraic instances. It supplies no independent
verification tier. A
[focused independent refutation attempt](evidence/verify/focused_bound/_index.md)
failed to refute the bound and asserts no tier. Its subject is retained
in `evidence/assets/focused_bound_subject/`; the current [lcm.md](lcm.md)
differs from that copy only in the wording of the two sentences comparing
its bound (1) with a cruder bound, which touches no statement, proof step,
estimate, code or input.
The declaration named in the `lean:` field, `Collatz.L2919.claim`, exists
in the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the card stays author-recorded (tier 0).

The sign condition and coefficient sector are essential to the displayed
argument. This is not an absolute-value estimate for arbitrary linear forms.
The bound is used by
[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_index|L2920]]
to close a specified restricted return class, not the full cycle conjecture.
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]]
combines it with that finite certificate to remove the threshold at a
weaker explicit constant and bound every hypothetical integer cycle's
minimum by (2^18433/3)K^(17/3).

The symmetric integral is inspired by Q. Wu and L. Wang, *On the irrationality
measure of log 3*, Journal of Number Theory 142 (2014), 264–273,
[DOI 10.1016/j.jnt.2014.03.007](https://doi.org/10.1016/j.jnt.2014.03.007).
The three-factor construction and every estimate used here are derived
directly. No theorem, asymptotic rate, or unprinted threshold from that
paper is a premise.

## Roadmap

The stated one-sided bound has no remaining obligation at author standing.
Removing its sign and sector restrictions is not part of this claim.
