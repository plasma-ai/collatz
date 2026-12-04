---
name: theory/g1_tower/L3874_signed_cut_capacity
desc: Signed binary cuts recover a finite ranked source resource when every rewarded piece has length at least two.
tags: []
sources: []
id: L3874
statement: >
  If N>=0, ell>=0, K-ell>=2, |R|<2^ell and N+R>=0 has all binary digits one on [ell,K), then N has a constant run on [ell+1,K) and N>2^K-2^(ell+1)>=2^(K-1). Fix a positive odd M, weights w_r>=0 decreasing to zero, and threshold s>=1. In the cut-priced resource defined in the proof, use disjoint intervals from corrected banks 3^a M-1+R, discard every position below bit_length(|R|), assign distinct ranks, and keep phases 0<=a<=A. Subject to L3580's inherited two-coordinate estimate, the rewarded total V satisfies V<=eta A+C_eta log2 M+D_eta for every eta>0. Hence sup(V-pA) is finite for each p>0. The unrestricted threshold-zero extension is false, already for M=3, phase zero and harmonic weights.
status: proved
tier: 0
depends_on: [L3580]
created: 2026-10-28T18:35:00Z
updated: 2026-10-28T18:45:26Z
---

# theory/g1_tower/L3874_signed_cut_capacity

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3874_signed_cut_capacity/_proof|_proof]]: The signed-cut lemma, repaired ranked finiteness, and exact length-one and net-correction failures.

***

**Standing.** Author-recorded proof, tier 0. The elementary signed-cut lemma is
unconditional. Resource finiteness consumes the two-coordinate estimate B10
from [[theory/g1_tower/L3580_priced_resonance_resource/_index|L3580]] at its
inherited standing; its published source proof is not rederived here. No
independent review or effective cutoff is claimed.

The [proof](_proof.md) includes the threshold-zero counterexample and the
late-endpoint consequence. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/norm_and_cuts|source and signed-cut account]]
explains why this finite resource alone does not pay for an H1 reset telescope.

**How to verify.** Read the proof and run the shared
[evidence entry point](../../../research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evidence/main.py).
It exhaustively checks the stated small signed-cut domain and reconstructs the
length-one and incompatible-view counterexamples.

## Roadmap

The stated finiteness theorem is complete at author standing. A useful uniform
bound on accumulated resets along one actual H1 source remains open.
