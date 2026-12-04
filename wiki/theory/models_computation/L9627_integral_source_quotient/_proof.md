---
name: theory/models_computation/L9627_integral_source_quotient/_proof
title: "Argument for L9627"
desc: "the integral source quotient retains every odd phase."
tags: []
sources: []
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:15:00Z
---

# Argument for L9627

***

The numerator on the left vanishes at Y=m, so polynomial division defines
G_w over Q. Its degree is k-1 and its leading coefficient is X. Write
g_j=[Y^(k-1-j)]G_w. Comparing coefficients gives

    g_0=X,
    g_j=m*g_(j-1)+d*2^s_(j-1) for 1<=j<k.

Before the first odd phase, 2^s_0*x_s0=X. Between consecutive odd
phases the native word affine formula gives exactly the same recurrence
for 2^s_j*x_sj. This proves the coefficient formula. Integral X makes
the entire recurrence integral, and the leading coefficient proves the
converse. Differentiating the defining identity at Y=m also gives

    G_w(m)=d*F_w'(m)+k*m^(k-1)*X.

The word may initially be rational: the equivalence identifies precisely
where it becomes one ordinary source. The rational unit words with minima
19/5 and 5/7 fail this premise.

## Regular sources

In R=Z[Y]/(Y^k-Q), for any native integral target g construct its integer
G_g by the same identity. Then d*F_w=(Y-m)*G_w and
d*F_g=(Y-m)*G_g. Multiplying and subtracting gives

    d*(G_w*F_g-G_g*F_w)=0 in R.

The ring R is free over Z, so nonzero d can be cancelled. Consequently
B=G_w,C=G_g is a certificate. When gcd(G_w(m),N)=1 it has unit evaluation.
The reverse implication is L9624. No irreducibility or coprimality of
p,k is required. This equivalence decides a certificate for a supplied
integral target; it supplies no target by itself.

Regularity must not be assumed. For the terminal word (10)^n,

    G_w(Y)=sum_{j=0}^{n-1} 4^(n-1-j)*Y^j,
    G_w(3)=4^n-3^n=D_3.

Thus every n>1 is singular. The primitive native source through 1489 at
offset 233 is singular too. No regularity theorem for hypothetical
primitive nonterminal unit sources is used here.
