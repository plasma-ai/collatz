---
name: theory/models_computation/tao_power_rate/L13851_precision_at_distinct_displacements
desc: |
  Along odd returns, charge simultaneous divisibility
  at any fixed finite set of primes to rises in log
  height. For distinct nonzero integers a corresponding
  bound uses the gaps between them and zero.
tags: []
sources: []
id: L13851
statement: |
  Use odd returns S of shortcut T. Write x_i=S^i z,
  A_i=sum of the first i gaps v_2(3x+1), and
  H_i=log_2(x_i+1). Let N tend to infinity with
  n,H_0=O(N) and z positive odd, possibly varying.
  Take a bounded nonempty list of dates i in [0,n]
  in increasing order, allowing ties. At each entry
  choose integers c_i>0,d_i with log_2(c_i+|d_i|)=o(N).
  Assume the numbers 2^A_i 3^(-i)(x_i-d_i/c_i)
  are nonzero and pairwise distinct. Assume the
  finite-place rational Subspace Theorem. For any fixed
  finite set P of primes put B(w)=sum_{p in P} v_p(w) log_2 p
  on nonzero integers. Then sum_i B(c_i x_i-d_i) is at most
  H_first + sum_(i,j successive) (H_j-min_[i,j] H) + o(N).
  More generally, for a bounded number of distinct nonzero
  integers E_i of size 2^O(N), sum_i B(E_i) is at most
  the sum of log_2 of the edge lengths of any spanning
  tree on these integers and zero, plus o(N).
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-13T19:38:51Z
updated: 2026-12-13T20:42:24Z
---

# theory/models_computation/tao_power_rate/L13851_precision_at_distinct_displacements

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13851_precision_at_distinct_displacements/_proof|_proof]]: The Subspace Theorem bounds the weights on each
rational subspace. Successive kernels separate
classes of real differences without dropping any
prime divisibility. A path through the displaced
integers gives the height bound.

***

**Both primes count at once.** A factor of two in one
comparison and a factor of three in another use the
same bound. Other fixed primes may be included.

## Statement

Assume the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
Use binary logarithms. Fix a finite set of primes
$\mathcal P$ and put
$
        B(w)=\sum_{p\in\mathcal P}(\log p)v_p(w)
                        \quad(0\ne w\in\mathbb Z).
$
For odd positive $z$ put
$$
 x_0=z,\quad g_i=v_2(3x_i+1),\quad
 x_{i+1}=(3x_i+1)/2^{g_i},\quad
 A_i=\sum_{h<i}g_h,\quad H_i=\log(x_i+1).
$$
As $N\to\infty$ allow $z,n$ to vary with $n,H_0=O(N)$.
Take a nonempty ordered list $I$ of bounded length
of dates $0\le i\le n$ in nondecreasing order. At
each entry choose integers $c_i>0,d_i$ with
$\log(c_i+|d_i|)=o(N)$. Labels at a repeated date
can be different. Require the displacements
$$
                  2^{A_i}3^{-i}(x_i-d_i/c_i)
$$
to be nonzero and pairwise distinct. Then
$$
 \boxed{\displaystyle
             \sum_{i\in I}B(c_ix_i-d_i)\le R(I)+o(N),}
$$
where
$$
 R(I)=H_{\min I}+
      \sum_{i,j\ {\rm successive\ in}\ I}
            \left(H_j-\min_{i\le h\le j}H_h\right).
$$
In particular $R(I)\le H_0+(\log 3-1)n$. This follows
by inserting dates, which never decreases $R$, and
using $x_{i+1}+1\le3(x_i+1)/2$.

Equality of two displacements says exactly that the
affine maps of the intervening gaps send one rational
label to the next. This exception is necessary. For
$z=2^{n+1}-1$ we have $x_i+1=2^{n+1-i}3^i$ through
date $n$. With label $-1$ throughout, all displacements
coincide. Take $N=n$, $c_i=1,d_i=-1$ and
$\mathcal P=\{3\}$. Taking dates $n-1,n$ would charge
$(2n-1)\log 3$ bits against $R(I)=1+n\log 3$ bits.

## Integer gaps

Let $E_1,\ldots,E_m$ be distinct nonzero integers
with $m$ bounded and $\log|E_i|=O(N)$. Put $E_0=0$.
For any spanning tree $\mathcal T$ on these entries,
$
    \boxed{\displaystyle
    \sum_{i=1}^m B(E_i)
         \le \sum_{ij\in\mathcal T}\log|E_i-E_j|+o(N).}
$
In particular take consecutive gaps in the sorted
list including zero. For odd returns use the order
of the dates instead.

## Comparison

[[theory/models_computation/tao_power_rate/L13849_gap_differences_at_a_first_meeting/_index|L13849]]
uses two integer paths with a bounded number of changes.
Here the comparisons use one path, even against moving
rational numbers. A bound on integer gaps permits
summing the contributions at every fixed prime in
the list. The comparison covers prime divisors,
gaps, displacements and odd returns in the ledger,
theory, research and library.

## Standing

Proved, tier 0, recorded by Plasma AI.
The errors are ineffective. The list length must stay
bounded and the set of primes must be fixed.

## How to verify

Check the Subspace Theorem separately on each fixed
rational space. In the argument on coordinate vectors,
check how the successive kernels preserve the real
weight and how their last intersection splits across
the classes. For the orbit calculation normalize each
difference by the later height.

## Roadmap

- [x] Bound the sum at all the chosen primes together.
- [ ] Independent adversarial verification for tier 1.
