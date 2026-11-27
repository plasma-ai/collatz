---
name: theory/g1_tower/L3983_cofinal_critical_faces
desc: An infinite critical subsequence has exact binary and ternary faces, a positive-root guard and an explicit remaining content price.
tags: []
sources: []
id: L3983
statement: |
  For epsilon_n=popcount(n) mod 2 and W_(a,N)=(3-epsilon_(a+i+j)),
  the dyadic determinants satisfy v2(det W_(0,2^m))=1 for m>=1,
  log2|det W_(0,2^m)|<=(m^2+7m)/2+log2(3), and infinitely many m
  have 3 not dividing det W_(0,2^m). The determinant W_(1,N) is odd
  exactly for N=0,3,4,5 modulo six. The integer resolvent recurrence
  in the proof gives an exact selection rule for the ternary-unit m.
  For the complete original Thue-Morse source xi after 1110 and the
  critical pencil D=det(q^(-4 binom(a+i+j,2)) A_(a+i+j)(X)), the
  primitive source valuation at a=0,N=2^m is
  H=(80N^3+81N^2-128N)/3+1. At a=1,N=2^m+2 on the selected
  infinite set it is H=(80N^3+201N^2+13N)/3, while the minimum
  coefficient three-valuation is k3=-37N^2-38N+31. Every root of
  these pencils lies in (-3,-1), all primitive coefficients can be
  chosen positive, and E_N=log2(||P||_1/|lead P|) lies in (N,2N).
  On the selected set, with l=log2(3) and the exact Vandermonde
  correction 0<V_N<N/100 defined in the proof, the primitive gain is
  log2 C6-(64l-80)N^3/3+(67-21l)N^2+(13-107l)N/3+31l+V_N-E_N.
  Here C6 is the full coefficient content coprime to six after prime
  normalization. No cofinal content dividend, upper bound on C6,
  irrationality of xi or L527 conclusion is asserted.
status: proved
tier: 0
depends_on: [L3969, L3981]
created: 2026-10-29T03:14:08Z
updated: 2026-10-29T03:14:08Z
---

# theory/g1_tower/L3983_cofinal_critical_faces

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3983_cofinal_critical_faces/_proof|_proof]]: Dyadic resolvent arithmetic and characteristic-two continued fractions settle both prime faces on an infinite critical selection.

[[theory/g1_tower/L3983_cofinal_critical_faces/evidence/_index|evidence/]]: Rebuild the complete finite subject with exact primitive coefficients, literal values and explicit controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
states the full scope and remaining gaps. No independent review or
whole-pillar conclusion is claimed.

**Dependency roles.** [[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|L3969 supplies the complete source]]. [[theory/g1_tower/L3981_two_prime_complete_price/_index|L3981 supplies the conditional prime faces]], whose residual conditions are discharged here on an infinite selection.

The [evidence](evidence/_index.md) rebuilds the exact finite tests and
controls. The infinite statements follow from the written argument,
not extrapolation from those tests.

## Roadmap

The stated result has no open proof step. Cofinal primitive height for
the actual source and acquisition on arbitrary H1 integer orbits remain
open in the [whole-source sketch](../../../research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/_index.md).
