---
name: research/models_computation/moving_scale_hubs/spatial_escape
title: "Spatial counts and the complete escape mask"
desc: "A quadratic count normalization pays the auxiliary stopping tail and isolates the actual Green-weighted positive residue imbalance."
created: 2026-10-27T08:45:00Z
updated: 2026-10-27T10:17:12Z
---

# Spatial counts and the complete escape mask

***

The [[theory/models_computation/moving_scale_hubs/L5449_spatial_escape_resolvent/_index|spatial resolvent]]
provides an exact upper interface for the same complete-climber problem as the
[[research/models_computation/moving_scale_hubs/maximal_potential|maximal-potential sketch]].
Its auxiliary chain has a proved finite expected duration. The unresolved
input is an arithmetic estimate on the actual complete escape mask, not a
truncated sample of it. All statements here retain author-recorded standing.

## Count identity and complete representation

Let \(f_H(n)\) indicate an eventual hit of \([H,\infty)\) by one ordinary
integer. Set \(F(x)=\sum_{1\le n\le x}f_H(n)\) and
\(\Delta(x)=3\sum_{n\le x,n\equiv2\pmod3}f_H(n)-F(x)\).
For \(a=\lfloor x/2\rfloor\), \(b=\lfloor(3x+1)/2\rfloor\),
the literal even and odd images give

\[
F(x)=F(a)+\tfrac13F(b)+\tfrac13\Delta(b),\qquad 1\le x<H.
\]

With \(g(x)=x(x+1)\), the identity \(3g(a)+g(b)=3g(x)\) gives
probabilities \(g(a)/g(x)\) and \(g(b)/(3g(x))\). The auxiliary chain
stops at 1 or at a state at least \(H\). Its positive logarithmic drift
gives expected duration at most \(36\log D\),
\(D=\lfloor(3(H-1)+1)/2\rfloor\). The complete representation is

\[
F(x)/g(x)=B_H(x)+U_+(x,H)-U_-(x,H),\qquad 0\le B_H(x)\le1/H,
\]

where \(U_\pm\) are the expected accumulated rewards
\((\pm\Delta(b(X_s)))_+/(3g(X_s))\) before stopping. Thus

\[
N(R,H)\le R(R-1)/H+R(R-1)U_+(R-1,H).
\]

**[GAP]** Prove [[theory/models_computation/moving_scale_hubs/L5978_critical_spatial_cost_bound/_index|the critical positive spatial-cost estimate]]:
on cofinal dyadic \(R\), \(U_+(R-1,R^3)=o(1/R)\).
The [[theory/models_computation/moving_scale_hubs/L5977_density_root_cost_consumer/_index|density-root consumer]]
shows that this suffices without a predecessor floor: any unbounded orbit
forces a persistent positive charge, which the exact auxiliary passage
probabilities amplify to at least a fixed multiple of \(1/R\).
The [[research/models_computation/moving_scale_hubs/density_root|complete density-root sketch]]
also gives the exact lower-scale transfer and signed-block alternative.

The distinct stronger
[[theory/models_computation/moving_scale_hubs/L5976_positive_spatial_cost_bound/_index|exponent-43/32 estimate]]
uses the count upper bound displayed above. Together with the
[[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_index|fixed-root boxed floor]],
this would imply boundedness. With the separately qualified
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1|published fixed-root exponent 0.84]],
the weaker cofinal \(o(R^{-29/25})\) would suffice. That source remains
statement-checked and proof-not-verified, with root-dependent threshold.
None of these rates for \(U_+\) is proved.

The signed cost's positive part is within \(1/H\) of
\(N(R,H)/g(R-1)\). Its critical decay condition is therefore equivalent
to the original complete-count condition. This equality supplies no upper
estimate. The unsigned positive cost is a distinct sufficient target.

## Exact first tests and failed sign shortcuts

Every source below the tested ceiling is resolved by an actual upper exit
or internal cycle. Monotone rational Bellman iteration encloses the complete
resolvent using its proved expected-duration bound; there is no uncharged
iteration tail. The table displays approximations to \(R(R-1)\) times
each quantity, not the exact interval endpoints used in the checks.

| Map | \(H\) | \(R\) | Positive cost | Negative cost | Boundary | \(N\) |
| --- | --- | --- | --- | --- | --- | --- |
| \(3x+1\) | 4096 | 16 | 0.69439124 | 0.72434265 | 0.02995141 | 0 |
| \(3x+1\) | 4096 | 64 | 11.29341905 | 3.83418357 | 0.54076453 | 8 |
| \(3x+1\) | 32768 | 32 | 0.00119235 | 0.01325210 | 0.01205976 | 0 |
| \(3x-1\) | 4096 | 64 | 0.10056271 | 0.50083626 | 0.40027354 | 0 |

For \(3x+1,H=4096\), the proposed signs both fail:
\(x=31,b=47\) has \(\Delta(b)=2\), while \(x=18,b=27\) has
\(\Delta(b)=-1\). The first row certifies strictly positive cost even
when the complete exit count is zero. Dropping negative charges is a valid
upper bound, but controlling the resulting overestimate is an open task.

For the minus sign replace residue 2 by residue 1; the same quadratic identity
and stopping proof apply, consistently with bounded cycles. For multiplier 5,
at \(x=100,a=50,b=250\) the normalized quadratic mass is
\(151/101>1\). The same stochastic normalization fails. This is an exact
coefficient comparison, not a proof of quinary divergence.

The next estimate must use the actual mask and its exact odd-image arithmetic.
Pointwise size bounds on \(\Delta\), uniform residue replacement, and
finite parity anti-concentration do not supply the required scale decay.
The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]]
states the complete finite domains and reconstructs all displayed witnesses.
