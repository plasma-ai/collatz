---
name: theory/g1_tower/L3293_mixed_grid_padded_supply
desc: |
  Exact odd saturation supplies two short vectors at every fixed phase
  count, while a matched integer-center lattice retains repeated roots.
tags: []
sources: []
id: L3293
statement: |
  In L3291's notation assume h divides n and put
  G_n=Lambda_n+2^V Z[X]_(degree<=n). Then G_n is exactly the odd
  saturation of Lambda_n and [Z^(n+1):G_n]=2^sum_(k=0)^n s_k.
  All L3291 Hasse bounds hold on G_n. For fixed h,d,
  sum s_k=(n+1)V-alpha_h n^4+O_(h,d)(n^3), where
  alpha_h=(3h^2+14h+22)/(24h)>0. There exist two independent
  Q_i in G_n with max_i log2||Q_i||_1<=V-alpha_h n^3+O_(h,d)(n^2).
  These conclusions hold for every odd multiplier c>=3 and either sign.
  For any integer M, the lattice H_M=sum_(k=0)^n 2^s_k Z(X-M)^k
  has the same local Smith exponents and index, obeys the same uniform
  Hasse bounds at M, and has a squarefree polynomial basis. Nevertheless
  every Q in H_M satisfying ||Q||_1 n max(1,abs(M))^n<2^(V-Gamma_1)
  is divisible by (X-M)^2. Thus the listed local invariants, supply,
  jet bounds and squarefree generators do not imply short root escape.
status: proved
tier: 0
depends_on: [L3291, L3164]
created: 2026-10-27T00:04:00Z
updated: 2026-10-27T00:21:56Z
---

# theory/g1_tower/L3293_mixed_grid_padded_supply

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3293_mixed_grid_padded_supply/_proof|_proof]]: The largest local invariant equals the padding precision; cube counting
gives short vectors and integer Taylor lattices show the escape gap.

[[theory/g1_tower/L3293_mixed_grid_padded_supply/evidence/_index|evidence/]]: Modular Smith elimination on rebuilt integer matrices checks all local
invariants, with a concrete short repeated-factor countermodel.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) uses
[[theory/g1_tower/L3291_mixed_grid_taylor_smith/_index|L3291's exact Smith orders]]
and [[theory/g1_tower/L3164_two_vector_squarefree_selection/_index|L3164's cube count]].
The [evidence](evidence/_index.md) independently computes local Smith
orders from rebuilt integer matrices, and checks the explicit model.
No independent review or formal verification is recorded.

Odd saturation means the set of integer coefficient vectors x for which
u x belongs to Lambda_n for some odd positive integer u. The equality
with the displayed padding is family-specific; it is not imported from
an assertion about the original three-phase aligned lattice.

The countermodel is an abstract lattice at an integer center. It does
not assert that the actual ramp lattice equals H_M, that its dyadic bank
is rational, or that actual arithmetic escape is impossible. It rules
out only a conclusion based on the listed data alone.

**Controls and integrality.** All padded supply conclusions transport
to multiplier five and both signs. The obstruction uses ordinary
integrality explicitly: small integer values and first derivatives with
large two-power divisors must vanish. A useful actual supplier needs a
nonzero value or jet at the same positive integer, with multiplicity
retained. Separate finite integer realizers are insufficient.

## Roadmap

The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/slow_ramps/_index|slow-ramp argument]]
asks for a bound on actual integer lifts or on the common repeated
factor of actual short polynomials. The exact index determines the
available volume but does not settle that placement problem or L527.
