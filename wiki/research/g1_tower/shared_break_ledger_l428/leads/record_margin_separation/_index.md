---
name: research/g1_tower/shared_break_ledger_l428/leads/record_margin_separation
desc: |
  The record margin is not free: a schedule obeying every structural
  law of a shortcut-T depth sequence has anchor depths tending to
  infinity yet fails H1, so this claim's original depth-quantified
  headline could not be read off THEOREM U plus the pd-record
  pullback -- and a twin schedule fails the FORWARD direction under
  the all-anchors reading. The exact repair, which L428 now carries:
  the anchor-stream condition equivalent to H1 is the clearance
  tending to infinity along pd anchors, not the depths.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-29T10:00:00Z
updated: 2026-12-05T03:44:34Z
---

# research/g1_tower/shared_break_ledger_l428/leads/record_margin_separation

[[research/g1_tower/shared_break_ledger_l428/leads/_index|..]]

[[research/g1_tower/shared_break_ledger_l428/leads/record_margin_separation/evidence/_index|evidence/]]: Machine evidence for both record-margin separations: the two
schedules built explicitly, their structural laws checked rather
than assumed, the vanishing clearance / recurring depth-zero pd
times and the H1-holding / depth-1-anchors-recurring patterns
computed exactly, with controls that must behave differently.

***

**Status: open.**

**Where this points.** [[theory/g1_tower/L428_shared_break_ledger/_index|L428]] (open, no
tier) first stated its headline as an equivalence: via THEOREM U
([[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]], tier 1, fenced to hop
identity and cycle-side ledger), `H1` is equivalent to the anchor stream
`(m_k, d_k)` self-tuning into ever-deeper 2-adic cosets, coset depths tending to
infinity — and added that each step is one line from a proved row. This lead
records that the equivalence needs one more ingredient than THEOREM U supplies,
names it, and points at where the exact repair lives. L428's statement has
since been repaired onto the clearance along pd anchors and carries this
separation as its index-set and currency warning; the paragraphs below
describe the depth-quantified form it replaced.

**What it rests on.** Two facts about L527's own definitions. First, the
**pullback**: if a time `k` is pd with `a_k > 0`, the start `r` of its maximal
odd run is also pd and `a_r ≥ a_k` — so `H1` does imply that the depths of late
**pd anchors** tend to infinity. Second, the **converse is not automatic**: an
odd run whose anchor is pd contains later pd times of strictly smaller depth, and
the even times after it can be pd too, so a statement about anchor depths alone
does not control the minimum depth over all pd times. That difference is the
**record margin**.

**The separation.** The margin is not a presentational nicety; the inference
genuinely fails. Take blocks `i = 1, 2, …`, block `i` being an odd run of depths
`i, i−1, …, 1` followed by an even gap of `2i` zero-depth times. This schedule
obeys every structural law a shortcut-`T` depth sequence obeys — the depth
decrements by exactly one through an odd run (the run law
`v2(T(x)+1) = v2(x+1) − 1` for odd `x`) and is zero exactly at even times — and
its anchor depths are `d_i = i`, tending to infinity. Yet its clearance at the
`i`-th anchor,
`Q_{r_i} = max(0, max_{j>i}[3d_j − 2(ρ_j − e_i)])`, vanishes for every `i ≥ 3`:
the `j = i+1` term is `3(i+1) − 4i = 3 − i ≤ 0`, the `j = i+2` term is `−7i`,
and beyond it the delay grows quadratically while `3d_j` grows only linearly. A
vanishing clearance makes the block's first even exit a **pd time of depth 0**.
So depth-zero pd times recur forever, `H1` fails at `V = 0`, and the anchor
depths tend to infinity all the same. Every anchor of this schedule is pd, so
the failure survives even the charitable reading of the stream as the **pd**
anchors only.

**The forward direction is not safe either, under the literal reading.** The
stream `(m_k, d_k)` the headline quantifies is THEOREM U's hop chain over ALL
consecutive canonical anchors, pd or not — the coset membership at modulus
`2^{d_{k+1}+v_k}` is the hop identity's own `v_2` computation, so the
condition's content is the depths `d_{k+1}` tending to infinity along that
chain. Read that way, the other inference also fails over the structural laws:
alternate deep blocks (odd `i`, an odd run of depths `i, …, 1`) with shallow
blocks (a single depth-1 point), every even gap of length 1. The clearance is
`3i` at deep anchors (the next deep term dominates) and `3i + 1` at shallow
ones, so every deep anchor is pd, no shallow anchor past the first block is pd
(`3i + 1 > 5`), no depth-zero pd time occurs past block 2, and the minimum pd
depth in deep block `i` is `⌈3i/5⌉`, tending to infinity — `H1` holds; yet
depth-1 anchors recur forever, so the anchor-depth stream does not tend to
infinity. Along **pd** anchors the forward direction is exactly the pullback
and holds — so the repair below must pin the index set as well as the
currency.

**Exactly what this does and does not establish.** Both constructions refute
**inferences** over schedules. Neither exhibits a `T`-orbit and neither claims
one: realizing the first arithmetically would demand
`2^{2i} ∣ 3^{d_i} m_i − 1` along the stream, which is open here, and the second
faces the same realizability question. What they establish is that over the
structural laws, "anchor depths tend to infinity" neither implies `H1` (the
first schedule — under both readings of the stream, since its every anchor is
pd) nor is implied by it (the second schedule — under the literal all-anchors
reading; along pd anchors the pullback direction survives). So this claim's
equivalence cannot be obtained from THEOREM U plus the pullback in either
direction as literally stated, and the "one line from a proved row" reading
understates the obligation. The same failure mode is the one
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]'s do-not-weaken warning was
written about, appearing here between "anchor depths tend" and "pd depths tend"
rather than between "tending" and "unbounded".

**What would upgrade this lead.** Either direction closes it. Proving the
failing schedules arithmetically unrealizable on divergent orbits would remove
the exhibited obstructions — itself substantial: for the first schedule it must
forbid gap lengths growing past `3/2` of the depth — though restoring the
equivalence as stated would still need an argument beyond the cited rows.
Alternatively, adopting the repair below and re-stating the equivalence on the
clearance along pd anchors closes it by correction; L428's statement now
takes that route, so the original depth-quantified headline is superseded
rather than carrying an open obligation.

**The repair, which exists and is exact.** The equivalent anchor-stream condition
is not `d_i → ∞` but `Q_{r_i} → ∞` along pd anchors, where the clearance is the
existing potential at the block's first even exit, `Q_r = D3(x_{e(r)})`. It is
still a function of the anchor stream alone, and it obeys an exact one-block
recursion in the hop data `(d', g)`. Both statements, with their arguments and a
runnable check, are filed as
[[research/spine_potential/g1_tower_kill_l527/routes/anchor_clearance_reduction/_index|L527's
anchor_clearance_reduction route]], whose full statement, proof and evidence
live at [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] (tier
0); this lead does not restate them. So the
program this claim names survives intact — its equivalence statement needs
replacing, not abandoning, and the named missing object (the divergent-side
demand rate law) is untouched either way.

**Relation to the rest of this ladder.** This lead does not compete with
`leads/one_purchase_both_horns`, whose mechanism is a windowed coset-minimum
increment at power-of-three conductors: that lead assesses the cost of a result
to be obtained, this one the cost of a statement. Nor does it bear on the cycle
side, where the ledger identity
already closes.
