---
name: theory/models_computation/unit_return_trace/L8159_wide_pair_sieve_witnesses/_proof
title: "Wide positive rational profiles survive the pair and prime tests \u2014 proof"
desc: "Exact argument, finite certificates, and scope."
created: "2026-10-28T05:30:00Z"
updated: 2026-10-28T05:34:54Z
---

# Wide positive rational profiles survive the pair and prime tests — proof

***

The explicit words are the arrays in
[[research/models_computation/unit_return_trace/height_carry/evidence/assets/wide_word.json|the first wide-word input]] and
[[research/models_computation/unit_return_trace/height_carry/evidence/assets/prime_word.json|the determinant-prime input]].
They are positive compositions of 485 into 306 parts. Since gcd(306,485)=1,
neither word is a proper repetition. For a word with prefix sums P_0=0,
P_j=sum_(t<j) a_t, reconstruct

    D=2^485-3^306,
    C_0=sum_(j=0)^305 3^(305-j)*2^P_j,
    C_(i+1)=(3C_i+D)/2^a_i.

The exact checker requires each division to be integral, all C_i odd,
C_306=C_0, and C_i>1025D. A direct rotated-word numerator sum checks
the affine reconstruction. This proves full local rational balance; these
are not pseudo-phases satisfying only averaged equations.

For each of the 46665 unordered pairs, strip the powers of two and three
from |C_i-C_j| and compare the remaining integer to D (or 3D). All
differences are nonzero. The first word's least size ratio occurs at
(170,187), with v2=8 and v3=0, and is greater than 3. Its original
denominator is D by the Euclidean gcd computation. Its maximum exponent
is six, and its 306 length-22 factors are distinct. Exact powers check
that 22 is the ordinary-height separation horizon for that profile.

The second word's least pair ratio occurs at (11,252) and is greater
than one. Its numerator gcd is exactly 929 and D is greater than 929.
Thus it satisfies the combined pair/prime conditions but is nonintegral
at original input one. The first word has C_0=684 mod 929, so adding
this prime genuinely discards the first witness while retaining the second.

For an actual integer cycle, D is coprime to six and
C_i-C_j=D(x_i-x_j), so the displayed weak pair inequality is necessary.
The existence of the two proper-denominator profiles proves it is not
sufficient, even with complete local balance, positive ordinary height,
and the tested prime condition. It does not prove that every possible
correlated arithmetic refinement fails.

An additional exact recurrence counts words in the fixed walk strip
[-3/2,3/2] by (prefix exponent,C modulo p). At (r,A,p)=(306,485,929)
and (665,1054,37), every residue occurs and the zero fiber is nonempty.
The latter determinant is negative and is not a positive plus-three
cycle family. These finite counts assert no equidistribution theorem,
no prime independence and no uniform lower bound for other word sets.
