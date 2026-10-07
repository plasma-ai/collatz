---
name: research/g1_tower/anchor_clearance_reduction_l577/leads/carry_chain_bound
desc: |
  The carry-chain length bound (candidate proof, census-silent): a
  maximal chain of consecutive carrying anchor transitions from r_0
  has length M ≤ 1.5·log2(x_{e(r_0)}+1) — carry raises the clearance
  by exactly 2 per elapsed step and outruns its own value ceiling.
  Corollary: along any clearance > V stretch the reset branch recurs
  with logarithmic gap and every reset lands a fresh block deeper
  than (V+2)/3. Kills nothing; the value is the recurrence structure.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T06:00:00Z
updated: 2026-10-07T20:48:46Z
---

# research/g1_tower/anchor_clearance_reduction_l577/leads/carry_chain_bound

[[research/g1_tower/anchor_clearance_reduction_l577/leads/_index|..]]

[[research/g1_tower/anchor_clearance_reduction_l577/leads/carry_chain_bound/evidence/_index|evidence/]]: Independent exact-integer audit over all odd seeds ≤ 100,000: the
L577(C) recursion cross-checked 1,099,406 times, CP2 at s = 1
checked 1,149,405 times, and the repaired display with both final
bounds verified on all 90,777 maximal carried chains, with two
mutation controls firing.

***

**Status: open (tier 0, author-recorded; candidate proof — elementary,
proof-backed, and census-silent: see the honesty block). Setting:
L577's; `u_k := log2(x_k + 1)`, `L3 := log2 3`. A transition between
consecutive anchors `r < r'` (depth `d'`, gap `g`) is a CARRY when
`Q_{r'} = Q_r + 2(d' + g)` — L577(C)'s carry branch.**

## Statement

> **Carry-chain bound (repaired display).** Along a maximal chain of
> `M` consecutive carrying anchor transitions from `r_0` (`ΔO` odd
> steps, `Δeven` even steps, exit-to-exit; L577(C)'s carry branch
> composed: `Q_{r_M} = Q_{r_0} + 2(ΔO + Δeven)`):
>
>     Q_{r_0} + (5 − 3L3)·ΔO + (8 − 3L3)·Δeven ≤ 3·log2(x_{e(r_0)} + 1),
>
> both coefficients positive (`5 − 3L3 = 0.245...`,
> `8 − 3L3 = 3.245...`); hence, with `Δeven ≥ M` (every block
> contributes at least one even step):
>
>     M ≤ (3·log2(x_{e(r_0)}+1) − Q_{r_0}) / (8 − 3L3)
>       ≤ 1.5·log2(x_{e(r_0)}+1).

*Proof.* CP2 at `s = 1` — `Q ≤ 3·log2(x + 1)`, re-proved in place: for
`j ≥ k`, `3a_j − 2(j−k) ≤ 3u_j − 2(j−k) ≤ 3u_k + (3L3−5)(j−k) ≤ 3u_k`
— plus the exact per-step law of `u = log2(x+1)`: an odd step adds
`+(L3−1)` exactly (`T(x)+1 = (3/2)(x+1)`); an even step adds at most
`−(2−L3)` (`(x+2)/2 ≤ (3/4)(x+1)` for even `x ≥ 2`). Apply CP2 at
`e(r_M)`, expand the ceiling back to `e(r_0)` by the per-step law, and
subtract the telescoped carry law: carry adds 2 per elapsed step, and
the ceiling cannot keep up. ∎

> **Reset-recurrence corollary (composition, candidate proof).** Along
> any anchor stretch with clearance `> V ≥ 1` throughout, the reset
> branch attains at least once in every
> `1 + ⌈(3·log2(x_e+1) − Q)/(8 − 3L3)⌉` consecutive transitions (from
> any anchor with exit value `x_e` and clearance `Q`), and at each
> reset `i` with `Q_i > V` the IMMEDIATE next anchor has depth
> `d_{i+1} = (Q_i + 2g_i)/3 > (V + 2)/3`. Composition of the chain
> bound with L577(C)'s reset formula
> (`Q_i = 3d_{i+1} − 2g_i` on the positive face, `g_i ≥ 1`): the
> clearance can ride a carry for only `O(log x)` blocks before a fresh
> deep block pays in person. Supply-side consumers read it so: the
> demand recurs as a DENSITY of deep anchors, with a floor degrading
> only logarithmically in the height.

## The mechanism, stated plainly

Carry raises the clearance by **exactly 2 per elapsed clock step**. Its
ceiling `3·log2(x+1)` rises by less than 2 per odd step
(`3(L3 − 1) = 3L3 − 3 < 2`) and falls on even steps. Carry therefore
outruns its own ceiling at a rate of at least `5 − 3L3` per odd step
and `8 − 3L3` per even step, so every carry chain must reset within
`O(log x)` blocks.

## Honesty block (rides verbatim)

Proof-backed, **census-silent**: the census cannot discriminate the
bound — the longest observed chain over all odd seeds `≤ 100,000` is
**5 blocks** (witness seed 9,079), against a per-chain bound that stays
below 27.4 blocks in that range (every orbit value there is below
`2^29.6`, and `3 · 29.6/(8 − 3L3) < 27.4`), and the halved-slack
mutation control of the grading pass fired **0 times** and is booked as
**non-discriminating**. The run confirms nothing beyond
consistency; this lead rests on its proof alone, and a genuine evidence
pass would need a family engineered to run long carry chains. The
machine face is the independent audit
(`evidence/carry_chain_audit.py`, all odd seeds `≤ 100,000`): 1,099,406
L577(C) recursion cross-checks with 0 fails, 1,149,405 exact CP2 checks
with 0 fails, 90,777 maximal carried chains with the repaired display
and both final bounds at 0 violations, and the reset-only and
CP2-constant-2 controls firing 78,374 and 4,558 times. On 2026-10-07
the earlier description of the bound as "in the hundreds" over this
census was corrected to its ceiling of 27.4 blocks; the 5-block
maximum and the census's non-discriminating standing are unchanged.

**The bound KILLS NOTHING.** H1 needs only `Q → ∞` along pd anchors,
and resets with large local demand `3d' − 2g` remain fully available —
bounded carry chains are compatible with H1. The value is the
recurrence structure the corollary states, not a wall.

## CP2 citation honesty

The ceiling `Q ≤ 3·log2(x+1)` is
[[theory/wall/wallb/connector/L331_prepayment_ledger/_index|L331]]'s LEMMA CP2
at `s = 1` (an **open, untiered** row — consuming it prices its own
verification) and is equally the D3-totality argument already on
[[theory/wall/wallb/d1/L194_ra1_admission_bar/_index|L194]],
[[theory/wall/wallb/d1/L304_end_to_end_map/_index|L304]],
[[theory/wall/wallb/d1/L265_run_ledger/_index|L265]],
[[theory/wall/wallb/d1/L266_every_horizon_demand/_index|L266]], and
[[theory/wall/wallb/d1/L292_three_roads/_index|L292]] — **cite, never
re-prove**; the duplicate ruling of record stands. The in-place
re-proof in the statement above exists for self-containedness of this
lead only, and is labeled as such.

## What would sharpen this

A family engineered to run long carry chains (making the census
discriminating), or a consumer that composes the reset-recurrence
density with a supply-side law on the fresh deep blocks it forces.
