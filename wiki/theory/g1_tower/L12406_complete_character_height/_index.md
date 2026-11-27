---
name: theory/g1_tower/L12406_complete_character_height
desc: The support of the complete odd character yields a norm certificate with a quantified rank-only reduction loss.
tags: []
sources: []
id: L12406
statement: |
  Let Gamma be a rank-r Euclidean lattice, r>=1, and let
  tau not be in Gamma but 2tau be in Gamma. Let lambda be the
  minimum norm in tau+Gamma and mu the minimum norm in the full
  intrinsic dual with <v,tau> in Z+1/2. For any complete integer
  basis b_i, write 2tau=sum a_i b_i and chi_i=a_i mod 2. Then
  mu>=1/Bchi, where Bchi=max_(chi_i=1)||b_i||. Intrinsically, let
  beta be the least B such that the class of 2tau in Gamma/2Gamma
  is in the F2-span of classes of lattice vectors of norm at most B.
  Then mu>=1/beta, 2lambda/r<=beta<=2lambda, and beta<=Bchi.
  If the basis has Gram-Schmidt coefficients |mu_ij|<=1 and squared
  lengths d_(i+1)>=d_i/2, then Bchi<=2^(r/2+1)lambda. For a
  nonempty complete original weighted contact class at level t and grade n,
  Theta=2^(t+1)mu>=2^(t+1)3^n/Bchi,int, where Bchi,int uses the
  entire embedding scaled by 3^n. One fixed ordinary integer C
  gives Theta<=sqrt(C^2+1). No source-conditioned bound on Bchi
  or cofinal supplier on actual H1 is asserted.
status: proved
tier: 0
depends_on: [L12402]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T09:01:42Z
---

# theory/g1_tower/L12406_complete_character_height

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12406_complete_character_height/_proof|_proof]]: Odd dual pairing, a short-vector span modulo two and checked weak reduction prove the character norm inequalities.

***

Author-recorded proof, with no independent or formal verification claim.
The complete argument is in [_proof.md](_proof.md). The
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/module_images/evidence/_index|shared evidence owner rebuilds the exact finite inputs and distinguishes them from the general proof]].

**Dependency role.**
[[theory/g1_tower/L12402_weighted_complete_prefix_transport/_index|L12402 supplies the complete original weighted class and its ordinary-integer ceiling]]. The character and reduction inequalities are proved here for arbitrary lattices.

The certificate uses a complete basis and its complete character. It
selects which norms occur in the bound; it does not delete any even
character direction from the lattice, the dual or an update.
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/module_images/phase_obstructions|The integral-phase controls explain why short old support and a surviving gcd do not price a new lift]].

## Roadmap

The algebraic certificate is proved at author scope. Proving its height
bound cofinally on every actual H1 source remains open. Its rank loss
must be paid if the rank grows.
