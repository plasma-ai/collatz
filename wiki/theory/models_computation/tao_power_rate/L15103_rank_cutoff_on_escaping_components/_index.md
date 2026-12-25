---
name: theory/models_computation/tao_power_rate/L15103_rank_cutoff_on_escaping_components
desc: |
  At a fixed terminal, bound the error of cutting off the signed
  arrival weights at the largest scores together. In an escaping
  component of odd minimum m a signal of order at least m^(-rho)
  persists above cutoff C m^rho with rho below 5.600. The lag
  can depend on the component. No exclusion of escape follows.
tags: []
sources: []
id: L15103
statement: |
  On positive odds put Sx=(3x+1)/2^v_2(3x+1),
  D(u)=sum_(Sv=u) 1/v - 1/u and B_j(y;X)=sum_(u<=X,S^j u=y) D(u).
  Set s=.906311, rho=1/(1-s^2) and tau=1+s^2/(1-s).
  For any escaping component (orbits meeting at possibly unequal
  dates) of minimum odd start m take x=Sm. There are absolute
  c,C>0 and H(m)=m^o(1) such that for each (a,b)=(rho,rho),(tau,1)
  a fixed integer d>=0 gives B_(n-d)(S^n x;X)>=c m^(-b)
  for all sufficiently large n and every X>=C m^a including
  infinity. The two lags may differ. For (tau,1) take d<=H(m).
  For every real U>=m in such a component one can choose a unit
  z in it with U<=z<=C U^rho giving B_t(S^t z;X)>=c/z at all
  sufficiently late t and all X>=C U^rho.
  At finite n>H(m) both cutoff rows hold with d allowed to depend
  on n, 0<=d<n, for any unit x<=2m (odd and prime to three)
  if every odd start reaching y=S^n x through n returns is >=m
  and each visits y at most a fixed number M of times through n,
  counting date zero. Here m>=1 and constants may depend on M.
  Use the strict arrival estimates of L15102, the finite-place
  rational Subspace Theorem and the integer checks of L14098.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L15102, L15072]
created: 2026-12-24T22:27:53Z
updated: 2026-12-24T22:27:53Z
---

# theory/models_computation/tao_power_rate/L15103_rank_cutoff_on_escaping_components

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15103_rank_cutoff_on_escaping_components/_proof|_proof]]: Count the large cut sites once across all depths or
in short translated intervals at each depth. Balance the
two estimates using the sum of the scores.

***

**A smaller set of starts suffices to detect an escape if
the required lower bound is reduced with the cutoff.**

## Statement

Use the odd return $S$ and the weights $D$ and $B_j$ above. Write
$$
 s=0.906311,\qquad \delta=1-s,\qquad
 \rho=\frac1{1-s^2}<5.600,\qquad \tau=1+\frac{s^2}{1-s}<9.768.
$$
Let $m$ be the least odd start in an escaping component and
$x=Sm$. For **each** row there is one integer $d\ge0$ such that
the indicated bound holds simultaneously at all sufficiently late
$n$ and all cutoffs in the row, including infinity.

| Cutoff | Lower bound for $B_{n-d}(S^n x;X)$ | Lag |
| --- | --- | --- |
| $X\ge C m^\rho$ | $c m^{-\rho}$ | May depend on the component |
| $X\ge C m^\tau$ | $c/m$ | At most $H(m)=m^{o(1)}$ |

For every real $U\ge m$ one can also choose an odd unit $z$
in that component with $U\le z\le C U^\rho$ and
$B_t(S^t z;X)\ge c/z$ at every sufficiently large $t$
and every $X\ge C U^\rho$. This statement has zero lag
but permits a change of starting point.

Here $c,C>0$ are absolute. For fixed $M$ the same two rows
hold at any $n>H(m)$ with the lag chosen anew, $0\le d<n$,
for any odd unit $x\le 2m$ if every odd start reaching $S^nx$
within $n$ returns is at least $m$ and each visits it at most
$M$ times through date $n$, counting date zero. The constants
may now depend on $M$. In particular if the least odd period
is $p$ and $n\le lp$, use $M=l+1$
for any fixed positive integer $l$, with $m$ the minimum odd
start in the entire component.

## What it says

For a fixed terminal the sum of the scores bounds the total
logarithmic correction on every incoming path. A small sum
confines the starts at each depth to short intervals. A large
sum allows a loss on some depths because the same starting
integer can contribute at only a bounded number of them.
The proof gives a joint error bound at every rank in (4).

## What it does not give

There is no bound here forcing the signed sum to be small on
a nonperiodic path. The smaller cutoff does not give the larger
signal in general by this argument. The finite assertion gives
no uniform estimate as the number of laps grows.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15020_separating_mass_on_cycles_and_rays/_index|L15020]]
groups reciprocal increments by component.
[[theory/models_computation/tao_power_rate/L15021_cutoff_for_reciprocal_mass/_index|L15021]]
cuts off the two original reciprocal sums on adjacent windows.
[[theory/models_computation/tao_power_rate/L15073_maximal_visit_sums_in_every_interval/_index|L15073]]
bounds first visit masses with each target free to choose
its own shortcut date.
Here the cutoff applies **after** forming $D$. We bound the
error on selected depths at one terminal and take an infimum
over the start cutoff separately at each depth.

**The search behind "new".** On 2026-12-24 the ledger, research
pages, theory pages and library Markdown were searched for
signed arrivals, rank cutoff, translated image, 0.906311,
5.59909, 5.61311, $Lh-h$, $M_{j+1}-M_j$, $S^j u=y$ and $B_j(y;X)$.
The comparison with L15072 and L15073 was made on 2026-12-25.
No search of the external literature was made.

## Standing

Proved, tier 0, recorded by Plasma AI. Working notes proposed
summing the errors by rank and balancing two cutoffs. An Astra
reader independent of the notes and the card author checked the
translated interval argument and the two alternatives, then
contributed the zero-lag consequence. The card author derived
the common rank estimate, both bounds and the consequence.
The underlying integer certificates and strict arrival estimates
are inputs at their recorded standing.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15102_localization_of_signed_odd_arrivals/_index|L15102]]
supplies the positive scores, strict prefix estimates and
reciprocal series.
[[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072]]
supplies the translated interval estimate, including the strict
slack in the exponent. Its separation and local norms use the
three integer checks of
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]]
and the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at infinity, two and three for separation at fixed windows
(library status: claims checked).

## How to verify

In the two shell counts distinguish the width from the height.
Check that every positive infimum needs a start
at the *smallest* cutoff, and that the lag selection uses
nonrepetition only in the all-late assertion.

## Roadmap

To obtain a signal of order $1/m$ at the smaller cutoff, it
would suffice to show that enough different depths have low
representatives, as quantified at the end of the proof.
