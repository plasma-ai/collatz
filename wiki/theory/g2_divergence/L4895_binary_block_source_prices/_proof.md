---
name: theory/g2_divergence/L4895_binary_block_source_prices/_proof
title: "Block prices, periodic exclusion and bounded-lag descent"
desc: "Nested cylinder minima exactly encode the ordinary-source obstruction; periodic addresses have a negative rational source."
tags: []
sources: []
created: 2026-10-28T14:20:00Z
updated: 2026-12-09T08:21:53Z
---

# Block prices, periodic exclusion and bounded-lag descent

***

**Verification record.** Author-recorded at the stated scope of
[[theory/g2_divergence/L4895_binary_block_source_prices/_index|L4895]].
The exact finite enumeration checks the displayed block and cylinder
arithmetic. No independent review or GE_bin exclusion is claimed.

## Block maps and depth

Iterating T(x)=x/2 for even x and T(x)=(3x+1)/2 for odd x gives

    M0=1101110: T^7(x)=(243x+287)/128,
    M1=1110110: T^7(x)=(243x+251)/128.             (1)

The unique source residues are respectively 91 and 39 modulo 128.
Both maps have multiplier 243/128>1 and positive additive term. Any
positive ordinary realization of infinitely many blocks therefore has
block endpoints tending to infinity. Every intervening iterate is at
least its block's starting value divided by 128, so the full orbit diverges.

Each block ends in zero, preventing odd runs from crossing block boundaries.
All odd runs have length at most three, and each block has one run of
length three. For d(t)=v2(T^t x+1) and D(t)=sup_(u>=0)(3d(t+u)-2u),
one has D<=9. At the start of each three-one run, D=3d=9: there are
cofinally many present-dominated bounded-depth times. Thus a hypothetical
source would belong to the L528 counterexample class, but its existence
has not been proved.

## Whole original prefixes and least representatives

For an address sigma of k blocks, compose (1) to get

    T^(7k)(x)=(243^k x+B_sigma)/2^(7k),
    B_empty=0, B_(sigma i)=243B_sigma+2^(7k)B_i.   (2)

A finite parity word has a unique binary residue cylinder: induction on
its length determines the next original bit since the odd multiplier is
invertible modulo two. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Therefore the cylinder in (2) has least positive
representative

    r_sigma=(-B_sigma)*(243^k)^(-1) mod 2^(7k).   (3)

For k>=1 this residue is nonzero because both words begin with an odd
step. The inverse in (3) exists because 243 is odd. Every extension retains
the previous cylinder and hence

    r_(sigma i)=r_sigma+2^(7k)j_(sigma,i),
    j_(sigma,i) in {0,...,127}.                  (4)

Let m_k=min_(|sigma|=k)r_sigma. Equation (4) makes m_k nondecreasing.
If an ordinary positive x realizes an infinite address, x>=m_k for every
k. Conversely, if m_k is bounded, its nondecreasing integer values
eventually stabilize to m. For each sufficiently large k, m itself is
the least representative of some allowed k-block cylinder. The actual
deterministic parity prefix of m is therefore allowed at every length.
It gives one infinite address, with no varying-source compactness argument.
Consequently

    GE_bin holds if and only if m_k tends to infinity.           (5)

Equivalently, the least representatives along every infinite address
must be unbounded; bounded nested representatives stabilize to one
ordinary source. This is the original-price obligation itself.

## Eventually periodic addresses

For an address of period p blocks, one period has affine map
(243^p x+B)/128^p with B>0. Its unique fixed point is

    x*=-B/(243^p-128^p)<0.                       (6)

The denominator is odd, so x* is 2-adically integral. If x_0 realizes
the infinitely repeated parity word, let x_j be its period endpoints.
Then

    x_j-x*=(243^p/128^p)^j(x_0-x*).

Since both terms on the left are 2-adically integral,
v2(x_0-x*)>=7pj for every j; hence x_0=x*. No positive ordinary
source can have that periodic address. An eventually periodic address
would yield a positive ordinary tail with a periodic address and is
excluded as well. Positivity of B is the sign-sensitive step.
Aperiodic addresses are not excluded by this calculation.

## A broader bounded-depth descent

For an ordinary odd n>=3 take h=(n-1)/2 and the usual X,Y pair.
Suppose all sufficiently late input odd runs have length at most R
and eventually |a|<=K. Within any sufficiently late Y-odd run the
lag decreases by one at each X-even step and is otherwise constant.
There are therefore at most 2K such steps, separating at most 2K+1
X-odd stretches of length at most R. Thus

    d_Y <= (2K+1)R+2K.                          (7)

L4873's bounded-lag argument transfers ordinary divergence from
n to h. Under these hypotheses h<n is another divergent source with
eventually bounded odd runs. If the class of all such sources is
nonempty, its least member is odd (an even member descends immediately)
and is at least three. Formula (7) excludes eventually bounded lag for
that least member, without any defect assumption or conditional phase
consumer. Its half-source lag must be unbounded.

This reduction uses the broader class; its least member need not retain
the binary-block language. Recurrent unbounded lag and either lag escape
remain open. Neither (7) nor the fast homogeneous growth of the block
maps closes those cases.

## Exact finite first test and controls

The evidence enumerates all 2^k cylinders at each level through k=14,
32766 in total, and directly replays the full minimizing parity word
on its least ordinary source. The first five minima are

    39, 4699, 244391, 16339547, 9634151591.

At k=14 the minimum is 59718906902231428199135911, with address
10011100011110. The exact full table is retained. None of these finite
values implies (5).

For 3x-1 the additive block constants change sign, and the fixed-point
sign argument in (6) no longer excludes positive cycles. The scalar
expansion of (1) is likewise not a convergence theorem for 5x+1; changing
the multiplier preserves formal cylinder arithmetic without supplying an
aperiodic ordinary-source exclusion. The integrality used in (5) is
eventual stabilization of least positive integers, not 2-adic compactness.
