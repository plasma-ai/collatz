---
name: theory/g0_cycles/shifted_gcd/L2779_paired_block_return_exclusion/_proof
title: "Proof of the paired-block interval exclusion"
desc: "Positive convex weights bound every pair boundary below its ordinary valuation floor."
tags: []
sources: []
created: 2026-10-28T03:26:10Z
updated: 2026-10-28T03:26:10Z
---

# Proof of the paired-block interval exclusion

***

## Exact pair maps

Write A=R_13, B=R_14 and F=B composed with A, H=A composed with B. Put

    P=3^27, Q=2^43, D0=Q-P=1170495537221,
    N_F=2353338253312, N_H=1935396044800,
    lambda=P/Q, f=N_F/D0, h=N_H/D0.

Direct composition gives F(u)=lambda*u+N_F/Q and
H(u)=lambda*u+N_H/Q, with 0<lambda<1 and 1<h<f<3. Equivalently, each
map is u->lambda*u+(1-lambda)c for c=f or h.

For m blocks with successive centers c_j, the unique fixed coordinate is

    [(1-lambda)/(1-lambda^m)] sum_(j=0)^(m-1) lambda^(m-1-j)c_j.

The coefficients are positive and sum to one. The coordinate belongs to
[h,f]. The same argument applied after every cyclic rotation of the
blocks bounds every pair boundary, with no restriction on the count or
arrangement of blocks.

## Ordinary floor and rational controls

By the full domain of L2759 and closure in L2760, an ordinary input to
R_t has valuation t+5. At each pair boundary the next letter is thirteen
or fourteen, so a positive ordinary value is at least 2^18. The interval
above lies below three. This proves the ordinary exclusion.

The rational controls used for the run-gap supplier require an additional
real positivity check. Every intermediate return coordinate is at least

    A(h)=12941302530071/9363964297768>1.

Indeed both boundary coordinates lie in [h,f], A is the smaller of the
two increasing maps on positive inputs, and A(h)<h. For the physical
paths, low phases use exponent one repeatedly and increase from their
starting coordinate. The high path starts at 256u-32 and has exponents

    (1,1,1,1,1,3,3,1,3,3),7,1^(t-12),3,   t=13 or 14.

Every intermediate expression is increasing affine in u. Evaluating these
two finite paths at u=1 gives the lower bound
1856467/2097152>1/3 on their shifted coordinates. Thus x=6U-1>1 on
every physical phase of every such rational control. These are rational
cycles, not positive ordinary integer sequences in the failure cell.

## Verification scope

The convex-combination identity proves the all-length result without a
Diophantine approximation theorem. `evidence/util/paired_block_checks.py`
checks the constants, the physical lower bound and all 510 pair words
through eight blocks as a first test. It also checks the geometric-factor
identities and exponent-seven spacing formula used in L2778 for n=1,...,32.
The formulas and their proofs, not these finite samples, supply the
unbounded conclusions. All checks are exact and optimization-immune.

A general R_t word need not admit this tiling. The word (13,14,14) already
has unequal letter counts. The two-run theorem handles that example, but
no coverage by the union of the two classes is proved.
