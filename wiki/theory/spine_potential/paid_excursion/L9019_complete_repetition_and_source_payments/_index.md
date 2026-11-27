---
name: theory/spine_potential/paid_excursion/L9019_complete_repetition_and_source_payments
desc: "Complete repeated-interval endpoint payment and equal-factor payment at the original source."
tags: []
sources: []
id: L9019
statement: |
  Let a live positive native-three path from m end at z and factor into
  N primitive words W. For every repeated interval V^s, s>=2, write
  F_V(x)=(Px+B)/Q, d=P-Q>0, and let S be the entire following suffix.
  Then R(V,s,S)=F_S(max(1,ceil((P^s-B)/d)))+1<=z+1.
  For equal parity factors of length k at primitive boundaries i<j,
  m>=ceil((2^k-(eta_j-eta_i))/(lambda_j-lambda_i)), where
  x_t=lambda_t*m+eta_t. Let M be the maximum of these bounds and 1.
  Then O=lambda_u*M+eta_u+1<=z+1. Maximizing R over all intervals,
  with default 1, retains the same upper bound. These are paid
  certificates; no lower bound for max(A(z),R,O) in terms of N is asserted.
status: proved
tier: 0
depends_on: [L9017]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T17:05:38Z
---

# theory/spine_potential/paid_excursion/L9019_complete_repetition_and_source_payments

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9019_complete_repetition_and_source_payments/_proof|_proof]]: Author proof of L9019 with complete native admission and scope.

***

Author-recorded result. No independent verification is asserted.
Read [the proof](_proof.md); the uniform source price and L529 remain open.

## Verification

Run `uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/paid_ancestry/evidence/main.py` from the repository root.
The [[research/spine_potential/paid_excursion/paid_ancestry/evidence/_index|evidence owner specifies the finite coverage and its limitations]].

## Roadmap

[[theory/spine_potential/paid_excursion/L9017_unique_primitive_ancestry/_index|L9017 supplies unique primitive factorization]].
The [[research/spine_potential/paid_excursion/paid_ancestry/_index|mixed supplier]] still needs a uniform lower bound
for max(A(z),R,O). The two proven upper certificates alone do not supply it.
