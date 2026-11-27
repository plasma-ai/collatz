---
name: theory/g1_tower/L3989_signed_theta_operator_price/_proof
desc: "The signed theta has an exact shift-operator product, but its complete original affine heads lose for every k at least three."
tags: []
sources: []
created: 2026-10-29T05:13:09Z
updated: 2026-10-29T05:13:09Z
---

# theory/g1_tower/L3989_signed_theta_operator_price/_proof

***

For t_n=(-1)^popcount(n) define
Theta_t(Q,Z)=sum_(n>=0)t_n Q^binom(n,2) Z^n as a formal series.
The coefficient ring can be Q(Q); for the source application take
Q=q^4 and q=2^10/3^8. All powers of the operator below are interpreted
formally, so its infinite product has finite coefficients at every degree.

The ordinary TM product suggests the tempting identity

    Theta_t(Q,Z) ?= product_(j>=0)
                      (1-Q^binom(2^j,2) Z^(2^j)).

It is false: the coefficient of Z^3 on the right is Q, while the
left coefficient is Q^3. The relevant rational nome is neither 0 nor
plus/minus 1.

There is a correct operator version. Put A f(Z)=Z f(QZ). Then
A^n 1=Q^binom(n,2)Z^n, and binary expansion gives

    Theta_t(Q,Z)=product_(j>=0)(1-A^(2^j)) 1.              (O)

The product is formally well-defined and all its factors commute as
powers of A. The two elementary operations, multiplication by Z and
Q-shift, do not commute; discarding the shifts is exactly the error
in the scalar product. The finite product through j<J is precisely
the first 2^J original terms, with no improved scalar tail.

This gives an exact replacement, then an exact failure of its cheapest
arithmetic consumer, rather than a generic prohibition on operator
methods. Evaluating the product at a point still needs shifted values.

## Paying the product at the original integer bank

The complete TM word starts with 1110, followed, for i>=0, by
1^(7+5i+epsilon_i)0(11010)^(5+i), with epsilon_i=popcount(i) mod 2.
Its carry is C_0=0, C_(t+1)=3^(omega_t)C_t+omega_t 2^t;
O_t counts odd letters and xi=lim(-C_t 3^(-O_t)).
Direct scalar truncation gives the original
primitive affine form

    P_k(X)=3^(b(k)+3) X+C_(t_k)+2^t_k,
    b(k)=16k^2+37k,
    t_k=20k^2+57k+4.

Its full coefficient gcd is one: its slope is a power of three and
its intercept is a three-adic unit. The next exact odd run has length
10k+7+epsilon_k, so

    H_k=v2(P_k(xi))=20k^2+67k+11+epsilon_k.

Since its slope is part of its ordinary norm,

    H_k-log2||P_k||_1
       <=20k^2+67k+12-(16k^2+37k+3)log2(3)
       <(-64k^2+101k+87)/12 < 0,  k>=3.

The middle inequality uses 3^12>2^19. Thus this scalar product/truncation
consumer cannot supply cofinal gain, uniformly and with the complete
original primitive content paid. This does not bound other directions
in the operator image or any different parity-word grammar.

The direct literal-prefix checks use k=1,2,4,8,16,32 and the operator
identity at lengths 2,4,8,16. The two positive finite affine gains at
k=1,2 are retained; all tested k>=3 lose by exact integer comparison.

The original-source coefficients and valuation are supplied by
[[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|L3969's complete coefficient identity]].
The scalar source is precisely the original variable after prefix 1110,
not a separately selected branch value. Multiplication by Z and
Q-shift cannot be replaced by commuting scalar factors. Other
operator-image directions and nonlinear compression are outside this
direct-head obstruction. The rapid-depth affine supplier is also
outside the bounded-defect grammar used here. Signed or multiplier-five
cycles do not have these complete heads or these prime-cost formulas.
