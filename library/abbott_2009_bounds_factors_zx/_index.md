---
name: abbott_2009_bounds_factors_zx
title: "Abbott (2009): bounds on factors in Z[x]"
desc: |
  Degree-sensitive coefficient bounds for integer polynomial factors.
  Section 3.2 records the Mahler--Mignotte bound by the Euclidean
  coefficient norm of the product; statements checked, proofs unverified.
tags: []
sources: []
license: reserved
created: 2026-10-21T06:50:00Z
updated: 2026-10-21T06:50:00Z
---

# Abbott (2009): bounds on factors in Z[x]

[[_index|..]]

***

## Source and access

John Abbott, *Bounds on Factors in Z[x]*,
[arXiv:0904.3057v1](https://arxiv.org/abs/0904.3057v1),
April 20, 2009. Page references use this version. The selected PDF
is served at its [versioned address](https://arxiv.org/pdf/0904.3057v1).
The arXiv record, read on 2026-10-21, assigns the
[non-exclusive distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/),
recorded here as `reserved`. No file of this source is held: no
license on record permits its redistribution.

## Digest and reading status

The paper compares coefficient bounds for polynomial factors, including
bounds using the factor's degree and bounds guaranteeing one small factor.
Its examples distinguish these questions from controlling every factor.

For a nonzero integer factorization $f=gh$, with $\deg g=d$,
Section 3.2 on page 7 records the Mahler--Mignotte estimate

\[
 \|g\|_1\le 2^d M(g)\le 2^d M(f)\le 2^d\|f\|_2.
\]

Here $M$ is Mahler measure and the norms are coefficient norms.
The paper attributes the bound to Mignotte's 1974 work. The
integer-factor setting supplies the normalization: a nonzero integer
cofactor has Mahler measure at least one. Arbitrary rescaling of
complex factors is not allowed. Powers of the variable can be removed
without changing these norms or measures.

**Read status: claims checked.** Section 2's definitions, Section 3's
scaling convention, and Section 3.2's displayed bounds were read in
the primary TeX; the last display was checked on the PDF page image.
The original Mignotte proof, the other coefficient bounds and the
paper's experimental comparisons are not verified here.

## Use and limits

The
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|sum-modulus
selection problem]] needs a height bound for a primitive integer
factor extracted from a short integer kernel polynomial. If
$\deg f\le 2r$, $\deg g\le r+1$ and
$\|f\|_\infty\le H$, the displayed estimate gives
$\|g\|_1\le 2^{r+1}\sqrt{2r+1}\,H$.
It does not supply such a kernel polynomial, a later noncancelling
discrepancy, or a Collatz exclusion.
