---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/core_bound
desc: "The source-conditioned doubled-threshold inequality leaves an unbounded single-two cone; finite path quantification is not a weaker uniform supplier."
tags: []
sources: []
created: 2026-10-27T15:44:50Z
updated: 2026-10-27T15:44:50Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/core_bound

***

[[theory/g0_cycles/L2356_doubled_threshold_fixed_core/_index|The fixed-core finite theorem]] proves, for reference $p/q$, excess $\delta$, actual
$d=(2^H-1)/g$ and terminal valuation at least $2H+2$,

$$
m+\delta<H+\log_2p-\log_2g,\qquad
(4/3)^H<\frac{p^\lambda}{2q3^\delta g^\lambda},\quad\lambda=\log_2 3.
\tag{1}
$$

For a single two at position $J$, $p=3^J+2^J$, $q=3^J$ and
$\delta=1$. The preceding ones and exact two imply
$\nu_2(d-v)=J$ for the crossing seed, so $J<H-\log_2g$.
The ideal upper slope in (1) is

$$
H<\frac{\lambda(\lambda-1)}{2-\lambda}J+O(1),
$$

whose coefficient exceeds two. The lower slope is one. Fixed lower
bounds on the missing factor $g$ therefore leave an unbounded cone.
This is a limit of this particular inequality, not a theorem excluding
stronger use of the source.

For an exact diagnostic use $7/5<\lambda<8/5$. If $g\ge g_0\ge1$,
a necessary condition is

$$
32q^5 3^{5\delta}g_0^7 4^{5H}<p^8 3^{5H}.
$$

At $J=1024$ the resulting intervals are:

|$g_0$|necessary remaining interval|
|---:|---|
|7|$1027\le H<2331$|
|21|$1029\le H<2326$|
|255|$1032\le H<2314$|

These intervals assert no event or source. The evidence checks 55 such
necessary-inequality calculations. The complete 245-core certificate
already excludes $J\le128$; $J\ge129$ remains unbounded. A relation
between the reference and the complete cyclic source is the missing input.
The three neighboring groups alone do not supply it by L2358.

## Distance and the incoming factor

If a negative input $-Y$ is reached after $m$ signed edges from a
crossing seed, then

$$
Y/d+1<(3/2)^m.
$$

The initial crossing gives $Y<d/2$, and each later step obeys
$Y'/d+1\le(3/2)(Y/d+1)$. A following output of valuation $\ell$
therefore requires exactly the lower estimate

$$
(3/2)^m>\frac{2^\ell/d+2}{3}.
$$

No stronger constant is inferred here. A unit seed can be preloaded with
any exact incoming ternary valuation by the construction in L2358.
If its high tail has length $m$ and total $P$, then
$P\ge m+2H+1$. For the preload exponent $a$, the extended entry satisfies
$V_{\rm scaled}<2^{A-N}$ with $A=a+P$, $N=m+1$; the high-tail cost
already makes this entry-size restriction compatible with the preload.

The nine complete distance controls preserve both the least reaching seed
and the shortest path from any seed. Representative events are:

|$d$|$Y$|valuation/output|least seed/distance|shortest seed/distance|
|---:|---:|---|---|---|
|31|11|6/1|3/1|3/1|
|127|299|10/1|7/19|31/16|
|5461|151097|16/7|13/155|1355/16|
|8191|2731|14/1|301/2|301/2|
|8191|19115|16/1|799/7|799/7|

No listed union reaches the doubled threshold. At $d=127$, seed seven
admits exact incoming valuations $J=1,\ldots,8$ with exponents
$11,5,23,131,455,1427,4343,26213$. This tests the preload and no
forcing-one high event.

Every vertex of an infinite seed union is still reached at a finite
length. Consequently a bound for **all** finite lengths is exactly the
uniform bound, not a weaker assertion. An actual-source restriction is
narrower because of its source predicates, not because its path is finite.
