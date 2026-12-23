---
name: theory/models_computation/tao_power_rate/L14442_first_cuts_at_consecutive_reflected_levels
desc: |
  On a reflected excursion conditioned to reach k, the first
  cuts across a prescribed growing interval of levels have
  the ordinary hit frequency. Pairs alone also give a growing
  square of successes before first reaching k, chosen after
  observation. The full rectangle frequency needs extra inputs.
tags: []
sources: []
id: L14442
statement: |
  Assume the finite-place rational Subspace Theorem. For positive
  shortcut T(2x)=x, T(2x+1)=3x+2 take a fixed meeting component
  of positive natural density p, for instance the basin of one.
  Start the reflected excursion at level and intercept (0,1).
  At (j,A) draw a fresh fair bit b, put e=(A-b) mod 2,
  j'=j+e-b, A'=(3^e A+e+3^(j') b)/2. Kill if the first step
  fails to enter positive levels or on return to zero.
  Condition on reaching k. A cut at d is a landing there with
  incoming b=1. It succeeds if its intercept belongs to the
  fixed component. Missing cuts fail. For fixed 0<a<1 and
  any prescribed integer interval I_k in [ak,k] of length
  tending to infinity, the fraction of levels in I_k with a
  successful first cut tends in probability to p as k tends
  to infinity. For some deterministic l_k tending to infinity,
  with probability tending to one there are l_k consecutive
  levels in I_k whose first l_k cuts all occur before first
  reaching k and all succeed. Assume additionally the normal
  smoothing (S) of L14121 and varying-function cube estimate (V)
  of L14122 at every fixed order. For fixed integers r,m>=1,
  among runs of r consecutive levels in I_k the fraction with
  all first m cuts successful at every level tends in probability
  to p^(rm). Both frequency limits hold counting cuts until
  death or requiring them strictly before first reaching k.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13744, L13756, L13778, L13786, L14121, L14122, L14123, L14124, L14165]
created: 2026-12-23T03:08:46Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14442_first_cuts_at_consecutive_reflected_levels

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14442_first_cuts_at_consecutive_reflected_levels/_proof|_proof]]: Retain both counts when propagating a model row. Compare
blocks at decreasing distances from first passage. Use
separated pairs to count first cuts and to arrange the
first returns at several levels in decreasing order.

***

**The first cut at each level recovers the ordinary hit frequency
on a single conditioned excursion.** On that same excursion one
can find a growing square of successful cuts by choosing the
levels after seeing the outcomes. Both results use only pairs
in the comparison of translated labels.

## Statement

Assume the finite-place rational Subspace Theorem. Use
$T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. Write $C(x)$
for the component of $x$ under meeting at possibly different
times, and $\mu$ for the natural density law of these components.
Fix a component $C_*$ with $p=\mu(C_*)>0$. In particular,
$C_*=C(1)$ tests eventual arrival at one.

Start at $(0,1)$. From level $j$ and intercept $A$, draw a fresh
fair bit $b$ and take
$$
 e=(A-b)\bmod 2,\qquad j'=j+e-b,\qquad
 A'=(3^e A+e+3^{j'}b)/2 .
$$
Kill if $j'\le0$, before using the new intercept. Condition on
reaching $k$ and let $\tau_k$ be the first such date. A cut at
$d$ is a landing there with incoming $b=1$. The first upcrossing
into $d$ has $b=0$. A cut succeeds if its intercept belongs to
$C_*$. A missing cut counts as failure.

Fix $0<a<1$. Prescribe integer intervals $I_k\subset[ak,k]$
with $|I_k|\to\infty$. For positive integers $r,m$ write
$J_k(r)$ for the starting levels of runs of $r$ consecutive
levels contained in $I_k$. Let $X_d(r,m)$ indicate that the
first $m$ cuts at each of $d,\ldots,d+r-1$ all succeed.
For the frequency limits one may either count cuts until death
or stop strictly before $\tau_k$. The time restriction concerns
the dates of the cuts. The test on each intercept uses its full
forward orbit.

**First cuts.** Under the conditional law,
$$
  \frac{1}{|I_k|}\sum_{d\in I_k} X_d(1,1)
       \longrightarrow p\quad\text{in probability}.             \tag{1}
$$

**Growing square.** There is a deterministic $\ell_k\to\infty$
such that with probability tending to one some $d\in J_k(\ell_k)$
has $X_d(\ell_k,\ell_k)=1$ **strictly before** $\tau_k$.

**Fixed rectangles.** Assume additionally normal smoothing (S)
of L14121 for centered component indicators and the varying-function
cube bound (V) of L14122 at every fixed order. For fixed $r,m$
one has
$$
  \frac{1}{|J_k(r)|}\sum_{d\in J_k(r)} X_d(r,m)
       \longrightarrow p^{rm}\quad\text{in probability}.         \tag{1a}
$$
Only lists of length at most $2rm$ enter from L14122 (1).

## What it says

Even a component of positive density disjoint from the basin of
one would have growing squares of its own. With $C_*=C(1)$,
finding such a square at an unspecified rate cannot show $p=1$.
If $p<1$, selecting the successful interval after inspection
also shows why (1) cannot hold uniformly over those selections.

## What it does not give

The proof gives no rate for $\ell_k$, no rule that predicts a
successful location before seeing its cuts and no guarantee of
success on a prescribed growing rectangle. The existence argument
for several cuts does not give their product frequency.

## What was on file and what is new

L14123 compares the state at a deterministic time. L14124 controls
long prefixes after a cut chosen using the past. L14126 to L14128
treat records at sampled ranks or measurements at specified
dates. Here the ranks start at one at every tested level. A first
visit to level $d$ has probability $1/(2d)$ before conditioning.
An absolute $o(1)$ error for expected occupation could lose that
entire visit. The proof compares paths below the first entrance,
then tests the labels at neighboring levels.

**The search behind "new".** The comparison on 2026-12-23 covered
the ledger and the statements of L14121 to L14124, L14126 to
L14128 and L14165 for reflected cuts, adjacent levels and
prescribed translates. It is confined to this corpus.

## Standing

Proved at tier 0 under the stated hypotheses. The argument
comes from working notes on first passage and averaging across
levels. Separate Astra readers reconstructed and challenged
those notes independently of this card's author. The
[proof](_proof.md) derives the comparison with both counts,
the first entrance law needed for the tests, the two frequency
limits and the construction of successive return trials.
The following tier 0 inputs are taken at the indicated scope
without rederiving their proofs. The readings confer no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14123_mixing_at_a_fixed_reflected_level/_index|L14123]]
gives the model rows and the affine representation.
[[theory/models_computation/tao_power_rate/L14124_visitor_fractions_after_a_reflected_cut/_index|L14124]]
specifies the excursion and supplies the wait and occupation
bounds in its proof §§1 and 7.
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]]
couples two intercepts and removes fixed residue restrictions.
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (E2) and (E3)]]
control ternary digits with the total gap retained and the cost
of changing precision.
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
gives the real density, its approximation and the squared
frequency integral in its proof §2.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives $\mu$ and positive mass to the head one.

[[theory/models_computation/tao_power_rate/L14165_three_macroscopic_translates/_index|L14165]]
with the empty target gives pairs of component labels by
projection. This suffices for (1) and the growing square.
Only (1a) uses the full list comparison of
[[theory/models_computation/tao_power_rate/L14122_fixed_lists_of_prescribed_shifts/_index|L14122 (1)]]
under its (V) and the normal smoothing hypothesis of
[[theory/models_computation/tao_power_rate/L14121_three_sites_at_prescribed_shifts/_index|L14121 (S)]].
Both shift comparisons use the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem (1.1)]]
over $\mathbb Q$ at $\infty,2,3$ in fixed dimension. See also
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|the integer formulation used for lists]].
The library checked these statements and imports the theorem.
L14164 concerns fixed marks and L14165 concerns triples. Neither
supplies the general list comparison.

## How to verify

In the [proof](_proof.md) sum over both counts before imposing a
boundary. Check the rounding cell and the number of blocks at
each distance. Freeze the shifts before removing residue conditions.
For the trials check the order of the targeted levels, the
atom bound after earlier successes and the probability of returning
to the entry level under the top conditioning. For (1a) check the
list length on disjoint runs. No finite search is used.

## Roadmap

An exact rectangle frequency without (S) and (V) would need
further control of joint labels. Quantitative bounds would be
needed to prescribe a growing square size.
