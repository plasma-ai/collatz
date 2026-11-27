---
name: theory/g0_cycles/L2969_unit_basis_closed_source_height
desc: "An index-one unit basis damps the same-source minimum term; coefficient, dyadic and valuation costs remain explicit."
tags: []
sources: []
id: L2969
statement: >-
  For a positive rational odd cycle with odd mu>=3, c>0, D=2^A-mu^K>0 and gcd(A,K)=1, let theta^K=2 and a_((-At) mod K)=2^(B_t-ceil(At/K))*x_t. Set sigma_t=sum_(0<=i<t)2^B_i/mu^(i+1), W=sigma_K and m=min x_i at phase zero. Then a_r=m*2^(-r/K)+E_r with |E_r|<=cW. If 1<=s<=K divides K, multiplication T_s by theta^s-1 is an integral determinant-plus-or-minus-one operation in the declared theta power basis, and for every integer j>=0, ||T_s^j a||_infinity<=m*(2^(s/K)-1)^j+3^j*cW<=m*(s/K)^j+3^j*cW. If the source is ballot, W<=K/mu. For H=max(0,max_t(ceil(At/K)-B_t)), transformed n-minors retain degree n and literal clearings 2^(nH) and q^n; on a ballot source their raw polynomial coefficient sum is at most n!*(3^j*2^(H+1))^n. The proof gives the closed-row residue forcing and sufficient norm bounds with all local valuations paid. It does not assert a uniformly strict nonzero selection.
status: proved
tier: 0
depends_on: [L2968]
created: 2026-10-28T00:58:36Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L2969_unit_basis_closed_source_height

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2969_unit_basis_closed_source_height/_proof|_proof]]: An index-one unit basis damps the same-source minimum term; coefficient, dyadic and valuation costs remain explicit.

***

**Verification record.** This is a complete author-recorded argument,
tier 0, with finite author checks. No independent review, formal proof,
claim of priority or proof of L526 is asserted. The
[[research/g0_cycles/cyclic_lag_minors/closed_source_units/evidence/_index|portable exact evidence]]
reconstructs its stated controls. The general deductions use the written
proof; numerical experiments are not a universal premise.

**Dependency roles.** [[theory/g0_cycles/L2968_full_phase_algebra_cofactors/_index|L2968 supplies the full phase coefficient and affine-cofactor identities]].

**Conventions and scope.** The [complete proof](_proof.md) defines every
matrix and residue convention. All components, indices, forcing factors
and native multipliers are retained. Positivity and integrality are
separate hypotheses. Finite controls do not imply an all-cycle selector.

## How to verify

Read the complete proof and run, from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/closed_source_units/evidence/main.py
```

## Roadmap

The stated identities and bounds are complete at author standing. The
[[research/g0_cycles/cyclic_lag_minors/closed_source_units/_index|uniform ordinary-source certificate and height supplier]]
remains open; these results do not settle it.
