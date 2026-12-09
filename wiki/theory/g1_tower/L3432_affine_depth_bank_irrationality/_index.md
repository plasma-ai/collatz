---
name: theory/g1_tower/L3432_affine_depth_bank_irrationality
desc: |
  Explicit partial-theta approximants exclude rational reset banks for
  eventually affine increasing depths and a fixed gap.
tags: []
sources: []
id: L3432
statement: |
  Let d_j,g_j be positive integers, S_0=T_0=0,
  S_(j+1)=S_j+d_j, and T_(j+1)=T_j+g_j+d_(j+1).
  For either eta=1 or eta=-1 define
  rho=-eta sum_(j>=0)(2^g_j-1)2^T_j/3^S_(j+1) in Z_2.
  If there exist s>=0 and positive integers A,D,G with
  d_(s+j)=Aj+D and g_(s+j)=G for all j>=0, then rho is irrational.
  In particular no rational original bank, and hence no positive integer
  original bank, realizes such an eventual reset tape.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T13:45:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3432_affine_depth_bank_irrationality

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3432_affine_depth_bank_irrationality/_proof|_proof]]: Explicit polynomial cancellation gives a quadratic divisibility gain over rational height.

***

**Standing.** Author-recorded, tier 0. The complete [proof](_proof.md)
derives its polynomial identity, denominator bound, exact dyadic error,
and integer norm contradiction. No external irrationality theorem,
independent review, or formal verification is presumed. Finite checks
are not premises of the infinite result.

**Relation to known arithmetic.** One-value Tschakaloff irrationality is
already recorded in the
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/derivation|arithmetic-ramp derivation]]
and its literature account. This page supplies a compact direct
normalization with explicit exponents for every positive integer slope
A, including odd A; it does not treat the known ramp case as a new open
target. The retained
[[../library/vaananen_wallisser_1989_tschakaloff_independence/satz|Vaananen--Wallisser theorem statement]]
places the one-value case within its window. In its terms every base
(2/3)^A has gamma=1-1/log2(3)=0.3690..., below
Gamma(1,0)=(3-sqrt(5))/2=0.3819.... So the printed theorem gives the
irrationality of the one value, with a measure. Its window for two
values at points with no ratio a power of the base,
Gamma(2,0)=(5-sqrt(17))/4=0.2192..., is not met at these bases. Neither
that statement nor an unread source proof is used as a premise here.

**Calibrated consequence.** For g_j=1 and d_j=4j+5, write
f(z)=sum_(k>=0)(16/81)^(k(k-1)/2)z^k and z=1024/19683. Then
rho=-f(z)/243. The proof constructs integer pairs with denominator
clearing 3^(10n^2+8n-5) and exact dyadic error valuation 16n^2+22n.
The strict inequality 2^16>3^10 is the quadratic gain. Together with
[[theory/g1_tower/L3430_primitive_coset_rational_obstruction/_index|the sparse coset theorem]],
this supplies primitive residue-covering families with unbounded margin
for this constant-bit calibration.

**Scope and target.** Any finite initial segment is permitted. The
tail must have exactly affine increasing depths and exactly constant
gaps. This does not cover arbitrary bounded depth perturbations, periodic
perturbations, the specified nonperiodic binary calibration, or arbitrary
H1 tapes. In particular
[[theory/spine_potential/L527_g1_tower_kill/_index|L527 remains open]].

The [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/_index|short-coset transfer account]]
retains exact finite tests of bounded perturbations, the two-ladder repair,
and the remaining coefficient-height input. These tests are not premises
of this claim.

**Controls and integrality.** The slope A must be positive. At A=0 the
bank series is geometric and can be rational, including the actual
3x+1 and 3x-1 constant-bank cycles. Replacing 3 by 5 reverses the
leading height inequality used here, so the proof supplies no analogous
exclusion for 5x+1. The contradiction assumes one fixed rational value
for the infinite series and clears its fixed denominator; finite
positive realizers are never substituted for that value.

**How to verify.** Check the finite product coefficient by coefficient,
the maximal denominator exponents, and strict growth of the tail
valuations. The all-order argument is symbolic and self-contained.

## Roadmap

The stated rational-bank exclusion for eventually affine increasing depths with a fixed gap is closed at author standing (tier 0; no independent review or Lean formalization). Extending to bounded or periodic depth perturbations, nonperiodic calibrations, and arbitrary H1 tapes in [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/_index|the short-coset transfer account]] remains open.
