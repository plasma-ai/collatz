---
name: research/g2_original_source_carry/ancestor_floor
title: Joining ancestors and the exact one-block floor
desc: All even exponents can be tested at a fixed clock, but unbounded inverse-word complexity remains part of the global minimum.
tags: []
sources: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:40:00Z
---

# Joining ancestors and the exact one-block floor

***

The results and computations here are author-recorded, tier 0.
Let $n$ be a hypothetical $J_9$ minimum in the divergent H2 set.
Every ordinary positive integer joining its future must have price
at least $J_9(n)$. A finite forward floor is only one part of this
condition. A cheaper joining ancestor would be a valid original
source even if it lies in the same orbit basin.

[[theory/g2_divergence/L4683_one_block_ancestor_floor/_index|The complete one-block predecessor test]]
removes any a priori bound on the even exponent. For a target $x$
and price ceiling $B=J_9(n)$, put $L=\lceil\log_2B\rceil$.
An ancestor following $k\ge1$ odd steps and then $e\ge1$ even
steps has

$$
u=\frac{2^k(2^ex+1)}{3^k}-1,\qquad
k<L,\qquad 2^ex\le3^L-2
$$

if it is cheaper. For each $k$, test only the least positive solution
to $2^ex\equiv-1\pmod{3^k}$, lifted exactly between periods
$2\cdot3^{k-1}$. The least positive representatives are nondecreasing.
The case $e=0$ tests the largest allowed $k=v_3(x+1)$. If $3\mid x$,
there is no positive odd block at any exponent.

The algorithm agrees with literal exhaustive exponent search for every
$3\le n\le149$, $1\le x\le99$. It then gives the following complete
one-block checks on the retained positive fixtures. Each horizon includes
all clocks from zero through the displayed endpoint.

| Fixture | Horizon | Candidate checks | Largest tested least positive e | Cheaper ancestors |
| --- | --- | --- | --- | --- |
| Six-burst original | 785 | 8547 | 27378 | 0 |
| Raised margin, ternary class 0 | 962 | 10547 | 32376 | 0 |
| Raised margin, ternary class 1 | 962 | 10551 | 32376 | 0 |
| Preload R=1, ternary class 0 | 4953 | 61091 | 168734 | 0 |
| Preload R=1, ternary class 1 | 4953 | 61099 | 168734 | 0 |

These 151835 candidates certify the one-block floor on the stated
finite horizons. They do not certify all ancestors, all clocks, or
an infinite orbit.

A separate deterministic inverse beam used at most twelve odd blocks,
even exponents $0$ through $24$, and width 500 after ordering by price.
At clocks $1,36,632,785$ of the six-burst original it visited respectively
$83403,85187,84525,83939$ distinct states and found no cheaper ancestor.
This is explicitly a pruned search; even its bounded-depth inverse tree
was not exhausted.

The bounded-block limitation is mathematical. For $z=x+1$, one odd
run has length at most $\log_2z$, and $3^5<2^8$ gives
$z_{\rm end}^5\le z_{\rm start}^8$. Even steps decrease $z$.
Through at most $r$ odd runs,

$$
z_{\rm end}^{5^r}\le z_{\rm start}^{8^r}.
$$

For a paid original $z_{\rm start}<B$. Therefore every fixed-$r$
test eventually passes automatically along a divergent input. This
does not make the full ancestor floor vacuous; it identifies the need
for unbounded inverse-word complexity if common futures are the supplier.

The exact missing implication is from the whole ancestor floor to a
usable bound on the coupled center surplus or to a cheaper original
with a genuine common future. Neither a bounded beam nor forward
height alone supplies it. All inputs, test domains and checks are in
[[theory/g2_divergence/L4680_original_center_transport/evidence/_index|the retained evidence]].
