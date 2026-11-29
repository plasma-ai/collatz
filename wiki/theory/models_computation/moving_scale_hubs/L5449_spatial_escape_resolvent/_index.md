---
name: theory/models_computation/moving_scale_hubs/L5449_spatial_escape_resolvent
title: "An exact spatial resolvent for complete ternary escape masks"
desc: "The literal odd-image progression yields a quadratic normalization, finite auxiliary stopping time and a complete positive-cost upper interface."
id: "L5449"
statement: "For T_c(n)=n/2 on even n and (3n+c)/2 on odd n, c in {-1,1}, let f_H(n) indicate eventual hitting of [H,infinity), H>=3, and let F(x)=sum_{1<=n<=x}f_H(n), Delta(x)=3 sum_{1<=n<=x,n=(3+c)/2 mod 3} f_H(n)-F(x). Set a=floor(x/2), b=floor((3x+1)/2), g(x)=x(x+1). Then F(x)=F(a)+F(b)/3+Delta(b)/3 and 3g(a)+g(b)=3g(x) for 1<=x<H. The auxiliary chain with probabilities g(a)/g(x),g(b)/(3g(x)), stopped at 1 or >=H, has expected duration <=36 log(floor((3(H-1)+1)/2)) and gives F(x)/g(x)=B+U_+-U_-, with B<=1/H and U_+/- the complete expected sums of +/-Delta(b)_+/(3g(x)). Hence N(R,H)<=R(R-1)/H+R(R-1)U_+(R-1,H) for 3<=R<=H. On 3x+1, cofinal U_+(R-1,R^3)=o(R^(-43/32)) on dyadic R implies boundedness."
status: "proved"
tier: 0
lean: Collatz.L5449.claim
depends_on: ["L5440"]
created: 2026-10-27T08:45:00Z
updated: 2026-11-24T18:27:42Z
---

# An exact spatial resolvent for complete ternary escape masks

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5449_spatial_escape_resolvent/_proof|_proof]]: The literal odd-image progression yields a quadratic normalization, finite auxiliary stopping time and a complete positive-cost upper interface.

***

The mask is the actual eventual-hit indicator of each ordinary integer.
For \(n\ge H\) it is one because time zero is allowed. For a cycle that
stays below \(H\) it is zero. The auxiliary chain is derived from a count
identity; it is not the law of a Collatz trajectory or an independence model.

**Dependency role.** [[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_index|The fixed-root complete-climber floor]]
consumes the resulting upper bound. The spatial identities themselves hold
for both ternary signs and allow their bounded cycles.

The [[research/models_computation/moving_scale_hubs/spatial_escape|spatial-count sketch]]
states the remaining positive residue-cost estimate. There is no unpaid
auxiliary time tail, but the estimate for the actual escape mask is open.


The complete argument is in [[theory/models_computation/moving_scale_hubs/L5449_spatial_escape_resolvent/_proof|the retained proof]].

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]]
reconstructs the declared finite witnesses and exact enclosures. Run:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --maximal-only
~~~

The infinite implication is a prose argument. Finite tests establish no
asymptotic upper estimate.

**Standing.** The declaration named in the `lean:` field,
`Collatz.L5449.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); the
Lean proof of the boundedness implication uses
[[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_index|L5440]].
No `Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the card stays author-recorded (tier 0).

## Roadmap

Author-recorded at tier 0; no independent verification or proof of boundedness
is claimed. [[theory/models_computation/moving_scale_hubs/L5976_positive_spatial_cost_bound/_index|The positive spatial-cost supplier]] remains open.
