---
name: theory/models_computation/tao_power_rate/L14137_marks_at_macroscopic_translates
desc: |
  A vector of marks at a uniform start in [X,2X) and at a
  prescribed positive translate has a product limit in total
  variation, uniformly for shifts comparable to X. The limit
  retains all dependence within each vector.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
id: L14137
statement: |
  Assume the finite-place rational Subspace Theorem. For shortcut
  T(2n)=n, T(2n+1)=3n+2 on positive integers, a mark is a bounded
  real function f with f(Tx)=f(x) except at finitely many positive
  integers, extended by zero at nonpositive integers. For every
  fixed finite vector G of marks let mu be its limiting law in
  total variation at a uniform integer in [1,X]. This law exists.
  Fix real 0<a<b. For x uniform on the integers of [X,2X), the law
  of (G(x),G(x+h)) converges in total variation to mu tensor mu as
  real X tends to infinity, uniformly in all integers aX<=h<=bX.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/models_computation/tao_power_rate/L14137_marks_at_macroscopic_translates

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14137_marks_at_macroscopic_translates/_proof|_proof]]: Reduce the centered product to the first entry into a band.
Average over the entry height by Plancherel, then bound the
possible count differences on a finite grid.

***

**Two copies of a mark vector become independent at every
prescribed positive shift comparable to the sample size.**

## Statement

Assume the finite-place rational Subspace Theorem. Use the
shortcut $T(2n)=n$, $T(2n+1)=3n+2$ on positive integers.
A mark is a bounded real function $f$ with $f(Tx)=f(x)$
outside a finite set of positive integers. Put $f(x)=0$
for integers $x\le0$. Fix any finite vector $\mathbf f$
of marks. Its law at a uniform integer in $[1,X]$ has a
limit $\mu$ in total variation.

Fix $0<a<b$ and take $x$ uniform on the integers in
$[X,2X)$. As real $X\to\infty$,
$$
 \sup_{\substack{h\in\mathbb Z\\aX\le h\le bX}}
 d_{\rm TV}\bigl(\mathcal L(\mathbf f(x),\mathbf f(x+h)),
                     \mu\otimes\mu\bigr)\longrightarrow0 .
$$
Here $d_{\rm TV}$ is the supremum of the absolute difference
of event probabilities, also for countably many values.

## What it says

The shift can vary with $X$. If $h$ in this range is a
power of two, the starts agree in every bit below that
power. Within each copy one draws the entire tuple with
its natural joint law.

## What it does not give

The lower cutoff excludes $h=o(X)$. The claim concerns two
starts and gives no joint law at three prescribed translates.

## What was on file and what is new

The ledger entry L14122 treats separated lists of component
labels under extra smoothing and cube estimates. Here a mark
may change at a finite set of sites, and the paper proves the
smoothing estimate used for the pair.

## Standing

Proved, tier 0. The statement is Theorem D(2) of the accompanying
paper, `paper/parts/front_matter/introduction.tex`,
`theorem_d_mark_at_related_starts`. The [proof](_proof.md)
derives the product limit from the paper's estimates for the
first entry into a band of heights and the remaining integral.

**Dependency roles.** The
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem in Evertse and Ferretti (1.1)]]
is used over $\mathbb Q$ at $\infty,2,3$ with fixed forms and
dimension in the estimate for occupied cells. The library
checked the statement against the print and imports the theorem
without verifying its proof.

## How to verify

Check the change of variables in the translation integral,
including the factor $1/a$. Bound the joint choice of phase
and count difference before passing to the limiting phase
measure. Check both marginal tails in the passage to total
variation.

## Roadmap

The uniform pair limit is proved. Independent verification
remains open.
