---
name: research/spine_potential/g1_tower_kill_l527/leads/anchor_free_zone
desc: |
  The anchor free zone (tier 0; inputs at tiers 0 and 1): every anchor of a
  positive realized orbit obeys 2^{d_r+O_r} <= 3^{O_r}(M+1), so the
  14/41 depth strip, the conductor-floor region, and every
  effective-irrationality face for log2 3 are EMPTY late, each in an
  O(log M) window; the clearance is capped linearly in O_r. Its product,
  the SUBSUMPTION TEST, returns any upward-closed depth-demand region's
  exact O-window. Fixed-orbit tail instrument (L600 route-(ii)), never
  word-side.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T09:02:33Z
updated: 2026-10-07T20:43:08Z
---

# research/spine_potential/g1_tower_kill_l527/leads/anchor_free_zone

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/anchor_free_zone/evidence/_index|evidence/]]: One checker leg: the two ceiling forms verified on 600,000 orbit
checks and the LOCK at 149,941 odd points; the subsumption test's
windows for three ladder regions at four seed scales plus window 4818
at M = 2^2000 - 1 under a hard inventory-cap assertion; closed-form
certificates with exact rational brackets; both filed censuses re-run
red-capable; and the tightness probe. Every result asserted against
the exact vector; firing controls each exit nonzero; exit 0 =
all-green.

***

**Status: open lead, tier 0 (author-recorded). Its two inputs are ledger
rows read at their live tiers —
[[theory/g1_tower/L308_tower_ledger/_index|L308]](TL3) integer form (a) at
tier 0 and [[theory/g1_tower/L521_lock_pinch_package/_index|L521]]'s LOCK
primitive at tier 1 (on the acceptance record under its card's
`evidence/verify/refutation_review_2/`), as cited by
[[theory/g1_tower/L578_clearance_financing_cap/_index|L578]](a) — and the
composition below is elementary algebra with an executed check. Nothing
here is claimed as new mathematics: the value is the assembled decision
procedure and the dead-route record it certifies. A claim of its own
waits on the open novelty question against the literature.**

## The free zone

Notation as in L577/L578, carried verbatim: positive shortcut-T orbit
`x_k = T^k(M)` with integer seed `M >= 1`; `O_k` the number of odd steps in
`[0, k)`; anchors `r` are maximal-odd-run starts with depth
`d_r = v_2(x_r + 1)`; `L3 = log2 3`.

> **LEMMA (ceiling; elementary, unconditional).** For every `k`,
> `2^{O_k}(x_k + 1) <= 3^{O_k}(M + 1)`.

*Proof.* In the shifted coordinate `y = x + 1` the map is `y -> 3y/2` at an
odd step (exact) and `y -> (y+1)/2 <= y` at an even step (valid for
`y >= 1`). Composing, `y_k <= (3/2)^{O_k} y_0`. ∎

This is the odd-clock corollary of L308(TL3)(a)
`(x_k+1)2^{2k-O_k} <= (x_0+1)3^k`, which is strictly sharper (it charges the
even steps too) and is the row to cite where the elapsed clock matters.

> **THEOREM (the free zone; candidate proof, tier 0).** At every anchor `r`
> of every positive realized orbit,
> `2^{d_r + O_r} <= 3^{O_r}(M + 1)`, i.e.
> `d_r <= (L3 - 1) O_r + log2(M + 1)`; in the elapsed clock
> `d_r <= O_r - (2 - L3) r + log2(M + 1)`.
> Every `(O, d)` above that line is unreachable.

*Proof.* The LOCK `2^{d_r} | x_r + 1` (L521's primitive, cited at L578(a))
gives `2^{d_r} <= x_r + 1`; multiply by `2^{O_r}` and apply the lemma (resp.
L308(TL3)(a)). ∎

**Tightness.** Equality is attained (`M = 1`, first anchor: `2^{1+0} = 3^0·2`),
so the constant `1` in `log2(M+1)` cannot be improved without further
hypotheses; the slope `L3 - 1` is approached by the near-critical staircase
family already executed on the rank-1 door (`d_{i+1} = ceil(d_i·L3)`, gap 1,
whose depths satisfy `d_i/O_i -> L3 - 1`).

## The subsumption test (the lead's product)

A **depth-demand region** is a predicate `P(O, d)` that is upward-closed in
`d` (every demand region on this ladder says the depth is LARGE). Define

> `window(P, M) := max { O : some d >= 1 has P(O, d) and 2^{d+O} <= 3^O(M+1) }`

with `window = 0` when no such `O` exists. Because `P` is upward-closed in
`d`, only `d = d_max(M, O) = bitlength(3^O(M+1)) - 1 - O` needs testing, so
`window` is computed exactly in integer arithmetic
(`evidence/main.py: free_zone_window`). The scan's finite inventory is an
explicit cap (default `O <= 3000`) held as a hard assertion: if the region
still fires at the cap, the checker exits red rather than returning the cap
as though it were the window. Executed past-cap instance: the depth-demand
region `d >= O` at `M = 2^2000 - 1` has window **4818**, computed under a
raised cap and asserted exactly; the same computation under a `3000` cap is
the named firing control `c_window_cap_3000` and must exit nonzero.

> **THE TEST.** If `window(P, M) < infinity`, then on every orbit whose
> odd-step count grows — in particular every divergent orbit, hence the whole
> residual H1 class — the region `P` is inhabited only at anchors with
> `O_r <= window(P, M)`. Any exclusion whose entire content is "P is
> impossible late" is therefore **subsumed**: it excludes nothing the two
> ledger rows above had not already excluded, and it needs no exception
> clause.

Executed windows (exact integers, asserted against the expected vector of
`evidence/main.py`, which writes them to `free_zone_test.json` in the run's
output directory):

| region | rule | `log2(M+1)=10` | `20` | `40` | `100` |
|---|---|---|---|---|---|
| `3^{41 O} < 2^{55 d}` (the 14/41 strip) | `O < 1.6763·log2(M+1)` | 16 | 33 | 66 | 166 |
| `2^d > 3^O` (the conductor floor) | `O < log2(M+1)` | 9 | 19 | 39 | 99 |
| `d/O > L3 - 1/10` | `O < (10/9)·log2(M+1)` | 10 | 21 | 43 | 110 |
| `d/O > L3 - 1/2` | `O < 2.0·log2(M+1)` | 19 | 38 | 79 | 199 |
| `d/O > L3 - 9/10` | `O < 10·log2(M+1)` | 96 | 197 | 397 | 997 |

The rule column is the bound with the depth read as a real number; the
executed window needs an integer depth and can fall below it (strip row at
`log2(M+1) = 40`: window 66, closed-form bound 67, both asserted). The strip
row's closed form is exact:
`3^{41 O} < 2^{55 d}` together with the free zone forces
`2^{55 O} < 3^{14 O}(M+1)^{55}`, i.e.
`O < 55·log2(M+1)/(55 - 14·L3)`, and
`55/(55 - 14·L3) ∈ (275000/164057, 2750000/1640521) ⊂ (1.6762, 1.6763)`
by the exact brackets `2^{15849} < 3^{10000}` and `2^{158497} > 3^{100000}`.

## What the test certifies dead

1. **The rational-approximation face is empty late.** At every anchor with
   `O_r >= 1`, `L3 - d_r/O_r >= 1 - log2(M+1)/O_r`, so the ratio `d_r/O_r`
   is bounded away from `L3` by a margin tending to **1**. Every effective
   irrationality measure for `L3` — [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]'s
   `1/(360·O^{143/10})` in particular — is quantitatively silent at every
   late anchor. **Dead route, walling brick: L308(TL3) at tier 0 + L521's
   LOCK at tier 1.** This is not a prose judgment.
2. **The 14/41 depth strip is empty late**, with no exception
   clause (strictly stronger than a pairwise "at most one" verdict).
   Census: over seeds 1…6000 every depth-strip late anchor has
   `O_r <= 8` and time `r <= 14`. The window bounds the odd-step count
   O_r, never the clock time: orbits can carry depth-strip anchors at
   clock times just past the seed's bit length while O_r is still small
   (census: seeds 200,001–240,000 hold 123 such anchors, all with
   O_r <= 11, none violating the window inequality, and no seed carries
   two) — on any orbit with O_r -> infinity, in particular every
   divergent orbit, the strip is empty once O_r clears the window.
3. **The conductor floor `2^{d} > 3^{O}` never fires late on a realized
   orbit** (`O < log2(M+1)`; census hits: 0). This is a **scope fact, not a
   defect**: [[research/spine_potential/g1_tower_kill_l527/leads/lift_bit_law_of_record/_index|lift_bit_law_of_record]](D)
   is a word-side instrument whose whole purpose is to exclude words that
   cannot be integer-seeded, and the free zone is exactly the statement that
   its firing region is the complement of the realized class at late times.

## Consequence for the clearance currency (the rank-1 door's bar)

At a pd anchor, L578(a) gives `Q_r <= 5 d_r`, so the free zone caps the
clearance itself:

> `Q_r <= 5(L3 - 1)·O_r + 5·log2(M+1)` — the clearance grows at most
> linearly in the odd-step count, with slope `5(L3 - 1) < 2.925`.

Any proposed demand rate law on `Q` must live under this cap; a rate law
requiring super-linear clearance growth in `O_r` is refuted before it is assessed.

## FENCES, stated loud

1. **Scope: fixed-orbit tail instrument only.** The constant is
   `log2(M+1)`, so this is an
   [[theory/g1_tower/L600_post_tape_universality/_index|L600]] route-(ii) object,
   exactly like `surplus_demand_law`'s `c`. It says nothing uniform over
   words, and it must never be quoted against a word-side instrument. The
   door's executed near-critical staircase (369-bit seed, 8 levels) sits
   inside its own window and is **not** contradicted.
2. **This does not close L527, and cannot.** It is a ceiling on the depth,
   never a floor: H1 asks for `d_r -> infinity`, which the free zone permits
   (it only forbids `d_r` from outrunning `(L3-1)O_r`). Its whole use is as a
   gate on candidate exclusions.
3. **No new mathematics is claimed.** Its inputs are L308 (tier 0) and
   L521 (tier 1); the composition is three lines.
   `surplus_demand_law`'s self-audit already records the general principle
   ("the law's demand follows from the LOCK … alone. The law therefore
   adds no leverage on realized divergent orbits"); this lead makes that
   principle executable and quantitative.
4. The `y = x+1` coordinate used in the lemma is the same sign-site the
   ladder's other leads use (`+1` enters as the `ω_N 2^N` carry injection);
   the ceiling is exactly the statement that the `+1` cannot help the value
   grow faster than `(3/2)` per odd step.

## Re-run

```sh
python3 evidence/main.py OUTPUT_DIR
```

Exits 0 only if every assertion holds and the printed JSON reports
`"status": "PASS"`: every displayed count, window, bracket, census figure,
and attainability result is asserted against the checker's exact result
vector, and a `FAIL` status can never exit 0. Named firing controls
(`python3 evidence/main.py OUTPUT_DIR --control NAME`), one per result
family, must each exit nonzero.
