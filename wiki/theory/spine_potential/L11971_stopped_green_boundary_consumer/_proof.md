---
name: theory/spine_potential/L11971_stopped_green_boundary_consumer/_proof
desc: "Complete author argument for L11971 at its stated scope."
tags: []
sources: []
created: 2026-10-29T10:50:00Z
updated: 2026-10-29T10:50:00Z
---

# theory/spine_potential/L11971_stopped_green_boundary_consumer/_proof

***

[[theory/spine_potential/L11971_stopped_green_boundary_consumer/_index|Claim L11971]]. All standing is author tier 0.


Use T, P_q, B_K, beta_K, f_t and H_n from the card. All source laws
have finite support and all finite prefixes are finite sums.
Fix n and prove all band bounds simultaneously by ordinary-time
induction. At n=0 they vanish. The finite base is already paid.
For a remaining band write H=H_K and W=G^H(K). If n<H,
G^n(K)<=W<=Gamma_K. If n>=H, the actual path identity is

```text
G^n(K)=W+<P_q^H beta_K,H_(n-H)>.
```

For each stopped reference law separately,

```text
<R(J,tau),H_(n-H)>
 =2^(-J)sum_(x in B_J)[H_(n-H+tau(x))(x)-H_tau(x)(x)]
 <=G^(n-1)(J)-C(J,tau),
```

because n-H+tau(x)<=n-1 for each original x. Pair the pointwise
boundary domination with the nonnegative H_(n-H), apply induction,
and use the complete price inequality. This proves G^n(K)<=Gamma_K.
Taking n to infinity pays every cycle tail, and L11956's consumer
for positive integers gives L529. No uniform upper bound on H_K is
assumed; finding a finite cut for every K belongs to the supplier.

If tau is constant c this is the ordinary mixed-clock identity
<P_q^c beta_J,H_(n-H)>=G^(n-H+c)(J)-G^c(J).
Every clock remains earlier than n, even when J is large. The
subtracted credit is an exact finite prefix. The complete future
price Gamma_J remains present; it is not a free renewal.

The same argument works for a fixed submeasure of beta_K when
other source classes are paid separately, as in
[[theory/spine_potential/L11974_binary_source_green_reduction/_index|L11974]].
The submeasure keeps its original normalization.

## Exact finite dual

Fix H and finitely many reference bands with G^(H-1)(J)<Gamma_J.
There are finitely many clock functions on those finite bands and
every price Gamma_J-C(J,tau) is strictly positive. In the finite
covering linear program, the dual variable eta is a nonnegative
price on the target boundary states, extended by zero elsewhere.
Its column inequalities are
<eta,R(J,tau)><=Gamma_J-C(J,tau). Maximize their left side plus
C independently over the clock of each reference original. The
result is exactly

```text
2^(-J)sum_(x in B_J)max_(0<=c<H)
 [H_c(x)+f_c(x)eta(T^c(x))]<=Gamma_J.
```

Finite LP duality identifies the least boundary price with the
supremum of <eta,P_q^H beta_K>; the original prefix W is added to
either price. If a target coordinate is uncovered, the primal is
infeasible and the corresponding dual is unbounded. This finite
separation identity supplies no uniform estimate of that maximum.

The maximum lies inside the average because the clock may depend
on the unchanged original. It differs from a mixture of common
clocks. On B_1={2,3}, tau(2)=0 and tau(3)=1 give
(delta_2+b delta_5)/2. No convex mixture of common clocks 0 and 1
on B_1 equals it: clock 0 also charges 3 and clock 1 also charges 1.
Thus the original/clock correlation is a genuine part of the rule.

## Synchronizing separately purchased original cuts

Suppose different portions of the original stop at h<=H and a
portion d at its boundary is dominated by sum_i a_i P_q^c_i beta_J_i,
with c_i<h. Move that portion and its separate reference pool by
H-h steps. The new clocks c_i'=c_i+H-h are still below H, and the
added original prefix is at most

```text
<d,H_(H-h)> <=sum_i a_i[G^c_i'(J_i)-G^c_i(J_i)].
```

Exactly this quantity is deducted from the new reference prices.
Hence the total price cannot increase, provided the advanced
reference prefixes G^c_i'(J_i)<=Gamma_J_i are themselves paid.
That proviso also pays the extended original window. A finite
packet must check it; proposed Gamma values alone do not imply it.
This applies to finite fractional stopping plans with separately
purchased pools. It makes no equivalence claim for shared path-space
comparisons or unpaid advanced references.

All these identities are algebraic. Native minus fails the full
finite Green base; native five loses the free contraction. There
is no optional-stopping or independence theorem hiding either loss.
