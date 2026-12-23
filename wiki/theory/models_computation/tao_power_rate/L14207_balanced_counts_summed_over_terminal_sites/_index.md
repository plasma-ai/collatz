---
name: theory/models_computation/tao_power_rate/L14207_balanced_counts_summed_over_terminal_sites
desc: |
  At one balanced odd count, a reciprocal sum over starts in
  a growing interval bounds the total shortcut period of all
  extra cycles up to a growing height. Subtracting the sum on
  a second interval gives a limit that detects both existence
  and finiteness of extra cycles. Escape remains open.
tags: []
sources: []
id: L14207
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers and let J_t(x)
  count odd T^i x for 0<=i<t. For positive integers N put
  R=(4/3)^N, a=N^(1/4), c=ln(4/3)/2. For b=1 or 1/2 let
  A_b(N) be sqrt(pi b N)/a times the sum of 1/x over all starts
  R^b exp(-2a)<x<=R^b exp(-a) with J_(2N)(x)=N. Count each
  positive cycle C once, with least shortcut period P_C, number
  K_C of odd sites, largest odd site Y_C, natural density d_C
  of all positive starts eventually entering C and
  eta_C=P_C ln 2-K_C ln 3. Let C_0={1,2} and call all other
  cycles extra. Let c_32>0 be a constant from L14132 giving
  visitor density at least c_32/y at every y prime to three.
  For all sufficiently large N, the sum of P_C over extra C
  with Y_C<=a is at most an absolute constant times A_1(N),
  and A_1(N)=o(a). As N tends to infinity, A_(1/2)(N) tends
  to d_(C_0) and A_1(N)-A_(1/2)(N) tends in the extended reals
  to c sum_C P_C d_C/eta_C >= (9 c c_32/64) sum_C P_C, both
  sums over all extra cycles. Thus A_1 is bounded on some
  unbounded subsequence iff there are finitely many cycles.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L3, L13889, L14132, L14147, L14158]
created: 2026-12-22T23:05:53Z
updated: 2026-12-23T02:08:49Z
---

# theory/models_computation/tao_power_rate/L14207_balanced_counts_summed_over_terminal_sites

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14207_balanced_counts_summed_over_terminal_sites/_proof|_proof]]: Split at the first visit to a fixed terminal site to
evaluate its contribution. Append laps to strict arrivals
at parents outside each cycle for a uniform lower bound.
For the upper bound sum over the first tilted minima.

***

**One balanced count measures contributions from every cycle
phase without specifying the terminal site.** The same count
on a smaller scale isolates the cycle through one.

## Statement

Use $T(2u)=u$ and $T(2u+1)=3u+2$ on positive integers. Let
$J_t(x)$ count the odd sites $T^i x$ for $0\le i<t$. For
positive integers $N$ put
$$
 R=(4/3)^N,\qquad a=N^{1/4},\qquad c=\tfrac12\ln(4/3).
$$
For $b\in\{1,1/2\}$ take
$$
 I_b=(R^b e^{-2a},R^b e^{-a}],\qquad
 A_b(N)=\frac{\sqrt{\pi bN}}a
       \sum_{\substack{x\in I_b\\ J_{2N}(x)=N}}\frac1x .
$$
Both parities of the starting integer are allowed.

Count each positive cycle $C$ once up to rotation. Write $P_C$
for its least shortcut period, $K_C$ for its number of odd
sites and $Y_C$ for its largest odd site. Thus $K_C$ is its
least period under return to the odd sites. Put
$$
 \eta_C=P_C\ln2-K_C\ln3,\qquad
 d_C=\lim_{X\to\infty}\frac1X
   \#\{1\le x\le X\mid T^i x\in C\text{ for some }i\ge0\}.
$$
Write $C_0=\{1,2\}$ and call every other cycle extra.
Take $c_{32}>0$ as in L14132, so that the natural density of
visitors to each positive $y$ prime to three is at least
$c_{32}/y$.

With an absolute implied constant, for all sufficiently large $N$,
$$
 \sum_{\substack{C\ne C_0\\Y_C\le a}} P_C\ll A_1(N),
 \qquad A_1(N)=o(a).                                           \tag{1}
$$
As $N\to\infty$ we have $A_{1/2}(N)\to d_{C_0}$ and
$$
 \lim_{N\to\infty}\big(A_1(N)-A_{1/2}(N)\big)
    =c\sum_{C\ne C_0}\frac{P_Cd_C}{\eta_C}
    \ \ge\ \frac{9c c_{32}}{64}\sum_{C\ne C_0}P_C .             \tag{2}
$$
The sums and limit in (2) allow $+\infty$.

## What it says

The ordinary cycle contributes $d_{C_0}$ in the limit at both
scales. The difference tends to zero if there are no extra
cycles. A finite nonempty list of extra cycles gives a finite
positive limit, and an infinite list gives $+\infty$. Thus
$A_1$ is bounded along some sequence $N\to\infty$ if and only
if the cycle list is finite. These alternatives allow escape.

## What it does not give

The upper bound in (1) allows a fixed positive contribution
from an extra cycle. It proves neither finiteness nor uniqueness
of the cycle list. The difference in (2) cannot by itself
exclude an escaping orbit.

## Comparison

Among the ledger entries on balanced counts and first visits,
L13784 uses reciprocal weights at a first visit to one.
L14060 counts starts in a moving interval at a fixed terminal
site, and L14146 fixes the site but allows all starting sizes.
L13790 gives a cumulative law for the odd count. Its cycle
parameter is $\eta_C/(cP_C)$. In the integrated profile of
L13791 the parameter $h_C=\ln(4/3)K_C/\eta_C$ satisfies
$$
 \frac{cP_C}{\eta_C}=1+\frac{\log_2 3}{2}(h_C-1).
$$
Neither cumulative formula gives a local estimate at one
lattice count.

For two successive departure bits $u,v$, the signed filter
$[11]-[00]$ of
[[theory/models_computation/tao_power_rate/L14206_higher_differences_of_the_signed_row/_index|L14206]]
equals $u+v-1$. On a complete lap each bit appears twice in
the sum over adjacent pairs, so the signed count is $2K_C-P_C$.
Here every phase counts and the log width is $N^{1/4}$.

For comparison, the period sum alone has a stronger bound from
L14098 under its finite-place rational Subspace Theorem and
three integer checks. All selected cycles lie in $[1,2a]$.
Every iterate permutes their union, so the zero schedule
there with $m=\lceil\log_2(2a)\rceil$ gives a bound
$O(a^\xi)$ for some $\xi<0.906311$. The addition in (1) is
the simultaneous lower bound on a single finite count.
The proof of (1) and (2) uses no such image estimate.

## Standing

Proved at tier 0 on the inputs below, recorded by Plasma AI.
The statement and argument come from work on balanced counts
and cycle periods. A separate reader (Astra), distinct from
the writer and the author of this card, checked the argument
including the uniformity in the cycle and the infinite sum.
The [[theory/models_computation/tao_power_rate/L14207_balanced_counts_summed_over_terminal_sites/_proof|proof]]
derives the two estimates from the stated inputs. The author
checked their scope and used their bounds without rederiving
them. No formal proof or independent verification record is filed.

**Dependency roles.**
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3, product identity (i)]]
gives the logarithmic correction on a lap.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
bounds products over distinct odd departures above one.
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives visitor densities and the lower bound at each parent
prime to three.
[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
supplies strict prefixes uniformly in those parents.
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
identifies the mass of the first-visit measure at each fixed
cycle site. In `paper/parts/p04_backward_tree/first_arrivals_uniform.tex`
we use `first_arrivals_uniform_row` and `first_visit_series`
for the reciprocal sum at a fixed site and `strict_bands_variation`
for a bound uniform over all strict targets.

## How to verify

Check the full and boundary rows at both scales and the two
phases of $C_0$. For the lower bound recover the last odd
departure outside the cycle even if an even site repeats.
For the upper bound check the two possible suffix lengths
and the summable majorant over tilted minima. No additional
finite calculation is needed.

## Roadmap

An upper bound strictly below $9c c_{32}/64$ for the lower
limit in (2) would settle
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, exclusion of extra cycles]].
The proof here gives no such upper bound.
