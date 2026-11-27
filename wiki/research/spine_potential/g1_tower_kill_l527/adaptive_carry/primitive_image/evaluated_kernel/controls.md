---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/controls
desc: "Cycle grouping and positive analytic source pins separate valuation geometry from orbit arithmetic."
tags: []
sources: []
created: 2026-10-27T21:00:00Z
updated: 2026-10-27T21:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/controls

***

**Standing.** Author-recorded controls. None is an H1 counterexample.

## Complete grouping does not by itself add source arithmetic

The dyadic convex-frontier argument depends only on the valuations
v2(f_j)=e_j and their strict convexity. It extends to arbitrary odd
units in the moments. This makes complete nonlocal grouping a possible
way to recover convex valuations from irregular tapes. Its first test
also shows the missing condition exactly.

Group the genuine bank-one plus-map cycle's convergent two-adic series

    sum_(k>=0) (4/3)^k = -3

into the complete intervals
j(j+1)/2 <= k < (j+1)(j+2)/2. At z=2 the grouped coefficients are

    f_j=2^(j^2)(4^(j+1)-3^(j+1))/3^(j(j+3)/2).

They are positive rationals, have v2(f_j)=j^2 (strictly convex), and
F(2)=-3 exactly. There is no discarded term or restarted source.
The evaluated kernel has rank two and the proved convex dyadic
frontier, but retains the local zero (1,3), corresponding to the
actual positive original seed one. Checks at N=3,4,6,8,10,12 retain
that zero and verify the exact frontier.

Therefore convexifying the valuations by complete grouping is not a
root-aware height theorem. The grouped odd units and their correlation
with the source must also be controlled. This example does not satisfy
H1, and it does not refute a grouping theorem which also uses the
one-integer H1 hypothesis. It isolates precisely what that additional
argument would have to supply.

The P2 prime-to-six product does not extend to these grouped moments.
It also has a concrete multiplier control: for q=2/5 the 2 by 3
Hankel rectangle has an extra prime-to-ten divisor 3, while D_2=1.
Here q-1=-3/5 vanishes at the exceptional prime 3, so the two-residue
rank lemma fails. For q=2/3, q-1=-1/3 is a unit at every prime outside
2 and 3. The 3x-1 transport has the same q and retains its positive
cycle zero; its bounded depths still fail H1. The seed-seven identity
Delta(s)=9(s-7)/4096 is unchanged and its admissible root is not
discarded. No five-map or minus-map cofinal source-height theorem is
claimed.


## Positive analytic convergence

The complete cycle grouping is real-divergent, so real positivity and
convergence are a meaningful repair to test.
[[theory/g1_tower/L3225_analytic_convex_integer_pin/_index|L3225 gives an explicit positive analytic countermodel to that repair]]:

$$
f_j=(2/3)^{j^2}u_j,\quad u_j\in\mathbb Z_{>0},\
\gcd(u_j,6)=1,\quad
F(4/3)=2^{14}\text{ in }\mathbb R,\quad F(4/3)=-39\text{ in }\mathbb Q_2.
$$

Its real radius is at least $8/3$, and its original integer pin is
25. The proof supplies the infinite construction; the evidence checks
44 positive unit coefficients and six rank-two images at
$N=3,4,6,8,10,12$, including both local indices and exact frontiers.
It retains the original root 25 at every tested cut.

The moments have variable odd units. They are not the actual orbit
word or toll coefficients of 25 or an H1 orbit. The paired quadratic
odd-prime product is not asserted for them.
Thus the surviving possible repair must use the actual identities
of the coefficients, not only positivity, convergence and convex
valuations.

## Sign and multiplier transport

The algebraic projection and dyadic calculation transport to other
odd multipliers; they cannot alone prove a positive-three-map
exclusion. For constant depth and gap the exact source zeros are:

| Multiplier, sign | Depth, gap | Source | Primitive local form | Actual cycle |
| --- | --- | --- | --- | --- |
| $3,+1$ | $1,1$ | $-3$ | $(1,3)$ | $1,2$ |
| $3,-1$ | $2,1$ | $9$ | $(1,-9)$ | $5,7,10$ |
| $5,+1$ | $2,3$ | $-25/7$ | $(7,25)$ | $1,3,8,4,2$ |

For the minus map the source is reflected, so the local zero at the
plus-coordinate source $-5$ corresponds to the positive minus-map
cycle. For the five map retain the transformed state $y=3x+1$
and its filter $y\equiv1\pmod3$. The actual seed-seven affine
zero remains $\Delta(s)=9(s-7)/4096$.
These bounded-depth cycles fail H1. The exceptional-prime
calculation for multiplier five also identifies the failure of
the P2 residue-field rank proof. No all-orbit height assertion for
any control map is inferred.
