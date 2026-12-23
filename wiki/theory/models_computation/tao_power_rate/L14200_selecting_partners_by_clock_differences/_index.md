---
name: theory/models_computation/tao_power_rate/L14200_selecting_partners_by_clock_differences
desc: |
  The least output entropy per partner for selecting orbits
  to meet a reference orbit is the entropy of the component
  densities. Differences of the first tilted minimum dates
  suffice. Each pool is fixed before the sampling limit.
  The argument gives no bound forcing zero entropy.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
id: L14200
statement: |
  Assume the finite-place rational Subspace Theorem. On positive
  integers take T(2u)=u and T(2u+1)=3u+2. Let p_C be the natural
  density of each component C under intersection of forward orbits.
  Use Shannon entropy H in nats. For each integer k>=1 choose a
  finite integer M_k>=k independent of X, including all probes.
  For real X>=2 draw n uniformly among the integers in [1,X].
  Arm i starts at x_i=5^i n for 0<=i<=M_k. Put t_X=floor(5 log_2 X).
  Let h_i be the earliest integer t in [0,t_X] minimizing
  2^(t/128) T^t x_i. A selector, allowed to depend on k and X,
  outputs an unordered set S of k distinct indices from 1 through
  M_k or a failure symbol. Success means the output is a set
  and at least one site is visited by arm zero and every
  selected arm at dates in [0,t_X], allowing unequal dates
  and site one. All other outcomes fail.
  H(S) counts the unconditional output including the symbol.
  Call a family reliable if limsup_(X->infinity) Pr(failure)
  tends to zero as k tends to infinity. Every reliable family,
  even with unrestricted observations, satisfies
  liminf_(k->infinity) liminf_(X->infinity) H(S)/k >= H(p).
  Some reliable family using only (h_i-h_0)_(1<=i<=M_k)
  at prediction satisfies limsup_(k->infinity)
  limsup_(X->infinity) H(S)/k <= H(p). Thus the infimum of
  the iterated lower limit over reliable families of such pools
  and selectors is H(p)=sum_C p_C ln(1/p_C)<infinity.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13902, L14131, L14138, L14158, L14172, L14174]
created: 2026-12-22T23:02:49Z
updated: 2026-12-22T23:07:38Z
---

# theory/models_computation/tao_power_rate/L14200_selecting_partners_by_clock_differences

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14200_selecting_partners_by_clock_differences/_proof|_proof]]: Pass from finite entrance marks to independent heads and
phases. Separate the heads under rotations by cutting at two
targets. Use extra arms to estimate the reference phase and
predict the first successful block. Bound the entropy of
its index by that of a mixture of geometric laws.

***

**Clock differences suffice to select partners at the same
optimal entropy rate as a rule that sees the full paths.**

## Statement

Assume the finite-place rational Subspace Theorem. Use
$T(2u)=u$, $T(2u+1)=3u+2$ on the positive integers. Two starts
belong to the same component if their forward orbits intersect.
Write $p_C$ for the natural density of component $C$. Use Shannon
entropy in nats, with $H(p)=\sum_C p_C\ln(1/p_C)$.

For each integer $k\ge1$ choose a finite pool of $M_k\ge k$
arms in addition to arm zero. Include all probes in the pool
and fix $M_k$ before taking the limit in $X$. For real $X\ge2$
sample $n$ uniformly among the integers in $[1,X]$. Put
$$
 x_i=5^i n\quad(0\le i\le M_k),\qquad
 t_X=\lfloor5\log_2 X\rfloor,\qquad
 h_i=\min\arg\min_{0\le t\le t_X}2^{t/128}T^t x_i ,
$$
where dates are integers. The observation is the signed vector
$(h_i-h_0)_{1\le i\le M_k}$.

A selector may depend on $k$ and $X$. It outputs an unordered
set $S=S_{k,X}$ of $k$ distinct indices in $\{1,\ldots,M_k\}$
or the symbol $\bot$. A set succeeds if all arms in
$S\cup\{0\}$ visit at least one common site by time $t_X$.
Time zero counts, the visit dates may differ and the site may
be one. Any other set and $\bot$ count as failures. Charge the
entropy of the output as issued, including $\bot$, without
conditioning on the observations or on success.

Call a family of pools and selectors reliable if
$e_k=\limsup_{X\to\infty}\Pr(\mathrm{failure})$ tends to zero.
Then for selectors using only the observation above,
$$
 \inf_{\mathrm{reliable}}\liminf_{k\to\infty}
       \liminf_{X\to\infty}\frac{H(S_{k,X})}{k}=H(p)<\infty .   \tag{1}
$$
Every reliable family satisfies the lower bound even with
unrestricted information. A reliable family using only the
clock differences at prediction attains the upper bound with
both lower limits replaced by upper limits.

## What it says

The selector can reserve extra arms to estimate a common
unknown phase. It then predicts the first successful block in
a fixed list of disjoint blocks. The output names only the
partners. Its entropy excludes the size of the observations
and the cost of constructing the rule.

## What it does not give

The proof gives no effective bound for the number of probes
and no estimate uniform in a pool growing with $X$. It does
not require simultaneous visits or identify a common date.
It leaves open whether the optimal rate vanishes.

## Comparison

L13825 recovers component entropy in the limit of finite cuts.
L13902 recovers it from powers of reciprocal endpoint weights.
L14084 studies endpoint information at moving exponents.
L14122 conditions the component label on a residue under its
additional hypotheses. Here the entropy belongs to the set of
indices chosen for a common visit. The new step is to attain
the optimum from differences of the original tilted dates,
using the separation of first visits in L14174.

## Standing

Proved, tier 0, recorded by Plasma AI. The selection and
calibration arguments come from work on common visits at
powers of five. A separate Astra reading checked the limit
for each fixed pool, separation of the two heads, recovery
from differences and the entropy estimates. The
[[theory/models_computation/tao_power_rate/L14200_selecting_partners_by_clock_differences/_proof|proof]]
derives these steps from the inputs below, which are used at
tier 0 without rederiving their estimates. No independent
verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a,b)]]
gives the head law at tilt $1/128$ and the densities of
invariant sets.
[[theory/models_computation/tao_power_rate/L13902_powers_of_endpoint_weights/_index|L13902]]
gives $H(p)<\infty$.
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
controls the first hit of a fixed finite set.
[[theory/models_computation/tao_power_rate/L14138_marks_at_polynomial_arguments/_index|L14138]]
gives independent limiting entrance labels at the fixed slopes.
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
gives the atomless first-visit correction laws.
The finite partition in the proof of
[[theory/models_computation/tao_power_rate/L14172_rigidity_of_first_visit_counts/_index|L14172]]
separates the first target on each branch.
[[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_index|L14174 (1) and its proof]]
separate dilations at one target and on disjoint branches.
The [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem in Evertse and Ferretti (1.1)]]
enters through L14138 and L14174 over $\mathbb Q$ at
$\infty,2,3$ with fixed systems of forms. The library checked
the statement against the journal pages and imports the theorem
without verifying its proof.

## How to verify

Check the time left after entrance using the finite-set clause
of L14131. For two heads check domination on continuous tests
before taking limits, including when a target is periodic.
In the calibration step fix the number of probes before
transferring the decision to the integer sample. In (1) check
the cost of an erroneous prediction on the finite block list.

## Roadmap

The optimum holds on the stated inputs. Since every component
has positive density, a reliable family of rate zero would
force all starts to reach one. No such family is established.
