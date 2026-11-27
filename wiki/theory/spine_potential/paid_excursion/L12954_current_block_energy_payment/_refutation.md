---
name: theory/spine_potential/paid_excursion/L12954_current_block_energy_payment/_refutation
title: "L12954: A current block pays every finite-bank row energy"
desc: "A current block pays every finite-bank row energy."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12954: A current block pays every finite-bank row energy

***

The statement fails at the unchanged original m=63728127, full width
K=46, and old height h=41. The retained exact energy minimizers before
and after this row have nonzero actual integer sources and kill all
required original carry rows. Their squared energy difference eta_41^2
is strictly positive, while the actual current carry h_41 is zero.
Hence eta_41^2<=C h_41 fails for every finite C.

The complete record through height H=46 has terminal scalar time 368.
Every scalar prefix through that terminal time has coefficient at least
one; the first dip is at time 376. This is a finite ordinary-positive
counterexample within the proposed finite-bank scope. Its exact vectors,
sources, row energy and carry appear in
evidence/assets/carry_63728127_46_46.json under the compactness research
owner, and the entry point reconstructs them from the same original.
The full overlapping carry I_41 is positive. No assertion is made that
every adaptively chosen width schedule incurs a positive net charge when
the current carry vanishes. The eventual comparison in L12956 is open.
