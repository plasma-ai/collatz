---
name: theory/g1_tower/L12401_nonstationary_hankel_cofactor/_proof
desc: A unique odd cofactor controls the binary quadratic form and a coefficientwise residue controls ternary content.
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g1_tower/L12401_nonstationary_hankel_cofactor/_proof

***

Let q=243/64, alpha1=512/6561, alpha2=128/2187 and

    v_0(C)=2C,
    v_n(C)=q^n v_(n-1)(C)+(4+epsilon_n/2)alpha1^n-3alpha2^n,

for any epsilon_n in {0,1}. Let C_epsilon be the unique seed obtained
by summing the convergent future-tail equation. These are the normalized
original-source states of the literal swap family in
[[theory/g1_tower/L12399_shallow_clock_polynomial_exclusion/_index|L12399's moment normalization]].

## Binary valuation

Unrolling from n into the future gives

    v_n(C_epsilon)=sum_(ell>=1)
       [w_(2,ell) beta_(2,ell)^n
        +w_(1,ell)(1+epsilon_(n+ell)/8) beta_(1,ell)^n],
    beta_(s,ell)=alpha_s q^(-ell),
    w_(1,ell)=-4alpha1^ell q^(-ell(ell+1)/2),
    w_(2,ell)= 3alpha2^ell q^(-ell(ell+1)/2).

The node orders are 6ell+9 and 6ell+7; the unmodulated weight orders
are 3ell^2+12ell+2 and 3ell^2+10ell. All tails converge in Q_2.
Put beta=beta_(1,1), B=w_(1,1)beta^a/8, r=3/4 and
u=(1,r,...,r^(h-1)). Factoring row/column powers of beta gives

    D_(a,h)(C_epsilon)=B^h beta^(h(h-1)) det(A+z u u'),
    A=8J+E+R,   E_(i,j)=epsilon_(a+1+i+j),
    z=-6r^(a+1).

Every entry of R is in2^(18+4a)Z_2. Indeed at n=a+i+j the first
omitted type-two node has excess order 18+4n, and the first omitted
modulated type-one node has excess order 21+6n. All later nodes
increase these lower bounds. Thus A is integral. Its bottom-right
cofactor is odd precisely under the stated leading-minor hypothesis.

The determinant identity, which does not require A invertible, is

    det(A+z u u')=det A+z u' adj(A)u.

The bottom-right summand of u'adj(A)u has order-4(h-1), and all
other summands have order at least two greater. The unique least
summand cannot cancel. Since v2(z)=-1-2a, the rank-one term has
order 3-2a-4h<0, while det A is integral. Finally
v2(B)=14+15a and v2(beta)=15, yielding

    v2(D_(a,h)(C_epsilon))=15h^2+(15a-5)h-2a+3.

For h=1 the empty cofactor equals one and the same proof applies.

The cofactor hypothesis cannot be replaced by full rank of E. With
epsilon supported at 3, a=1,h=2, E with rows (0,1) and (1,0) has full rank, but
the relevant cofactor of8J+E is8. Simply adding its order 3 to the
odd-cofactor formula predicts 84; exact evaluation gives 85 because
the least quadratic-form terms cancel. No arbitrary-cofactor extension
without a unique-minimum condition is asserted.

## Ternary coefficient content

Write w_n(C)=alpha1^(-n)v_n(C). Its recurrence is

    w_n=q^n alpha1^(-1) w_(n-1)
             +4+epsilon_n/2-3(alpha2/alpha1)^n.

Starting from w_0=2C, induction gives coefficientwise 3-integrality.
For n>=1 the previous-state multiplier has order 5n+8, and the final
term has order n+1. Therefore

    w_n(C)=1-epsilon_n mod 3

coefficientwise, with zero coefficient of C modulo 3. For a>=1,
factoring alpha1 powers from the determinant rows and columns gives

    nu3(D_(a,h))>=-8h(a+h-1).

If det(1-epsilon_(a+i+j)) is a unit modulo 3, the remaining determinant
has unit constant coefficient, so equality holds. This is a statement
about ALL coefficients, not evaluation at one seed.

## Verification and scope

The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/evidence/_index|shared exact evidence]] tests 768 source/offset/order triples, of which 454 meet the odd-cofactor hypothesis and all agree with the formula.
The range is a=0,...,3, h=1,...,8, for power-of-two, Thue-Morse and 22
deterministic binary samples. It also replays the even-cofactor boundary
and twelve ternary controls. Thue-Morse h=4,6,8 at a=1 attain
-128,-288,-512, respectively.

The proof supplies the infinite quantifiers; the finite checks do not.
Neither formula controls complete content at primes at least five,
an archimedean lower bound, every adaptive degree, or a different
polynomial constructor. A single ordinary positive integer has not
been substituted for C_epsilon. Standing is author-recorded only.
