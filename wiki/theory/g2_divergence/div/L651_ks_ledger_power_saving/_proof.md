---
name: theory/g2_divergence/div/L651_ks_ledger_power_saving/_proof
desc: |
  Candidate proof of L651: run injection by maximality
  (R_j <= V_j <= N_j), distinct values via L325(a), the per-window
  census N_j <= 8(j+1)2^{(139/140)j} for j >= 29, the block-capacity
  head 405/2, and the exact rational tail
  8 sum_{j>=29} j(j+1)(277/278)^j in closed form -- total below
  343000000; polynomial moments by the same series. Carries the
  conservative source-scope ruling of record as part of the proof's
  standing.
tags: []
sources: []
created: 2026-08-01T01:59:00Z
updated: 2026-10-07T20:16:54Z
---

# theory/g2_divergence/div/L651_ks_ledger_power_saving/_proof

[[theory/g2_divergence/div/L651_ks_ledger_power_saving/_index|..]]

***

Notation as in the statement. **Standing: candidate proof awaiting
adversarial audit, author-recorded.** The counting rows are consumed at
their live ledger tiers --
[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329]] (tier 1)
fixes the run convention and supplies maximality,
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]](a)
(tier 1) supplies distinct values -- and the census input is consumed
from the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/ledger_census_power_saving/_index|ledger_census_power_saving]]
lead on [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]'s
ladder, at that lead's own recorded standing (tier 0, author-recorded),
riding [[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] (tier 0,
kernel-checked) through its dossier instantiation.

**(1) Run injection.** A j-run is a maximal set of consecutive odd
points lying in `B_j` (L329's setting fixes the convention). Maximality
alone makes distinct j-runs disjoint, and each is nonempty, so
`R_j <= V_j := #{p : x_p in B_j}`. On a divergent orbit the values are
pairwise distinct (L325(a)), so `V_j` counts distinct integers; odd
points are orbit values, hence `V_j <= N_j := #(orbit value set ∩ B_j)`.
No exhaustive window allocation, no scale alignment, and no
multiplicity bound enters -- disjointness is free from maximality.

**(2) Per-window census.** For `j >= 29`,
`N_j <= 8(j+1) 2^{(139/140) j}` -- the per-window census carried on
the ledger_census_power_saving lead over L683's dossier legs, consumed
at `delta2 = 139/140`, the CONSERVATIVE source-custody-safe exponent
needing only the source's printed certificates (the ruling of record;
the lead's sharp `138/139` reading is not consumed).

**(3) Head.** `B_j` contains exactly `2^{j-1}` odd integers, and
distinct runs are disjoint nonempty sets of odd points in `B_j`, whose
values are pairwise distinct by (1), so `R_j <= 2^{j-1}` without the
census. For `2 <= j <= 28` this gives
`j R_j 2^{-j} <= j/2`, so the head contributes at most
`sum_{j=2}^{28} j/2 = 405/2`.

**(4) Tail.** For `j >= 29`, steps (1)-(2) give
`j R_j 2^{-j} <= 8 j(j+1) 2^{-j/140}`. Put `r = 277/278`; the exact
integer certificate `278^140 <= 2 * 277^140` gives `2^{-1/140} <= r`,
so the tail is at most `8 sum_{j>=29} j(j+1) r^j` -- an exact rational
via the closed form `sum_{j>=0} j(j+1) x^j = 2x/(1-x)^3` (equal to
`2 * 277 * 278^2 = 42815336` at `x = r`) minus the partial sum over
`j < 29`. Exactly,

```text
    sum_{j>=2} j R_j 2^{-j}  <=  405/2 + 8 sum_{j>=29} j(j+1) r^j
                              =  342462706.8922322983...
                              <  343000000.
```

**(5) Polynomial moments.** Replacing `j` by `j^m` for any fixed
`m >= 0` leaves the head a finite sum and the tail the convergent power
series `8 sum_j j^m (j+1) r^j` with `r < 1`; only `delta2 < 1` is used,
so every polynomial moment is finite. ∎

**Source-scope ruling of record (part of this proof's standing).** The
batch fresh-context verification ruled the census lead's
sharp-vs-conservative exponent question CONSERVATIVE: the sharpened
`138/139` route is an internally correct integer certificate that no
frozen, auditable source statement transfers to the source theorem, so
this proof consumes the census only at `delta2 = 139/140`, the route
needing the source's printed certificates alone. The constant is
recomputed at that exponent, never silently retained: the same
majorant `r = 277/278` re-certifies at `q = 140`
(`278^140 <= 2 * 277^140`), the closed-form tail is unchanged, and the
total `342462706.89...` stays below `343000000`. The pinned sharp-route
proof is refuted-as-stated by that pass; this conservative restatement
is the candidate proof of record, awaiting fresh whole-row adversarial
verification (the exponent/source-scope disclosure stays carried on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/ledger_census_power_saving/_index|ledger_census_power_saving]]).
