---
name: research/models_computation/survival_sturmian_cocycle_l47/doors/exact_rate
desc: |
  Exact-rate interpretation after the author sharp-survival proof:
  the entropy rate and non-C-finiteness have direct combinatorial
  arguments. Unbounded ladder norms differ from boundary-seeded
  counts; finite-family language lifts and periodic approximants
  still require their own comparison bridges.
tags: []
sources: []
status: open
created: 2026-07-23T17:00:00Z
updated: 2026-10-07T20:37:05Z
---

# research/models_computation/survival_sturmian_cocycle_l47/doors/exact_rate

[[research/models_computation/survival_sturmian_cocycle_l47/doors/_index|..]]

[[research/models_computation/survival_sturmian_cocycle_l47/doors/exact_rate/evidence/_index|evidence/]]: Exploratory Lean construction for the Construction and Lemmas 3–4 of the
matrix-lift argument, with its clause-to-declaration correspondence; an
author check outside the accepted import closure, conferring no tier.

[[research/models_computation/survival_sturmian_cocycle_l47/doors/exact_rate/mather_language_lift|mather_language_lift]]: Finite-memory language lift for the Morris variational interface: a
first-letter-labeled higher-block graph with one matrix block per edge
reproduces the constrained finite-length norm suprema of the memory-m
outer language exactly. Morris Theorem 2.1 applies, and the outer rates
decrease to the constrained rate. Records the zero-growth case, the
absence of a uniform memory bound over all languages, and the periodic
comparison and consumer identifications still missing for L47.

***

## The boundary-seeded rate

The [[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/_index|sharp-survival argument]]
gives an author proof of

$$
N_3(k)=\Theta(k^{-3/2}r^k),\qquad
r=2^{H(\log_3 2)}<2.
$$

It proves both existence of the exponential rate and failure of every
eventual constant-coefficient recurrence. Its
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/fluctuations|phase profile]]
also shows that $k^{3/2}N_3(k)/r^k$ has no single limit. These are
author-recorded derivations; L47's and the finite bounds' independent
standing does not transfer to them. The entropy value is therefore
supported by a proof here, beyond the former heuristic.

The generating identity follows from splitting words at their minimum.
It needs no effective irrationality estimate. For m = 5 the positive
surviving fraction and rate 2 remain the separate result of
[[theory/models_computation/L493_m5_survival_lower_bound/_index|L493]].
The distinction is whether the required ones density $\log_m2$ lies
above or below $1/2$.

## Which operator is being measured

L47's $M_0,M_1$ act on an unbounded excess ladder. The count starts at
$g_1=(1,0,\ldots)$; it is not an unrestricted operator norm. For every
specified product of $k$ steps, sufficiently high starting excess prevents
any path loss. Its unrestricted $\ell^1$ norm is consequently $2^k$,
even though the boundary-seeded count has rate $r<2$.

The non-C-finiteness conclusion rules out a scalar realization
$u^TA^kv$ by a fixed finite matrix, because Cayley-Hamilton would give
a constant-coefficient recurrence. Aperiodicity alone would not prove
that exclusion. Conversely, the language lift linked above concerns an
already specified finite matrix family and retains its own author
standing. It supplies no identification of that family with the actual
unbounded survival ladder.

## Remaining comparison questions

Periodic slope approximants and finite ladder truncations can still be
useful for effective finite bounds and boundary profiles. To consume
their Perron data, a comparison must specify the truncation, initial
state, loss at the artificial boundary, and the order of limits. No such
comparison follows from the entropy calculation alone.

The reopening record on
[[theory/models_computation/L492_survival_spectral_gap/_index|L492]], its
[[research/models_computation/survival_spectral_gap_l492/doors/reopened_spectral_program/_index|reopened_spectral_program]]
door,
retains the warning that discrepancy control does not by itself give
effective growth estimates for noncommuting products. An application of
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective irrationality bound]]
to periodic approximation would need that additional mechanism. A
different, explicit use of L328 is available in the
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/arithmetic|affine first-failure bound]]:
it controls the carry threshold needed to turn a coefficient failure into
actual descent for sufficiently large starts.

The
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/effective_bounds|effective refinement supplies explicit all-length constants and a 193/100 rational floor]].
The
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/positive_walk_toolkit|local endpoint theorem]]
gives a direct ballot bound and a uniform renewal expansion. Its
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/renewal_profiles|renewal law connects the length and weight phase profiles]]
while preserving their one-sided values and identifying the optimal
terminal-excess tail. These additions keep author standing.
The
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/phase_transfer|exact first-crossing phase transform]]
and
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/residual_life|conditional failure law]]
connect the two projections to averaged residue extensions, while retaining
the obstruction to a continuation bound uniform over individual cylinders.
The next questions are the source and claim integration of the author
proof, optimization of those constants where it serves a finite
certificate, and a concrete finite-dimensional comparison if operator
methods are pursued further.
