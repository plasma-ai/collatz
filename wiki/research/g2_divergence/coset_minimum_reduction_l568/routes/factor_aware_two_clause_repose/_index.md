---
name: research/g2_divergence/coset_minimum_reduction_l568/routes/factor_aware_two_clause_repose
desc: |
  Open route: the surviving re-pose of the periodic-conductor order
  import after its displayed dominant-case inequality was refuted at
  exact census classes. Two clauses -- (FA-I) an arithmetic tail for
  r >= R(pi) with the exponent-share collapse conceded up front via a
  per-factor demand floor, and (FA-II) a certified finite-window
  decision for r < R(pi). Calibrated onsets; the sole open arithmetic
  content is the X_d cap. Lead language throughout.
tags: []
sources: []
status: open
created: 2026-07-31T06:20:00Z
updated: 2026-10-07T22:32:57Z
---

# research/g2_divergence/coset_minimum_reduction_l568/routes/factor_aware_two_clause_repose

[[research/g2_divergence/coset_minimum_reduction_l568/routes/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/routes/factor_aware_two_clause_repose/evidence/_index|evidence/]]: Evidence legs for the two-clause re-pose: the exact census generator
(census_orders.py), the FA-L1/FA-L2 calibration script and output,
and the even-(11,17) tower probe with its Pocklington certificate
tree and dependency-free verifier (fast leg: verify_certificates.py
tower_certificates.json).

***

**Status: open. Tier 0 (author-recorded).** This route is the unique
surviving shape of the
[[research/g2_divergence/coset_minimum_reduction_l568/leads/periodic_conductor_order_import/_index|periodic_conductor_order_import]]
after the displayed inequality was refuted at exact census classes: no
pure per-factor order statement recovering the display at all
`r < r_0` exists, so the import survives only split into an arithmetic
tail plus a certified finite window. On 2026-10-07 the census figures
in obstruction 1 were corrected to the recomputation recorded on that
lead: the earlier deficit range 1.7× to 56.3× and frozen-window law
`[onset, ~Δ/log₂ 3]` did not match the failing windows.

**Why no pure order statement survives.** The obstruction is
four-part, each part exact:

1. The display is false at calibration classes on exact windows —
   41 of the 115 reduced-conductor classes through period 22 fail,
   the largest count-over-order ratio on a failing class's window
   running from 1.07× to about 2.97×10^4 (census:
   `evidence/census_orders.py`; each nondegenerate failing class
   fails on one contiguous `r`-interval whose onset is `0` or at most
   `1+σ+a`, while the right ends do not track `Δ/log₂ 3`).
2. The count side cannot descend to factor moduli (the ceiling
   count at `M_π` is not a product of per-factor counts — the
   three-step descent argument fails at the recombination step).
3. The order side only loses by descending (per-factor orders divide
   the global order's factor parts).
4. The small orders are FORCED — the exponent-share collapse
   **FA-L1**: every primitive prime `p` of the cyclotomic part
   `Φ_e(3^a, 2^b)` has `e | p − 1` and `e | d | S`, so `2^S` kills
   the `e`-part of the order at every prime of the factor
   simultaneously; and the lcm collapse **FA-L2**: at the `d = 3`
   conductor, per-prime order health is essentially perfect (2 a
   primitive root at two of three primes) yet the subgroup index is
   `95040 = 432 (forced) × 220 (lcm collapse)` (calibration:
   `evidence/calibration.py`, which prints these figures).

**The re-pose.** For every primitive supercritical `π` with reduced
conductor `M_π`:

- **(FA-I) arithmetic tail.** For `r ≥ R(π)`, the order-import
  inequality holds, with the demand posed per algebraic factor at the
  floor `lcm_e ω_e ≥ φ(M_π) / (X_d · Π_e e^{ν_e})` — FA-L1's forced
  loss conceded up front; `X_d` caps residual indices and collisions.
- **(FA-II) finite window.** For `r < R(π)`, exact decision with a
  certified theta-cost budget.

**Calibration.** The onset `R(π)` is exact where computed: the `d = 3`
conductor class has `R = 21` (true failing window exactly
`r = 0..20`); `d = 2` classes have `R ≤ 16`; cancellation `G = 61`
shrinks the window `21 → 4`. Order-hopeless classes — `count_0 ≥
λ(M_π)` at 15 census classes, where no order bound of any strength
can win — route to FA-II decisions or a shape-aware count by
construction, never to FA-I.

**Finite-window shape evidence.** The even-(11,17) tower
`(D, S) = (22, 34)·m` fails the original display at every member
`m = 1..6` on `Θ(Δ)`-long windows, but certified exact computations
break the pattern at the next two members: `m = 7` (74-digit
conductor, complete factorization, `log₂ ord − D = 36.9`) has no
failing `r` in `0 ≤ r < 292`, and `m = 8` (`log₂ ord − D = 23.3`) has
no failing `r` in `0 ≤ r < 328` — Pocklington certificates for every
conductor and order factor, re-verified by a dependency-free stdlib
checker (`evidence/probe_tower.py`, `evidence/tower_certificates.json`,
`evidence/verify_certificates.py`; fast leg:
`python3 evidence/verify_certificates.py evidence/tower_certificates.json`).
No known infinite falsification family: on every family computed
the failure set is finite and windowed — the shape FA-II prices.
What no lattice strengthening can add: the universal relation-desert
form of the tail is false at exact classes
([[research/g2_divergence/coset_minimum_reduction_l568/leads/relation_desert_reformulation/_index|relation_desert_reformulation]]),
so FA-I cannot be strengthened to a universal repulsion statement —
the per-factor floor with the `X_d` cap is the honest demand.

**The posed sub-problem.** Mint FA-L1 and FA-L2 as claim-grade lemmas
with the `R(π)` onset formula, then attack the `X_d` cap — the sole
open arithmetic content. A landed cap turns all-pattern PP-COS-ESC on
the whole `gcd(Δ,S) > 1` sub-family into arithmetic plus a certified
sweep.

**First probe.** State `X_d` precisely on the computed conductor
classes (the census data carries exact indices and orders for all 115
classes) and test the candidate cap against the four decided
period-15 residual classes, whose indices are exact data.

**Sign-site.** The `C_π`-reduction clause exactly: the raw-factor
draft asserts `ord_139(2^11) = 138 > 16 = count` and FALSE-KILLS the
realized twin 17-cycle; the `C_π`-reduced pose sees `M^{(e)} = 1` and
abstains. Realized twin cycles have total cancellation `G = |F|`,
`M_π = 1` — the statement is empty exactly at realized cycles, and
the sign-awareness of the periodic program lives in the `M_π = 1`
cell.

**Fences and scope.** Periodic-core boundary only: a landed re-pose
closes the periodic-pattern kill (PP-COS-ESC), not L260/L261's
aperiodic bulk, and is not L528. The order-hopeless classes are a
standing fence: any draft whose FA-I clause claims them is wrong by
construction.

**Done-condition sketch.** FA-L1/FA-L2 as filed claims; the `R(π)`
onset formula exact on the computed classes; an `X_d` cap statement
surviving the census (no false-kill at any decided class, twin test
abstaining at `M_π = 1`); the FA-II budget certified on the failing
windows.
