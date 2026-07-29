---
name: spine_potential/L527_g1_tower_kill/routes/anchor_clearance_reduction
desc: |
  Open reformulation route, equivalent direction: the checkpoint
  potential D3, the pd predicate, and the H1 horn are functions of
  the ANCHOR stream alone -- the odd-run starts THEOREM U (L379)
  hops between. The clearance Q_r = D3 at the first even exit has a
  closed anchor form and an exact one-block recursion with a
  carry/reset dichotomy, so H1 becomes a rate demand written in
  THEOREM U's own coordinates. Bounds nothing; lead language
  throughout.
tags: []
sources: []
status: open
created: 2026-07-29T10:00:00Z
updated: 2026-07-29T10:47:15Z
---

# spine_potential/L527_g1_tower_kill/routes/anchor_clearance_reduction

[[spine_potential/L527_g1_tower_kill/routes/_index|..]]

[[spine_potential/L527_g1_tower_kill/routes/anchor_clearance_reduction/evidence/_index|evidence/]]: Machine evidence for the anchor-clearance reduction: exhaustive
exact-integer checks of the anchor-only record form of pd, the
closed anchor form and one-block recursion of the clearance, the
carry/reset dichotomy, THEOREM U's coordinates and hop autonomy,
and the minimum-pd-depth clause -- each paired with a mutation
control proving the check can fail.

***

**Status: open.**

**Implication direction: equivalent.** Every statement below is an exact
restatement of L527's own `H1` on L527's own definitions; nothing here is
stronger or weaker than the horn it reformulates. **Bridge obligation: none
outstanding** -- the equivalence is proved in place by the elementary argument
recorded here, not deferred to a future claim. What remains outstanding is the
mathematics `H1` was always missing: this entry bounds nothing, kills nothing,
and leaves [[spine_potential/L527_g1_tower_kill/_index|L527]] exactly as open as
it found it. Lead language throughout, and tier 0 by construction -- these
arguments are author-recorded and have had no independent pass.

## Mechanism -- why the reformulation could matter

The rank-1 door
([[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/_index|break_ledger_rate]])
asks for a divergent-side demand rate law, and the ledger it must contradict is
[[g1_tower/L428_shared_break_ledger/_index|L428]]'s, whose currency is the anchor
stream `(m_k, d_k)` hopped by
[[g1_tower/L379_break_rewrite_dissolved/_index|L379]]'s THEOREM U (tier 1, fenced:
its dagger set and E1 are cycle statements and it proves nothing about divergent
orbits). `H1`, by contrast, is stated over **pd times**, which are not anchors:
most positive-depth pd times sit strictly inside an odd run. So a rate argument
has had to cross a vocabulary boundary — local hop carries on one side, a
global future-maximum potential on the other — and the crossing has never been
written down.

This entry removes the boundary. It shows that `D3`, `pd`, `H1` and `H2` are
determined by the anchor stream alone, that the pd predicate on anchors is
**positional** (a suffix record of `3d − 2ρ` along the stream), and that the
clearance the horn actually measures obeys an exact one-block recursion in the
hop data. A rate argument may then be attempted entirely in THEOREM U's
coordinates.

## The reformulation

Fix a positive shortcut-`T` orbit `x_k = T^k(n)`, `n ≥ 1`, and write
`a_k = v2(x_k + 1)` (L527's checkpoint depth) and `B_k = 3a_k − 2k`. L527's
statement module supplies, kernel-proved, that `D3` is an attained max
(`d3_isGreatest`) and that pd times recur beyond every index
(`exists_isPd_iterate_ge`); those two facts are cited here, never re-derived.
Since `D3(x_k) = max_{j≥k} B_j + 2k` and `3a_k = B_k + 2k`, a time is pd exactly
when `B_k = max_{j≥k} B_j`.

**The run law (the sign-site).** For odd `x`, `T(x) + 1 = 3(x+1)/2`, so
`v2(T(x)+1) = v2(x+1) − 1`; and `a_k ≥ 1` iff `x_k` is odd. The depth therefore
decrements by **exactly** one through an odd run. Call `r` an **anchor** when
`a_r ≥ 1` and (`r = 0` or `a_{r−1} = 0`): the anchors are the maximal-odd-run
starts, an anchor of depth `d = a_r` occupies times `r,…,r+d−1` with depths
`d,…,1`, and `e(r) := r+d` is even. Anchors are infinite (a positive integer
cannot be halved forever) and their intervals tile the times from the first
anchor onward. Every exactness below descends from this identity: erase the `+1`
and there is no run law, no anchor structure, and no reduction. A drift or
word-count statement that never reads `v2(x+1)` has not engaged this site.

**(A) pd is an anchor-only record.** For every time `k`,
`pd(k)` holds iff `B_k ≥ B_ρ` for every anchor `ρ > k`. *Argument.* One direction
is immediate. For the other it suffices that `B_k ≥ B_j` for all `j > k`, and the
`j` split into three exhaustive cases: inside `k`'s own run the run law gives
`B_j = B_k − 5(j−k)`; at an even `j` we have `B_j = −2j ≤ −2k ≤ B_k`; and an odd
`j` in a later run has `B_j = B_ρ − 5(j−ρ) ≤ B_ρ` for its own anchor `ρ > k`.
Hence `D3(x_k) = max(3a_k, max_{anchors ρ>k}[3a_ρ − 2(ρ−k)])`: no non-anchor time
carries any information about `D3`, `pd`, `H1` or `H2`.

**(B) The clearance in closed anchor form.** For an anchor `r` with `d = a_r` and
`e = e(r)`, put `Q_r = D3(x_e)`. Then
`Q_r = max(0, max_{anchors ρ>r}[3a_ρ − 2(ρ−e)])`, because `a_e = 0` and there is
no anchor in `(r, e]`. Restricted to anchors, (A) reads: `ρ_i` is pd iff
`3a_{ρ_j} − 3a_{ρ_i} ≤ 2(ρ_j − ρ_i)` for every later anchor `ρ_j` — the pd
predicate is **positional**.

**(C) The one-block recursion and the carry/reset dichotomy.** For consecutive
anchors `r < r'` with `d' = a_{r'}` and even-gap length `g = r' − e(r) ≥ 1`,

```
Q_r = max( 0 , 3d' - 2g , Q_{r'} - 2(d' + g) )
```

so exactly one of two things happens: the clearance **resets** to the next
block's own demand `max(0, 3d' − 2g)`, forgetting the far future; or it is
**carried**, and then `Q_{r'} = Q_r + 2(d' + g)` exactly — two units per elapsed
time step, no approximation. *Argument.* Split the anchors `ρ > r` in (B) into
`ρ = r'`, contributing `3d' − 2g`, and `ρ > r'`, whose terms shift by exactly
`−2(d'+g)` when re-based at `e(r')`; the `max(0, ·)` commutes with that shift
because the shift is by a positive amount.

**(D) The stream is THEOREM U's stream.** Write `x_r + 1 = 2^{a_r} m_r` with
`m_r` odd — L428's anchor coordinates. Iterating the run law over the run gives
`x_{e(r)} + 1 = 3^{d} m_r`, hence `x_{e(r)} = 3^{d} m_r − 1`, `g = v2(3^d m_r − 1)`,
`x_{r'} = (3^d m_r − 1)/2^{g}`, and

```
m_{r'} * 2^{d' + g} = 3^{d} m_r + (2^{g} - 1),
```

which is THEOREM U with `v = g`. Two things this adds to the cited row, without
re-deriving it: the hop is **autonomous** (the pair `(d, m)` fixes `g`, `d'` and
`m'`), and `d' ≥ 1` always, since `3^d m_r − 1 = 2^{g}u` with `u` odd forces
`3^d m_r + 2^g − 1 = 2^{g}(u+1)` with `u+1` even.

**(E) The exact H1 demand, in hop coordinates.** The clearance controls the horn:
a run point of depth `a ∈ {1,…,d}` at time `e−a` is pd iff `5a ≥ Q_r` (its score
is `5a − 2e` and everything at or past `e` has maximum `Q_r − 2e`), so the
minimum pd depth in a pd-anchor block is `⌈Q_r/5⌉` when `Q_r > 0` and `0` when
`Q_r = 0`, and therefore `H1` holds iff `Q_r → ∞` along pd anchors. *Argument
for the "therefore", which makes the equivalence complete in place.* A
positive-depth pd time pulls back through its run to the run's anchor: in-run
scores decrease by exactly 5 per step, no anchor lies strictly inside a run, so
(A) transfers the record property to the anchor, which is therefore pd of at
least the checkpoint's depth — every positive-depth pd time lies in a pd-anchor
block, with depth at least that block's minimum. A depth-zero pd time at or past
the first anchor sits in some block's even gap; were that block's `Q_r > 0`, the
index attaining the future maximum would lie at or past the next anchor and
strictly beat every gap score (gap scores `−2j` fall below `B_e = −2e < Q_r −
2e`), so no gap time could be pd — hence its block has `Q_r = 0`, which
conversely makes the first even exit pd at depth 0 and the anchor pd
(`0 ≤ 5d`). Blocks with anchor below any fixed bound cover finitely many times,
and pd anchors recur beyond every index (`exists_isPd_iterate_ge` plus the
pullback), so `H1`'s eventual quantifier reads blockwise in both directions:
for every `V`, "eventually every pd time is deeper than `V`" holds exactly when
"eventually every pd anchor has `Q_r > 5V`" does — with both quantifiers read
past the first anchor per the fence below. With (B) this is a statement about the stream alone:

> `H1` holds iff for every `V` there is `R` such that every pd anchor `r ≥ R`
> admits a later anchor `ρ` with `3a_ρ − 2(ρ − e(r)) > V`.

Read plainly: from the first even exit of every late pd anchor block, the orbit
must reach a later anchor whose depth beats two-thirds of its own arrival delay by
an unbounded and growing margin. **Quantifier discipline:** this is the
eventually-always form, matching the repaired tending horn the shell pins — the
shell's do-not-weaken warning is load-bearing here, and a rate law stated against
merely-unbounded depths would overlap
[[spine_potential/L528_g2_prime_top_density_kill/_index|H2]] and register false
progress.

**Scope, stated as a fence.** The tiling of times by anchor blocks starts at the
**first** anchor: an even seed opens with an even segment belonging to no block,
and that segment can contain depth-zero pd times. Every eventual quantifier above
is therefore read past the first anchor, which is legitimate exactly because `H1`
is an eventual statement. Any argument that needs the initial segment must handle
it separately.

## The posed sub-problem

Unchanged in substance from the rank-1 door, now stated where THEOREM U lives:
**prove that no divergent positive orbit can satisfy (E)**. Concretely, on the
autonomous stream of (D) with clock `ρ_{i+1} = ρ_i + d_i + g_i`, show that the
positional pd condition of (B) together with the carry/reset dichotomy of (C)
cannot sustain `Q → ∞` along pd anchors. The two named handles the corpus already
owns and this entry does not consume: the perpetual freshness of the stream
([[g1_tower/L378_consecutive_germ_empty/_index|L378]] no frozen mantissa,
[[g1_tower/L381_u2_collar/_index|L381]] LEMMA LOCK zero carry freedom, both tier 1
with their own closing scopes) and the budget side
([[g1_tower/L305_arrival_depth_atlas_ii/_index|L305]] tier 1, fenced to its stated
finite censuses and engineered prefixes and proving no divergence statement;
[[g1_tower/L521_lock_pinch_package/_index|L521]] tier 1, whose divergent clauses
are fenced to anchored windows and which explicitly does not kill re-anchored
DEEP-TOP).

**What would falsify the route's usefulness rather than its correctness:** a
demonstration that the carry/reset dichotomy is compatible with `Q → ∞` under
every constraint the corpus can currently impose on `(d_i, g_i, m_i)` — that is,
that the reduction has moved the difficulty without narrowing it. The first cheap
probe below is aimed at the opposite risk, that the reduction is simply wrong.

## First cheap probe

The weakest joint is (C): the recursion is the only step where a global maximum is
claimed to reduce to one block plus a shifted tail, and it is the step every later
statement rests on. `evidence/main.py` checks it, and (A), (B), (D) and (E)'s
minimum-depth clause, in exact integer arithmetic on all seeds in `[1,5000)` —
even seeds included, so the initial-segment fence is exercised — plus a long-orbit
sample. It also runs **mutation controls**: each check is re-run against a
deliberately perturbed prediction and must fail, so a green run cannot be a
vacuous one.

What the probe cannot do is seek the falsifier that matters: a divergent orbit. It
exists to stop a wrong recursion from being built on, not to support any
asymptotic claim.

## Literature flag for the front's survey

Before any statement here is fixed for filing as a claim of record, the front's
PLAN-time survey should check the positional pd criterion of (B) and the
odd-run-return map of (D) against the classical parity-vector, `2`-adic conjugacy
and stopping-time literature: the component identity `v2(T(x)+1) = v2(x+1) − 1` is
elementary and L379's page already records it as such (Syracuse in `x+1`
coordinates), so the novelty question concerns the assembled reduction, not its
parts. Flag, not a survey.

## What this entry deliberately does not do

It files no claim: promoting (A)–(E) to a claim of record needs a
captain-allocated `L`-id, and nothing here mints one. It does not rank: the
front's roadmap owns ranking. It does not touch the rank-2 recycling funnel. And
it does not repair
[[g1_tower/L428_shared_break_ledger/_index|L428]]'s stated equivalence, though it
supplies what the repair needs — that finding is filed on L428's own ladder as
`leads/record_margin_separation`.
