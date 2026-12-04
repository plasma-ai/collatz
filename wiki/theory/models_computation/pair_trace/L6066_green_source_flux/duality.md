---
name: theory/models_computation/pair_trace/L6066_green_source_flux/duality
desc: "Fixed completion measures and strict sub-power supersolutions, with their multiplier-specific hypotheses."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L6066_green_source_flux/duality

***

Let K_s be the operator in [_proof.md](_proof.md), and P_s its dual
on positive atomic measures. Its coordinate equation is
P_s mu(y)=((p if y odd else 1)/2)^s mu(T_p(y)).

## Finite completion measures

For a divergent p=3 joining class C and s>1, set
mu_s=sum_(y in C)L(y)^(-s)delta_y. This is finite and nonzero since
L(y)>=y. The completion relations
L(2x)=2L(x) and L((2x-1)/p)=(2/p)L(x) prove P_s mu_s=mu_s.
This algebraic construction is valid for other positive odd p only
when finite completion on the class is supplied.

Conversely a finite nonzero positive P_s-fixed measure supported on
positive integers has no positive atom on an eventually periodic
orbit. The coordinate equation transports positivity to the cycle,
where its clock A_c<1 would give mu(y)=A_c^s mu(y). Some atom is
positive, so a divergent integer orbit exists. This direction holds
for every positive odd p>=3; p=3 gives the equivalence using finite
completion. The fixed measure is not shown impossible.

Its even mass is 2^(-s) of its total, and its mass in 2x=1 mod p is
(2^s-1)/p^s of its total. Its average forward log-clock is therefore
(1-2^(-s))log(p)-log(2). At p=3,s=2 this is positive, since 27>16.
Moreover T_*mu(x)=[2^(-s)+(p/2)^s 1_(2x=1 mod p)]mu(x), so this
measure is not T-stationary. A negative mean at another exponent is
not a stationary ergodic-drift proof.

## Strict sub-power supersolutions

Fix s>1 and 0<=a<s. At p=3 absence of divergence is equivalent to
existence of g>=0 and h>0 on the positive integers, and finite C,
such that g(x)<=C*x^a and g>=h+K_s g.

For the reverse implication, the actual head from n to x_t gives
g(x_t)>=A_t(n)^s h(n). If n diverges, finite L(n) makes this lower
bound grow as a positive multiple of x_t^s, contradicting a<s.
This direction for p=5 is conditional on the same finite-completion
premise and is not asserted unconditionally.

If every orbit is eventually periodic, define

```text
h(m)=m^(-2) inf_(t>=0)[x_t(m)^a A_t(m)^(-s)(1+t)^(-2)].
```

The infimum is positive: on the eventual cycle, A_t tends to zero
exponentially while x_t remains in a fixed finite positive set.
Let g(x) sum A_t(m)^s h(m) over all actual incoming heads to x.
Every term is at most x^a*m^(-2)(1+t)^(-2), so
g(x)<=zeta(2)^2 x^a and last-edge decomposition gives g=h+K_s g.
This direction works for any positive odd multiplier. The construction
does not imply a uniform polynomial lower bound on h(m).

For a finite height cutoff and h=epsilon*x^a, the optimal epsilon
under 0<=g(x)<=x^a is min_(x<=B)x^a/G_B^0(x), where G_B^0 has
forcing x^a. The inverse is positive, so this is both necessary and
attained. Every retained head m->x bounds epsilon above by
(x/m)^a/A_t(m)^s. These finite certificates see genuine excursions;
their positivity for each B is no uniform infinite estimate.

## The multiplier-specific resource

For Haar measure on Z_p the formal incoming multiplier is
m_p(theta)=2^(-theta)(1+p^(theta-1)). Its second derivative is
strictly positive. At p=3 it equals one exactly at theta=1 and 2
and is smaller between them. At p>=5 it equals one at theta=1
and at exactly one beta_p in (0,1): m_p(0)>1, m_p(1)=1 and
m_p'(1)=log(p/4)/2>0, with strict convexity. In particular there is
no subcritical exponent above one for p>=5.

For mu_s(x)<=x^(-s) and g(x)<=C*x^a, the automatic summable bound
on the integral uses theta=s-a>1. The three-map has subcritical
Haar exponents in that range; the five-map does not. This is a
genuine p-specific input, not a positive-integer selector. Special
sparse measures might have other integrability properties; none is
assumed here. The square Haar stopping weights are 1/4 and 3/4 at
p=3, whereas at p=5 they would be 1/4 and 5/4. The square tail
bound used by L6045 through L6010 is therefore not p-general.

The shifted pointwise capacity also changes with p. With c=1/(p-2),
(x_t+c)/A_t is invariant at odd steps and increases by c/A_t at
even steps. Hence a head of clock W into x obeys W(m+c)<=x+c.
At p=5, the head 1->3 has W=5/2: W(1+1)=5>4, while the corrected
shift 1/3 gives equality. Raw W*m<=x holds for all positive maps.
