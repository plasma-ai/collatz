---
name: theory/models_computation/L11899_finite_mixed_clock_cutoff_obstructions/_proof
desc: "Explicit clock words exceed the unit-prefactor completion cutoff and retain same-source derivative charges."
tags: []
sources: []
created: 2026-10-30T01:53:42Z
updated: 2026-10-30T01:53:42Z
---

# theory/models_computation/L11899_finite_mixed_clock_cutoff_obstructions/_proof

***

Put r=9/8 and B_(m,n)=8^m/[(r^n-1)(g_0+1)+2n]. Use [[theory/models_computation/L11897_boundary_clock_primitive_quotient/_index|the primitive boundary-clock quotient and full integer basis construction]]. The two-clock notation below uses b,c for its coin sizes.

The clock family can retain a rich free period.Fix b=5 and choose ell
coprime to5, with 3(ell+5)-ell<5ell. The d pulses have different residues
modulo ell until the end of the retained word. Set the affected initial
period entries to0, choose the other entries as specified binary data, and
choose a pulse phase and a zero penultimate entry. These explicit conditions
ensure binary realization. L11897 gives the exact quotient. The vector y=S_ell S_5, padded by one zero, satisfies y^T Q=(1,...,1,2). The height-one filter is now

    P=(x^ell-1) S_5=(x-1) S_ell S_5.

The exact first test includes ell=31,53,101,251,503,1009. At ell=1009,

    m=1014, n=2028,
    2^3277 < T < 2^3278,
    T * 81^1014 > 512^1014.                              (P5.1)

The comparisons in(P5.1) are integer arithmetic. Thus at this concrete scale there is neither a nonzero nonnegative
kernel vector nor a complete family of height at most(512/81)^m. The exact period and same positive source are retained in `clock_periods.json`; the checker reconstructs the full word and exact quotient denominator.
The first-difference charge again gives actual B<1.

The all-scales, unit-prefactor version of the positive-vector-or-complete-family assertion is false. This single finite case does not refute
the quantified assertion L11900 with an arbitrary C and eventual threshold,
nor an assertion restricted to affordable prefixes of one eternal source.
The latter remain OPEN, rather than being silently replaced by this finite
counterexample.

## A second clock separates both orders zero and one

Enlarge the source-positive branch to allow any nonzero kernel polynomial

    c=A+(x-1)B,    A,B coefficientwise nonnegative, deg c<n,
                  deg A<n, deg B<n-1.                   (P6.1)

The short clock is then charged. A second clock tests whether this suffices.
Take s=2, coin sizes b,c, and d_j=[x^j]x^a/((1-x^b)(1-x^c)). Restrict to a
length before repeated coin representations and before two d pulses use the
same period residue. Set those affected period entries to0 and choose the
free entries as recorded. The first tests explicitly check every retained
digit and the uncharged penultimate position. Put m=ell+b+c and

    y=S_ell S_b S_c, padded by two zeros.

The exact clock identity is

    y^T Q0 at column j = j+b+c-1-a.                      (P6.2)

One way to verify(P6.2) is to apply S_b(E)S_c(E) to the coin sequence d.
The product kills the nontrivial root-of-unity terms in its rational
generating function. The pole at1 has polynomial part
(j+(b+c)/2-a)/(bc), giving j+b+c-1-a after those forward sums. This also
follows by multiplying out the recurrences and evaluating the first two
values. Here 0<=a<gcd(b,c), so no polynomial initial transient remains.
Because y has two terminal zeros, the boundary change from L11897 leaves(P6.2)
unchanged. Its values and their first differences are strictly positive.
Consequently it pairs positively with every nonzero generator in(P6.1).
There is no kernel vector in that entire mixed order-zero/one cone.

The primitive quotient from L11897 is unchanged in form, now with
h=(1-x^b)(1-x^c)p+x^a. The explicit tests are:

| ell | b,c | m | floor(log2 T) | T>(512/81)^m |
| --- | --- | --- | --- | --- |
| 251 | 68,72 | 391 | 600 | no |
| 503 | 92,96 | 691 | 1458 | no |
| 1009 | 116,120 | 1245 | 3447 | yes |
| 2003 | 160,164 | 2327 | 7923 | yes |

These floors follow from the exact primitive quotient, not from LLL heights.
The unit-prefactor complete-family-or-order-zero/one assertion therefore
fails at the last two concrete scales. Its eventual arbitrary-prefactor
variant remains unrefuted here.

There is a tested order-two source repair, retaining the original. We already
have Delta f>=0. Also

    8 Delta^2 f=Delta f+Delta delta >= -2,

so integrality forces Delta^2 f>=0. Three consecutive second differences
cannot all be zero. They would make four successive first differences equal
to an integer d>=0; then four successive delta values form an arithmetic
progression of step-d. If d>=1 their range exceeds2. If d=0 they contradict
the first-difference zero trap. Therefore the filter

    P=(x-1)^2 y=(x^ell-1)(x^b-1)S_c                     (P6.3)

has P.f>0. In these fixtures ell>b+c, so P has height one. Membership in
ker Q follows from L11897's cheap shifted recurrence vectors. Divisibility again gives P.f>=8^m and actual B<1.

The finite fixed-order cutoff failures and order-two source charges have the stated scope. They are not a universal
counterexample to mixed-order source pricing. They explain why merely
appending the first Newton cone to L11900 is not a complete repair.
## Native entrance and divisibility

For a positive integer binary native source, f_j=(g_j+e_j)/8>=1 and
8 Delta f_j=f_j+delta_j>=0, so Delta f_j>=0. Two consecutive zeros would
force two consecutive digit differences equal to-1, impossible for binary
digits. Thus any positive sum covering two adjacent first differences is
strictly positive, as required for the one-clock filter. The second-order
argument above is similarly at the same original. For either filter put
V_i=sum_j P_j f_(i+j). Kernel membership gives8V_(i+1)=9V_i for i<m,
so8^m divides V_0. Its strict positivity and height one imply
8^m<=P.f<=sum_(j<2m)f_j<(r^(2m)-1)(g_0+1)+4m. Hence B<1.
