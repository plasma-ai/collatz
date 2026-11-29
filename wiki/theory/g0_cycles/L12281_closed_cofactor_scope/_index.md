---
name: theory/g0_cycles/L12281_closed_cofactor_scope
desc: "A closed affine word has an exact integral cofactor interface; its full norm does not determine point divisibility or every selected minor."
tags: []
sources: []
id: L12281
statement: >-
  Let mu be an odd positive integer, c an integer, a_j positive integers,
  K their number, A their sum, B_j the prefix sums, and D=2^A-mu^K nonzero.
  Define S(X)=c sum_j 2^B_j X^(K-1-j), x_0=S(mu)/D and the closed labels
  x_(j+1)=(mu*x_j+c)/2^a_j. Then T(X)=sum_j 2^B_j*x_j*X^(K-1-j)
  satisfies (X-mu)T=S+x_0(X^K-2^A), and T has integer coefficients if and
  only if all labels are ordinary integers. For R=Z[X]/(X^K-2^A),
  R/(X-mu) is Z/DZ. If theta=2^(A/K), y_j=2^B_j*x_j/theta^j and
  C_(r,s)=y_((s-r) mod K), then the rank-K algebra norm satisfies
  N(T)=(-1)^(K-1)*2^(A*(K-1))*det(C) and
  det(C)=N(S)/(D*2^(A*(K-1))). If gcd(A,K)=1 this is a field norm.
  Even at coprime totals, D dividing N(S) need not imply D dividing S(mu):
  mu=3,c=1,w=(1,1,1,1,2,2,1,4) is a primitive positive rational counterexample.
status: proved
tier: 0
lean: Collatz.L12281.claim
depends_on: []
created: 2026-10-29T13:16:33Z
updated: 2026-11-25T01:24:40Z
---

# theory/g0_cycles/L12281_closed_cofactor_scope

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12281_closed_cofactor_scope/_proof|_proof]]: Direct closing-row cofactor identity, formal quotient, Fourier determinant and point-versus-norm counterexample.

***

Author-recorded, tier 0. The [proof](_proof.md) retains the closing row,
the formal algebra at noncoprime totals and the sign of the full determinant.
It does not identify arbitrary selected minors with that determinant.

The declaration named in the `lean:` field, `Collatz.L12281.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained, so
the card stays author-recorded (tier 0).

## How to verify

Read the proof and run:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/affine_row_norms/evidence/main.py
```

[[research/g0_cycles/cyclic_lag_minors/affine_row_norms/evidence/_index|The
evidence]] checks the explicit witnesses and native controls. The universal
identities follow from the proof, not from the finite tests.

## Roadmap

The stated interface has no open obligation at author standing.
[[research/g0_cycles/cyclic_lag_minors/affine_row_norms/_index|The selection
sketch]] retains the unresolved source-conditioned strict height supplier.
