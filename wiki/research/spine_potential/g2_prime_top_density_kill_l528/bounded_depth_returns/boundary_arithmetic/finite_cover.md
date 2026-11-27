---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/finite_cover
title: A complete finite cover of boundary-family parameters
desc: Disjoint exact parameter cylinders and checked singleton exits cover all admissible a through 10^19, supplying the finite bridge in L1024.
tags: []
sources: []
created: 2026-10-25T02:11:14Z
updated: 2026-10-25T02:11:14Z
---

# A complete finite cover of boundary-family parameters

***

For `a>=6`, `a=1 mod 5`, put `Z_a=7(3^(3a+2)-1)/22`.
The finite assertion is

```text
Z_a in D and a<=10^19  implies  fut(Z_a)<4a,
D={z>=4:v_2(z) in {2,3}}.
```

The exit block is excluded from fut. This is an author-recorded
computational proof, required by the all-parameter three-run
consequence in
[[theory/g2_divergence/L1024_runwise_boundary_future_bound/_index|L1024]].
It is not a proof of the same assertion for every parameter with
arbitrary switching. The following reduction makes the finite
coverage exact and small enough to rerun.

## A disjoint tree of parameter cylinders

The elementary lifting proof in
[[theory/g2_divergence/L1023_dense_p5_boundary_family/_index|L1023]]
gives one parameter class, of period `5*2^(M-1)`, for each cylinder
`Z_a=r mod 2^M` with M>=3 and r divisible by four. Initial membership
in D is exactly the disjoint pair

```text
depth two:    a=16 mod 20,
depth three:  a=6 mod 40.
```

Indeed odd a gives odd Z_a. For even a,
`v_2(Z_a)=1+v_2(3a+2)`. Combining valuations two or three with
`a=1 mod 5` gives the two stated classes.

A node stores a complete future prefix with time T, odd count O,
carry E and exact terminal depth e in {2,3}. Its precision is
`M=T+e+1`; its least admissible parameter is a_0 and its period is
`P=5*2^(M-1)`. At a fixed ceiling A the population is zero if a_0>A,
and otherwise `1+floor((A-a_0)/P)`.

Completing the current depth-e block changes the affine data to

```text
T'=T+e+1,
O'=O+e,
E'=3^e E+2^(T+e).
```

The two possible continuing depths f in {2,3} give child residues

```text
M'=T'+f+1=M+f+1,
r'=(2^(T'+f)-E')*3^(-O') mod 2^M'.
```

They are disjoint subcylinders of the parent. Every member outside
these two children exits at exactly time T, because the block just
completed has its terminal anchor outside D. Checking T<4a_0 proves
the required inequality for all these exiting parameters at once.
No exit block is counted by this convention.

## Fast exact child refinement

Put delta=f+1, which is three or four. For integers 0<=j<2^delta,

```text
Z_(a_0+jP)=Z_(a_0)+j Delta  (mod 2^(M+delta)),
Delta=7*3^(3a_0+2)*(3^(3P)-1)/22,
v_2(Delta)=M.                                  (1)
```

Here `v_2(3^(3P)-1)=M+1`. In the binomial expansion of
`(3^(3P))^j`, every term of degree at least two, after division by
22, has valuation at least `2M+1>=M+delta`. This proves (1).
After dividing the required residue difference by 2^M, its slope
is odd modulo 2^delta. There is therefore a unique digit j solving
the child condition. The new least parameter is a_0+jP and the new
period is `P*2^delta`. A separate modular exponentiation checks
that each computed parameter actually has the stated residue.

Only residues of powers of three are computed. The checker never
constructs the integer Z_a when a is large.

## Terminal leaves and exhaustive accounting

An empty cylinder is discarded. If P>A, a nonempty cylinder has
only the parameter a_0. Its actual future is followed modulo a
sufficiently high power of two until an exit is observed. Precision
starts at 128 bits and may increase through 256,512,1024,4096.
If none yields an exit, the check fails; a precision limit never
counts as a proof of termination. Every successful leaf checks
`fut(Z_(a_0))<4a_0`.

At a nonsingleton node the precision grows by three or four, so
only finitely many such levels can occur. The required singleton
calculations are all actually run. Counts of exiting groups and
singleton leaves must sum to the population of the initial pair
of classes. The future-time histogram must have the same sum.

The complete default calculation at A=10^19 gives:

| Quantity | Exact value |
|---|---:|
| Parameters with Z_a in D | 750000000000000000 |
| Nonempty tree nodes | 431382 |
| Child refinements | 616576 |
| Singleton leaves | 123094 |
| Parameters exiting in groups | 749999999999876906 |
| Largest node precision | 65 |
| Largest group exit time | 58 |
| Largest singleton and overall future time | 85 |

These values describe the finite domain and its coverage, not an
independent verification. Every inequality and population is
recomputed by the [evidence entry point](evidence/main.py).
No saved success output is used as a premise.

A maximum-future witness is

```text
a=8697148943183121836,
word=(2,3,3,2,3,3,3,2,2,3,3,3,2,2,3,3,2,2,3,2,2,3,2,3),
T=85, O=61, terminal depth=2.
```

The following block exits with odd transformed anchor. The checker
independently composes the complete word, verifies every departure
depth and the terminal depth from one exact dyadic residue, and
checks the next exit. It also compares the complete tree for
a<=10000 with direct modular iteration, including the full
future-time histogram of all 750 admissible parameters.

The code's explicit exceptions remain active under `python -O`.
The proof's finite assertion is accepted here at author standing
only. The analytic argument in L1024 covers all larger a for at
most three runs; the finite cover alone covers no untested a.
