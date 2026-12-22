---
name: theory/models_computation/tao_power_rate/L14172_rigidity_of_first_visit_counts
desc: |
  A finite sum of shifted, marked first-visit counts either
  cancels on individual starts outside a logarithmic exceptional
  set or has many large values in every fixed date class near
  one of the Gaussian centers.
tags: []
sources: []
id: L14172
statement: |
  On positive integers let T(2n)=n, T(2n+1)=3n+2. Take a finite
  list of positive integer targets y_i, bounded real marks f_i
  on the positive integers with f_i(Tx)=f_i(x) outside a finite
  set, integer shifts h_i and clocks c_i=(a_i,b_i) of relatively
  prime nonnegative integers. For c=(a,b) let C_y^c(x) be the
  cost up to the first T-visit to y, including time zero. Charge
  a per even and b per odd departure before the visit. Set the
  cost to infinity on a miss. For each integer N let A_(c,N)(x)
  be the sum of f_i(x) over i with c_i=c and C_(y_i)^c(x)=N+h_i.
  Set A_N(x)=sum_c A_(c,N)(x) over distinct clocks in the list
  and gamma=1-(log_2 3)/2. Exactly one of the following holds.
  (1) For every sufficiently large x prime to three, A_(c,N)(x)=0
  for all c and N simultaneously. Among all positive starts
  through real X, only O(1+ln X) fail any of these identities.
  (2) There exists s among the sums a_i+b_i such that for every
  bounded open real interval I of positive length, integer m>=1
  and integer r there are constants p,q>0 and X_0>1 such that
  for every real X>=X_0 at least p sqrt(ln X) distinct integers
  N congruent to r modulo m satisfy both
  (N-s log_2(X)/(2 gamma))/sqrt(log_2 X) in I and
  abs(sum_(1<=x<=X) A_N(x)) >= q X/sqrt(ln X).
  The constants and threshold may depend on the list, I and the
  residue class. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14132, L14158]
created: 2026-12-22T06:13:13Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14172_rigidity_of_first_visit_counts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14172_rigidity_of_first_visit_counts/_proof|_proof]]: Cut the paths at a finite set to make all marks constant
on disjoint branches. Gap endpoints distinguish branches
and date shifts. Gaussian widths separate clocks even when
their frequencies agree on a progression.

***

**Cancellation to order $o(X/\sqrt{\ln X})$ uniformly in the date
forces exact cancellation on each sufficiently large start
prime to three, separately for each clock.**

## Statement

Take $T(2n)=n$, $T(2n+1)=3n+2$ on the positive integers.
Fix a finite list $(y_i,f_i,h_i,c_i)$. Each $y_i$ is a positive
integer and $h_i\in\mathbb Z$. Each mark $f_i$ is a bounded
real function on the positive integers whose defect set
$\{x:f_i(Tx)\ne f_i(x)\}$ is finite. Each clock $c_i=(a_i,b_i)$
has relatively prime nonnegative integer costs.

Let $t_y(x)$ be the first $t\ge0$ with $T^tx=y$, with value
$\infty$ on a miss. Let $J_t(x)$ count odd $T^jx$ for $0\le j<t$.
For $c=(a,b)$ and finite $t=t_y(x)$ put
$$
 C_y^c(x)=a(t-J_t(x))+bJ_t(x).
$$
Set $C_y^c(x)=\infty$ on a miss. For $N\in\mathbb Z$ put
$$
 A_{c,N}(x)=\sum_{i:c_i=c} f_i(x)
              \mathbf1_{\{C^c_{y_i}(x)=N+h_i\}},\qquad
 A_N(x)=\sum_c A_{c,N}(x),
$$
where $c$ ranges over the distinct clocks in the list.
Write $\gamma=1-(\log_2 3)/2$. Exactly one alternative holds.

**(1)** For every sufficiently large $x$ prime to three,
$A_{c,N}(x)=0$ simultaneously for all $c,N$. Among all starts,
$$
 \#\{1\le x\le X:A_{c,N}(x)\ne0\text{ for some }c,N\}
       =O(1+\ln X).
$$

**(2)** There is an $s$ among the sums $a_i+b_i$ with the
following property. Fix any bounded open real interval $I$
of positive length and any residue class $r\bmod m$ with
$m\ge1$. For every sufficiently large real $X$ there are
$\gg\sqrt{\ln X}$ distinct dates $N\equiv r\pmod m$ with
$$
 \frac{N-s\log_2 X/(2\gamma)}{\sqrt{\log_2 X}}\in I,
 \qquad
 \left|\sum_{1\le x\le X} A_N(x)\right|\gg\frac X{\sqrt{\ln X}} .
$$
The constants and threshold may depend on the list, interval
and residue class.

## What it says

The first alternative has one threshold for all clocks and
dates. The second uses one center for all intervals and date
classes. In particular, a uniform bound
$\sup_N|\sum_{1\le x\le X}A_N(x)|=o(X/\sqrt{\ln X})$
implies the first alternative.

## What it does not give

There can be infinitely many exceptional starts. For target
$3$, mark $1$, shift zero and clock $(0,1)$, exactly the starts
$3\cdot2^j$ with $j\ge0$ contribute, all at date zero.
The first visit always refers to the shortcut orbit, even if
one parity costs zero.

## What was on file and what is new

L14158 estimates a single first visit at a prescribed shortcut
time. Here several targets, marks, shifts and clocks can enter
the same sum. The conclusion distinguishes a pointwise identity
from cancellation confined to some dates.

## Standing

Proved, tier 0. This is `theorem_date_rigidity` in
`paper/parts/front_matter/introduction.tex`. The corresponding
statement is `Collatz.Paper.Rigidity.DateCounts`. The definition
records only the proposition. The [proof](_proof.md) derives
the alternatives using the finite partition and the separation
of clocks in `paper/parts/p04_backward_tree/conditional_starts.tex`.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives positive visitor density at each target prime to three
and describes all predecessors of multiples of three.
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
gives the atomless correction measure and the compact null
closure of all corrections. The paper's strict arrivals identify
the support also for even targets. Its reciprocal row estimate
gives the date law for every clock in the list.

## How to verify

Check that the partition respects first visits even on cycles.
Combine equal shifts after charging the remaining path. Check
the support at even targets and the sign of each translation
at a gap endpoint. In a fixed date class, check the average
when two clocks give exactly the same frequency.

## Roadmap

The alternatives and their mutual exclusion are proved.
