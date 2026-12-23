---
name: theory/g2_divergence/L14435_rank_at_separated_digit_offsets
desc: |
  At every sufficiently late date in M -> M + floor(M/8) from
  fixed M_0 >= 8, the offsets supporting short integer relations
  on the digit samples fit in 24k consecutive positions out of
  34k+1. Each remaining matrix has rank 20k - O(log k). This
  restriction does not exclude infinite binary digit sequences.
tags: []
sources: []
id: L14435
statement: |
  Use binary logarithms. From an integer M_0 put e_i = M_i mod 8 in
  {0,...,7} and M_(i+1) = M_i + floor(M_i/8). For an integer t >= 1 put
  k = max(16,ceil(2 log(4(t+1)))), d = ceil(t/(5k)),
  m = 60k, a = 6k, n = 20k and L = t + 19dm. Assume M_0 >= 8, or
  M_0 >= 2 with e_i in {0,1} for all 0 <= i < L. For integer 0 <= p <= 34k
  let R_p have entries e_(u+j+s) - e_(u+j) with u = t + im + p,
  rows (i,s) for 0 <= i < 19d, 1 <= s < a, and columns 0 <= j < n.
  Call a nonzero integer null vector of R_p of l1 norm at most
  2^(2k) a short relation at p.
  (1) If two offsets at distance at least 24k each admit a short
  relation, possibly different at the two offsets, then
  log M_0 >= 19t/100 - 17k/2.
  (2) If log M_0 < 19t/100 - 17k/2, all offsets with short relations
  lie in an interval of 24k consecutive integers. At least 10k+1
  offsets have no short relation. Each offset without one has
  rational rank at least n(2k - log n)/(2k + 3) > n - 10 log(8n).
  The height hypothesis in (2) holds at every sufficiently large
  t for each fixed M_0 >= 8, including every fixed M_0 >= 2 whose
  digits stay binary forever. For independent fair bits in place of
  the digits, almost surely all the matrices have full column rank
  for every sufficiently large t.
  [map: M -> M + floor(M/8) on the integers]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T03:06:49Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14435_rank_at_separated_digit_offsets

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14435_rank_at_separated_digit_offsets/_proof|_proof]]: Divide out any factor 8X-9 while keeping each block relation.
The resulting integer observations have a common growth factor.
Separate their leading coefficients by powers of two, count
sums across both offsets and bound the rank by counting images.

***

**Two short integer relations at sufficiently separated offsets
force an exponential lower bound on the starting integer.**

## Statement

Use $\log=\log_2$. Read the last octal digit at each step of
$$
 M_{i+1}=M_i+\lfloor M_i/8\rfloor=\frac{9M_i-e_i}{8},
 \qquad e_i=M_i\bmod 8\in\{0,\ldots,7\}.
$$
For an integer $t\ge1$ set
$$
 k=\max\{16,\lceil2\log(4(t+1))\rceil\},\qquad
 d=\lceil t/(5k)\rceil,\qquad m=60k,\quad a=6k,\quad n=20k .
$$
Take $19d$ consecutive blocks of $m$ digits beginning at $t$.
Write $L=t+19dm$. Take any integer $M_0\ge8$, or an integer
$M_0\ge2$ with $e_i\in\{0,1\}$ for every $0\le i<L$.

For each integer $0\le p\le34k$ form a matrix $R_p$ with rows
$(i,s)$, $0\le i<19d$, $1\le s<a$, and columns $0\le j<n$.
Its entries are
$$
 R_p[(i,s),j]=e_{u+j+s}-e_{u+j},\qquad u=t+im+p .
$$
Call a nonzero vector $f\in\mathbb Z^n$ a short relation at $p$ if
$R_pf=0$ and $\sum_j |f_j|\le 2^{2k}$.

**(1)** If two offsets $p,p'$ with $|p-p'|\ge24k$ both admit
short relations, then
$$
 \log M_0\ge \frac{19}{100}t-\frac{17}{2}k .
$$
The two vectors can differ. At each offset the same vector must
work in all $19d$ blocks.

**(2)** If $\log M_0<19t/100-17k/2$, all offsets admitting short
relations lie in an interval of $24k$ consecutive integers.
At least $10k+1$ offsets have no short relation. Every offset
without one satisfies
$$
 \operatorname{rank}_{\mathbb Q}R_p
 \ge n\,\frac{2k-\log n}{2k+3}>n-10\log(8n).
$$
For each fixed $M_0\ge8$ this holds at every sufficiently late
$t$. It applies in particular to any fixed $M_0\ge2$ whose digits
are binary forever. The interval can change with $t$.

For comparison, replace the digits by independent fair bits.
Almost surely all $34k+1$ matrices have full column rank over
$\mathbb Q$ at every sufficiently late date.

## What it says

At offset $p$ the relation makes $\sum_j f_j e_{u+j+s}$ constant
for $0\le s<a$ inside each block. The constant can change between
blocks. This output has length $6k$, one tenth of a block. The input
digits used by the matrix span $n+a-1=26k-1$ positions per block.
At $0,27k$ the two input intervals are disjoint. At the smaller
separation $24k$ they overlap. In particular, (2) guarantees the
rank bound at one or both of $0,27k$.

For example, the vector with entries $1,-1$ at columns $0,a$ and
zeros elsewhere asks that two adjacent strings of length $a$
have constant difference. A square, where the two strings agree,
suffices. Imposing squares at $0,27k$ leaves $m-2a=48k$
freely chosen binary digits per block. More generally, each relation
gives integer observations close to a geometric progression. The
powers of two in their leading coefficients separate the two
progressions, so one can count sums using both.

## What it does not give

For the shortcut map $T(2b)=b$, $T(2b+1)=3b+2$, a positive
trajectory with successive parity blocks $110$ or $101$ would
give a binary digit sequence here. The
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|exclusion of such a trajectory in L9960]]
does not follow. There is no argument here forcing both relations
at arbitrarily late dates on one such trajectory.

Independent fair bits satisfy the rank requirement almost surely.
Every finite binary word can occur from a positive
integer chosen for that word. Neither assertion supplies a fixed
integer for the infinite sequence.

## What was on file and what is new

[[theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/_index|L13773]]
gives the change of variable $M=(x+7)/2$ at three-step boundaries.
In the binary filter arguments,
[[theory/models_computation/L11858_paid_native_filter_certificate/_index|L11858]]
compares two equal filtered words,
[[theory/models_computation/L11873_overlap_native_filter_family/_index|L11873]]
requires full rank of shifted coefficient rows, and
[[theory/models_computation/L13111_source_selected_informative_kernel/_index|L13111]]
finds a small relation on one initial window.
[[theory/models_computation/L11903_cheap_informative_filter_reduction/_index|L11903]]
removes the factor $8X-9$ for one binary difference matrix.
Here division keeps the output constant within every block,
even for octal digits.

[[theory/g2_divergence/L13775_packing_of_sums_of_states_of_a_low_follower/_index|L13775 (a)]]
counts sums on a single recurrence.
[[theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/_index|L13753 (a2)]]
treats a common suffix.
[[theory/g2_divergence/L13776_descent_for_words_with_a_copied_stretch/_index|L13776 (b)]]
gets a positive exponential rate for one periodic stretch when
its copied fraction exceeds $\log_9(81/64)>1/10$. Each square
above copies only $1/10$ of its block. The new count combines
two separately chosen relations without requiring either to
describe a literal copy.

[[theory/g2_divergence/L14368_even_counts_and_hankel_rank/_index|L14368]]
estimates the rank of a contiguous matrix of powers of three
formed from counts of even steps.
[[theory/g2_divergence/L14380_collisions_for_edited_rotations/_index|L14380]]
and [[theory/g2_divergence/L14381_collision_spread_on_edited_words/_index|L14381]]
analyze collisions for edits to a repeated binary base. Here the
blocks can vary throughout and the two relations may overlap.

**The search behind "new".** On 2026-12-23 the search covered the
ledger, research and theory pages and library cards. Terms included
“19d”, “27k”, “34k”, “8X-9”, “copied fraction”, “copied stretch”
and “paired digit”. The comparison concerns the results above.
There was no outside literature search.

## Standing

Proved, tier 0. The two-sample argument comes from working notes
on the digit recurrence at $9/8$. Two Astra readers examined
those notes separately. An additional reading extended the
separation estimate to the full offset range, and a second reader
checked that extension separately from this writeup. No independence
from the original writer is assumed. The card's
author derived the full argument, including the uniform offset
count, binary correspondence and fair-bit comparison. No
verification record is filed.

**Dependency roles.** The proof is elementary and self-contained.
The earlier cards were read for comparison only.

## How to verify

In the [[theory/g2_divergence/L14435_rank_at_separated_digit_offsets/_proof|proof of both bounds]],
check that division retains all blocks and that the least gap
between valuations still exceeds $6k$ at separation $24k$.
Check both the last column and the last shift. Their combined
shift uses block $19d-1$. The proof gives the integer comparisons
for all constants. No numerical search is required.

## Roadmap

Both bounds are proved. The
[[research/kills_and_linear_floor/critical_rate_tie|comparison of counts at the growth rate of $9/8$]]
explains the difficulty of distinguishing binary from octal
orbits. For L9960 a further argument would have to use the
fixed starting integer to exclude the remaining binary words.
