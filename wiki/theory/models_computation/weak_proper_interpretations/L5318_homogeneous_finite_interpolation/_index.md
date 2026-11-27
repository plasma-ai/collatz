---
name: theory/models_computation/weak_proper_interpretations/L5318_homogeneous_finite_interpolation
desc: "A positive homogeneous readout on a fixed two-coordinate encoder can fit any finite set of binary comparisons while remaining uniformly proper."
tags: []
sources: []
id: L5318
statement: |
  Let F=2((1,0),(1,1)), T=2((1,1),(0,1)), s=(1,1), and choose M>=2 distinct binary words with states v_i=A_w(i)s. Put d=M-1, B_i(z)=product_{j!=i} det(v_j,z)/det(v_j,v_i), R(z)=sum_i B_i(z)^2 and C=sum_i(v_i,1^(2d)+v_i,2^(2d)). Then R is a positive-away-from-zero homogeneous polynomial of degree 2d, R(v_i)=1, and R(A_w s)>=(2/C)(3/2)^(d|w|) for every binary word w. Thus every comparison between chosen states is equality. For the 24 endpoint states specified in the proof, the resulting degree-46 value nevertheless fails at the literal shortcut step 31->47.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T19:20:00Z
updated: 2026-10-26T19:30:38Z
---

# theory/models_computation/weak_proper_interpretations/L5318_homogeneous_finite_interpolation

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5318_homogeneous_finite_interpolation/_proof|_proof]]: Cardinal homogeneous polynomials fit finitely many projective states and have an explicit uniform lower bound.

[[theory/models_computation/weak_proper_interpretations/L5318_homogeneous_finite_interpolation/evidence/_index|evidence/]]: Exact cardinal interpolation and a literal counterexample to the resulting degree-46 value.

***

Binary words omit the actual leading 1, with f for a zero bit and t for a
one bit. State vectors are columns and A_w=A_(last)...A_(first), so letters
act in reading order, with A_f=F and A_t=T. The shortcut map is
C(n)=n/2 for even n and C(n)=(3n+1)/2 for odd n.

## Meaning and construction

The quantifier is one readout for each finite set; no single readout is
asserted to fit all words. The [proof](_proof.md) supplies the cardinal
polynomials, positive lower bound and fixed finite counterexample.

The state dimension stays two, but the readout degree grows with the
number of fitted states. Thus finite fitting is not a certificate of
weakness. In fact [[theory/models_computation/weak_proper_interpretations/L5319_weighted_encoder_obstruction/_index|the weighted-encoder obstruction]] excludes
every continuous positive homogeneous readout on these fixed matrices.
That theorem is context only: the construction and its 31->47 witness
are proved directly here.


## Standing and verification

Author-recorded proof, tier 0. No independent whole-statement verification is claimed.

Check the [general proof](_proof.md), then from the repository root run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5318_homogeneous_finite_interpolation/evidence/main.py`. The exact rational checker reconstructs the degree-46 cardinal polynomials, verifies their interpolation identities and selected comparisons, and checks the strict 31->47 failure. Expected runtime is a few seconds.

## Roadmap

The stated result has no remaining mathematical gap. The construction of a
finite weak proper value remains open in the
[[research/models_computation/weak_proper_interpretations/_index|whole-target sketch]].
