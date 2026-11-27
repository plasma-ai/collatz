---
name: theory/g2_divergence/L4336_genuine_delayed_exit_failures/_proof
title: Genuine delayed exit failures on a divergent integer orbit — proof
desc: |
  Exact hypotheses, integer argument and control scope.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Genuine delayed exit failures on a divergent integer orbit — proof

***

Use the ordinary positive ternary map and the prefix and square notation of L4333.
For each exit i, its raw coefficients at the disjoint times T_i,T_i+1 are
c_i0=n_i+b_i-c_i1 and c_i1=-n_i-b_i*z_T_i. Write R_i,j for the sum of
these same two coefficients times the prefix rows at T_i+j,T_i+j+1.
For integer weights w define F_j=sum w_i*R_i,j and A=sum w_i*a_i^2.
No coefficient is reselected after shifting.

## Uniform dyadic content

Fix one ordinary positive source z, d=v2(z), and exits T_i>d. Let
(c_i0,c_i1) be their two-prefix coefficients. Since u_i>d and y_i is odd,

    v2(c_i1)=d,  v2(c_i0)>=d+1.                        (P8)

For weights w with A=sum w_i*a_i^2 odd, sum w_i is odd. Every prefix
multiplier a_t is odd, so at every common shift j>=0 the leading output
coefficient satisfies

    v2(F_A,j)=d.

Each original summand evaluates to c_ih*2^(T_i+j+h)*z_(T_i+j+h).
All orbit values are ordinary integers. It follows that

    F_j(z) is divisible by 2^(T_min+j+d),
    v2(gcd(F_A,j,F_B,j))=d,                            (P9)

and every nonzero evaluation has primitive precision at least T_min+j.
The constant coordinate is divisible by 2^d because
F_B,j=F_j(z)-z*F_A,j. In fact it has valuation 2d, since T_min>d.
The leading coefficient is never zero, including at shifts where the
evaluated form vanishes. This statement retains the full odd content;
it specifies only its dyadic factor.

## Odd genuine kernels with a prescribed delay

Let E be any cofinal set of actual exits of the same integer orbit.
Fix R>=0 and a lower time cutoff. For each sufficiently late exit i form
the finite column

    C_i=(n_i^2, a_i*n_i, e_i,1,...,e_i,R),
    e_i,j=R_i,j(z),

where R_i,j is that exit's shifted two-prefix square row. Every entry
of C_i tends to zero in the two-adic topology as T_i tends to infinity:
the moment valuations are 2u_i and u_i, and the evaluated-row valuation
is at least T_i+j+d by the coefficient valuations above. This assertion uses the original integer
orbit, not a varying realizer.

Let r be the rational rank of all these columns. Choose r actual
columns spanning their rational column space, and choose a nonsingular
r-row submatrix. Express each later column in this fixed basis. The
coordinate vector tends to zero two-adically, so a sufficiently late
column has every coordinate in 2 Z_2 intersect Q. Clear the odd common
denominator of those coordinates. This gives integer weights that are
even on all the basis columns and odd on the last one. Hence

    sum w_i*n_i^2=0,  sum w_i*a_i*n_i=0,
    F_j(z)=0 for 0<=j<=R,  A=sum w_i*a_i^2 is odd.      (P10)

The first two equations imply

    sum w_i*(a_i*X+b_i)^2=A*(X-z)^2,
    F_0=(-z*A,z^2*A).

Thus the initial polynomial is genuine. At most r+1<=R+3 exits are
needed, and they can all lie beyond the chosen cutoff in E. The proof
supplies existence and a finite rational-coordinate search, but no
Archimedean bound on its odd denominator or on its original price.

## Eventual nonzero failure

Use the bank and weights of (P10). If F_j(z)=0 for every j, writing the
two original coefficients at their original time indices gives

    sum_(i,h=0,1) w_i*c_ih*2^(T_i+h)*z_(j+T_i+h)=0
                                                        for every j.

This is a nontrivial constant-coefficient recurrence for a tail of the
orbit. The coefficient at the largest occupied time is nonzero: distinct
exits are at least two steps apart, and c_i1 has valuation d. Alternatively
an identically zero dictionary would contradict the nonzero F_0 above.
[[theory/g2_divergence/L4335_recurrent_integral_shortcut_orbits/_index|The integral recurrence lemma]] contradicts DIV. Hence there is a finite first
failure J>R. By (P9), its full primitive form has precision at least
T_min+J, and its initial polynomial is genuine with odd A.

This proves, under DIV alone, cofinal genuine failures after any chosen
vanishing delay, inside ANY cofinal exit subset. Under H2, L4315 supplies
the permitted shallow-pd exit subset. The theorem makes no bound on J,
the selected span, the odd content, the coefficient price, or the two
output coordinates. Those omissions are exactly why it is not L528.

The eventual-nonvanishing argument also applies conditionally to the
five-map on its shifted lattice z=3x+1. It supplies no five-map height
bound. The positive z2 and signed z4 cycles instead admit the genuine
all-zero weights (192,-28,1) and (4608,-136,1), respectively. All selected exits of each cycle have a common phase and hence one exit
value y. Since 2^T_i=n_i/(y-beta), and each c_ih is a linear combination
of n_i and a_i, both sums sum_i w_i*c_ih*2^T_i vanish by the two zero
moments. Each shifted evaluation is 2^j times a linear combination of
these sums with the two common future phase values. It vanishes at every
shift. The executable tests
also check 80 such shifts; that finite check is not the infinite proof.
