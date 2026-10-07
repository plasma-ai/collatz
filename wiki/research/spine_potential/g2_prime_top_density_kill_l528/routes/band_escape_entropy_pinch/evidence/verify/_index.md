---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/band_escape_entropy_pinch/evidence/verify
desc: |
  Verification record and preserved keeper leg for the pinch
  route's fresh-context verification cycle: verdict refuted-as-stated
  at the frozen pin on the c-uniform O_c(N) ramp count (exact de
  Bruijn counterexample family), the rotation-language equality,
  and the exact-arithmetic evidence descriptor — with the repaired
  per-word entropy pinch and the greedy all-target exclusion
  surviving the attacks. Neither closes nor adjudicates L528.
tags: []
sources: []
created: 2026-08-05T00:00:00Z
updated: 2026-10-07T22:35:39Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/band_escape_entropy_pinch/evidence/verify

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/band_escape_entropy_pinch/evidence/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/band_escape_entropy_pinch/evidence/verify/HARNESS_NOTES|HARNESS_NOTES]]: How to run the structurally disjoint verification harness
(verify_band_escape.py) — target-first code-automaton paths, an
adversarial de Bruijn prefix with exact-integer band recovery,
and independent series enclosures of h0 and c* — and the
catalog of inputs that make each leg fail, from the de Bruijn
count mutation to the collapsed h0 interval.

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/band_escape_entropy_pinch/evidence/verify/verify_band_escape.py|verify_band_escape.py]]: ...

***

**The verdict of record.** An isolated fresh-context non-author pass (the
independent verifier's first subject, graded by the root reviewer)
audited this route frozen on 2026-07-30 and returned
**REFUTED-AS-STATED** on three auditable claim surfaces:

1. **The `c`-uniform `O_c(N)` ramp-window count is false**, by an exact
   symbolic counterexample family: for every `m`, an order-`m` de Bruijn
   depth prefix extends to an eventually band-locked `c = 2` word (the
   exact threshold rule's increments drive and then trap the error in the
   strict unit band), and its `binom(m, floor(m/2))` depth words with
   `floor(m/2)` depth-two letters encode to distinct same-length T-factors
   (length `2m + floor(m/2)`) — exponential against a linear bound, so no
   constant depending only on `c` exists. **Local repair:** `O_{c,J}(N)`
   or per-word `O_w(N)`; under either, the per-word binomial entropy cap
   and the greedy all-target exclusion survive.
2. **The boundary-order argument proves containment, not equality:** the
   late factor set is contained in the `(ℓ+1)`-word rotation language;
   the printed "equals" is not what the argument delivers.
3. **The "Four exact-arithmetic legs" descriptor is false:** the greedy
   leg decides on high-precision `Decimal` diagnostics — its own output
   names itself a finite high-precision diagnostic.

**Survived by name, in the same pass:** the repaired per-word entropy
pinch and greedy all-target exclusion (subject to the flags below), the
independent exact enclosures of `h₀` and `c_*` (reproduced by a disjoint
series), the height/Liouville zero-margin contact (the route bounds no
`I_N` or height), and the twin answer (three named failing inputs, not a
sign analogy). The Matveev quotation was checked faithful against the
primary source; the anchored effective-engine import stays loudly flagged
under standing order CV1, not adjudicated in the pass.

**Dependency reading filed with the verdict:** on the proof-fragment
reading (telescope, T-clock height cap, escape-time injection, and
FLOOR-to-band implication re-derived in the pass), the external premise
rows are L260(T1) (tier 2), L29(i) (tier 1), and L683 (tier 1) — clause
(e) passes; on a literal wholesale-citation reading of the two consumed
tier-0 leads, the frozen card fails clause (e) outright. The
classification belongs to the commissioning chain. Those tiers are as
read when the verdict was filed and are stale: the ledger rows give
L260 and L683 tier 0 (L29 tier 1).

**Fences.** The verdict neither closes nor adjudicates L528, and asserts
no tier move; the route card's chain-(I) flag carries this report. Repair
of the three refuted sentences on the route card is owed to the card's
author; this record does not edit the card.

**The keeper leg** is preserved verbatim (`verify_band_escape.py`, notes and
failing inputs in `HARNESS_NOTES.md`). Run from the repository root:

```sh
python3 wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/band_escape_entropy_pinch/evidence/verify/verify_band_escape.py \
  --debruijn-order 12 --parser-max-factor 24 --recovery-steps 12000
```

Exit 0 with the JSON verdict `REFUTATION_WITNESS_CONFIRMED` is the record
(about 90 seconds); committed output carries zero evidentiary weight —
re-run before trusting.
