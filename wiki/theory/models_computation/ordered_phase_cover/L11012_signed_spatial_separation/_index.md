---
name: theory/models_computation/ordered_phase_cover/L11012_signed_spatial_separation
desc: "Balanced band equations have separated positive and negative supports, excluding long literal amplification cascades but not bounding elimination cost."
tags: []
sources: []
id: L11012
statement: |
  Let P=sum_{q=0}^{r-1}(1-1_J(q)/2)Y^q in Q[Y]/(Y^r-1/2),
  where J subset {1,...,t-1} and 0<t<3r/4. Put
  E_{q,p}=4[Y^q](P Y^p). For every integer Q with sum Q_p=0,
  E_q Q equals 2 sum_{p<=q, q-p notin J}Q_p minus
  sum_{p>q, q-p+r in J}Q_p. If J is nonempty and d=max J,
  every edge from a positive column to a negative column in the same
  signed row increases the column index by at least r-d. Every directed
  path has at most floor((r-1)/(r-d))<=3 edges. If J is empty there
  are no negative coefficients. This bounds literal original-row cascades,
  not the coefficient growth of row combinations.
status: proved
tier: 0
depends_on: ["L10996"]
created: 2026-10-29T04:22:44Z
updated: 2026-10-29T04:30:37Z
---

# theory/models_computation/ordered_phase_cover/L11012_signed_spatial_separation

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11012_signed_spatial_separation/_proof|_proof]]: Proof retaining the exact word, hypotheses and remaining consumers.

***

Let P=sum_{q=0}^{r-1}(1-1_J(q)/2)Y^q in Q[Y]/(Y^r-1/2),
where J subset {1,...,t-1} and 0<t<3r/4. Put
E_{q,p}=4[Y^q](P Y^p). For every integer Q with sum Q_p=0,
E_q Q equals 2 sum_{p<=q, q-p notin J}Q_p minus
sum_{p>q, q-p+r in J}Q_p. If J is nonempty and d=max J,
every edge from a positive column to a negative column in the same
signed row increases the column index by at least r-d. Every directed
path has at most floor((r-1)/(r-d))<=3 edges. If J is empty there
are no negative coefficients. This bounds literal original-row cascades,
not the coefficient growth of row combinations.

**Standing:** proved, tier 0 (author-recorded). No independent examination
or kernel proof is claimed. Any analytic source qualification in the proof
remains part of this warrant.

**Significance:** Balanced band equations have separated positive and negative supports, excluding long literal amplification cascades but not bounding elimination cost.

**Dependency roles.** [[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|L10996]]
supplies the exact common-J object for ordinary band sources. The
[[theory/models_computation/ordered_phase_cover/L11011_bounded_entry_lift_costs/_index|generic critical-cost cascade]]
is a comparison: its repeated negative pivots would require a long path
in these original signed rows.

The [proof](_proof.md) gives the complete argument and its limits. The
[[research/models_computation/ordered_phase_cover/evidence/_index|shared exact evidence]] reconstructs the
complete words, native controls and retained filters. Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/main.py
```

## Roadmap

The stated result is closed at author level. The
[[research/models_computation/ordered_phase_cover/sketch|complete cycle-exclusion sketch]] retains uniform
coefficient cost, smaller periods, arbitrary heights, noncoprime inputs
and an ordinary unit-cycle descent as open obligations.
