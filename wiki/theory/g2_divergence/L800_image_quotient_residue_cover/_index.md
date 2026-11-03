---
name: theory/g2_divergence/L800_image_quotient_residue_cover
desc: |
  L800: common minor content reduces the clearing factor in a pivot
  quotient. A certified fundamental domain on selected free columns
  gives a full integral rational span with an explicit height bound.
tags: []
sources: []
id: L800
statement: |
  Let A be a full-row-rank integer r by n matrix, n>r. Put
  L=A Z^n, let g be the gcd of all maximal minors, and let D be
  their largest absolute value. Choose an invertible column minor
  B=A_I with determinant Delta, and write J for the free columns.
  Suppose psi:L/B Z^r -> Z/dZ is surjective, d>=1, with a free
  column j_0 having unit image. Let gamma be a positive divisor
  of g and put kappa=|Delta|/(gamma d), an integer.
  For J_0 contained in J, containing j_0 and of size m, let
  b_1,...,b_m be independent integer vectors in
  K_0={x in Z^J_0: sum_j psi(A_j)x_j=0 modulo d}.
  Put T=max_i ||b_i||_infinity, R=(1/2)sum_i ||b_i||_infinity,
  U=max(T,1,R), and S=max(mT,1+mR).
  Then ker_Q A is spanned by n-r integer vectors, of heights
  at most max(kappa U,S D/(gamma d)). They are obtained by
  adjoining to the anchor basis one vector e_j-y_j for each
  j in J\J_0, where y_j is an integral anchor representative
  of psi(A_j) with ||y_j||_infinity<=R, and lifting a free
  vector x by free part kappa x and pivot part
  -kappa B^(-1) sum_j x_j A_j. Neither a basis of L nor
  generation of K_0 over Z is required.
  In particular, for n=2r+1, r>=2, if
  T,R<=2^(r/2) and max(kappa,D/(gamma d))<=2^(3r), the
  entire family has height at most 2^((9/2)r).
status: proved
tier: 0
lean: Collatz.L800.claim
depends_on: []
created: 2026-10-20T21:36:16Z
updated: 2026-10-20T21:36:16Z
---

# theory/g2_divergence/L800_image_quotient_residue_cover

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L800_image_quotient_residue_cover/_proof|_proof]]: Proof of L800 by the index of the actual column image, rounding in
a certified congruence fundamental domain, and an integral pivot lift.

***

This refines the cyclic lifting construction by using the column image
L before clearing the kernel of its character. It also replaces a
separate two-coordinate reduction for every free column by a complete
residue cover on selected columns. The remaining free directions are
then filled by exact integer representatives.

**Standing.** Elementary author proof by Plasma AI, tier 0, in
[_proof.md](_proof.md). No geometry-of-numbers or external height theorem
is a premise. The finite applications and small arithmetic controls are
checked by
[[theory/g2_divergence/L801_residue_cover_height_separation/_index|L801's
literal-window comparison]]. The declaration named in the `lean:` field,
`Collatz.L800.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded (tier 0).

The arithmetic hypotheses are substantive. A Z-basis of K_0 can be
certified by its congruences and absolute determinant d, because the
unit anchor makes K_0 have index d. This stronger certificate is used
in the finite test; a nonzero determinant and all congruences already
suffice for the theorem. No determinant alone bounds T or R. Nor is
a character onto Z/d enough to ignore its remaining kernel: the exact
clearing factor is retained.

If the character is given by a rational row v, it suffices to check
that vA is integral, that every entry of vB is divisible by d, and
that vA_(j_0) is a unit modulo d. Integrality on the column image is
enough; v need not be integral on all of Z^r.

For the integer-character notation of
[[theory/g2_divergence/L784_cyclic_congruence_kernel_span/_index|L784's
pivot lift]], |Delta|=hd. A certified common divisor gamma of all
maximal minors replaces its clearing factor h by h/gamma and its
bound by max((h/gamma)U,S D/(gamma d)). Taking gamma=g is allowed
when the whole content has been certified. A sampled gcd is not such
a certificate.

## Roadmap

The conditional construction is complete. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/residue_cover|residue-cover
investigation]] tests its strong quantitative premise and keeps the
unbounded same-level height obligation open.
