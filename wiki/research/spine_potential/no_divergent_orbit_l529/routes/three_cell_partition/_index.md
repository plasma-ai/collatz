---
name: research/spine_potential/no_divergent_orbit_l529/routes/three_cell_partition
desc: |
  Open reformulation route, equivalent direction: the divergence
  problem partitioned unconditionally into three cells -- bounded
  checkpoint depth (automatically H2), unbounded depth with H2, and
  H1 (automatically unbounded depth) -- with no tameness predicate
  and no FLOOR hypothesis in the statement. Refines the kernel
  two-horn partition by lifting L396's depth split off the CARRY
  face. Bounds nothing; lead language throughout.
tags: []
sources: []
status: open
created: 2026-07-29T14:07:32Z
updated: 2026-10-07T20:52:47Z
---

# research/spine_potential/no_divergent_orbit_l529/routes/three_cell_partition

[[research/spine_potential/no_divergent_orbit_l529/routes/_index|..]]

[[research/spine_potential/no_divergent_orbit_l529/routes/three_cell_partition/evidence/_index|evidence/]]: Machine evidence for the three-cell partition route: the literal
cells partition the label states allowed by BoundedDepth => H2 (the
forbidden bounded-H1 state exhibited as the one double-count),
bounded depth forces a bounded-depth pd subsequence on every finite
test orbit, a depth-bounded orbit admits no depths-to-infinity pd
stream, and both displayed equivalences hold exhaustively over the
Boolean cell states, mutation controls convicted.

***

**Status: open.**

**Implication direction: equivalent.** Both displayed equivalences are checked
in the kernel against the spine shells' own definitions, in a scratch file not
retained in the tree (a candidate proof; no tier). **Bridge obligation:
none outstanding** — there is no bridge to owe, because the statements are
equivalences and not a stronger statement. This entry bounds nothing, kills
nothing, and leaves L529 exactly as open as it found it. Tier 0 by construction;
lead language throughout.

## Mechanism — why the reformulation could matter

The corpus states the bounded/unbounded checkpoint-depth split only *inside* the
CARRY face: [[theory/g2_divergence/L396_carry_deep_sat_reduction/_index|L396]] is
"Setting as in L325: the CARRY face is the never-cofinally-tame branch of the
G2' working decomposition. (DEPTH SPLIT): kill(CARRY) ⟸ kill(CARRY-DEEP) AND
kill(CARRY-SAT(D)) over all D", and
[[theory/g2_divergence/L566_carry_four_gap_reduction/_index|L566]] (refuted as
stated, re-scoped in place to a conditional branch template) shares the same
bounded/unbounded split of the carrier depth `v2(x_i + 1)` on the CARRY face, by
classical logic. So every consumer of the depth split reaches it
only downstream of FLOOR and of the cofinal-tameness vocabulary, and every face
predicate carries a `CT`/`NT` conjunct that has to be scoped, transported
between two clocks, and audited.

The split does not need the face. Lift it onto the bare divergent set and the
tameness vocabulary disappears from the statement of the target: the bounded-depth
cell needs no horn conjunct because bounded depth *implies* H2, and the H1 cell
needs no depth conjunct because H1 *implies* unbounded depth. What remains is a
three-cell partition of the divergent set that mentions neither `CT` nor `NT`
nor FLOOR, and whose cells are exactly the lanes the fronts already prosecute.

## The reformulation

Fix the shortcut map `T`, the checkpoint depth `a_k(n) = v2(T^k(n) + 1)`, the
attained `D3` and the pd predicate of
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]], and H2 =
`BoundedDepthSubsequence` on [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]'s
own shell. Put

```
BoundedDepth(n)  <=>  exists D, forall k, a_k(n) <= D
```

— L396's SAT condition, read on the whole orbit rather than on a face — and

```
(a) CellBounded(n)      =  Div(n)  and  BoundedDepth(n)
(b) CellUnboundedH2(n)  =  Div(n)  and  H2(n)  and  not BoundedDepth(n)
(c) CellH1(n)           =  Div(n)  and  H1(n)
```

The names are deliberately NOT the fronts' lane names: the filed `CARRY-SAT(D)`
and `CARRY-DEEP` are face-scoped objects (each carries an `NT` conjunct, and
SAT an H2 conjunct, that the bare cells drop), and one vocabulary read at two
scopes is exactly the defect class this partition exists to remove. The lane
correspondence is stated below, in prose, where its scope can be qualified.

**(1) The cells cover the divergent set and are pairwise disjoint.** Given a
divergent orbit: either some `D` bounds every depth — cell (a) — or none does,
and then the kernel horn partition
`Collatz.L527.h1_iff_not_h2` puts the orbit in exactly one of (b), (c).
Disjointness: (a) is bounded-depth and (b), (c) are not — (b) by definition,
(c) by (3) below; (b) is H2 and (c) is H1 = not-H2.

**(2) Cell (a) carries no horn hypothesis, because bounded depth implies H2.**
For every `n` and `D`, if `a_k(n) <= D` for all `k` then `H2(n)` holds with
witness `V = D`: pd times recur beyond every index by
`Collatz.L527.exists_isPd_iterate_ge`, and each such time meets the bound. So
`BoundedDepth(n) => H2(n)`, and `Div and BoundedDepth` is already an H2 cell.
This is the sharp form of the SAT ⊆ H2 clause the g2 board's assembly needs, and
it is a three-line kernel consequence of an existing theorem.

**(3) Cell (c) carries no depth hypothesis, because H1 implies unbounded depth.**
If the checkpoint depths tend to infinity along pd times then no `D` bounds them:
take the index `K` past which every pd time has depth `> D`, take a pd time
`k >= K` from `Collatz.L527.exists_isPd_iterate_ge`, and the bound fails at `k`.
So `CellH1 => not BoundedDepth`, and the depth split is **empty** on the H1 cell —
there is no bounded-depth fragment of H1 to attack separately.

**(4) The two equivalences.** With (1)–(3),

```
L528  <=>  kill(CellBounded) and kill(CellUnboundedH2)
L529  <=>  kill(CellBounded) and kill(CellUnboundedH2) and kill(CellH1)
```

with no hypotheses. **Where each direction's weight sits, precisely.** The
right-to-left directions of both equivalences are cover logic: given the
kills, a divergent orbit is caught by (1)'s case split — for the L529 form
through the kernel horn partition (`Collatz.L315.noDivergentOrbit_iff_kills`,
cited below). The one place a redundancy fact is consumed is the
**left-to-right direction of the L528 equivalence**: cell (a) as stated drops
the horn conjunct, so `L528 => kill(CellBounded)` needs (2)
`BoundedDepth => H2` to know cell (a) is no larger than L528's own target. A
model with a divergent bounded-depth H1 point satisfies L528's statement while
inhabiting cell (a) and breaks exactly that direction — the evidence exhibits
11 such models and (2) is exactly what forbids them. The L529 equivalence
consumes neither (2) nor (3): its left-to-right direction is immediate (every
cell contains divergence) and its right-to-left is the cover. (3)'s role is
different: it is what makes the three cells pairwise DISJOINT — without it
cell (c) could meet cell (a) — and it is the no-depth-split fact on the H1
cell. In the Boolean model space the shadows of (2) and (3) coincide (both
say `bounded => H2` once `H1 = not H2`), so a single model-space restriction
carries both; in the kernel they are distinct theorems with distinct
consumers. So the two redundancy facts are not decoration on a purely logical
partition: (2) is what makes cell (a) coincide with the shells' targets, and
(3) is what makes the cover a partition.

The L529 form composes with the kernel-held
`Collatz.L315.noDivergentOrbit_iff_kills`
([[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]]'s proof module:
`L529.statement <-> (L527.statement and L528.statement)`, standard trio) —
cited, not re-proved. The logical core of (1)–(4) is machine-checked against the
kernel shells in a scratch file (candidate proof; a scratch check, no tier).

## What the reformulation buys, and what it costs

**Buys.** Cells (a)–(c) correspond exactly to the live lanes: (a) is the SAT
lane's ground read globally (L566's Cesàro/occupancy/DRS residuals), (b) is the
DEEP lane's within H2 (L567's funnel and
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]'s windowed
coset minimum; L566, L567 and L568 are each refuted as stated and re-scoped in
place with its reduction made conditional, so they name the lanes' ground, not
a held kill), (c) is L527 — with the scope caveat the naming paragraph above
carries: the filed lane objects sit INSIDE the corresponding cells (each face
object carries an `NT` conjunct the cell drops), so a lane program's filed kill
does not close its cell until FLOOR makes the `NT` conjunct free. Stated this
way, the H2-scope question that the CARRY-face reading forces cannot arise:
(a) needs no horn conjunct, (c) is H1 outright, and the scope difference
between the H2-scoped and global never-tame cells lives on (b) alone. Nothing
here has to name a clock, so the L325(e)-to-L393 two-clock transport is off
this statement's path entirely.

**Costs, stated plainly — and checked against the ledger.** Cells (a) and (b)
drop the `NT` conjunct, and L396's forced-structure legs — (F1) ascent-step
density `>= 2 - log2 3` cofinally and (F2) the deep-entry floor — are stated
for a CARRY realization, i.e. under `NT`. The F1 half of that cost turns out
to be already paid, at tier 0, on the bare divergent set:
[[theory/wall/foundations/L45_depth2_reentry_forcing/_index|L45]](iii) gives
`liminf O^{t>=2}/O >= 2 - log2 3` on ANY divergent positive orbit — no `NT`,
no FLOOR, no depth hypothesis — and L45(i)'s drop identity makes the `t >= 2`
steps exactly the `v = 1` ascent steps, so this IS the F1 density, cell-free
(the bank leg is
[[theory/wall/foundations/L31_divergent_boundary_conditions/_index|L31]](ii)'s
`E_k = o(k)`, and
[[theory/wall/drift/L63_quantified_drift_floor/_index|L63]](iii) carries the
odd-density edge at every prefix with explicit constants). What `NT` buys F1
is only a sharpening: bare divergence gives the liminf form (the exact
constant cofinally is not implied — a liminf permits approach from below),
while on an `NT` realization `R_p -> infinity` gives `3^p > 2^{e_p}`
eventually and the pointwise counting `e_p + n1_p >= 2p` cashes it as
`n1_p/p > 2 - log2 3` strictly, eventually — three lines, no bank input. The
residual cost of the reformulation is therefore F2 alone (plus any consumer
needing the exact cofinal constant on bare cells). **This is still a better
statement of the target, not a cheaper one**, and it is filed as an
equivalent formulation rather than as a reduction. What it changes is the
bookkeeping a consumer must audit, and where the scope obligations sit.

**On the tameness apparatus.** Its function is visible from here: the `CT`/`NT`
split isolates the half FLOOR pays for. Before FLOOR the split does real work —
`kill(FaceCARRY)` is then strictly weaker than L528. Once FLOOR lands, every
divergent orbit is `NT`, so every face's `NT` conjunct is inert and
`kill(FaceCARRY)` and L528 are the same statement. Tameness is a financing
device for the DIV half; it is not part of the target's shape.

## The posed sub-problem

**Restate L396's deep-entry floor (F2) — or find its replacement — on cells
(a) and (b) as stated here, without the `NT` conjunct.** That is the residual
debt this reformulation incurs, and closing it would make the partition usable
by the SAT and DEEP programs directly rather than only downstream of FLOOR.
The F1 half of the original debt is discharged by citation, not by
construction: divergence alone supplies the ascent density in liminf form
(L45(iii) via L45(i), tier 0, cell-independent — the cost section displays the
disposition, including the three-line `NT` sharpening to the exact eventual
constant). The corresponding question for F2 is open: determine what the
deep-entry floor consumes beyond divergence — and whether the depth split's
own quantities (the entry bound the split already quantifies) supply it on the
bare cells.

## First cheap probe

`evidence/main.py`, exact `int` arithmetic, stdlib only: cover-and-disjointness
of the route's literal cells on the (2)-allowed label states, with the
forbidden bounded-depth-H1 state exhibited as the one place the literal triple
would double-count — (2)/(3) are what make the cover a partition; `BoundedDepth
=> H2` and its finite pd surrogate; the depth-bounded/H1 incompatibility; and
the exhaustive Boolean audit of (4)'s two equivalences with the (2)-dropping
mutation convicted (11 breaking models, each containing a bounded-depth H1
point — the configuration (2) and (3) jointly forbid; by the Boolean-shadow
coincidence in (4) there is no separate (3)-mutation to convict). What the
probe cannot do is seek the falsifier that matters, a divergent orbit; it
exists so that a wrong cell definition is not built on.

## Sign-site

The partition is conditional propositional assembly over existing predicates and
is sign-free; it claims no transfer inequality. The `+1` enters its ingredients
at one site only, the checkpoint depth `a_k = v2(T^k(n)+1)`, whose exact descent
on a positive-depth step is `v2(T(x)+1) = v2(x+1) - 1`; erase the `+1` and every
depth is `0` and all three cells collapse. The sign-consuming inequalities remain
where the board records them — the `v2(x+1)` toll on the SAT lane and L568's
`-b/D` zero-run/coset site on the DEEP lane. Nothing here promotes sign-free
assembly to a kill — and the same honesty binds the cost section's density
disposition: L45(v) records that the density facts are invariant under the
3n−1 mirror, so F1-class structure is sign-blind and can never be a kill
instrument by itself (L45(iv)'s no-go: depth ≥ 3 is not density-forced).

## Literature flag for the front's survey

The depth/pd vocabulary, the recurrence of pd times, and the horn partition are
this corpus's own objects; the partition is bookkeeping over them and **no
novelty is claimed** against the classical parity-vector, 2-adic conjugacy or
stopping-time literature, nor against this corpus — the one non-immediate
ingredient, `BoundedDepth => H2`, is a consequence of `exists_isPd_iterate_ge`,
already kernel-held, and the density facts the cost section cites are carried
corpus rows (L45, L31, L63), consumed by citation and never re-derived. A
survey is owed before any statement here is fixed for filing as a claim of
record. Flag, not a survey.

## What this entry deliberately does not do

It files no claim and mints no id: both equivalences are one-line kernel facts
over existing definitions, and minting an id for them would present bookkeeping
as ground. It does not rank — the owning program's roadmap owns ranking. It
grants no tier to any cell's program, and it does not repair L396's or L566's
wording, though it supplies what a repair would need.
