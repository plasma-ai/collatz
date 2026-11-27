---
name: theory/g1_tower/L3720_affine_carry_cycle_corrections
title: Complete corrections from affine carry cycles
desc: Original-bidisk corrections from five-state ternary and quinary relations, an exact cycle-versus-unfolding gain, signed prefix accounting and a full-gradient repair.
tags: []
sources: []
id: L3720
statement: |
  For five nonconstant consecutive positive integer shortcut states,
  whose first four steps are odd, with a=3 or a=5 and c in {-1,1},
  the minimum nonzero equal-cardinality, equal-time,
  equal-spatial-sum relation has coefficient vector
  (-a,a+2,a-2,-a-2,2), up to sign, and order L=2a+2.
  Its source-difference walk defines L distinct bidisk monomials,
  one the origin, whose complete Gram for the five-state graph is
  6I+Adj(C_L). For any even L>=4 and cycle Gram lambda I+Adj(C_L), lambda>2,
  the minimum with origin coefficient one is
  D(1-z^L)/(1+z^L), where D=sqrt(lambda^2-4) and
  z=(lambda-D)/2. Its saving against two independent arms of
  length L/2 is 2D(1+z^2)z^L/((1+z^L)(1-z^(L+2)))>0.
  The full source-65535 prefix of length 23 has this eight-cycle
  Gram with lambda=24 and complete energy 3939936/164737.
  Every correction h=H(s,u^4096) with h(0,0)=1 for that prefix has
  energy at least 19. Joining all five-state odd windows and taking the full
  bidisk gradient preserves normalization and has the exact paid
  descent E_new=E-||r||^4/<r,(I+M_F^*M_F)r>, with r the projected
  full gradient and r!=0. None of these statements supplies a cofinal H1 bound.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:45:00Z
updated: 2026-10-27T15:50:47Z
---

# Complete corrections from affine carry cycles

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3720_affine_carry_cycle_corrections/_proof|_proof]]: Five-state balanced relations yield normalized cycle Grams and a positive paid gain; residue separation limits one repeated family and a complete-gradient repair escapes it.

[[theory/g1_tower/L3720_affine_carry_cycle_corrections/evidence/_index|evidence/]]: Complete rational replay of cycle Grams, mixed-window corrections and signed source-prefix balances, with all terminal coefficients retained.

[[theory/g1_tower/L3720_affine_carry_cycle_corrections/source_transport|source_transport]]: The exact boundary cost minus complete Schur saving, its growing-space term and actual-source tests of the unresolved cumulative estimate.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) retains both
norms and the origin coefficient. Its gain compares specified finite
Gram spaces; it is not a bound on a cofinal family of orbit prefixes.

[Signed source transport](source_transport.md) gives the exact change
when the next original orbit state is appended. The update is indefinite,
even at source 1. A complete Schur saving must pay its signed boundary
cost; when support grows, the old gradient in the new directions remains.

The [evidence](evidence/_index.md) replays the balanced moment relations,
full cycle Grams, repeated corrections, the residue floor, prefix updates,
all-window fits, full-gradient steps and signed and quinary cycle controls.
All checks are exact author checks. No independent standing is claimed.

## Roadmap

The local relation closes a source-conditioned correction and yields a
paid gain beyond a branch contraction. Its order is eight for a=3 and
twelve for a=5; both toll signs admit it. Its small size alone does not
pay the full return. Repeating one scaled window remains in a residue
subalgebra, while joining all available odd windows and taking the full
gradient escapes that restriction and has complete finite tests.

The [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/_index|L527 sketch]]
still needs a cumulative complete-energy estimate on one positive
integer H1 orbit. The signed balance and cross-window corrections supply
an explicit interface for that estimate. No upper bound with the required
cofinal rate, or whole-target proof, follows from the finite gains.
