---
name: theory/g2_divergence/L14380_collisions_for_edited_rotations
desc: |
  At all large widths the block collision test at 9/8 passes
  for every rotation of a binary period in a fixed number of
  rows with boundedly many changes of column sums. Almost a
  full initial row may be edited. Every collision passes for
  a primitive base.
  The result assumes the rational Subspace Theorem and gives
  no effective threshold.
tags: []
sources: []
id: L14380
statement: |
  Assume the finite-place rational Subspace Theorem at
  infinity, 2 and 3. Fix integers t>=1, C>=0 and real
  0<epsilon<1. Put k=tL for integers L tending to infinity.
  Write a binary base of length k in t consecutive rows of
  length L. Suppose the column sums change at most C times
  cyclically. Repeat any cyclic rotation of the base to
  length 2k-1. Obtain w by flipping any subset of positions
  0 through min(k-2,floor((1-epsilon)L)), indexed from zero.
  Set d to the last flipped position, or -1 if none.
  For 0<=j<k put A_j=sum_(0<=i<k) 9^(k-1-i) 8^i w_(i+j).
  A collision is a nonzero integer vector c of length k
  with abs(c_j)<=8 and sum_j c_j A_j divisible by 9^k-8^k.
  Put J=sum_j c_j 8^(k-1-j) 9^j and H=sum_j abs(c_j).
  A collision passes if abs(J)>=9H and is active if some
  c_j with j<=d is nonzero. For some eta>0 and all large
  L, uniformly in the base, rotation and edits, every
  active collision and at least one collision overall have
  abs(J)>=exp(eta L), hence pass. If the least cyclic period
  of the base is k or its column sums are nonconstant, every
  collision has abs(J)>72k for all large L.
  The active and existence bounds also hold allowing the
  sums to vary freely in a fixed number of cyclic column
  intervals, counting only changes between adjacent columns
  outside the intervals, if their total length is at most
  any prescribed o(L) bound, or for t>=2 at most delta L
  with fixed 0<=delta<epsilon/(t+1). Constants and thresholds
  may depend on the fixed parameters and length bound.
  For all sufficiently large L in each family, no integer
  M strictly between (64/9)^k/72+1 and 8^(2k)/(64(9^k-8^k))
  gives w as the list of M_i mod 8 for 0<=i<2k-1 where
  M_0=M and M_(i+1)=M_i+floor(M_i/8).
  [map: integer iteration M -> M + floor(M/8)]
status: proved
tier: 0
depends_on: [L13773]
created: 2026-12-23T00:43:09Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/L14380_collisions_for_edited_rotations

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14380_collisions_for_edited_rotations/_proof|_proof]]: Reduce modulo the determinant for one row and expand the
resulting quotient at two and three. Fixed linear forms
exclude small active moments. For an untouched suffix use
the full determinant and represent signed moments directly.

***

**A fixed number of rows with few changes in the column sums
gives a passing collision at every rotation, even after edits
covering nearly the first row.**

## Statement

Assume the finite-place rational Subspace Theorem at
$\infty,2,3$. Fix integers $t\ge1$, $C\ge0$ and a real
$0<\epsilon<1$. Put $k=tL$. Write a binary base of length
$k$ in $t$ consecutive rows of length $L$. Require at most
$C$ changes between successive column sums, including the
last and first. Entries within each column are arbitrary.

Rotate the base by any number of positions and repeat it to
length $2k-1$. Flip any subset of the positions
$$
           0\le i\le\min\{k-2,\lfloor(1-\epsilon)L\rfloor\}
$$
to obtain $w$. Let $d$ be the last edit, or $-1$ if there
are none. Write
$$
 D_m=9^m-8^m,\qquad A_j=\sum_{i=0}^{k-1}9^{k-1-i}8^i w_{i+j}
                  \quad(0\le j<k).
$$
A collision is a nonzero integer vector $c$ of length $k$ with
$|c_j|\le8$ and $D_k\mid\sum_{j<k}c_jA_j$. Put
$$
 J=\sum_{j=0}^{k-1}8^{k-1-j}9^j c_j,\qquad H=\sum_{j=0}^{k-1}|c_j|.
$$
The collision passes if $|J|\ge9H$. Call it active if some
$c_j\ne0$ with $j\le d$.

For some $\eta>0$ and all sufficiently large $L$, uniformly
over the bases, rotations and edits, **every active collision
and at least one collision overall** satisfy
$$
                         |J|\ge\exp(\eta L)>72k\ge9H.           \tag{1}
$$
If the base has least cyclic period $k$ or the column sums
are nonconstant, **every collision** has $|J|>72k$ eventually.

**Exceptional intervals.** One may allow arbitrary column sums
inside a fixed number of cyclic intervals, counting only changes
between consecutive columns both outside. The conclusion (1)
still holds for any prescribed bound $o(L)$ on their total
length. For $t\ge2$ it also holds for total length at most
$\delta L$ with fixed $0\le\delta<\epsilon/(t+1)$. The rate
and starting length may depend on the fixed parameters and the
bound on exceptional lengths.

## What it says

By L13773 (b), for every sufficiently large $L$ in each family
no integer
$$
         \frac{(64/9)^k}{72}+1<M<\frac{8^{2k}}{64(9^k-8^k)}
$$
can give $w$ as the first $2k-1$ residues modulo eight of
$M_0=M$, $M_{i+1}=M_i+\lfloor M_i/8\rfloor$.

For $t=3$ and $L\ge2$, take one prescribed empty column and
all other columns of weight two. This gives $3^{L-1}$ bases.
Any period must fix the empty column modulo $L$. Neither
nontrivial cyclic shift of the three rows preserves a column
of weight two. Thus every base in this example has least
period $k$.

## What it does not give

For an unedited zero word every nonzero vector in the box
is a collision, and one can have $J=1$. The existence claim
therefore needs the distinction between some and every.
The exceptional interval conclusion concerns active collisions
and existence. The proof gives neither an effective starting
length nor a bound uniform in a growing number of rows.

## What was on file and what is new

[[theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/_index|L13773]]
gives the collision test and proves it for every binary word
at widths three through six. The
[[research/kills_and_linear_floor/common_wall|discussion of block collisions in Section 18]]
reports further finite computations.
[[theory/g2_divergence/L13776_descent_for_words_with_a_copied_stretch/_index|L13776]]
bounds when an integer can follow blocks with copied stretches.
Here the congruence itself gives a large moment at unbounded
widths for the indicated structured words, without assuming
any integer follows them.

**The search behind "new".** A search on 2026-12-23 of the ledger,
theory, research and library pages covered L13773, passing
collisions, $9^k-8^k$, column counts and edited periods.
The comparison concerns the results above. No outside
literature search was made.

## Standing

Recorded at tier 0. The statement and argument come from
working notes on edited binary periods and two expansions of
a quotient. Two Astra readers independent of the writers
and the card author checked the working argument, including
the range of exceptional intervals. The card author derived
the projection, both estimates at finite places, the reduction
to a fixed subspace and the construction on the untouched
suffix. The imported theorem and the integer exclusion below
are used as stated. No independent verification record is filed.

**Dependency roles.** The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
forces a fixed linear dependence for active collisions.
The forms at $\infty,2,3$ have fixed dimension on a subsequence.
The library records claims checked for the statement on printed
page 741 and imports the theorem without a proof check.
[[theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/_index|L13773 (a) and (b)]]
at tier 0 supply the collision convention, the elementary
existence step repeated here and the implication for integer
followers.

## How to verify

In the [proof](_proof.md), check the edit numerator at its
first nonzero coefficient and last flipped bit. Keep the full
modulus for collisions ignoring the edits. For active ones
check the product after selecting independent coordinates,
then compare both extreme exponents when $t=1$. Check the
suffix construction with signed digits, including negative
remainders.

## Roadmap

To apply the universal criterion of L13773 to
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960 on the two shortcut blocks]],
one needs a passing collision for every binary word of length
$2k-1$ at unboundedly many widths $k$. The column restriction
leaves that step unresolved.
