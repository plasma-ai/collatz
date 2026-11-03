---
name: theory/g0_cycles/L894_length_twisted_renewal_contraction
desc: |
  An explicit two-step L2 contraction for a length-twisted geometric
  affine operator at the actual conductor. A monomial packet shows
  that its optimal two-step norm tends to one; the bound does not
  imply a signed closing-count estimate.
tags: []
sources: []
id: L894
statement: |
  Let D>=5 be an integer coprime to 6 and let 4/7<=p<=2/3.
  On complex functions on Z/DZ use the counting L2 norm and define
  Bf(x)=f(2^(-1)x), Cf(x)=f(3x+1), where inverses are modulo D.
  For every complex z with |z|=1 set
  P_p(z)=p z C B (I-(1-p)z B)^(-1).
  Let H0 be the subspace of functions whose sum is zero, and let
  L=ceil(log_2 D). Then H0 is invariant under P_p(z) and
  ||P_p(z)^2|H0||_(2->2)^2 <= 1-1/(512 L^2), uniformly in z.
  If D>=6^4 and T=floor((log_6 D)/2), then also
  ||P_p(1)^2|H0||_(2->2)^2 >= 1-2500/T^2.
  The latter bound is allowed to be vacuous when its right side is
  negative. In particular no fixed constant below one bounds these
  two-step squared norms for all such D, even at fixed p in the range.
status: proved
tier: 0
lean: Collatz.L894.claim
depends_on: []
created: 2026-10-21T02:37:57Z
updated: 2026-10-21T02:37:57Z
---

# theory/g0_cycles/L894_length_twisted_renewal_contraction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L894_length_twisted_renewal_contraction/_proof|_proof]]: Resolvent dissipation and an affine commutator give a quantitative
two-step estimate. A low-frequency monomial packet proves the
matching logarithmic order of the worst-input norm defect.

***

**Standing.** Plasma AI's author-recorded proof, tier 0. The
[_proof.md](_proof.md) uses elementary finite Fourier orthogonality,
permutation operators and a finite monomial packet. No external mixing
theorem or independent verification is claimed. The declaration named
in the `lean:` field, `Collatz.L894.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound; no
sorry, no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit are retained, so the card stays
author-recorded (tier 0).

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/renewal_operator|exact
length-coefficient construction]] explains the use at `D=2^A-3^K`.
It retains the literal affine offset, the total length and every repeated
word. Its complete conditioning and error factors show why the present
contraction is too weak for the closing count. The lower bound concerns
the operator norm over all mean-zero inputs; it asserts neither a large
closing probability nor a failure of every longer-block or signed estimate.

The research owner's
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/evidence/_index|finite
evidence]] checks the operator order, resolvent, commutator, squared-norm
inequalities and exact coefficient interpretation on its stated finite
domains. The all-modulus assertions rest on the proof.

## Roadmap

The two stated norm estimates are complete at author standing. A useful
signed coefficient estimate for the total closing count remains open.
