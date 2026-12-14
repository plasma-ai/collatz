---
name: theory/models_computation/tao_power_rate/L13866_two_minima_and_two_means_of_a_subset_count
desc: |
  The minimum of one subset count divided by n
  tends to the density missing one on a short
  interval and to the escaping density on a longer
  one. The logarithmic means tend to one and to
  one plus a positive contribution from each other
  cycle. An integer test recovers the density
  missing one without minimizing over locations.
tags: []
sources: []
id: L13866
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers
  and Sx the odd part of 3x+1 on positive odd x.
  Put R=4/3. For each cycle C of S write delta_C
  for the natural density of positive starts visiting
  C and r_C for the average of log_R(1+1/(3y))
  over y in C. The cycle [1] of one has r_[1]=1.
  All others have 0<r_C<=log_R(10/9)<1/2. Every orbit
  reaches one, enters another cycle or eventually
  leaves every finite set. The respective natural
  densities rho=delta_[1], delta_c and delta_e
  and all delta_C exist and are positive for
  nonempty sets. Then delta_c=sum_(C!=[1]) delta_C
  and rho+delta_c+delta_e=1.
  For integers n>=2 and m>=1 take all subsets
  0=a_1<...<a_(2n+1)=h of {0,...,12n}. Let b be
  the least nonnegative residue of
  -sum_(j=1)^(2n+1) 2^(a_j)3^(-j) modulo 2^(h+1).
  Let N_(n,m)(t) count those with 0<b-t 2^h/12^n<=2m.
  Write A_n,B_n for the minima of N_(n,n) on
  [1,R],[1,R^n] respectively. The minima can also
  be taken over rational t. As n tends to infinity
  A_n/n tends to 1-rho, B_n/n to delta_e and
  (A_n-B_n)/n to delta_c. On [1,R], N_(n,n)/n
  tends to 1-rho locally uniformly off a compact
  Lebesgue null set. For U>1 let L_n(U) be the mean of
  N_(n,n)/n for probability dt/(t ln U) on [1,U].
  Then L_n(R) tends to 1 and L_n(R^n) tends to
  1+2 sum_(C!=[1]) (1-r_C)delta_C. The latter
  limit is 1 iff there is no other cycle. Every
  positive integer reaches one iff
  liminf_n (B_n/n+L_n(R^n))<=1, equivalently iff
  A_n=o(n) on a subsequence.
  For each fixed m the minima of N_(n,m) over real
  or rational t on these intervals eventually equal
  the numbers of odd x through 2m missing one and
  escaping, respectively.
  For n=2k let Q_(k,m) count the same subsets with
  floor(2^(h-7k))<b<=floor(2^(h-7k))+2m.
  The lower limit of Q_(k,2k)/(2k) is 1-rho.
  This ratio converges to 1-rho in natural density.
  The fraction of exceptions for each positive
  tolerance tends to zero uniformly on consecutive
  blocks of k as their lengths tend to infinity.
  For fixed m, Q_(k,m) equals the number of odd
  misses through 2m outside a set of indices with
  the same vanishing block fractions.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13807, L13826, L13863, L13864]
created: 2026-12-14T12:48:44Z
updated: 2026-12-14T12:48:44Z
---

# theory/models_computation/tao_power_rate/L13866_two_minima_and_two_means_of_a_subset_count

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13866_two_minima_and_two_means_of_a_subset_count/_proof|_proof]]: Express the count by intervals indexed by odd
inputs. Avoid dilates of null sets to take the
long minimum. For the mean sum the reciprocal
weights at one first target per cycle. An
irrational rotation gives the integer test.

***

**The minimum on the longer interval measures
escape. The difference of the two minima measures
entry into other cycles.**

## Statement

On positive integers take $T(2x)=x$, $T(2x+1)=3x+2$.
On positive odd integers let $Sx$ be the odd part
of $3x+1$. Put $R=4/3$.

Each orbit reaches one, enters a cycle other than
$\{1,2\}$, or escapes, meaning it eventually leaves
every finite set. Write $\rho,\delta_c,\delta_e$
for the respective natural densities of starts.
For each cycle $C$ of $S$ write $\delta_C$ for the
natural density of all positive starts visiting $C$
under $T$. These densities exist and each is positive
if its set is nonempty. With $[1]$ the cycle of one
under $S$,
$$
 \rho=\delta_{[1]},\qquad
 \delta_c=\sum_{C\ne[1]}\delta_C,\qquad
 \rho+\delta_c+\delta_e=1 .
$$
Define
$$
 r_C=\frac1{|C|}\sum_{y\in C}\log_R(1+1/(3y)).
$$
Then $r_{[1]}=1$ and $0<r_C\le\log_R(10/9)<1/2$
for every other cycle.

For integers $n\ge2$ and $m\ge1$ use all subsets
of $\{0,\ldots,12n\}$ of size $2n+1$ containing zero.
List their elements in order and form the residue
$$
 0=a_1<\cdots<a_{2n+1}=h,\qquad
 b=\left[-\sum_{j=1}^{2n+1}2^{a_j}3^{-j}\right]_{2^{h+1}}
$$
using modular inverses and the least nonnegative
representative. For a common real $t$ let $N_{n,m}(t)$
count the subsets satisfying
$$
                   0<b-t\,2^h/12^n\le2m .                    \tag{1}
$$
Write $N_n=N_{n,n}$ and set
$$
 \begin{aligned}
 A_n&=\min_{1\le t\le R}N_n(t),\qquad
 B_n=\min_{1\le t\le R^n}N_n(t),\\
 L_n(U)&=\frac1{\ln U}\int_1^U\frac{N_n(t)}n\frac{dt}t
 \quad(U>1).
 \end{aligned}
$$
All minima here and in (4) can be taken over
rational $t$. As $n\to\infty$,
$$
 \frac{A_n}n\to1-\rho,\qquad
 \frac{B_n}n\to\delta_e,\qquad
 \frac{A_n-B_n}n\to\delta_c .                                 \tag{2}
$$
On $[1,R]$ the count $N_n(t)/n$ tends to $1-\rho$
uniformly on compact subsets of the complement of
one compact Lebesgue null set. The means satisfy
$$
 L_n(R)\to1,\qquad
 L_n(R^n)\to1+2\sum_{C\ne[1]}(1-r_C)\delta_C .                 \tag{3}
$$

For fixed $m$ write $M_m$ and $E_m$ for the numbers
of positive odd $x\le2m$ missing one and escaping,
respectively. For all sufficiently large $n$,
$$
 \min_{1\le t\le R}N_{n,m}(t)=M_m,\qquad
 \min_{1\le t\le R^n}N_{n,m}(t)=E_m .                          \tag{4}
$$

### An integer test

For $k\ge1$ take $n=2k$. Let $Q_{k,m}$ count the same
subsets with
$$
 \left\lfloor 2^{h-7k}\right\rfloor<b\le
             \left\lfloor 2^{h-7k}\right\rfloor+2m .
$$
In particular $Q_k=Q_{k,2k}$ uses width $4k$. Then
$$
 \liminf_{k\to\infty}\frac{Q_k}{2k}=1-\rho,\qquad
 \frac{Q_k}{2k}\longrightarrow1-\rho
                    \quad\text{in natural density}.           \tag{5}
$$
More precisely, for each $\epsilon>0$ take
$F=\{k:|Q_k/(2k)-(1-\rho)|>\epsilon\}$. For
integer block lengths $H$ and offsets $j$,
$$
 \lim_{H\to\infty}\sup_{j\ge0}
       \frac{\#(F\cap\{j+1,\ldots,j+H\})}{H}=0 .              \tag{6}
$$
The same holds for $F=\{k:Q_{k,m}\ne M_m\}$ at
each fixed $m$.

## What it says

A zero limit for $B_n/n$ is equivalent to no escape.
The long mean tends to one exactly when there are
no other cycles. This is also equivalent to a zero
limit for $(A_n-B_n)/n$. Each of the following is
equivalent to every positive integer reaching one.

- $A_n=o(n)$, even just on a subsequence.
- $\liminf_n(B_n/n+L_n(R^n))\le1$.
- $\liminf_k Q_k/(2k)=0$.

## What it does not give

The formulas leave both kinds of failure open.
It remains to bound the lower limit in the second
test by one. Equation (6) allows infinitely many
exceptional indices for a fixed tolerance.

## Comparison

[[theory/models_computation/tao_power_rate/L13864_subsets_in_moving_intervals/_index|L13864]]
uses the same subsets on $[1,R]$. On $[1,R^n]$
the count also sees repeated laps after the first
visit to any other cycle. The excess in the mean
weights each such basin by $2(1-r_C)$.

## Standing

Proved, tier 0, recorded by Plasma AI. A working
text on moving intervals gave the long minimum
and mean. A separate reader (Astra), distinct from
the writer and the author of this card, checked
the argument, derived the mean by a second method
and gave the fixed-width long minimum and the
integer test. The proof here derives the extensions
using one first-visit count per basin for the mean.
A separate reader (Sol) checked the draft proof,
including both endpoints, the cycle sum and the
integer test on consecutive blocks.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]]
give the law of the minimizing state and the
densities of invariant sets.
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|L13807]]
gives a limiting visiting density for a singleton.
Its proof supplies the bound for distinct paths
and the summable binomial convolution used to
weigh first visits at a fixed odd count.
[[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_index|L13826 (2)]]
gives the null closure for products at the least
odd site on each cycle.
[[theory/models_computation/tao_power_rate/L13863_first_visit_products_at_fixed_odd_count/_index|L13863]]
gives the compact null set of first-visit products
at one used in the integer test.
[[theory/models_computation/tao_power_rate/L13864_subsets_in_moving_intervals/_index|L13864 (2) and (3)]]
give the short minimum, short mean, local uniform
limit and fixed-width short minimum.

## How to verify

Check the last parity and both ends of (1). At the
upper endpoint $R^n$ bound losses from escaping
inputs. For the long mean, check the multiplicity
on each cycle, the intervals clipped at either end
and the weight of the omitted basins with the date
cutoff in place. Check uniformity in the first index
of each block in (6).

## Roadmap

- [x] Separate escape from other cycles by the two minima and means.
- [x] Give an integer test without minimization.
- [ ] Independent adversarial verification for tier 1.
- [ ] Decide whether $Q_k=o(k)$ on a subsequence.
