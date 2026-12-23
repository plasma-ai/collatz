---
name: theory/g1_tower/L765_perron_schedule_seed_transcendence
desc: |
  On a finite cone of Perron schedules the two series values and 1
  are linearly independent over the algebraic numbers by the finite-place
  Subspace Theorem. The words satisfy DIV*/TENDING and have
  transcendental 2-adic seeds.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513–590, equation (1.1).
id: L765
statement: |
  Let W_0,...,W_4 and N_0,...,N_4 be positive integers, and extend
  both sequences by U_{j+5}=U_{j+1}+U_j. Put
  d_j=W_{j+1}-W_j, g_j=N_{j+1}-N_j-d_j,
  Q_j=3d_{j+1}-2g_j, D_j=5d_j-Q_j, and h_j=3W_j-2N_j.
  Suppose each of the six streams d_j, g_j, D_j, Q_j,
  Q_{j+1}-Q_j, h_{j+1}-h_j is strictly positive for j=0,...,4.
  Define the literal word w=product_{j>=0} 1^{d_j}0^{g_j}.
  For O_t=sum_{s<t} w_s, put S_t=sum_{s<t} w_s 2^s/3^{O_{s+1}},
  P_t=3^{O_t}/2^t, and nu(w)=-lim_t S_t in Z_2. Define a_t
  as the number of consecutive ones starting at t (zero at a zero),
  B_t=3a_t-2t, and pd(t) by B_t>=B_s for all s>=t.
  Then P_t(1+S_t) tends to infinity in R, and for every integer V>=0
  there is K>=0 such that t>=K and pd(t) imply a_t>V. There are infinitely many
  pd anchors. The seed nu(w) is transcendental over Q; in particular
  it has infinitely many nonzero binary digits.

  More precisely, let M act on columns by
  M(u_0,...,u_4)^t=(u_1,u_2,u_3,u_4,u_0+u_1)^t, and let
  T=diag(M,M) act monomially on z=(x_1,...,x_5,y_1,...,y_5).
  For q_j=e_1^t M^j set F_1(z)=sum_{j>=0} x^{q_j} and
  F_2(z)=sum_{j>=0} y^{q_j}. For 0<=i<=4 put
  alpha_{i+1}=2^{N_{i+1}}/3^{W_{i+1}} and
  alpha_{i+6}=2^{N_i+d_i}/3^{W_{i+1}}.
  These functions converge in the open unit polydisc over C_2;
  1,F_1,F_2 are linearly independent over Qbar(z), and
  1,F_1(alpha),F_2(alpha) are linearly independent over Qbar in C_2.
  The exact identity is
  -nu(w)=1+(3^{W_0}/2^{N_0})(F_1(alpha)-F_2(alpha)).
  The six finite positivity tests hold for
  W=(30,35,41,48,56), N=(40,47,55,64,75), and for every simultaneous
  positive integer multiple of these two initial vectors.
status: proved
tier: 0
depends_on: []
created: 2026-10-20T01:15:00Z
updated: 2026-12-22T21:29:39Z
---

# theory/g1_tower/L765_perron_schedule_seed_transcendence

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L765_perron_schedule_seed_transcendence/_proof|_proof]]: The run sums give the seed identity. The finite-place Subspace
Theorem confines a tail and a fixed number of terms to finitely
many proper subspaces under a putative value relation. Growing
valuation gaps exclude each subspace.

[[theory/g1_tower/L765_perron_schedule_seed_transcendence/_refutation|_refutation]]: Failure of L765's supplied general analytic source inference.
A common-scale family satisfies the printed near-unit hypotheses
while escaping the coset and finite-ratio conclusions. The direct
Subspace Theorem proof of L765 avoids that inference.

[[theory/g1_tower/L765_perron_schedule_seed_transcendence/evidence/_index|evidence/]]: Exact finite controls for L765: cone inequalities, recurrence matrix,
support and valuation conventions, TENDING clearance formulas, and
literal, block, and ten-variable seed residues modulo 2^16384,
with sign, normalization, and matrix mutations.

***

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter studies
which infinite words can have nonnegative integer seeds]]. The words
in this finite cone satisfy DIV*/TENDING and have transcendental seeds.

## Significance

The two series values at alpha are linearly independent together
with 1 over the algebraic numbers. Their signed difference gives the
seed by the stated identity. This proves TIF* throughout the cone.
The first run starts at time zero, and the factor 3^{W_0}/2^{N_0}
in the identity accounts for that choice.

[[theory/g1_tower/L821_primitive_matrix_seed_transcendence/_index|L821
proves seed transcendence at tier 1 for a wider primitive-matrix
class]]. It does not give the independence of the individual values.
The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/_index|Perron
route compares the two results]].

## What it does not give

The six positivity tests are sufficient conditions. This result
does not cover every Perron schedule or the full L527 horn.
It does not assert algebraic independence of the two values or
supply a general lifting theorem over C_2.

## How to verify

Read the [proof](_proof.md). Check the boundary term in (3), the
normalization in (6) and the clearance test (11). In Section 7,
fix the coefficient field before choosing the block count J.
Check the product of local forms with projective height, then apply
the valuation gaps to the coefficients of a single fixed exceptional
relation. From the repository root run

```sh
uv run --no-sync python wiki/theory/g1_tower/L765_perron_schedule_seed_transcendence/evidence/main.py
```

The evidence checks the finite cone certificates, the matrix conventions,
and three constructions of the seed modulo 2^16384, with mutation controls.
It does not certify transcendence, infinite membership, or the source theorem.

## Current standing

Proved, tier 0, by the author argument in [_proof.md](_proof.md).
No independent acceptance of this proof or Lean warrant is asserted.

**Dependency roles.** Value independence and hence transcendence use the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place
Subspace Theorem as stated by Evertse and Ferretti (2013), equation (1.1)]].
It gives a finite union of proper subspaces over the coefficient field
in dimension 2J+1. Only at the chosen place above 2 does one form
differ from a coordinate. The library checked the statement on
pages 513–514 against the print. Its proof is an external input.
No project claim is a premise. L601 supplies the name TIF* and L577(E)
the comparison with the TENDING clearance formulation.

**Scope of the adverse review.** The
[independent review](evidence/verify/report.md) of 2026-10-20 found
the [submitted proof](evidence/assets/verification_2026_10_20/reviewed/assets/proof.md)
defective and left the statement unresolved. The
[separate grade](evidence/verify/grade.md) passed that adverse examination.
The [verification account](evidence/verify/_index.md) preserves the
reviewed text, findings and isolation ruling. The [counterexample](_refutation.md)
defeats the general near-unit theorem invoked in the submitted Section 7.
It leaves the fixed-S exact-unit case untouched. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/source_audit|source
audit traces that coset argument and its unresolved premise]].

The statement is unchanged. Sections 1 and 6 spell out the spectral
and character arguments. Section 7 replaces the reviewed value argument
with a direct proof using (1.1). It needs neither the coset premise
nor the two arithmetic inputs in the review's conditional alternative.
The review does not cover this replacement.

## Roadmap

- [x] Prove joint value independence without the failed near-unit inference.
- [ ] Independently examine the full proof including the fixed system
  of forms and the exclusion of its exceptional subspaces.
