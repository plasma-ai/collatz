---
name: theory/g1_tower/L765_perron_schedule_seed_transcendence
desc: |
  Open finite-cone value-independence claim with direct DIV*/TENDING
  and functional arguments. The supplied proof's general analytic
  source inference fails; the required exact-unit value consequence
  remains an explicit unresolved arithmetic obligation.
tags: []
sources: []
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
status: open
depends_on: []
created: 2026-10-20T01:15:00Z
updated: 2026-12-04T02:12:50Z
---

# theory/g1_tower/L765_perron_schedule_seed_transcendence

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L765_perron_schedule_seed_transcendence/_proof|_proof]]: Proof of the finite-cone Perron theorem: exact word and joint carrier,
functional independence, TENDING membership, finite intersections with
proper torus cosets, and value independence from the arbitrary-place
S-unit theorem with explicit projective-height control.

[[theory/g1_tower/L765_perron_schedule_seed_transcendence/_refutation|_refutation]]: Failure of L765's supplied general analytic source inference.
A common-scale family satisfies the printed near-unit hypotheses
while escaping the coset and finite-ratio conclusions. The exact-unit
L765 statement remains unresolved.

[[theory/g1_tower/L765_perron_schedule_seed_transcendence/evidence/_index|evidence/]]: Exact finite controls for L765: cone inequalities, recurrence matrix,
support and valuation conventions, TENDING clearance formulas, and
literal, block, and ten-variable seed residues modulo 2^16384,
with sign, normalization, and matrix mutations.

***

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter studies
the TENDING tower horn; this proposed claim concerns natural seeds for
one explicit family of words in that horn]].

## Significance

The proposed conclusion includes TIF* for a specified infinite family of
Perron schedules and the stronger independence of two individual series
values with 1. The supplied argument does not establish that whole
conclusion: its general analytic source inference fails, as the
[_refutation.md](_refutation.md) explains. The direct membership and
functional arguments remain distinct from the unresolved value step.
Seed transcendence alone follows at author standing from
[[theory/g1_tower/L821_primitive_matrix_seed_transcendence/_index|L821's
separate primitive-matrix argument]], which does not prove the stronger
individual-value independence here. The literal word starts with the displayed first run; no
unstated prefix or rescaling of its seed is used.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/_index|Perron
route explains the ten-variable carrier and the scope of this family]].
This is not a theorem about every Perron schedule or the full L527 horn.
There is no asserted realization by a nonnegative integer: transcendence
excludes that realization.

**Proof and source.**

The [_proof.md](_proof.md) retains the submitted argument: recurrence
estimates, the exact signed-stream identity, functional independence and
infinite DIV*/H1 precede a defective value-independence inference.
Its proposed external arithmetic input is
[[../library/corvaja_zannier_2005_ens/_index|Corvaja–Zannier's
Theorem 1 on S-unit points and analytic values at an arbitrary place]]
(2005, printed page 78). The source is used at a place above 2, with
algebraic coefficients and all four height hypotheses checked explicitly.
The library card is claims checked; the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/source_audit|source
audit records the additional proof reading and the imported arithmetic
lemmas]]. This is an application of that published theorem, not a new
general nonarchimedean Mahler lifting theorem.

The library card's consumer description covers the separate AF import;
its catalog entry for this direct application remains to be completed.
The precise source use and qualifications for this claim are the ones
stated here and in the source audit.

The exact common-scale family in [_refutation.md](_refutation.md)
contradicts the printed general formulations of Lemma 3, Theorem 1 and
the first conclusion of Proposition 3. It is not an exact-unit family
for one fixed finite set of places, so it does not refute the
specialization needed here or L765's statement. It does defeat the
submitted appeal to the general theorem. Further composition must retain
the needed exact-unit consequence as an unproved premise.

No project claim is a proof premise. L601 supplies the name TIF* and
L577(E) supplies the comparison with the TENDING clearance formulation;
the seed and word-level clearance arguments are proved directly here.
Their wider equivalence and realized-orbit theorems are not needed.

## How to verify

Read the proof, especially the distinction between projective height and
the sum of coordinate heights in the source application. From the repository
root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L765_perron_schedule_seed_transcendence/evidence/main.py
```

The evidence checks the finite cone certificates, the matrix conventions,
and three constructions of the seed modulo 2^16384, with mutation controls.
It does not certify transcendence, infinite membership, or the source theorem.

## Current standing

Open, with no tier. The [independent whole-conclusion review](evidence/verify/report.md),
examined on 2026-10-20, gives the submitted proof the verdict **proof
defective; statement unresolved**. A separate [independent contract
grade](evidence/verify/grade.md) passes the review as an adverse examination;
it supplies no whole-statement acceptance. The reviewer and grader were
distinct, each using gpt-6-astra in a fresh context, separate from authorship.
The initial statement and proof snapshots, exact source counterexamples,
keeper closure and [materiality ruling](evidence/verify/isolation.md) are
retained in the [verification account](evidence/verify/_index.md).
The general near-S-unit source inference is refuted, while the needed
fixed-S exact-unit specialization and the L765 statement are not refuted.
The surviving elementary, analytic and positional findings keep their
exact reviewed scopes; the separate arithmetic implication remains
conditional on its two explicitly imported, unexamined original
arithmetic proofs. Finite controls do not establish value independence.
No tier or Lean warrant is asserted.

## Roadmap

- [ ] Supply a complete exact-unit value argument with its arithmetic
  inputs justified independently of the refuted general formulation.
- [ ] Independently examine that repaired whole formulation and retain its
  accepted verification record.

A conditional alternative uses the place-two Subspace-Theorem small-sum
input and projective finiteness for nondegenerate exact-unit zero sums.
Those two arithmetic inputs must be established at the precise scope
consumed; the failure of the general near-unit theorem proves neither
their failure nor their applicability. Extending the family or proving
only seed transcendence does not settle individual-value independence.
