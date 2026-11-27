---
name: theory/models_computation/L11244_cofinal_useful_contact_families
title: "Cofinal useful quadratic families with an explicit integer lift price"
desc: "A nilpotent contact shift gives a whole useful family at every normal Hankel block after one contact is removed; its full integer and primitive original prices remain explicit."
tags: []
sources: []
id: "L11244"
statement: "Let J>=1, D=J+1, K=2J-1, and let e be a binary word through index D+K-1 with H_J=(e_(i+j))_(0<=i,j<=J) nonsingular. Choose t with e_(t-1)=1 and put L_i=Y_i-e_(i-1)Y_t and L_i^-=Y_(i-1)-e_(i-1)Y_(t-1), for 1<=i<=D, i!=t. Let P_a run through L_i L_j, i<=j, let Z_a=L_i^- L_j, and let C be the first K coefficient rows of P_a(phi), phi_i=sum_(m>=0)e_(i+m)z^m. Then C has full row rank. For any positive integer delta and integral A with CA=delta I, the quadratics F_a=delta P_a-sum_b(AC)_(b,a)P_b and G_a=delta Z_a-sum_b(ASC)_(b,a)P_b, where S is the lower jet shift, have contact K and norm at most B=4(delta+max_a{norm1((AC)_a),norm1((ASC)_a)}). For coprime p>q>0 and qY_(i+1)=pY_i+(p-q)e_i, their common source zero set is exactly the intersection of that affine line with span((1,0,...,0),(0,e_0,...,e_(D-1))); consequently some member is nonzero at every positive ordinary source. Every prime of the integer image index divides det H_J. An infinite positive native 243/128 path would supply such families cofinally, even with odd det H_J. Each native member retains the full general quadratic primitive price stated in the proof; no cofinal upper bound on B is asserted."
status: "proved"
tier: 0
depends_on: ["L11234", "L11240", "L11243"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T23:25:28Z
---

# Cofinal useful quadratic families with an explicit integer lift price

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11244_cofinal_useful_contact_families/_proof|_proof]]: Boundary multiplication, constant-loss contact rank, nilpotent-shift nonvanishing and the fully paid original-source consumer.

[[theory/models_computation/L11244_cofinal_useful_contact_families/evidence/_index|evidence/]]: Complete integer inverse witnesses, every family contact and original price, binary rank and boundary censuses, and native nonunit and fixed-source controls.

[[theory/models_computation/L11244_cofinal_useful_contact_families/metric|metric]]: Native families, nonunit indices, primitive-content failures and fixed-source controls isolate the remaining cofinal coefficient bound.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) supplies
the construction, its cofinal acquisition and its exact cost. The
[evidence](evidence/_index.md) checks the retained integer inverses,
entire families, source identities and primitive prices. No independent
examination or Lean proof is held.

**Dependency roles.**
[[theory/models_computation/L11234_recurrence_jump_source_survival/_index|L11234 supplies the recurrence-jump inequality]]
used in the cofinal selection; its field-independent proof is applied
to the binary word over finite fields.
[[theory/models_computation/L11240_homogeneous_source_images/_index|L11240 supplies finite endpoint substitution and the complete homogeneous original price]].
[[theory/models_computation/L11243_integral_source_zero_division/_index|L11243 supplies the integral formal image and universal-zero division]]
used to identify the boundary family. That identification is separate
from the nilpotent-shift nonvanishing proof.

The scalar delta pays the entire integer image, not just rational rank.
Its least possible value is the largest Smith invariant. The bound B
also pays the actual inverse columns. Odd determinant does not imply
a primitive image, and individual family members can vanish at the
positive source. [The metric tests](metric.md) retain both failures.

## Roadmap

The finite family and its cofinal acquisition are proved at author
standing. The remaining input in the
[[research/models_computation/source_arithmetic_tools/logarithms/homogeneous_contacts|useful-height construction]]
is B<=C(y_0)2^(epsilon K) at cofinal acquired indices, with
epsilon<log2(128^2/243), or a weaker bound using the actual primitive
contents of useful members. No such bound, native termination or
whole-conjecture consequence is claimed.
