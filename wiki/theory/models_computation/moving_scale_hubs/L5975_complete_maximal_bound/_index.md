---
name: theory/models_computation/moving_scale_hubs/L5975_complete_maximal_bound
title: "An open complete adaptive maximum estimate"
desc: "A cofinal subcritical bound on the actual scalar potential maximum would close the fixed-root climber argument."
id: "L5975"
statement: "For the ordinary 3x+1 adaptive schedule and complete scalar maximum A(R) of L5447, there exists an unbounded sequence of dyadic R along which A(R)/R^(45/32) tends to zero."
status: "open"
depends_on: ["L5447"]
created: 2026-10-27T08:45:00Z
updated: 2026-10-27T09:15:07Z
---

# An open complete adaptive maximum estimate

[[theory/models_computation/moving_scale_hubs/_index|..]]

***

[[theory/models_computation/moving_scale_hubs/L5447_scalar_credit_maximum/_index|The scalar maximum consumer]]
proves that this would imply boundedness. The separate eventual hypothesis
\(A(R)=O(R^{11/8})\) would imply the stronger uniform record bound
\(M(n)=O(n^{63})\). No such rate follows from the critical cofinal
assertion alone.

The [[research/models_computation/moving_scale_hubs/maximal_potential|maximal sketch]]
retains complete source identities and the actual greedy arithmetic-cell
schedule. Finite tests certify zero maximum excess at the declared ternary
cutoffs. They do not prove the cofinal assertion. The explicit local control
shows that short-cell facts alone cannot supply it; unrestricted-depth
integer arithmetic remains available.


## How to test

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared finite evidence]]
is run by:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --maximal-only
~~~

It tests exactly the declared finite domains. It cannot establish the
asymptotic or all-input assertion.

## Roadmap

The assertion is open and has no verification tier. No proof of boundedness,
strict-weakness classification or keystone claim is supplied.
