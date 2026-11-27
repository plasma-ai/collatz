---
name: theory/models_computation/moving_scale_hubs/L5971_native_quarter_transfer
title: "An open native integrated quarter-peak inequality"
desc: "The tested first-dip repair retains each original source entry and its already paid peak; stronger pointwise variants are false."
id: "L5971"
statement: "For the ordinary 3x+1 map, every dyadic pair 2<=L<R and integer ceiling H>=R satisfies J(R,L,H)<=(R/L)Z(L,H), where J is the joint first-dip future excess of L5970 and Z(L,H)=sum_{L/2<=v<L}(M_H(v)^(1/4)-L^(1/4))_+."
status: "open"
depends_on: ["L5970"]
created: 2026-10-27T08:45:00Z
updated: 2026-10-27T09:15:07Z
---

# An open native integrated quarter-peak inequality

[[theory/models_computation/moving_scale_hubs/_index|..]]

***

[[theory/models_computation/moving_scale_hubs/L5970_native_peak_decomposition/_index|The exact first-dip decomposition]]
defines the joint term using one source's entry \(v_n\) and pre-dip peak
\(a_n\). It does not assume flat entry weights.

The [[research/models_computation/moving_scale_hubs/peak_recursion|complete sketch and failure analysis]]
give a finite positive test for all 104 pairs \(R=2^k\), \(3\le k\le15\),
\(L=2^\ell\), \(1\le\ell<k\), at every ceiling. Exact breakpoint
integration proves that finite statement. It does not imply the assertion
at untested source cutoffs.

Three stronger shortcuts fail on the actual map at \(R=256,L=64\).
Entry 61 has 37 sources, exceeding \(R/L=4\). At height 253 there are
25 late hitting sources but only six low hitting sources, so a pointwise
comparison fails. For capped linear reward at cap 1322 the signed excess is
1840. These failures do not refute the stated quarter-power integral.

Even if this assertion holds, using only a diagonal bound for \(C(L,L^3)\)
leaves the larger ceiling \(H=R^3\) unpaid. The research page states that
remaining gap explicitly. The ternary-minus finite tests pass; actual
quinary native cohorts fail at \(R=1024,L=128\) and 256. Those are finite
controls, not divergent orbits or a proof of the ternary assertion.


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
