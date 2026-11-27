---
name: theory/g0_cycles/shifted_gcd/L2769_signed_shadow_jump_bound/_proof
title: "Rejected signed shadows bound local exponent jumps"
desc: "Author-recorded proof of L2769."
tags: []
sources: []
created: "2026-10-27T23:55:44Z"
updated: 2026-10-28T00:02:01Z
---

# Rejected signed shadows bound local exponent jumps

***

Write

    Y_P=21u-5,       Y_Q=21(8^l u-a)-5=8^l Y_P-C.

An allowed ordinary row has v2(Y_P)=3k_P and v2(Y_Q)=3k_Q. Its next
physical numerators are n'_P=Y_P/8^k_P and n'_Q=Y_Q/8^k_Q, both odd.
If l+k_P=k_Q=t, subtraction of two numbers of exact valuation 3t
has higher valuation, so s>3t. This already gives a finite list, with t>=l.

Otherwise the smaller valuation equals that of C. Hence
s=3min(l+k_P,k_Q), and s must be divisible by three. Put t=s/3.
For l+k_P>k_Q=t one obtains

    n'_Q=8^j n'_P-H,       j=l+k_P-t>=1.

For l+k_P=t<k_Q one obtains

    n'_P=8^j n'_Q+H,       j=k_Q-t>=1.

In either case the relevant successor differs from the stated signed odd
shadow by 8^j times an odd numerator. After a common shadow prefix of total
exponent E, their difference has exact valuation 3j-E: the multiplier
three is odd. If the next shadow row has valuation e with E+e<3j, the
actual row has the same exact valuation. Thus a forbidden shadow row whose
cumulative sum S is less than 3j contradicts an infinite permitted actual
path. Equality is retained; it is not a rejection. This proves 3j<=S.

For each remaining nonnegative k_P,k_Q, solve simultaneously

    3u + 5(8^k_P-1)/7 = 0 modulo 2^(1+3k_P),
    3(8^l u-a) + 5(8^k_Q-1)/7 = 0 modulo 2^(1+3k_Q).

These are linear congruences with powers of two as moduli. Their intersection
is empty or one exact dyadic cylinder. A resulting integral successor v
has physical numerator 14v-5 odd; therefore the exponent is exact, not just
a lower bound on the valuation. Positive source coordinates give positive
successors. This constructs common-input rows rather than assigning
independent values to the two paths. The finite list is a necessary local
condition for infinite continuation, not a sufficient one.

For C=0, the two Y values differ by 8^l, so allowed rows have
k_Q=l+k_P and their physical successors agree. This is coalescence.
For C!=0 the assertion is conditional on the indicated explicit shadow
rejection. The signed value -5 is a permitted fixed point of 3n+5 with
exponent one; it supplies no bound. Neither a search timeout nor the absence
of an observed cycle supplies a rejection.

At a level-zero pair (u,u+h), h odd, a split with exponents 1+3j and 1
gives n'_high=8^j n'_low+21h. Its offset is
[5(8^j-1)-21h]/14; it is a strict crossing exactly when
63h<5(8^j-1). For h=2^v*d with d odd, if t equal-exponent rows precede
the first split and have total exponent E, the remaining difference has
valuation v-E. Unequal allowed valuations force v-E to be a nonnegative
multiple of three. Since E>=t and E=t modulo three, 0<=t<=v and
t=v modulo three. Removing the remaining power of two leaves odd split
parameter 3^t*d. Its shadows
are +/-21*3^t*d. This is a finite shadow list for a fixed h, with
termination still required separately for every member.

The retained local graph has 1059 expanded states with complete candidate
lists and 1056 requested signed shadows, all explicitly rejected. It has
270 unexpanded target states. These finite facts check the construction
without implying a finite global state space or universal shadow termination.
