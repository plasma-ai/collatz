---
name: theory/models_computation/weak_proper_interpretations/L5317_proper_rational_norm_counterexample
desc: "An exact rational expanding norm passes sources 2 through 18 but fails at 19, and its matrix pair fails every positive even homogeneous readout."
tags: []
sources: []
id: L5317
statement: |
  For F=((83,97),(97,-75))/100, T=((89,-233),(-98,-85))/100, H=((27,-36),(-36,73))/50 and s=(1,0), the binary value V(w)=(A_w s)^T H(A_w s) is at least (1/10)(5/4)^|w|. It satisfies V(b(n))>=V(b(C(n))) for every 2<=n<=18 and fails for n=19. Moreover no continuous positive-away-from-zero even positively homogeneous readout of positive degree on these fixed F,T,s is weak for every positive integer shortcut step: the spectral tail inequality of L5316 fails at m=2.
status: proved
tier: 0
depends_on: ["L5315", "L5316"]
created: 2026-10-26T19:20:00Z
updated: 2026-10-26T19:30:38Z
---

# theory/models_computation/weak_proper_interpretations/L5317_proper_rational_norm_counterexample

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5317_proper_rational_norm_counterexample/evidence/_index|evidence/]]: Exact rational witness, Gram bounds, literal steps, and quadratic-field tail obstruction.

***

Binary words omit the actual leading 1, with f for a zero bit and t for a
one bit. State vectors are columns and A_w=A_(last)...A_(first), so letters
act in reading order, with A_f=F and A_t=T. The shortcut map is
C(n)=n/2 for even n and C(n)=(3n+1)/2 for odd n.

## Exact witness and scope

The matrices in the statement and initial vector are retained in
`evidence/assets/model.json`. This is a proper model of finitely many
necessary weak tests, not a weak proper interpretation of the eleven
rules. It refutes extrapolation from a finite integer-matrix search to
nonexistence over the reals, and shows why a longer literal-tail test is
needed before changing its readout.

**Dependency roles.** [[theory/models_computation/weak_proper_interpretations/L5315_block_norm_properness/_index|L5315 turns the Gram inequalities into properness]];
[[theory/models_computation/weak_proper_interpretations/L5316_spectral_tail_necessary_condition/_index|L5316 makes the exact spectral failure independent of the readout]].

## Properness and finite comparisons

Exact rational arithmetic shows that both A^T A-(5/4)I are positive
definite for A=F,T, and that H-(1/10)I is positive definite. In dimension
two this is checked by the positive leading entry and determinant of each
symmetric difference. Since s has squared norm one, iteration gives
the stated uniform lower bound.

The evidence evaluates binary words from their actual leading 1. It checks
the seventeen literal inequalities at n=2,...,18 exactly and the strict
failure V(19)<V(29). It also checks failure at the finite endpoints
27->445 and 41->167. No floating-point fit is consumed.

## Spectral failure for every eligible readout

The eigenvalues of T are (2+sqrt(30403))/100 and
(2-sqrt(30403))/100. The positive eigenvalue

    mu=(2+sqrt(30403))/100

has strictly larger modulus. A left eigenvector is

    ell=(-98,sqrt(30403)-87).

At m=2, whose target prefix is 8, direct arithmetic in Q(sqrt(30403))
gives

    mu^2 (ell z(2))^2 - (ell z(8))^2
      = 1367743837271137/62500000000 - (3139352390147/25000000000) sqrt(30403) < 0.

For positive rational A,B the sign of A-B sqrt(30403) is decided by
comparing A^2 and 30403 B^2. The checker reconstructs this expression
from the matrices and verifies its sign, so L5316 excludes every
eligible homogeneous readout on this fixed pair. For the displayed H,
the family n=3*2^k-1 first violates weakness at k=112. In contrast the
pure prefix m=1 passes its first 100 such finite comparisons. These
finite coverage statements do not imply eventual success of that prefix.

General noncommuting matrices with block properness remain open. The
failure cannot be repaired merely by increasing homogeneous readout
degree on these particular matrices.


## Standing and verification

Author-recorded proof, tier 0. No independent whole-statement verification is claimed.

From the repository root run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5317_proper_rational_norm_counterexample/evidence/main.py`. The deterministic rational and quadratic-field checker takes a few seconds. It checks the displayed witness and finite comparisons, not the general spectral-limit proof.

## Roadmap

The stated result has no remaining mathematical gap. The construction of a
finite weak proper value remains open in the
[[research/models_computation/weak_proper_interpretations/_index|whole-target sketch]].
