---
name: theory/g1_tower/L3612_sparse_bank_packing_sublinearity
desc: Every fixed vanishing-rank spatial packing has sublinear priced value on the positive sparse banks 1+2^L, so its height upper bound is not a compulsory linear cost.
tags: []
sources: []
id: L3612
statement: |
  Let w_r be a fixed nonnegative nonincreasing sequence of finite
  real weights tending to zero, s>=0 a fixed integer, and p>0 fixed.
  For the ordered spatial-packing resource P_(w,s,p) of L3606,
  P_(w,s,p)(1+2^L)/L tends to zero as the positive integer L
  tends to infinity. In particular no positive constant c gives
  P_(w,s,p)(M)>=c*log2(M) for all sufficiently large odd M.
status: proved
tier: 0
depends_on: [L3606]
created: 2026-10-27T03:07:55Z
updated: 2026-10-27T03:07:55Z
---

# theory/g1_tower/L3612_sparse_bank_packing_sublinearity

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3612_sparse_bank_packing_sublinearity/_proof|_proof]]: A fixed positive three-coordinate S-unit estimate makes each long run sublinear in phase and bank height; vanishing tail weights then control the entire ordered packing.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) uses
Evertse (1984), Theorem 2, display (14), at a fixed three-coordinate
specialization. The constants remain ineffective. There is no claim
of an effective exponent cutoff or a growing-dimension estimate.

**Dependency roles.**
[[theory/g1_tower/L3606_ranked_spatial_packing/_index|L3606 supplies
the ordered packing definition, nonnegativity and fixed-bank finiteness]].
The proof applies
[[../library/evertse_1984_sums_of_s_units/_index|Evertse's fixed-dimensional
inequality]] directly to the positive binary expansion of these banks.

**Role.** The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/completion_and_depth|re-anchoring
analysis]] distinguishes a source-height upper estimate from the actual
resource cost. This family refutes a universal positive linear lower
cost. It is a family of banks, not an H1 orbit or a cofinal reset bound.
The [[theory/g1_tower/_index|G1 area]] supplies that target context.

## Roadmap

The asymptotic statement is closed at author standing. Whether actual
H1 chains admit sufficiently inexpensive, useful re-anchoring blocks
remains open; the present bank family establishes no such chain.
