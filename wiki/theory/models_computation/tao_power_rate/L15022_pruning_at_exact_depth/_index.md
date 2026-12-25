---
name: theory/models_computation/tao_power_rate/L15022_pruning_at_exact_depth
desc: |
  At most half the starts are lost by excluding multiples of
  three at a root prime to three. The sharp cutoff for equality
  changes when earlier visits are forbidden.
tags: []
sources: []
id: L15022
statement: |
  Let F_k(z) count signed starts reaching z in exactly k
  shortcut steps and P_k(z) count those prime to three.
  For every k>=0 and integer z prime to three,
  P_k(z)<=F_k(z)<=2P_k(z), allowing earlier visits or
  requiring first visits in both counts. The last depth
  of equality on the right is five with earlier visits
  and six for first visits. At depth six only 1 and -7
  give equality for first visits. [map: signed shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T17:27:52Z
updated: 2026-12-24T17:27:52Z
---

# theory/models_computation/tao_power_rate/L15022_pruning_at_exact_depth

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15022_pruning_at_exact_depth/_proof|_proof]]: An order-preserving recurrence handles the whole level.
At a periodic root remove the level one period earlier and
check the possible exits from short cycles.

***

**At a signed root prime to three, at least half of each exact
level survives pruning, even among first visits.**

## Statement

Let $T(2x)=x$ and $T(2x+1)=3x+2$ on the integers. Write
$F_k(z)$ for the number of $x$ with $T^kx=z$ and $P_k(z)$ for
the number prime to three. For all $3\nmid z$ and $k\ge0$,
$$
                P_k(z)\le F_k(z)\le 2P_k(z).
$$
The right equality occurs exactly as follows.

| Depth | Root classes | Modulus |
| ---: | --- | ---: |
| 1 | 5 | 9 |
| 2 | 5, 7 | 9 |
| 3 | 7, 8, 16, 25 | 27 |
| 4 | 4, 31, 53, 58 | 81 |
| 5 | 67 | 81 |

The inequalities also hold if both counts exclude earlier
visits. Equality on the right holds at the same pairs and at
five more pairs $(k,z)$, namely $(3,-1),(4,-1),(5,2),(6,1)$
and $(6,-7)$.

## Standing

[[../library/bobcik_2026_uniform_growth_of_pruned_trees/full_tree|Bobčík, §10.1]] gives a factor of
eight for full levels. The proof here obtains two directly,
including the separate first-visit comparison. See
`ph_pruning` and `ph_pruning_visits` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.

## How to verify

Compute the signed differences by residue, then remove preimages
at the preceding return time. The script
`paper/checks/elementary_checks.py` also enumerates the short
cycles and checks the last two first-visit rows directly.

## Roadmap

The [[theory/models_computation/tao_power_rate/L14047_uniform_growth_of_inverse_levels/_index|weighted rate]]
at weight one transfers to pruned counts. The bound compares
two counts at the same root, so it cannot compare different roots.
The [[../library/bobcik_2026_uniform_growth_of_pruned_trees/theorem_1_1|uniform exponential rate]]
does not give a constant factor relative to $(4/3)^k$.
