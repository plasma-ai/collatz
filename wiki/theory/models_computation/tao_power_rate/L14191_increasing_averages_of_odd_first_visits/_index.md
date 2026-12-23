---
name: theory/models_computation/tao_power_rate/L14191_increasing_averages_of_odd_first_visits
desc: |
  One fixed averaging kernel makes reciprocal first visits
  increase at every odd depth for all targets prime to six.
  At one the averages give a hitting law on odd starts. With
  harmonic widths the finite rational sums increase only
  eventually. The mass of misses remains undetermined.
tags: []
sources: []
id: L14191
statement: |
  On positive integers take T(2u)=u, T(2u+1)=3u+2. On odd
  integers x>0 let Sx be the odd part of 3x+1. For odd y>0
  put tau_y(x)=min{j>=0 with S^j x=y}, infinity on a miss.
  Let lambda_y be the natural density among all positive starts
  of those visiting y under T and c=ln(4/3)/2. For j>=1 sum
  1/x over all positive odd x with tau_y(x)=j to obtain B_j^y.
  For real H>=1 put R_H(a)=(1+max(a,0)/H)^(-2),
  w_H(a)=R_H(a)-R_H(a+1), C_n^y(H)=sum_(j=1)^n w_H(n-j) B_j^y.
  There are absolute H_*>=1 and b>0 such that for all H>=H_*,
  y prime to six and integers n>=0,
  C_(n+1)^y(H)-C_n^y(H)>=b w_H(n)/y. At fixed such H,y the
  limit is c lambda_y. For 3 dividing y all rows with j>=1 vanish.
  For each such H there is a probability beta_H on odd x>1
  positive at each of them with C_n^1(H)=c Pr_beta_H(tau_1<=n)
  and Pr_beta_H(tau_1=infinity)=1-lambda_1.
  For n>=1 put H_n=sum_(j=1)^n 1/j and A_n=C_n^1(H_n).
  Form Ahat_n by retaining in each row only first visits with
  total shortcut duration at most 10n+2. Then
  0<=A_n-Ahat_n<=[10(2/3)^10]^n/4. Both sequences converge to
  c lambda_1 with successive increments at least a positive
  absolute constant times (ln n)^2/n^3 for all sufficiently
  large n. Yet Ahat_1>=3/20>c and Ahat_2>1/3>1/5>A_3.
  [map: shortcut T and odd return S]
status: proved
tier: 0
depends_on: [L13778, L13814, L14003, L14169]
created: 2026-12-22T22:23:45Z
updated: 2026-12-22T22:28:15Z
---

# theory/models_computation/tao_power_rate/L14191_increasing_averages_of_odd_first_visits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14191_increasing_averages_of_odd_first_visits/_proof|_proof]]: Prepend one odd parent before cutting at a tilted minimum.
A uniform fifth moment controls the averaging error. An
off-cycle parent covers the losses at cycle entry. At one
the global minimum gives a probability on actual starts.

[[theory/models_computation/tao_power_rate/L14191_increasing_averages_of_odd_first_visits/evidence/_index|evidence/]]: Exact sums from four with duration at most 10n and binomial
tail bounds enclose the first four harmonic averages. Both
the finite and the full averages decrease from two to three.

***

**One averaging kernel makes the reciprocal mass of first visits
increase strictly at every odd depth for every target prime to six.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. On positive
odd integers let $Sx$ be the odd part of $3x+1$. For odd $y>0$ set
$$
 \tau_y(x)=\inf\{j\ge0\mid S^jx=y\},\qquad
 B_j^y=\sum_{\substack{x\ge1\ \mathrm{odd}\\\tau_y(x)=j}}\frac1x
 \quad(j\ge1),\qquad \inf\varnothing=\infty .
$$
The rows include odd multiples of three, with no size cutoff.
Omit depth zero. Let $\lambda_y$ be the natural density among
**all** positive integers of those visiting $y$ under $T$. Put
$c=\tfrac12\ln(4/3)$ and $U=\{y\ge1\mid\gcd(y,6)=1\}$.

For real $H\ge1$ take
$$
 R_H(a)=(1+\max(a,0)/H)^{-2},\qquad
 w_H(a)=R_H(a)-R_H(a+1),\qquad
 C_n^y(H)=\sum_{j=1}^n w_H(n-j)B_j^y .
$$
On integers $w_H$ is a probability supported on $a\ge0$.
Take $C_n^y(H)=0$ for $n\le0$.

**Fixed width.** There are absolute $H_*\ge1$ and $b>0$ such
that for every $H\ge H_*$, $y\in U$ and integer $n\ge0$,
$$
 C_{n+1}^y(H)-C_n^y(H)\ge b\,w_H(n)/y .                       \tag{1}
$$
For each fixed such $H,y$, $C_n^y(H)\uparrow c\lambda_y$.
If $3\mid y$, every positive-depth row vanishes.

**Starting law at one.** For each fixed $H\ge H_*$ there is a
probability $\beta_H$ supported on the odd $x>1$, positive at
every such $x$, with
$$
 C_n^1(H)=c\,\Pr_{\beta_H}(\tau_1\le n),\qquad
 \Pr_{\beta_H}(\tau_1=\infty)=1-\lambda_1 .                    \tag{2}
$$
Formula (9) of the [[theory/models_computation/tao_power_rate/L14191_increasing_averages_of_odd_first_visits/_proof|proof]]
assigns the mass using the first minimum of $2^{t/128}T^t(Sx)$
over $t\ge0$. It allows the minimum at $t=0$ and requires no
decision about an eventual visit.

**Corollary at harmonic widths.** Put $H_n=\sum_{j=1}^n1/j$ and
$A_n=C_n^1(H_n)$ for $n\ge1$. Form $\widehat A_n$ by keeping in
each row only the starts first reaching one in at most $10n+2$
shortcut steps. Equivalently invert $j$ positive gaps from four
with total at most $10n$. These finite rational sums satisfy
$$
 0\le A_n-\widehat A_n\le \tfrac14[10(2/3)^{10}]^n .          \tag{3}
$$
Both sequences converge to $c\lambda_1$. For all sufficiently
large $n$ they are strictly increasing lower bounds, with
$$
 \widehat A_{n+1}-\widehat A_n
   \asymp A_{n+1}-A_n\gg (\ln n)^2/n^3 .                       \tag{4}
$$
At small depths $\widehat A_1\ge3/20>c$ and
$A_2\ge\widehat A_2>1/3>1/5>A_3\ge\widehat A_3$.

## What it says

Averaging uses only the positive depths through $n$. For (1)
the same width works at every $y\in U$, including each odd site of
any additional cycle. At one, dividing by $c$ gives the cumulative
distribution of the first hit under a single law at fixed width.
The harmonic choice changes that law with $n$ once $H_n\ge H_*$.

## What it does not give

The increment bound is uniform. The limit is for a fixed target,
with no uniform rate asserted. The proof gives no explicit onset
in (4). Neither the sign nor the summable lower bound determines
the mass of misses. For instance $S(5)=S(85)=1$. The two visitor sets
are disjoint, and (1) and the limit give each positive density,
so both limits are strictly below $c$.

## Comparison

[[theory/models_computation/tao_power_rate/L13784_balanced_first_visits/_index|L13784]]
retains duration at one and
[[theory/models_computation/tao_power_rate/L13863_first_visit_products_at_fixed_odd_count/_index|L13863]]
retains the product and starting size there. L14169 gives the
scalar limit at every unit by taking the whole line. In the
paper's `mass_first_visit` in
`paper/parts/p04_backward_tree/odd_first_visits.tex` the sum of
successive differences in interval norm is bounded uniformly over
odd targets. Even a positive scalar sequence of bounded variation
converging to one can give averages above one. For $1+1/j$ the
average is at least $(1+1/n)(1-R_H(n))>1$ eventually at fixed $H$.

L13903 counts steps of a different three-branch map. L14006
requires a positive cost on even steps. L14177 weights inverse
levels and L14179 prescribes both duration and odd count.
[[theory/models_computation/tao_power_rate/L14183_first_entries_by_residue_class/_index|L14183]]
gives limits, finite variation and summable residue errors for
first entry to a finite set at fixed shortcut dates. Here each
row sums all durations at a prescribed odd count. The sign in
(1) and the realization in (2) use the strict arrival rows.

## Standing

Proved at tier 0 on the cited inputs, recorded by Plasma AI.
The statement and argument come from working notes on averaging
odd first visits. A separate Astra reader, independent of the
working derivation and this card, checked the normalization, both
width estimates, the cycle split and the early sums. The reader
also gave the elementary tail estimate in (3). The card's author
derived the claims from the inputs below and replayed the early
sums. The cited estimates are used at their recorded standing
without rederiving their proofs. No independent verification
record or formal proof is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
gives the strict row comparison with zero or one prescribed
ternary digit and the limiting constant at tilt $1/128$.
[[theory/g2_divergence/L14003_odd_and_shortcut_counts/_index|L14003]]
supplies the partition at nonperiodic targets in Section 2 of
its proof.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]]
normalizes the law on the minimizing sites at one.
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169]]
gives $B_j^y\to c\lambda_y$ for fixed $y\in U$, including cycle
sites. All four inputs are at tier 0.

## How to verify

In the [[theory/models_computation/tao_power_rate/L14191_increasing_averages_of_odd_first_visits/_proof|proof]]
check the extra parent before the minimum, the ratio in (7),
the forward lag from the first cycle site and the restriction
$0\le a\le n$ for the changing width. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14191_increasing_averages_of_odd_first_visits/evidence/main.py
~~~

The [[theory/models_computation/tao_power_rate/L14191_increasing_averages_of_odd_first_visits/evidence/_index|exact replay]]
encloses the first four harmonic averages and verifies the
decrease from depth two to three.

## Roadmap

All stated bounds hold on the cited inputs. To deduce convergence
from every start it remains to prove that the fractional decreases
of $c-\widehat A_n$ on the increasing tail have divergent sum.
