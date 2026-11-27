---
name: theory/models_computation/L9541_exact_guarded_composition_certificates
desc: "Signed congruences, cyclic successors and a monotone rounding fixed point exactly encode the guarded source of a concatenated gap word."
tags: []
sources: []
id: L9541
statement: |
  Let w use G_A(d)=2d/3 guarded by 3|d and G_B(d)=floor((4d+1)/3).
  Put Q=3^|w| and s_i=i+#B in its first i letters. A positive d survives
  iff d+sum_(i:B) 3^(i-1)*2^(-s_i)*delta_i=0 mod Q for some integral
  delta_i in {-1,0,1}. Equivalently H(F(d))=d, where F composes in word
  order f_A(x)=2ceil(x/3), f_B(x)=floor((4x+1)/3), and H composes in
  reverse word order h_A(y)=3ceil(y/2), h_B(y)=floor((3y+2)/4).
  For a nonempty split UV, write G_U(r+Q_U*t)=v+P_U*t for its complete
  rows 0<=r<Q_U and 0<=v<P_U. If R_V is V's allowed source set mod Q_V,
  S=P_U^(-1)*R_V mod Q_V, b=P_U^(-1)*v mod Q_V, and ell is 1 for r=0
  and 0 otherwise, then mu(UV) is the minimum over rows of
  r+Q_U*(ell+dist(b+ell,S)), with dist the forward cyclic distance.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:33:10Z
updated: 2026-10-28T03:33:10Z
---

# theory/models_computation/L9541_exact_guarded_composition_certificates

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9541_exact_guarded_composition_certificates/_proof|_proof]]: Author-recorded proof of L9541, including its hypotheses, exact scope and limitations.

[[theory/models_computation/L9541_exact_guarded_composition_certificates/evidence/_index|evidence/]]: Complete small-word successor, signed-cylinder and rounding checks, the full S4-square row certificate, and source-preserving counterexamples.

***

Author-recorded proof, tier 0; no independent examination or formal verification.

The [[theory/models_computation/L9541_exact_guarded_composition_certificates/_proof|proof]] gives the
complete argument and its scope. The [local executable evidence](evidence/_index.md) reruns its finite checks. Finite checks support their stated
finite clauses; they are not an independent proof review or an asymptotic
survivor-floor certificate.

## Roadmap

Prove uniform exclusion of the cyclic intervals (or signed lattice boxes) for the dyadic powers at X=ceil(2^(eta*(j-1)*q_n))-1. Absolute source location is necessary by [[theory/models_computation/L9540_close_pairs_in_gap_domains/_index|L9540]].

The complete conditional consumer is the
[[research/record_depth_duality/characteristic_hard_factors/_index|characteristic hard-factor sketch]]. Its arithmetic floor,
arbitrary-path charge and matching FAST estimate remain separate obligations.
