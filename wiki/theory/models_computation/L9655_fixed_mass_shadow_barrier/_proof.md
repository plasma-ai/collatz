---
name: theory/models_computation/L9655_fixed_mass_shadow_barrier/_proof
desc: "Exact argument, source conventions, coefficient costs and limits."
tags: []
sources: []
created: 2026-10-28T13:33:53Z
updated: 2026-10-28T13:33:53Z
---

# theory/models_computation/L9655_fixed_mass_shadow_barrier/_proof

***

## Source and scope

Write sigma(y)=|y|_infinity |y|_2 |y|_3 for nonzero rational y.
Put lambda=9/8 and, for n>=2 and t>=1 with D=8^n 2^t-9^n>0, set

    Z=5*2^(3n-2)*(2^t-1)/D,
    q_j=lambda^j Z-1,
    x_(2j)=4lambda^j Z-5,
    x_(2j+1)=6lambda^j Z-7,  0<=j<n.

Substitution verifies exponents (1,2) repeated n times with the last
exponent replaced by 2+t, including closure. The q_j are all maximal-block
quotients. Their numerators
5*2^(3(n-j)-2)*9^j*(2^t-1)-D are odd, as are all rotation numerators.
The unique exceptional exponent makes the word primitive.
Its length and weight are K=2n and A=3n+t, so thinness is t<n/2.

For every fixed positive integer mass bound M_0, there is a source of this form
on which **all odd-sum coefficient vectors of mass <=M_0 have sigma>=1**.
There can simultaneously be no even-sum vector of that mass with literal
nonzero image of magnitude below two, although the pair norm certificate
and a growing-mass compiler remain available.

The elementary separation input is: for lambda>1, a finite nonzero real
coefficient alphabet C and at most a fixed number r of terms, zero is isolated
among sums sum d_i lambda^j_i, d_i in C, j_i>=0. Moreover the isolation
constant is computable when lambda and C are rational. Here is a proof.
Let a=min|C|, b=max|C|, and choose R so that
a lambda^(R+1)-(r-1)b>1. If the largest exponent gap exceeds R, the largest
term dominates and the sum has magnitude >1. Otherwise combine its two
largest terms. Their new coefficient belongs to the finite alphabet

    C union {c lambda^h+d: c,d in C, 0<=h<=R, c lambda^h+d !=0}.

A zero combination deletes two terms. A nonzero combination leaves at
most r-1 terms. The base r=1 has lower bound min|C|. Induction supplies a positive separation
epsilon. This argument handles exact leading cancellations explicitly;
it does not assert a Diophantine bound for an unbounded number of terms.

For mass M_0, use r=M_0 and the integer alphabet +-1,...,+-6M_0.
Writing each coordinate as a_i lambda^j Z-b_i, its type has
(a_i,b_i) in {(1,1),(4,5),(6,7)}. Thus y=ZS-B with
S=sum c_i a_i lambda^j and B=sum c_i b_i. We have |B|<=7M_0,
and every nonzero S has |S|>=epsilon. Choose L with
3^(L+1)>7M_0 and constrain t to multiples of T_0=2*3^L. The binomial
identity for 4^(3^L)-1 gives v_3(Z)>=L+1. For odd coefficient sum, B is
nonzero odd and v_3(y)=v_3(B). Choose Z epsilon>14M_0+2. Nonzero S then
gives sigma(y)>1, since odd coefficient sum also gives v_2(y)=0.
The case S=0 gives the nonzero integer -B. For even sum,
nonzero S gives |y|>2; S=0 gives an even integer, either zero or of
magnitude at least two.

Such parameters exist without a conjecture about logarithm approximation.
The number alpha=T_0 log 2/log(9/8) is irrational by unique prime
factorization. Its multiples modulo one are dense. For completeness,
pigeonhole supplies a positive multiple with fractional part arbitrarily
close to zero: if the close difference is 1-d instead, multiplying it by
floor(1/d) gives a fractional part in (0,d). Multiples of a sufficiently
small positive step meet any prescribed interval; translation gives the
same fact for every tail of the sequence. Set t=T_0 m and n=floor(m alpha).
Then eta=log(9/8){m alpha}. Choose a fixed sufficiently small positive
interval for eta. With delta=1-exp(-eta), it makes Z sufficiently large while keeping delta
bounded below. Infinitely many m meet it. For large m, t<n/2 and
D>5(2^t-1). The former follows from t/n tending to log_2(9/8)<1/2.
The latter follows from D=8^n 2^t delta and the fixed positive lower
bound on delta. Since D is odd, integrality of q_0 would imply
D divides 5(2^t-1), which the strict inequality forbids. Large Z also
makes every rotation greater than five and every quotient positive.

## Pair certificate and growing coefficient cost

Let b=v_3(2^t-1), s=5(2^t-1)/3^b and M_1=2^(3n-5)3^b. Then

    q_1-q_0=Z/8=M_1 s/D,   0<s<D.

This nonzero pair has sigma=s/D<1. With c=e_(q_1)-e_(q_0), the unit
u=-3e_(x_0)+2e_(x_1), a centered inverse m of M_1 modulo D and
k=(mM_1-1)/D, the vector v=(1+ks)u-mc has image 1-s/D in (0,1).
Here k and s are odd, so v has even coefficient sum. Its support is at
most four and its mass is 5|1+ks|+2|m|, with |m|<D/2 and
|k|<=M_1/2+1/D. This coefficient mass is allowed to grow; it does not
contradict the obstruction at the fixed prescribed M_0.

This is a family obstruction to a *fixed* mass supplier over the stated
rational test class. It is not an obstruction to growing coefficients,
nor a proof about the unknown ordinary fibre.
