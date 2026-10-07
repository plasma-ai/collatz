---
name: research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/two_completion_bank_pinch
desc: |
  Open lead, probed: the bounded-bank hop equation is pinched between
  the two completions -- L328's Archimedean measure bounds the
  two-log form from BELOW, the 2-adic valuation cap (LTE or
  Bugeaud-Laurent) bounds the Mersenne gap from ABOVE. Where the
  target bank is a 3-power multiple of the source, the pinch is
  EFFECTIVE: explicit depth cutoffs, exhaustive solution sets, count
  zero on any divergent orbit for the sixteen cells with banks
  <= 15. Tier-0; candidate proof that one independent pass failed
  to refute (no record retained).
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T04:52:24Z
updated: 2026-10-07T22:28:49Z
---

# research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/two_completion_bank_pinch

[[research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/_index|..]]

[[research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/two_completion_bank_pinch/evidence/_index|evidence/]]: Exact-arithmetic execution of the two-completion pinch: certified
rational-interval logs, the L328 lower bound against the LTE /
Bugeaud-Laurent upper bound, explicit depth cutoffs and exhaustive
solution sets for all sixteen 3-power-ratio bank cells with both
banks <= 15, a real ceiling-inflation mutation, and an independent
orbit-simulation verify leg that never uses THEOREM U to find a
successor.

***

**Status: open (probed).** Everything here is Tier 0; the central
statement is a **candidate proof that an independent fresh-context
verification pass failed to refute, conditional on L580's stated
anchor coordinates and THEOREM U** — a candidate verdict, not a tier
move; L580 remains the named condition, consumed at the tier the live
ledger row carries. The verifier independently supplied the implicit
`q = d − k ≥ 1` seam, audited the Bugeaud–Laurent specialization and
propagated cutoff, reproduced the six-hop census by a disjoint reverse
enumeration, and checked that all six sources reach 1. Author-side
assessment: the evidence re-run from the corpus home is green and
byte-identical (16 cells settled, 6 hops, every source reaches 1, the
ceiling-inflation mutation fires); the marginal-content claim holds
against the standing rows (the only effective-and-exhaustive result on
the bank square, on its declared slice); the twin-blind admission is
the honest reading of the lens — the sign-site is named and its
non-consumption recorded as a limit, lawful for a demand-side fragment
with no H1 input. No record of that verification pass is retained with
this lead (its `evidence/verify/` holds the disjoint orbit crosscheck).
Independent whole-statement verification of this lead remains open.

**What it is.** L580(a)'s bounded-endpoint hop exclusion is ineffective by
construction — the claim's own scope clause says so loud: *"Ineffective
(Subspace lineage): no bound on the finite prefix, no scale-uniform
cutoff, ..."* This lead replaces the Subspace input on one slice of the
bank square by a **two-completion pinch** that is effective, and executes it.

**The pinch.** Carry L580's anchor coordinates verbatim: an anchor is a
maximal-odd-run start `x` with `x + 1 = 2^d·m`, `d = v_2(x+1) >= 1`, `m`
odd; THEOREM U sends it to the next anchor by

    m'·2^(d'+g) = 3^d·m + (2^g − 1),      g = v_2(3^d·m − 1) >= 1.

Suppose the target bank is a 3-power multiple of the source, `m' = 3^k·m`
(`k` in Z; `k = 0` is the same-bank case). Put `A = d' + g` and
`q = d − k`. The identity gives `m'·2^A − m·3^d = 2^g − 1 > 0`, hence

    Λ := A·log2 − q·log3 = log(1 + (2^g − 1)/(m·3^d)) in (0, 2^g/(m·3^d)].

The 3-power ratio is what makes `Λ` a **two-log** form; a general bank
ratio leaves a third logarithm and is outside this lead (see the fence).
The two completions now push from opposite sides:

- **Archimedean, from below.** `Λ > 0` forces `A/q > log2(3)`, so
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's named effective
  measure]] applies at `(p,q) = (A,q)`:
  `Λ = log2·q·(A/q − log2 3) > log2/(360·q^13.3)`.
- **2-adic, from above.** `g = v_2(3^d·m − 1)` is polylogarithmic in `d`:
  exactly `1` or `2 + v_2(d+s)` by LTE when `m = 3^s`, and otherwise capped
  by Bugeaud–Laurent (1996) Theorem 3 specialized at `(p,D,f,g) =
  (2,1,1,1)`, `α_1 = 3`, `α_2 = 1/m`, `b_1 = d`, `b_2 = 1`, `A_1 = 3`,
  `A_2 = m` — the same specialization L568's
  [[research/g2_divergence/coset_minimum_reduction_l568/leads/gap_cost_dlog_law/_index|gap_cost_dlog_law]]
  lead prices on the conductor side.

Chaining the two, a hop of this shape forces
`log m + d·log3 + loglog2 < log360 + 13.3·log q + g·log2`. Substituting a
**monotone majorant** for the 2-adic ceiling makes the negation

    Margin(d,m,k) = d·log3 + log m + loglog2 − log360 − 13.3·log(d+|k|)
                    − log2·Ḡ(d,m)  >  0

a sufficient condition for no such hop at depth `d`; and `Margin` is
eventually nondecreasing (`Margin' ≥ log3 − 13.3/d − (log2·Ḡ)'`, with the
majorant's derivative decreasing while the first two terms increase), so one
certified positive value is a **depth cutoff** and everything below it is a
finite exhaustive search. Each `(d,m)` determines exactly one hop, so that
search is complete, not a sample.

**What was executed** (`evidence/`, exact integers and rational-interval
logs; no floats). All sixteen ordered bank cells with both banks odd `<= 15`
and ratio a power of 3 were settled: cutoff computed, everything below it
enumerated. Six hops exist in total, and **every one of their source anchors
reaches 1**:

| source → target | depth `d` | gap `g` | `d'` | source anchor |
| --- | --- | --- | --- | --- |
| 1 → 1 | 1 | 1 | 1 | 1 |
| 1 → 1 | 2 | 3 | 1 | 3 |
| 1 → 3 | 4 | 4 | 1 | 15 |
| 3 → 1 | 1 | 3 | 1 | 5 |
| 3 → 3 | 3 | 4 | 1 | 23 |
| 9 → 3 | 2 | 4 | 1 | 35 |

**Consequence (candidate proof).** By
[[theory/wall/foundations/L29_divergence_dichotomy/_index|L29(i)]] a divergent
positive orbit's values are pairwise distinct and tend to infinity, so it
contains none of `1, 3, 5, 15, 23, 35`. Hence **no divergent positive
`T`-orbit has an adjacent anchor hop whose endpoint mantissas are both at
most 15 with 3-power ratio** — the count on those sixteen cells is zero,
not merely finite, and the argument is effective end to end.

**Marginal content against the standing rows, stated so this cannot read as
a restatement.** L580(a) gives finiteness on every bounded-bank cell but no
cutoff; L579 is effective but carries a gap hypothesis; the ESS uniform
count (see the sibling
[[research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/ess_uniform_count/_index|ess_uniform_count]]
lead) bounds how many solutions exist but not where. This lead is the only
one of the four that produces an explicit depth cutoff and an exhaustive
solution list, and it does so on a strict slice of the square.

**The fence (what this does NOT do).**

- **Off the 3-power-ratio slice it says nothing.** A general bank pair
  leaves `Λ = A·log2 − d·log3 + log(m'/m)`, a genuine three-log form; L328
  cannot bound it. The route is effective via any explicit three-log Baker
  bound — the shelf holds
  [[../library/mignotte_voutier_2022_three_logs_kit/_index|Mignotte–Voutier's 2022 three-log
  kit]] — but no constants have been extracted here, so the general case is
  a stated obligation, not a result.
- **Fixed banks, not moving ones.** The cutoff is per cell. Making it usable
  when the bank bound moves with the contemporaneous clearance is L580's
  MOVING-BANK obligation, untouched.
- **`W = 1` only.** Multi-hop bridges keep more than two S-unit directions
  and do not collapse to a two-log form.
- **`D(m)` is a valid cutoff, not the least one.** For non-3-power `m` the
  reported cutoff is the certified monotonicity threshold, past which the
  margin is already positive; the true crossover is smaller.
- **No door opens.** This is a demand-side finiteness fragment in L580's
  sense, with no H1 input; it survives deleting the tower hypothesis
  entirely.

**Sign story (the lens).** The sign-site is present and named — the `−1` of
the positive Mersenne carry `2^g − 1`, equivalently the `−1` in
`3^d·m − 1`, which is L146 P3's additive channel in anchor coordinates —
but it is **not consumed**: the pinch is twin-blind, since the `3n−1`
analog negates the carry and both bounds survive unchanged. Recorded as a
limit, not hidden.

**Where the Archimedean input comes from is the point.** A conditional-route
pricing that reads Archimedean linear forms as worthless is scoped to the
uniform cycle wedge, where
[[theory/g0_cycles/L5_real_relaxation_barrier/_index|L5]] bars them. L5 bars
arguments built *solely* on the cycle identity over R, the floor, and true
Archimedean bounds, and says in terms that position-using arguments are not
barred and that uniform exclusion must consume integrality/divisibility,
orbit-realizability, or the positional structure of rho. This pinch consumes
integrality twice — through `g = v_2(3^d·m − 1)` and through the demand that
the target mantissa be a specific odd integer — so it sits in exactly the
class L5 exempts. The Archimedean measure that is worthless for the wedge is
the load-bearing half here.

**Bridge obligations (Tier 0, future-looking; they inform, never support).**

1. **THREE-LOG.** Extract explicit constants for `A·log2 − d·log3 +
   log(m'/m)` from a held three-log bound and rerun the cutoff over the full
   bounded-bank square. *First increment:* one cell with `m'/m` not a power
   of 3, with the constant displayed. *Kill:* if the three-log constants
   push the cutoff past what exhaustive search can reach, the general case
   is effective on paper and inert in practice — record it as such.
2. **MOVING-BANK.** Replace fixed `M` by `M(Q)` tracking the contemporaneous
   clearance. *Kill:* if the cutoff grows faster than `Q` for every
   admissible `M(Q)`.
3. **MULTI-HOP.** Find the analog for `W >= 2`, where the endpoint-only
   identity has `2W+1` directions. *Kill:* a proof that no two-log
   degeneration exists past `W = 1`.
