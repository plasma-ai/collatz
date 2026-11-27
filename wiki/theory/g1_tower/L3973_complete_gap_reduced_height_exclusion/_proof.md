---
name: theory/g1_tower/L3973_complete_gap_reduced_height_exclusion/_proof
desc: "A complete-gap two-adic logarithmic exclusion with reduced bank and toll height explicitly paid."
tags: []
sources: []
created: 2026-10-28T19:06:50Z
updated: 2026-10-28T19:06:50Z
---

# theory/g1_tower/L3973_complete_gap_reduced_height_exclusion/_proof

***

[[theory/g1_tower/L3973_complete_gap_reduced_height_exclusion/_index|Claim and exact scope]].

## Complete transition

At a deep anchor put x+1=2^d m, with m positive odd. After its d odd
steps the state is `3^d m-1`. Let the entire following gap word have length
g and o odd letters, with ordinary affine numerator b:

    2^g x' = 3^o (3^d m-1)+b.

If the next deep anchor has x'+1=2^d' m', then

    2^B m' = 3^A m+c,
    A=d+o, B=g+d', c=b+2^g-3^o.                 (1)

In the y=x+1 coordinate an odd letter multiplies y by 3/2 and an even
letter sends it to (y+1)/2. Therefore c is the sum of the positive deposits
from all the even letters in the gap. The gap starts even, so its first
deposit is odd and all later deposits even. In particular

    c>0, c odd, c <= 3^o(2^g-1),
    v2(3^A m+c)=B.                              (2)

The last equality uses m' odd. Thus no `v2(c)` correction remains in this
actual complete-gap setting. Formula (1), including its b and o, is never
replaced by a pure-even gap unless that is the actual word.

Put h=gcd(m,c). Equation (1) also gives h=gcd(m,m'), since both banks are
odd. Define

    L=log max(m/h,c/h,2),
    P(A,L)=max(log(A/L+1/log 3)+log log 2+2/5,10).

Here and throughout this subsection log is natural logarithm.

## Published two-logarithm bound

Apply Bugeaud--Laurent Theorem 3 to

    p=2, alpha_1=3, alpha_2=-c/m, b_1=A, b_2=1,
    D=f=g_BL=1, log A_1=log 3, log A_2=L.

Both numbers are 2-adic units, and the second has precisely the reduced
rational height used in L. The theorem allows negative algebraic units.
Its multiplicative-independence condition is met unless c/m=3^j for an
integer j. Outside that exceptional face it gives the explicit estimate

    B <= (48 log 3/(log 2)^4) L P(A,L)^2.         (3)

The valuation on the left is that of `3^A-(-c/m)`, which is B by (2).
Nonvanishing follows already from positivity in (1).

The exceptional face is elementary and is **not** discarded: after removing
the odd factors m and 3^j, its valuation is that of `3^(A-j)+1`.
For integer A-j, including zero and negative values, this is 1 if A-j is
even and 2 if it is odd. Hence B<=2 there. Multiplicative dependence has
been exhausted: a rational number multiplicatively dependent with 3 has
absolute value 3^j, as follows by comparing all prime exponents.


[[theory/g1_tower/L591_linear_forms_import_row/_index|L591(C.1) supplies the published Bugeaud--Laurent Theorem 3 with its hypotheses and proof-status qualification]].
The primary statement is retained in
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|the source theorem record]].
It is consumed as published; the long proof is not claimed rederived by
this argument or by the finite evidence.

## Scoped exclusion

No sequence of exact positive-integer transitions (1)
can have B_i tending to infinity and

    L_i P(A_i,L_i)^2 = o(B_i).

A simpler sufficient asymptotic is
`L_i(1+log(A_i+2))^2=o(B_i)`. For example, if A_i=O(d_i),
B_i is bounded below by a positive multiple of d_i, and
`log m_i+g_i=o(d_i/(log d_i)^2)`, then (2) bounds L_i and (3) contradicts
the displayed valuation demand. This is a precise thin-height exclusion,
not an all-H1 theorem.
## Controls and use of one integer

For multiplier a and sign eta use y=(a-2)x+eta. Odd steps multiply y by
a/2 and even steps send y to (y+eta)/2. Thus a complete gap has the signed
deposit eta*c_a, where c_a is computed with multiplier a. The cycle data
(a,eta,d,g,m)=(3,1,1,1,1),(3,-1,2,1,1),(5,1,2,3,1) give B=2,3,5.
For the negative sign, the dependent value is 3^t-1, whose valuation for
positive even t is 2+v2(t); the plus-sign bound B<=2 cannot be transported
unchanged. For multiplier 5 the base in the logarithmic theorem changes.
None of these constant-depth cycles supplies the asymptotic small-height
hypothesis. The seed-seven zero remains 9(s-7)/4096 at s=7.

The transition bound applies separately to each actual integer transition.
Using it for an orbit requires the selected transitions and their complete
tolls to come from that same orbit. The small-height condition is not
obtained by choosing independent finite realizers.
