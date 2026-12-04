---
name: theory/models_computation/pair_trace/L6066_green_source_flux/_proof
desc: "Proof of finiteness, critical source tails, signed flux and the first-exit approximation."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L6066_green_source_flux/_proof

***

Write x_t=T_p^t(m), O_t for its odd count, A_t=p^O_t/2^t and
L_t=x_t/A_t. The positive affine carry gives A_t*m<=x_t.
The dual incoming operator is

```text
K_s g(x)=2^(-s)g(2x)+(p/2)^s 1_(2x=1 mod p)g((2x-1)/p).
```

At an eligible positive x the odd predecessor is a positive odd integer.
All iterations of this operator therefore enumerate exactly the actual
incoming heads, with their full source guards.

## Pointwise construction

If x is nonperiodic, a source m reaches x at most once. Each summand
in G(x) is at most x^s*m^(a-s), so G(x)<=x^s*zeta(theta), theta=s-a>1.
If x belongs to a positive cycle of length r and clock A_c, its affine
equation x=A_c*x+b with b>0 implies A_c<1. Each source's visits to
x have weights in a geometric sequence of ratio A_c^s. The preceding
bound multiplied by 1/(1-A_c^s) therefore proves finiteness at x too.
This counts repeated visits rather than discarding them.

Decomposition by the last edge proves G(x)=x^a+K_s G(x). Every finite
head lies in some height cutoff, so monotone convergence gives G_B up
to G. The finite graph has only exiting trees and trees entering cycles;
every cycle product is below one. Hence I-K_(s,B) is invertible with
nonnegative inverse. Peeling the trees and solving the remaining scalar
cycle recurrences computes G_B using O(B) arithmetic operations.

At nonperiodic x the normalized contribution from m>M is bounded by
sum_(m>M)m^(-theta)<=M^(1-theta)/(theta-1). This bound uses distinct
positive integer sources, not independently realizable words.

At p=3, if every orbit is eventually periodic, each fixed source visits
a bounded set. The tail bound and dominated convergence imply G(x)/x^s
tends to zero along nonperiodic x tending to infinity. Conversely, a
divergent n has finite L(n) by L6000--L6001. Its actual head contributes
G(x_t)/x_t^s>=n^a/L_t(n)^s, tending to n^a/L(n)^s>0. This proves the
growth equivalence. No p=5 finite-completion premise is imported.

## Normalized mass and the signed boundary

Put F(x)=G(x)/x^s and lambda(m)=m^(-theta). An edge from y to T_p(y)
has normalized weight alpha(y)=1 at even y and (p*y/(p*y+1))^s at
odd y. Its path product is rho_t(m)=(m/L_t(m))^s. Thus

```text
F(x)=sum_(m,t:x_t(m)=x) lambda(m)*rho_t(m),
F(x)=lambda(x)+sum_(y:T_p(y)=x)alpha(y)*F(y).
```

All sums at a fixed endpoint are finite by the construction above.
Let O_B sum alpha(y)F(y) over y<=B<T_p(y), let I_B sum F(y) over
even B<y<=2B, and let D_B=sum_(y<=B)(1-alpha(y))F(y). These are
respectively outgoing flux, returning flux and dissipation. Summing
the recurrence gives J_B=O_B-I_B=Lambda_B-D_B, where
Lambda_B=sum_(m<=B)lambda(m). The only outside predecessor of x<=B
is 2x, so the unnormalized boundary is exactly

```text
b_B(x)=2^(-s)G(2x)1_(B<2x<=2B),
G|_[1,B]-G_B=(I-K_(s,B))^(-1)b_B.
```

For one source m write D_(m,B) for the sum of
rho_t(m)(1-alpha(x_t)) over its visits inside the cutoff. Because this
summand is rho_t-rho_(t+1), 0<=D_(m,B)<=1, including repeated cycles.
Tonelli's theorem gives

```text
J_B=sum_m lambda(m)[1_(m<=B)-D_(m,B)].
```

The contribution from m>M has absolute value at most sum_(m>M)lambda(m),
uniformly in B. Letting B increase proves
J_B -> E=sum_m lambda(m)rho_infinity(m)>=0. Eventually periodic sources
have rho_infinity=0 by cycle contraction. A divergent p=3 source has
rho_infinity=(m/L(m))^s>0. Thus E=0 is exactly no divergence at p=3.
At other p a divergent source with infinite completion is not excluded
by this argument. Positive nontrivial cycles give zero escaping mass.

## First-exit approximation

Let tau_B(m) be the first exit for m<=B. If it never exits, its finite
graph component reaches a positive cycle and loses all of its mass.
Otherwise exactly rho_tau_B survives its first exit. Therefore, with
F_B=G_B/x^s,

```text
U_B=sum_(m>B)lambda(m)+sum_(m<=B,tau_B finite)lambda(m)rho_tau_B(m)
   =zeta(theta)-sum_(x<=B)(1-alpha(x))F_B(x).
```

Since F_B increases to F, U_B decreases to E. Each finite U_B is
computable with a source-tail enclosure, without assuming eventual
convergence of any source that exits. At s=2,a=0 the omitted source
tail is at most 1/B. The exact identity supplies an upper approximation,
not its required limiting value.

The first-exit term from m is m^a/L_tau_B(m)^s, with
L_t=m+sum_(i<t,x_i odd)2^i/p^(O_i+1). A p=3 first-exit prefix cannot
repeat before exiting. L6000 yields L_t<=Gamma*m there, with
Gamma=exp(K/3), K=8/(1-2^(-1/40)). Its surviving mass is therefore at
least Gamma^(-s)m^(-theta). Positive carry losses alone cannot make
these nonrepeating exit contributions vanish. A power bound
U_B<=C B^(-delta) would imply a polynomial maximum-height bound of
order m^(theta/delta); no such new estimate is proved here.

## Fixed landings and the moving source

The normalized recurrence also reads

```text
F(x)=x^(-theta)+F(2x)
     +(1-1/(2x))^s 1_(2x=1 mod p)F((2x-1)/p).
```

For fixed x, F(2^k x) is the mass of heads at x ending in at least k
even steps. These are decreasing subsets of the finite sum F(x), with
empty intersection because each head has finite length. Thus
F(2^k x)->0, also at periodic x. If p divides x, every odd term is
absent and F(x)=x^(-theta)/(1-2^(-theta)).

More generally F(y)->0 as nonperiodic y tends to infinity in the
backward basin of a fixed x. Each fixed source visits a bounded part
of that basin: after it first enters it reaches x in finite time, and
another return would force x periodic, still with a finite cycle.
Apply the uniform physical-source tail to the remaining sources.

This limit is not uniform in a moving landing. Conditional on a
divergent p=3 joining class C, finite completions satisfy
L(x_t)=A_t(n)L(n). The incoming clock from m to x_t is L(x_t)/L(m).
Consequently

```text
F(x_t)=[L(n)/L_t(n)]^s sum_(m reaches x_t)m^a/L(m)^s
   -> sum_(m in C)m^a/L(m)^s>0.
```

The source sets increase to C and each summand is at most m^(-theta).
This is a conditional identity, not a claim of an actual divergent orbit.

## Controls and standing

For 3x-1, odd normalized weights exceed one and the 5,7,10 cycle has
clock 9/8. The loss and finite-Green arguments cannot transfer to it.
The finite construction does hold for 5x+1; the p=3 finite-completion
input, needed to make zero flux exclude divergence, has not been
proved for five. All results here are author-recorded. No infinite
conclusion rests on the finite checks.
