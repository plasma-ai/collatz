---
name: theory/models_computation/source_elimination/L13051_virtual_power_bank_separation/_proof
title: "Virtual separation of the affordable power bank: proof"
desc: "Every integer power index up to 526 has a native virtual path avoiding the negative source fixed point; the proof includes all lower indices by an invariant interval."
tags: []
sources: []
created: "2026-10-30T01:15:49Z"
updated: 2026-10-30T01:27:00Z
---

# Virtual separation of the affordable power bank: proof

***

Parity for an odd-denominator rational is the parity of its reduced
numerator. Both native letters preserve that domain. The interval
(-1,infinity) is forward invariant; strictly positive values remain
positive. Also -2 maps to -1, and -1 is fixed.

## Positive indices: a complete finite reduction

For each 1<=k<=526, resolve the positive base 3^k-1 to 1, with length
tau_k and odd count omega_k. The exact evidence reconstructs all 526
paths and checks tau_k<=3942. Append the actual 1,2 cycle to the common
clock 3942, obtaining base endpoint a_k in {1,2} and total odd count o_k.

The virtual parameter R is 1 modulo 2^3942. Hence this entire word is
also native at 3^k R-1 and gives the virtual endpoint

    a_k-3^(k+o_k-2478).

The complete finite calculation gives 512 strictly positive rational
endpoints and 14 equal to -19682. The 14 indices are 507 through 516
and 523 through 526. Their charge 2k+2omega_k-tau_k is 1032; all other
charges are at most 1003. Substitution in the displayed expression gives
the stated signs and exact value.

The native integer path from -19682 has 40 transient letters and then
the cycle

    -61,-91,-136,-68,-34,-17,-25,-37,-55,-82,-41.

Its 51 distinct states avoid -2 and -1. The evidence reconstructs this
path and closes the cycle exactly. Positive rational endpoints cannot
later reach these negative states. If any earlier prefix had reached
-2 or -1, its clock-3942 endpoint would be -1, contrary to the computed
endpoint. This proves the claim for the positive indices.

## All lower indices

Write k=-h, h>=0. Direct integer comparison gives -3^10<R<0. For
h>=10 the initial rational 3^(-h)R-1 lies in (-2,-1). Its numerator
is even, so its first E lies in (-1,0). The invariant interval then
excludes both forbidden values forever. The initial reduced denominator
is 3^(2478+h)>1, since the numerator
3^2478-2^3942-3^(2478+h) is not divisible by 3, so the initial point
is neither forbidden integer.

For h=0 through 9, exact native replay reaches (-1,infinity) after
respectively

    15,15,47,47,23,23,8,8,3,3

letters. Before those entries the reduced denominator is still a
nontrivial power of 3: each O clears exactly one factor, and the total
odd count is less than the initial exponent 2478+h. None of these
prefixes can equal the integers -2 or -1. Invariance completes the proof
for these last ten cases. The result therefore has no lower index cutoff.

## Interpretation and exact limitation

With Delta=243*2^3940*t and N=527+Delta, every originally affordable
pure power q_b=2^b-1 has 1<=b<=N-1=Delta+526. Its O^b prefix ends at
3^b-1. On writing k=b-Delta and Z=3^Delta, that endpoint is the
affine anchor 3^k Z-1. The virtual value Z=R corresponds to v=-3 in
the paired entrance, whose source becomes -2 and then -1 forever.

An affine merger identity between source and anchor words, both native
at this virtual value, would remain a merger there. The proved
separation forbids it. This includes every affordable pure power index,
not just the finite positive-index anchor table.

It does not prove that one positive ordinary source avoids those
originals forever. Actual words may leave the virtual guard, numerical
equalities need not be affine identities, and nonpower originals are
outside this bank. In particular the actual bank contains q=1. The
[[theory/models_computation/source_elimination/L12883_fixed_paired_bank_noncoverage/_index|finite-bank virtual obstruction supplies related context but is not a premise of the complete index argument above]].
