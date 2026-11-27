---
name: theory/g1_tower/coherent_carry/L12609_unpaid_floor_variation
desc: Source 27 refutes charging all positive changes of complete-pd-block source floors to the original source height.
tags: []
sources: []
id: L12609
statement: |
  Let M be a positive odd integer and N_j its successive pd run heads
  for the tie-inclusive shortcut-3x+1 future envelope. Fix m>=1, put
  ell_j=N_{j+m}-N_j+1, and let rho_j be the least source residue of the
  complete suffix word from N_j of length ell_j. With
  2^N x_N=3^{S_N}M+T_N, set
  R_j=max(1,(2^{N_j}rho_j-T_{N_j})/3^{S_{N_j}}).
  On every finite consecutive list of such banks after bitlength(M),
  starting with previous value 1, the product of max(1,R_j/R_previous)
  is at most M.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T16:53:56Z
updated: 2026-10-29T16:53:56Z
---

# theory/g1_tower/coherent_carry/L12609_unpaid_floor_variation

[[theory/g1_tower/coherent_carry/_index|..]]

[[theory/g1_tower/coherent_carry/L12609_unpaid_floor_variation/_refutation|_refutation]]: Exact one-, two-, and three-block countercells with stabilized original source 27.

***

**Standing.** Refuted at author standing, tier 0, by $M=27$ with
$m=1$, and also with $m=2$ and $m=3$. All tested banks are beyond
the original source's bit length, so the source lift digits already
vanish. The [refutation](_refutation.md) gives exact countercells.

The [[research/spine_potential/g1_tower_kill_l527/coherent_carry/failed_suppliers|carry payment analysis]]
uses this failure to retain downward and changing-cell charges. This
claim does not refute a supplier conditioned on H1.

## How to verify

Read the refutation and run the [[research/spine_potential/g1_tower_kill_l527/coherent_carry/evidence/_index|exact pd and quotient reconstruction]]
from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/coherent_carry/evidence/main.py
```

## Roadmap

The unconditional payment is refuted. A running-record correction is
paid, but its missing H1 drift is analyzed in the linked research page.
