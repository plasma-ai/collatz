---
name: theory/g2_divergence/L4701_finite_abel_carry_certificate/_proof
title: Finite telescoping, signs and original-source precision
desc: Summation by parts proves the real certificate, while integral block endpoints give the binary valuation after full content removal.
tags: []
sources: []
created: 2026-10-27T11:58:05Z
updated: 2026-10-27T11:58:05Z
---

# Finite telescoping, signs and original-source precision

***

The notation and hypotheses are those of
[[theory/g2_divergence/L4701_finite_abel_carry_certificate/_index|L4701]].
All sums below are finite.

## Telescoping and Abel summation

Writing X_j for the state at the jth cut, composition gives

$$
2^{\ell_j}X_{j+1}=a^{d_j}X_j+B_j,\qquad
n+S_j=2^{t_j}a^{-O_j}X_j.
$$

The second identity follows inductively because

$$S_{j+1}-S_j=c_j\alpha^j=B_j2^{t_j}a^{-O_{j+1}}.$$

For p<=m<=r put

$$U_m=\sum_{i=0}^p Q_i\alpha^i(n+S_{m-i}).$$

Expanding the increments gives

$$U_{m+1}-U_m=\alpha^m[QF]_m.$$

Moreover U_p=nQ(alpha)+P(alpha): in the remaining double sum, substitute
m=i+j to obtain exactly the terms of QF of degrees less than p.
Cancellation therefore makes U_r=U_p.

Write each S_(r-i) as S_(r-p) plus its intervening increments, and
exchange the finite sums. This gives

$$
nQ(\alpha)+P(\alpha)
=Q(\alpha)(n+S_{r-p})
+\sum_{i=0}^{p-1}T_i(S_{r-i}-S_{r-i-1}). \tag{1}
$$

Each increment is nonnegative for the positive-sign map. If Q(alpha)>0
and every T_i>=0, (1) at n=0 gives P(alpha)>=0, and at n>0 gives
strict positivity. More generally, the reverse triangle inequality
proves the stated absolute-value criterion for all n>=1.

For 0<alpha<1, a useful sufficient cone construction is Q=(1-z)R
with R nonzero and coefficientwise nonnegative. Each monomial of R
contributes a positive weighted partial sum, followed by its positive
factor 1-alpha. Thus every weighted partial sum of Q is nonnegative
and Q(alpha)>0. This is sufficient, not necessary.

## Binary precision and the retained source

For an actual integer trajectory, substitution of its integral endpoints
in U_r gives

$$
U_r=\sum_{i=0}^p
Q_i\,2^{\ell i+t_{r-i}}a^{-oi-O_{r-i}}X_{r-i}. \tag{2}
$$

Since a is odd, the valuation of (2) is at least the minimum of the
displayed powers of two, including the valuations of Q_i. Multiplication
by D and division by g give exactly the stated lower bound M.
There is no infinite denominator tail, and ell need not be a lower
bound for the block lengths.

If the blocks start after t_0 binary steps, the starting endpoint is
y=(A_0 n+B_0)/2^t_0. Multiplication of A y+B by 2^t_0 gives

$$A A_0 n+A B_0+B2^{t_0}.$$

This adds t_0 to the raw precision. Divide the complete pulled-back
pair by its positive gcd, subtracting the full binary valuation of
that gcd. This retains the original n rather than choosing a new seed
at every return.

A nonzero integer divisible in the two-adic sense by 2^M has ordinary
absolute value at least 2^M; for M<0 the same inequality is automatic.
For n>=1 the primitive form therefore satisfies

$$2^M\le |A'n+B'|\le n(|A'|+|B'|).$$

## Controls and scope

For the odd branch (a x+b)/2 with b=-1, the two algebraic identities
remain valid with signed B_j. Their nonnegative-increment premise does
not. Reflection x to -x carries positive signed cycles to negative
sources of the positive-sign map, which the n>0 certificate allows.

The same positive-sign argument works for a=5. It therefore cannot
alone exclude a divergent five-map orbit. Any ternary conclusion
must come from a separate small-height supply theorem.

The finite residue of a formal word may check (2), but a different
residue for each word is not the fixed n in the last inequality.
Neither density nor formal real growth supplies that integrality.
