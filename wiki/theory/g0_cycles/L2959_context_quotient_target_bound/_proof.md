---
name: theory/g0_cycles/L2959_context_quotient_target_bound/_proof
desc: "Bounded translations of moving-context quotient coordinates cannot produce a nontrivial ordinary unit target."
tags: []
sources: []
created: 2026-10-27T19:34:40Z
updated: 2026-10-27T19:34:40Z
---

# theory/g0_cycles/L2959_context_quotient_target_bound/_proof

***

Let a positive ordinary unit cycle have odd rows
3x_i+1=2^{e_i}x_{i+1}, indices modulo K. Fix h>=0 and l>=1.
At phase i take the exact context of h past and l future rows.
Its positive ordinary starting labels form one class

    x_i=r_i+Delta_i t_i,  0<r_i<Delta_i,
    Delta_i=3^h 2^{F_i+1},  F_i=sum_{a=0}^{l-1}e_{i+a}.

For example, if the past block has translation S_p and weight E_p,
and the future block has translation S_f and weight F_i, its CRT residues
are S_p*2^{-E_p} modulo 3^h and
(2^{F_i}-S_f)*3^{-l} modulo 2^{F_i+1}. These congruences give all
intervening integral odd labels by the ordered affine rows. An ordinary
positive source has t_i a nonnegative integer.

## Moving the context with both overlap indices

Put G_i=3^h 2^{F_i-e_i+1} and e=e_{i+l}. The image
y_i=(3r_i+1)/2^{e_i} and r_{i+1} realize the common h past and
l-1 future rows. Their difference is therefore a multiple of G_i.
Furthermore Delta_{i+1}=2^e G_i and
(3/2^{e_i})Delta_i=3G_i. Subtraction gives

    2^e t_{i+1}=3t_i+j_i,
    j_i=(y_i-r_{i+1})/G_i in Z,
    -2^e<j_i<3.                                             (1)

For the lower bound use y_i>=1 and r_{i+1}<2^e G_i. For the
upper bound use y_i<3G_i+2^{-e_i} and r_{i+1}>=1. This includes
the closing seam; no open-path extension is presumed.

## Odd coordinates and changed exponents

Choose integers b_i with |b_i|<=L, L a nonnegative integer, and put
z_i=2(t_i+b_i)+1. Suppose these are positive and themselves form a
unit cycle, allowing arbitrary exponents a_i>=1. Let
j_i'=j_i+2^e b_{i+1}-3b_i. Then

    2^e z_{i+1}=3z_i+2j_i'+2^e-3,
    (2^{a_i}-2^e)z_{i+1}=4-2j_i'-2^e.                      (2)

By the integral bounds in (1), the last right side lies between

    -(2L+1)2^e-6L and (2L+1)2^e+6L+2.

If a_i>e its positive coefficient is at least 2^e, so
z_{i+1}<=5L+2. If a_i<e, then e>=2 and its absolute coefficient
is at least 2^{e-1}, giving z_{i+1}<=7L+2.

If no exponent changes, the z_i have the shifted source word.
Its rational closed solution is unique since 2^A!=3^K, so z_i=x_{i+l}.
Let Y_i be the positive odd terminal label of the l future rows from r_i.
Exact affine transport gives

    x_{i+l}=Y_i+2*3^{h+l}t_i.

Thus 2(3^{h+l}-1)t_i=2b_i+1-Y_i<=2L, and z_i<=3L+1.
In every case the proposed target has minimum at most 7L+2.

The fifteen retained strict descents from odd starts 3..31 imply that
a nontrivial positive unit cycle has minimum at least 33. Hence L<=4
cannot give a nontrivial target. In particular L=0 gives only the fixed
odd cycle at one: any exponent change in (2) then has z_{i+1}<=2,
so its odd positive target is one.

## Scope and controls

This does not refute the original source. The quotient is an integer
coordinate, but its natural forcing in (2) is generally variable.
The unrestricted choice

    b_i=(Y_i-1)/2+(3^{h+l}-1)t_i

restores the original shifted source and pays a source-dependent size;
it gives no strict decrease. Large adaptive shifts are not ruled out.

The exact tests cover 23000 rows from 500 ordinary unit paths, with
contexts (h,l)=(0,1),(1,1),(2,3), and 137512 positive rows after shifts
in {-4,0,4}. Native closed controls retain their own multiplier, sign
and forcing. The unit-positive carry bound is not applied to negative
sources or changed forcings. The claim concerns this specified target
construction, not the existence of every possible ordinary target.

**Verification record.** The general argument is author-recorded.
The tests replay exact local rows, closed seams, and the small-minimum
descent witnesses. No independent review or formalization is claimed.
