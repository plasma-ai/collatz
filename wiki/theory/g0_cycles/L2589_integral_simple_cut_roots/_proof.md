---
name: theory/g0_cycles/L2589_integral_simple_cut_roots/_proof
desc: Unique least dyadic valuations and even support size force every value through the last support to be an odd integer.
tags: []
sources: []
created: 2026-10-27T14:56:00Z
updated: 2026-10-27T14:56:00Z
---

# theory/g0_cycles/L2589_integral_simple_cut_roots/_proof

***

Put S_j=sum_(i<j)e_i. Unrolling the literal rows gives

    z_j(x)=(m^j x+B_j)/2^S_j,
    B_0=0,  B_(j+1)=m B_j+d 2^S_j.

For j>=1, B_j is odd: B_1=d is odd and the subsequent added term
is even. Clear the denominator of F by 2^S_L, writing

    2^S_L F(x)=U x+V.

In each of U and V, the last term is odd and every earlier term is
even. Thus U and V are odd, U!=0, and an integral zero a=-V/U is odd.

All formal values z_j(a) are dyadic rationals. Suppose the first
nonodd value occurs at j. If it is not an integer, its dyadic valuation
is negative. Multiplication by odd m preserves this valuation; addition
of the odd integer d cannot change it; division by 2^e strictly lowers
it. Therefore the last supported term c_L z_L(a) has strictly smaller
dyadic valuation than every earlier supported term. Such a term cannot
cancel in a sum, contradicting F(a)=0.

If the first nonodd value is an even integer and j<L, its next
numerator m z_j(a)+d is odd, so z_(j+1)(a) is nonintegral. The
same argument applies. If instead j=L, every earlier supported value
is odd. A balanced nonzero simple coefficient vector has equally many
+1 and -1 entries, hence even support size. There are an odd number
of earlier supported values, whose signed sum is odd. It cannot cancel
the even last term. This is again impossible.

Thus every value through L is an odd integer. Each equation then has
v_2(m z_j(a)+d)=e_j because its quotient z_(j+1)(a) is odd and
nonzero. If m,d,a are positive, positivity follows along every row.

## Necessary hypotheses

For the word (1,2), the balanced multiplicity form

    -z_0-3z_1+4z_2=1-x

has zero x=1, but its values are (1,2,7/4). Its coefficients are not
simple. For the word (1,1), the unbalanced simple form

    z_0+z_1-z_2=(x-3)/4

has zero x=3 and values (3,5,8). The last value is even; this support
has odd size. Neither example contradicts the stated proposition.

The parity proof holds also for 3x-1, 5x+1 and odd offsets greater
than one. It is a local realization theorem, not a cycle exclusion.
