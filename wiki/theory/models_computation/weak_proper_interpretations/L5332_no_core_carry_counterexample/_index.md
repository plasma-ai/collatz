---
name: theory/models_computation/weak_proper_interpretations/L5332_no_core_carry_counterexample
desc: "A positive rank-two tensor pair has exact carries and strict row growth but no common invertible core."
tags: []
sources: []
id: L5332
statement: |
  The displayed rational four-dimensional tensor tuple has strictly positive F,T of rank two, exact carry equalities, carry ranks (2,4,2), minimum digit row sum 21/8, and B2<=T. Its digit images have zero intersection, so no nonzero common subspace supports invertible restrictions of both digits. Nevertheless no nonzero nonnegative alpha and positive beta makes its canonical scalar value weak for every shortcut step from n>=2; it is not a full certificate.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T21:45:00Z
updated: 2026-10-27T00:33:55Z
---

# theory/models_computation/weak_proper_interpretations/L5332_no_core_carry_counterexample

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5332_no_core_carry_counterexample/evidence/_index|evidence/]]: Exact deterministic finite checks supporting L5332; no numerical solver or cached success is used.

***

## Exact counterexample and its limits

It is false that every nonnegative tuple with exact carries, irreducible
F+T, and strict row growth has a positive invertible core. The following factorized rational witness is evaluated exactly by
`evidence/main.py`.

Take u=(3/4,5/4)^T, x=(5/4,3/4)^T, v=(1/2,1/2), and

    Fr=2*u*v, Tr=2*x*v,
    Br0=u*v, Br1=I, Br2=x*v.

As a second factor take

    Fa=[[3/2,1/2],[1/2,3/2]],
    Ta=[[13/8,5/8],[3/8,11/8]],
    Ba0=[[2,1],[1,2]],
    Ba1=[[17/8,9/8],[7/8,15/8]],
    Ba2=[[9/4,5/4],[3/4,7/4]].

Each factor satisfies the six carry equalities. Hence so do
F=Fr tensor Fa, T=Tr tensor Ta, Bc=Brc tensor Bac. F and T are strictly
positive four-by-four matrices of rank two, their minimum row sum is
21/8, and the carry ranks are (2,4,2). The digit images are respectively
span(u) tensor R^2 and span(x) tensor R^2; their intersection is zero.
Any common subspace on which F,T are invertible would lie in this
intersection. Thus there is no nonzero invertible core at all.

This is NOT a full certificate. Its terminal comparison even holds
entrywise, B2<=T, but its initial B1 inequality fails for alpha=e1.
More strongly, no nonnegative nonzero alpha and positive beta can make
its value weak on every positive integer. The row l=(1,1,1,1) satisfies
lF=lT=4l. Since both digit matrices are strictly positive, after the first
digit either of the two possible state rows is bounded above and below
by positive multiples of l. Therefore all canonical values are bounded
above and below by fixed positive multiples of 4^length. The finite odd
prefixes 2^k-1 -> 3^k-1 contradict weakness by comparing the two uniform length bounds.

Consequences: a universal common-core lemma is false,
and the first non-core tensor model is also excluded. A geometric extension of the core argument
must control a family of moving images rather than a single invariant
space. This does not provide a certificate escape: [[theory/models_computation/weak_proper_interpretations/L5335_positive_terminal_spectral_obstruction/_index|the positive-terminal theorem]]
separately excludes all tuples under the full row-growth criterion. The witness
has just two images for all nonempty products; a finite-image analysis
must at least cover it and recover its bounded-factor length obstruction.
No theorem that all singular tuples have a finite family of images, or
that such a theorem would follow from the six relations, is claimed.

The dyadic profile argument in [[theory/models_computation/weak_proper_interpretations/L5330_positive_core_carry_obstruction/_index|the positive-core proof]] only needed a bounded profile
which is positive on some open interval, and a finite phase permutation.
It also applies to a finite piecewise-continuous profile with those
properties. It does not supply such a profile for arbitrary singular
matrices. The polynomial profile in [[theory/models_computation/weak_proper_interpretations/L5330_positive_core_carry_obstruction/_index|the positive-core proof]] was derived from an exact
normal form; it was not inferred from masked weak orientation, the error
excluded by L1310. Its circle coordinate is continuous, so it is not an
instance of a finite additive-control hypothesis.

## Standing and verification

Author-recorded, tier 0. No independent whole-statement verification is claimed.
Run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5332_no_core_carry_counterexample/evidence/main.py`
for the exact finite evidence described below. The executable checks
do not replace the universal parts of the proof.

## Roadmap

The stated result has no remaining gap. The construction needed for the
[[research/models_computation/weak_proper_interpretations/_index|whole boundedness sketch]] remains open.
