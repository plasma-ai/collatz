---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/kernel_geometry
title: 'Auxiliary kernel geometry and the uniform height gap'
desc: |
  Rank, parity escape and three-adic content isolate an unproved uniform height bound and preserve its finite countertests.
tags: []
sources: []
created: 2026-10-28T05:10:00Z
updated: 2026-10-28T05:16:25Z
---

# Auxiliary kernel geometry and the uniform height gap

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/kernel_geometry/evidence/_index|evidence/]]: Portable exhaustive small-profile checks, saturated bases and finite height counterexamples.

***

The target remains the full P5 count and the separate fixed-source H2
count. This construction treats only binary-perturbed increasing run lengths
j+epsilon_j. Its strongest open input is a uniform height estimate.

[[theory/g2_divergence/L4990_auxiliary_kernel_rank_escape/_index|L4990 proves that the evaluated auxiliary kernel has rank two]]
and identifies a congruence sublattice whose complement gives nonzero
remainders. [[theory/g2_divergence/L4991_auxiliary_minor_content/_index|L4991 supplies an exact three-adic minor divisor]]
and a uniform cubic covolume bound. Both results are author-recorded, tier 0.
Neither volume nor full image rank bounds the images of a small coefficient
box. [[theory/g2_divergence/L4989_perturbed_two_image_bound/_index|L4989 remains open]].

A sufficient remaining estimate is

```text
lambda_d(K)<=2^(eta*n^2+o(n^2)), eta<135-82log2(3),
```

uniformly over epsilon on a common unbounded set of even n. This implies
L4989 by rank two. A weaker sufficient irrationality input is a vector of
that height outside K_Delta; its index is exactly 2^(27n+10). A separate
unbounded order set for each epsilon suffices for each individual
irrationality conclusion, but does not prove L4989's uniform quantifiers.

## Exact content and height tests

The exact tests expose the distinction:

| n, profile | v3(G) | bit length of G/3^v3(G) | largest returned basis coefficient, bits | shortest returned odd vector, bits |
|---|---:|---:|---:|---:|
| 24, zero | 1350 | 798 | 428 | 122 |
| 24, binary-digit parity | 1246 | 1 | 419 | 288 |
| 32, zero | 3296 | 1988 | 761 | 212 |
| 32, binary-digit parity | 3110 | 1 | 742 | 527 |

The affine resultant factors are present, but a proposed universal large
factor prime to 3 is false already on the displayed non-affine profiles,
where G is exactly a power of 3. A useful arithmetic balance theorem could
still exploit L4991; no such theorem follows from it alone.

## Three-adic concentration and the real/dual repair

For n>=4 and i<=ell, convexity makes every maximum of E_ij occur at
j=0 or j=n, with no interior maximum. Hence every row modulo 3 is
supported only in these two columns. This proves rank at most two, and
the explicit n=6 all-zero profile has rank one. A full-rank
anti-triangular array modulo 3 is therefore the wrong input.

The higher 3-adic information is not lost: it is recorded by L4991.
The attempted repair was to combine it with the real Toeplitz shape to
bound the distance of an integer vector from the row space, and thereby
control the kernel's large directions. A positive-definite Gaussian
comparison is unavailable. The legal profile epsilon_(m+1)=1 with the
nearby bits zero gives h(1)=h(-1)=0, so rows/columns 1,2 of the normalized
matrix are exactly ((1,1),(1,1)).

The shifted minors in L4990 remain odd, so this does not rule
out a shifted-window or arithmetic transversality estimate. The exact open
input is a quantitative bound for those real/integer distances, or directly
for the last minimum/escape vector, with logarithm O(n^2) below the required
constant. The finite matrix profiles do not supply that estimate.

## Restricted supports and the surviving test

Siegel pigeonholing on each support cutoff only produces a nonzero vector.
It does not ensure that the new coordinate is nonzero, or that vectors from
different cutoffs are independent. At n=4, epsilon=0,

```text
X=(9,-17,9,0,0)
```

satisfies both middle equations. The same vector can be returned for every
N=2,3,4. This refutes the bare independence assertion in the proposed
support argument. It does not refute constructing suitably independent
vectors with additional work.

The repair was tested using full saturated integer bases of the restricted
kernels, and explicitly measuring the parity functional rather than relying
on a support label. At n=32, N=24, the binary-digit-parity case has rank 9,
largest returned coefficient 539 bits and an odd vector of 538 bits. The
fixed seeded random case has the same two bounds. The full rank-17 parity
kernel has corresponding bounds 742 and 527 bits. All returned bases are
checked by an exact unimodular transformation and annihilation, so these are
finite upper bounds, not heuristic LLL lengths or an unsaturated nullspace.

The missing input is a uniform bound on the restricted basis or on one vector
escaping K_Delta. Pigeonholing supplies the first vector but still does not
control whether it escapes the congruence sublattice. This repair remains
unrefuted by the tests; its uniform estimate is open.

## The explicit cofactor witness

For epsilon_j equal to the parity of the number of ones in the binary
expansion of j, the fixed-window primitive cofactor vector has:

| n | coefficient bits | certified raw margin, bits | exact-Phi version |
|---:|---:|---:|---:|
| 24 | 998 | 1736 | 2060 |
| 32 | 2286 | 2645 | 3077 |
| 48 | 7692 | 3566 | 4214 |
| 64 | 17815 | 2347 | 3211 |
| 72 | 25579 | 1 | 973 |
| 80 | 34970 | -3327 | -2247 |

The displayed raw margin is V-bit_length(D)-coefficient_bits-2; the last
column substitutes Phi_(ell+1) for V. These include the factor four for P;
a putative fixed rational A/B adds a constant depending on A,B. Positive
finite margins alone do not exclude an arbitrary rational. The threshold
comparison at n=80 is exact:

```text
||X*|| * 3^(82 n^2) > 2^(135 n^2).
```

This defeats that witness's requested height bound at this order, including
the raw certificate using its exact nonzero valuation. It does not prove
that its asymptotic height is cubic, that its primitive evaluated pair cannot
have a separate cancellation saving, or that no unbounded good subsequence
exists. The last-minimum and two-image
bounds remain distinct open statements.


## Remaining proof obligations and next tests

The next same-matrix attempt is an arithmetic balance estimate for the
restricted-support kernels or a short vector outside K_Delta. Its finite
first test uses saturated bases, actual functional values and every exact
small profile. Those tests pass at their stated scope. The unresolved step
is a uniform bound on the exceptional large direction or an escape vector;
abstract volume and parity do not supply it. No converse from L4989 to a
last-minimum bound is proved.

A possible broader application is a return-word-sensitive matrix criterion
for nonperiodic bounded-gap P5 words. The first generic transfer fails on
geometric coefficients, whose rows have rank one even with formal
parameters. Any repair must state a condition excluding that degeneracy
while preserving periodic signed and quinary controls. No such condition
or count theorem is asserted here.

The separate H2 consumer cannot discard the source. An infinite constant
depth-four word at a fixed positive z_0 is excluded directly: its first r
blocks force 2^(5r) to divide 81^r(49z_0+16), hence to divide the fixed
nonzero integer 49z_0+16. The bound r<=v2(49z_0+16)/5 applies only to that
constant word. It cannot be reapplied to later changing anchors without
retaining the intervening affine carries. The full fixed-source count and
actual boundary estimate remain open.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/kernel_geometry/evidence/_index|The evidence entry point reconstructs the finite tests]]
with all required code in the corpus. No asymptotic statement follows from
the finite tables. The preserved integer norm consumer and controls are
spelled out in L4990's proof.
