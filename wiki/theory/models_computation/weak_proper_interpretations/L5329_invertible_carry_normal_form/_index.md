---
name: theory/models_computation/weak_proper_interpretations/L5329_invertible_carry_normal_form
desc: "Invertible exact carry relations force a binary and ternary power-conjugacy normal form."
tags: []
sources: []
id: L5329
statement: |
  Let F,T,B0,B1,B2 be real matrices satisfying all six carry equalities, and suppose F,T,B0 are invertible. Set U=F^(-1)T. Then F^(-1) U F=U^2, B0^(-1) U B0=U^3, F*B0=B0*F, B1=B0*U and B2=B0*U^2; conversely these identities imply the six carry equalities. For each positive integer n with L=floor(log2 n), the canonical word product is A_b(n)=F^L U^(n-2^L). Every eigenvalue of U is a root of unity of order coprime to six.
status: proved
tier: 0
depends_on: [L5328]
created: 2026-10-26T21:45:00Z
updated: 2026-10-26T21:56:18Z
---

# theory/models_computation/weak_proper_interpretations/L5329_invertible_carry_normal_form

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5329_invertible_carry_normal_form/evidence/_index|evidence/]]: Exact deterministic finite checks supporting L5329; no numerical solver or cached success is used.

***

## Proof

The equality system is the one in [[theory/models_computation/weak_proper_interpretations/L5328_carry_slack_rigidity/_index|L5328]].

Under exact carry equalities, suppose F,T,B0 are invertible. Set U=F^-1 T
and V=F^-1 U F. Then B1=B0 U and B2=B0 V. The remaining relations give

    B0 V U=U B0,
    B0 (F^-1 V F)=U B0 U,
    B0 (F^-1 V F) U=U B0 V.

Comparing the last two and cancelling U B0 yields V=U^2. Hence

    F^-1 U F=U^2, B0^-1 U B0=U^3, FB0=B0F,
    B1=B0 U, B2=B0 U^2,
    A_b(n)=F^L U^(n-2^L).

Conversely these invertible identities imply all six carry equalities.
The formulas are exact, not a claim that all carry matrices are invertible.

For the word identity, the empty word at n=1 gives I. If its product is
F^L U^(n-2^L), appending bit x gives

    F^L U^(n-2^L) F U^x = F^(L+1) U^(2n+x-2^(L+1)),

using U^e F=F U^(2e). This proves the identity by induction on the actual
binary word.

Since U is similar to both U^2 and U^3, every complex eigenvalue of U
is a root of unity of order coprime to six. Indeed the finite nonzero
spectrum is permuted by squaring and cubing, giving z^(2^k-1)=1 and
z^(3^j-1)=1 for suitable positive k,j. Thus a power of U is unipotent;
the resulting U^n is polynomial in n on each of finitely many residue
classes. This is a finite algebraic reduction in every dimension.

[[theory/models_computation/weak_proper_interpretations/L5330_positive_core_carry_obstruction/_index|The positive-core obstruction]] uses this normal form with
nonnegative matrix growth. Spectral radii alone do not prove properness.

## Exact examples

The evidence checks a three-dimensional polynomial numeral representation
and its canonical word identity for n<=256. It also checks a five-state
permutation representation in which U has order five. Thus U need not be
unipotent: the finite spectral phases in [[theory/models_computation/weak_proper_interpretations/L5330_positive_core_carry_obstruction/_index|the positive-core proof]]
must be retained. Neither example is a full weak proper certificate.


## Standing and verification

Author-recorded, tier 0. No independent whole-statement verification is claimed.
Run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5329_invertible_carry_normal_form/evidence/main.py`
for the exact finite evidence described below. The executable checks
do not replace the universal parts of the proof.

## Roadmap

The stated result has no remaining gap. The construction needed for the
[[research/models_computation/weak_proper_interpretations/_index|whole boundedness sketch]] remains open.
