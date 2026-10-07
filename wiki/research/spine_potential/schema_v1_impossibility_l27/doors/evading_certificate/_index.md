---
name: research/spine_potential/schema_v1_impossibility_l27/doors/evading_certificate
desc: |
  Refutation approach to L27: search for an evading schema-v1
  certificate by adaptive partition refinement with attacker-chosen
  windows and bribed gauges. Walled by the forcing chain of part
  (ii) -- nothing the search varies is actually free.
tags: []
sources: []
status: walled
created: 2026-07-23T12:35:00Z
updated: 2026-10-07T21:12:35Z
---

# research/spine_potential/schema_v1_impossibility_l27/doors/evading_certificate

[[research/spine_potential/schema_v1_impossibility_l27/doors/_index|..]]

***

**The approach.** Refute part (ii) by exhibiting a certificate the
theorem says cannot exist: run adaptive partition refinement from the
trivial partition, splitting every failing class one bit deeper, with
the attacker choosing per class the BEST window length (maximize the
obligation coefficient K over all determined lengths) and gauges built
to bribe the all-ones residue (gamma(-1 mod 2^tau) huge against flat 1
elsewhere, plus spread gauges), margin q pushed to 999/1000, tau up to
4, refinement pushed past depth 16. If any round certifies every class,
the theorem is false.

The wall is the forcing chain in part (ii) of
[_proof.md](../../../../../theory/spine_potential/L27_schema_v1_impossibility/_proof.md) itself: any class containing a deep all-ones
integer has its residue pinned to -1 mod 2^d, its window valuations
pinned all-ones by (D3), and BOTH gauge arguments pinned to the same
residue -1 mod 2^tau by (C3) -- so no choice of partition, window
lengths, gauge, or margin remains free, and the bribe cancels itself
(the bribed value multiplies both sides of the obligation). The all-ones
lineage 2^d - 1 survives every refinement round with K < 0 and
g_start = g_end in every configuration; refinement never terminates,
which is precisely "no finite adaptive partition". The mechanism is
forced, not searched.

**Machine leg.** L27's `evidence/main.py` (refinement leg) re-runs the search:
adaptive refinement with best-window selection, bribed and spread gauges
at tau <= 4, q = 999/1000, asserting the all-ones lineage survives with
K < 0 and canceled gauges at every round. As the mutation half, the same
K-machinery certifies a genuinely good class (1 mod 8, one block of valuation 2)
at a modest margin -- the searcher is capable of returning positives, so
its uniform negative on the all-ones lineage is a property of the
mechanism, not of the harness.
