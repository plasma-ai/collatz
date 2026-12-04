---
name: theory/models_computation/weak_proper_interpretations/L8309_rotating_reset_obstruction
desc: "A nontriangular rank-two rotating reset fails every PSD quadratic weak completion, including its exceptional three-bit parameter."
tags: []
sources: []
id: L8309
statement: |
  Let 0<a<1, A0=((1,-1,0),(0,a,-1),(a-1,1-a,0)),
  A1=((1,1,0),(0,1,1),(0,0,1)), and c1=(0,0,1).
  For arbitrary s,c0 in R^3 and any positive semidefinite quadratic
  form Q, initialize z(1)=s and z(2m+b)=Ab z(m)+cb.
  Then W(n)=floor(log_2 n)+Q(z(n)) fails W(Tn)<=W(n)
  at some n>=3 for the positive integer shortcut 3x+1 map T.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:30:11Z
---

# theory/models_computation/weak_proper_interpretations/L8309_rotating_reset_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8309_rotating_reset_obstruction/_proof|_proof]]: Stable source periods, expanding output modes, actual prefix differences and literal PSD faces exclude the rotating reset.

[[theory/models_computation/weak_proper_interpretations/L8309_rotating_reset_obstruction/evidence/_index|evidence/]]: Exact characteristic polynomials, initialized affine determinants, suffix visibility and literal finite carry checks for the rotating reset.

***

The [proof](_proof.md) compares actual repeated binary blocks and keeps the
readout kernel. Three bottom suffixes force Q to vanish on the zero-map
image. Even weakness then forces Q=0, contradicting 3->5.

The zero map has rank two and characteristic polynomial
t(t^2-(a+1)t+1). Its two nonzero eigenvalues lie on the unit circle;
the conclusion does not follow from a contracting triangular reset.
At a=2/3 the three-bit comparison is inconclusive, and a separate
five-bit comparison supplies the required expanding mode.

**Standing.** Author-recorded, tier 0. The proof covers arbitrary seed,
zero translation and PSD readout. No independent examination is supplied.
The [evidence](evidence/_index.md) checks its exact algebra and finite
literal carry instances; the infinite limiting argument is in the proof.

## Roadmap

The stated family is excluded. General nonidempotent zero maps remain
part of the
[[research/models_computation/weak_proper_interpretations/signed_affine_construction|actual four-invariant-set construction gap]].
