---
name: theory/g2_divergence/L4939_rational_clearing_depth_limits/_proof
title: "Complete rational depth bounds and a logarithmic counterexample \u2014 proof"
desc: "Positive shifted rational references with ternary denominator have a finite height bound, but exact exponential congruences refute a proposed sharper logarithmic estimate."
tags: []
sources: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:00:00Z
---

# Complete rational depth bounds and a logarithmic counterexample — proof

***

Let T(x)=(3x+1)/2 for odd positive integers and T(x)=x/2 for even
ones. In shifted coordinates z=x+1, the two literal maps are
F_1(z)=3z/2 and F_0(z)=(z+1)/2. A word is read from left to right;
1 denotes an odd native step. Put I=110, J=101, d(x)=v2(x+1),
J9(x)=(x+1)^9/2^(8d(x)), and D(x)=sup_(t>=0)(3d(T^t x)-2t).
H2 means that D is bounded at cofinal times. Every original below is
one ordinary positive integer. Rational comparison values prescribe words
but never replace an original source.

For a native reference B>-1 with denominator 3^q, write its shifted value
as N_0/3^q and H=max(N_0,3^q). While the denominator is nontrivial its
positive shifted numerator evolves as

    N -> N/2                       on an odd native step,
    N -> (N+3^q_current)/2          on an even native step.

Thus 0<N_t<=H until the denominator clears. Thereafter its ordinary
positive shifted integer is at most H. Since (3/2)^3<4, the usual
integer growth estimate gives a complete rational-reference depth bound

    D_reference <= 3 log_2 H.                        (1)

This is a proved linear-in-q bound, not a bound on the actual original.
It makes a complete depth check finite: trace the q odd clearings and then
use the ordinary 15*bit_length cutoff from the cleared integer. In particular
none of the rational-depth tests uses an arbitrary finite horizon.

The precise candidate tested first was, for B=A +/- 3^(-q),

    D_reference <= 3 bit_length(q)
                   +3 bit_length(A+1)+6.             (2)

All 32768 tests passed: A=0,1,2 through q=4096 and A=3,6,24,412 through
q=1024, both signs. That passing family did not survive the strongest
cheap countertest. Binary lifting of exponential congruences gives

    A=24, sign=-, q=1416594922,
    25*3^q-1 = 0 modulo 2^39.

The depth already at time zero is at least 39, hence D_reference>=117,
where (2) allows only 114. Another witness is A=6, sign=+,
q=248833169947474: 7*3^q+1 is divisible by 2^54, giving D>=162 against
159. Modular exponentiation certifies these witnesses without allocating
the enormous integer 3^q. Therefore (2) is FALSE.

## Verification standing

This is the author-recorded argument for the exact statement above. The
shared evidence recomputes the finite inequalities and witnesses; passing it
is not independent mathematical review and does not establish an unrestricted
original-source supplier. Native signed and quinary cycle controls are
replayed and remain admitted.
