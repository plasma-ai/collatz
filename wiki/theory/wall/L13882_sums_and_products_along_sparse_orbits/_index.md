---
name: theory/wall/L13882_sums_and_products_along_sparse_orbits
desc: |
  A geometric subsequence gives many distinct sums when few
  inputs are even. Averaging the lengths of the geometric
  pieces bounds the number of products.
tags: []
sources: []
id: L13882
statement: |
  Use the positive shortcut T. For n,N>=1 let A be the set of
  T^i(n)+1 for 0<=i<N. Let E count even inputs before N and e
  before N-1, and put r=e+1. For integers k>=1 let kA and A^(k)
  denote sums and products of k elements with repetition.
  Then |kA|>=binom(N-3e-2(k-1),k) with value zero if N-3e-2(k-1)<k,
  even for sums of k distinct values. Also
  |A^(k)|<=binom(r+k-1,k)(1+k(N-r)/r).
  If k(E+k)=o(N), the counts of sums with and without repetition
  are both asymptotic to binom(N,k). A fixed sum has at most
  r^(k-1) times the product of 1+floor(log_(3/2) j) for 2<=j<=k
  multiset representations. For integers k>=2, m>=0 and real
  c>=(12k)^k, if (E+1)^k k c<N^(k-1-1/(m+1)), then |kA|>=N^k/c.
  [map: shortcut]
status: proved
tier: 0
depends_on: []
created: 2026-12-15T06:10:48Z
updated: 2026-12-15T06:11:13Z
---

# theory/wall/L13882_sums_and_products_along_sparse_orbits

[[theory/wall/_index|..]]

[[theory/wall/L13882_sums_and_products_along_sparse_orbits/_proof|_proof]]: Retain a list growing by at least three halves. Space
the chosen ranks by three so that the largest unmatched
summand dominates. Average over products of the runs.

***

**When few inputs are even, an elementary count produces asymptotically as many distinct sums as choices of positions.**

## Statement

Let $T$ halve even positive integers and send odd $x$ to $(3x+1)/2$. For $n,N\ge1$ put $y_i=T^i(n)+1$, $A=\{y_i:0\le i<N\}$ and $E_j=\#\{0\le i<j:T^i(n)\text{ is even}\}$. Write $E=E_N$, $e=E_{N-1}$ and $r=e+1$. Let $kA$ and $A^{(k)}$ denote the sets of sums and products of $k$ elements of $A$, allowing repetition. The orbit itself may repeat.

For every integer $k\ge1$,
$$
 |kA|\ge \binom{N-3e-2(k-1)}k,\qquad
 |A^{(k)}|\le \binom{r+k-1}k\left(1+\frac{k(N-r)}r\right).
$$
The binomial lower bound is zero when the upper entry is below $k$. It holds even for sums of $k$ distinct values. If $k(E+k)=o(N)$, the number of distinct such sums and $|kA|$ are both asymptotic to $\binom Nk$. In particular for fixed $k\ge2$ and $E=o(N)$ the number of sums is asymptotic to $N^k/k!$, while the number of products is $O_k(N(E+1)^{k-1})=o(N^k)$.

For $k\ge2$, $m\ge0$ integral and any $c\ge(12k)^k$, the following implication holds without a sum-product hypothesis.
$$
 (E+1)^k k c<N^{k-1-1/(m+1)}
 \quad\Longrightarrow\quad
 |kA|\ge\frac{(N/2)^k}{k!}\ge\frac{N^k}{c}
 \ge\frac{N^{k-1/(m+1)}}{c}.
$$

For any prescribed sum the number of unordered representations by
$k$ values, with repetition allowed, is at most
$$
 r^{k-1}\prod_{j=2}^k(1+\lfloor\log_{3/2}j\rfloor).
$$

## What it says

The estimates use the positions of even inputs. They allow repeated iterates and require no hypothesis that the segment begins at a local minimum.

## What it does not give

The sumset bound does not imply separation modulo a prescribed integer, a linear lower bound on the number of even steps, or the collision span estimate in L13689(a2).

## What was on file and what is new

The geometric decomposition occurs in
[[theory/wall/L13689_erdos_szemeredi_orbit_sumset_and_barriers/_proof|Section 1.1 of the proof of L13689]].
There the sumset conclusion in part (a1) uses
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13654_erdos_szemeredi/_index|the many-term sum-product bound in L13654]].
Here the ranks alone prove that conclusion. The constant in part (a1)
is obtained by nine iterations of $x\mapsto2^x$ starting at
$10^9k^4(m+1)^2+2$, so it exceeds $(12k)^k$. The product estimate
uses the average of the lengths in the composition count.

## Standing

Tier 0, author-recorded. Both estimates are elementary. The cited results are comparisons and do not enter the proof.

## How to verify

Check the charge of at most three skipped positions per even departure in the [[theory/wall/L13882_sums_and_products_along_sparse_orbits/_proof|proof]]. After cancellation the opposing sum is at most $18/19$ of the largest remaining summand. For products, sum the possible exponent intervals over the weak compositions.

## Roadmap

The stated counts are complete. Controlling the span of nondegenerate collisions is a separate question.
