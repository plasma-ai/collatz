---
name: g2_divergence/div/L651_ks_ledger_power_saving/_proof
desc: |
  Candidate proof of L651: run injection by maximality
  (R_j <= V_j <= N_j), distinct values via L325(a), the per-window
  census N_j <= 8(j+1)2^{(138/139)j} for j >= 29, the block-capacity
  head 405/2, and the exact rational tail
  8 sum_{j>=29} j(j+1)(277/278)^j in closed form -- total below
  343000000; polynomial moments by the same series. Carries the
  sharp-vs-conservative source-scope disclosure as part of the
  proof's standing.
tags: []
sources: []
created: 2026-08-01T01:59:00Z
updated: 2026-08-01T01:59:00Z
---

# g2_divergence/div/L651_ks_ledger_power_saving/_proof

[[g2_divergence/div/L651_ks_ledger_power_saving/_index|..]]

***

Notation as in the statement. **Standing: candidate proof awaiting
adversarial audit, author-recorded.** The counting rows are consumed at
their live ledger tiers --
[[g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329]] (tier 1)
fixes the run convention and supplies maximality,
[[g2_divergence/div/L325_divclose_equivalence_package/_index|L325]](a)
(tier 1) supplies distinct values -- and the census input is consumed
from the
[[spine_potential/L528_g2_prime_top_density_kill/leads/ledger_census_power_saving/_index|ledger_census_power_saving]]
lead on [[spine_potential/L528_g2_prime_top_density_kill/_index|L528]]'s
ladder, at that lead's own recorded standing (tier 0, author-recorded),
riding [[spine_potential/L683_garcia_tal_floor/_index|L683]] (tier 2)
through its dossier instantiation.

**(1) Run injection.** A j-run is a maximal set of consecutive odd
points lying in `B_j` (L329's setting fixes the convention). Maximality
alone makes distinct j-runs disjoint, and each is nonempty, so
`R_j <= V_j := #{p : x_p in B_j}`. On a divergent orbit the values are
pairwise distinct (L325(a)), so `V_j` counts distinct integers; odd
points are orbit values, hence `V_j <= N_j := #(orbit value set ∩ B_j)`.
No exhaustive window allocation, no scale alignment, and no
multiplicity bound enters -- disjointness is free from maximality.

**(2) Per-window census.** For `j >= 29`,
`N_j <= 8(j+1) 2^{(138/139) j}` -- the verified per-window census
carried on the ledger_census_power_saving lead over L683's dossier
legs, with `delta2 = 138/139` that lead's sharp integer-certificate
exponent.

**(3) Head.** `B_j` contains exactly `2^{j-1}` odd integers, and
distinct runs are disjoint nonempty sets of odd points in `B_j`, so
`R_j <= 2^{j-1}` unconditionally. For `2 <= j <= 28` this gives
`j R_j 2^{-j} <= j/2`, so the head contributes at most
`sum_{j=2}^{28} j/2 = 405/2`.

**(4) Tail.** For `j >= 29`, steps (1)-(2) give
`j R_j 2^{-j} <= 8 j(j+1) 2^{-j/139}`. Put `r = 277/278`; the exact
integer certificate `278^139 <= 2 * 277^139` gives `2^{-1/139} <= r`,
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

**Source-scope disclosure (part of this proof's standing).** The
displayed bound rides the SHARP `138/139` exponent route of the census
lead: `delta2 = 138/139` is the corpus's own sharpened
integer-certificate reading of the source's tilted Chernoff step, while
the conservative variant needing only the source's printed certificates
gives `delta2 <= 139/140`. The exponent/source-scope disclosure carried
on
[[spine_potential/L528_g2_prime_top_density_kill/leads/ledger_census_power_saving/_index|ledger_census_power_saving]]
is part of this proof's standing: an independent verification audit
must rule sharp-vs-conservative BEFORE any promotion of this row. If
the conservative exponent is selected, the constant here must be
recomputed and restated at that exponent -- never silently retained.
