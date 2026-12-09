---
name: theory/models_computation/moving_scale_hubs/L5287_fixed_horizon_signed_obstruction
title: "An unpaired positive source after every fixed forward horizon"
desc: "All-odd prefixes obstruct uniform finite-time cancellation of the one-step spatial coefficient vector."
id: L5287
statement: "For the shortcut 3x+1 map and x>=4, let d_x(n)=1[n<=x]-1[n<=floor(x/2)]-(1/3)1[n<=floor((3x+1)/2)] on positive integers. For every ell>=1 and every x>=4 divisible by 2^ell, the pushforward of this signed vector under T^ell has coefficient exactly 2/3 at y=3^ell x/2^ell-1; its only source there is n=x-1. Hence no fixed forward horizon makes every coefficient nonpositive for all sufficiently large x. This does not obstruct adaptive forward mergers or signed blocks of length greater than one."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:15:00Z
updated: 2026-12-09T08:08:24Z
---

# An unpaired positive source after every fixed forward horizon

[[theory/models_computation/moving_scale_hubs/_index|..]]

***

Let \(b=\lfloor(3x+1)/2\rfloor\) and \(n=x-1\). The source
\(n\) has \(\ell\) odd steps, since \(x\) is divisible by
\(2^\ell\). Thus \(T^\ell n=3^\ell x/2^\ell-1\), and its
coefficient is \(2/3\).

For any \(\ell\)-step parity word with \(k\) odd steps,

\[
T^\ell z=\frac{3^kz+B}{2^\ell},\qquad
0\le B\le3^\ell-2^\ell.
\]

The upper bound follows by induction: the largest affine numerator is
obtained by choosing an odd step every time. If \(k<\ell\) and
\(z\le b\), this gives

\[
T^\ell z\le
\frac{3^{\ell-1}b+3^\ell-2^\ell}{2^\ell}
<\frac{3^\ell n+3^\ell-2^\ell}{2^\ell}=T^\ell n,
\]

because \(3n>b\) for \(x\ge4\). If \(k=\ell\), the all-odd
affine map is injective, so equality with the target requires \(z=n\).
There are no other sources in the support. This proves the claim for every
such \(x\), an arbitrarily large family for every fixed horizon.

The [[research/models_computation/moving_scale_hubs/signed_cancellation|signed-exit construction]]
permits different forward lengths and actual mergers, which the assertion
does not exclude. It also does not prove that an actual escape flag at the
unpaired endpoint is 1. No finite growth prefix is called divergent.

This is an author-recorded barrier for a specific attempted simplification,
tier 0, without independent verification or a boundedness conclusion. The
[[research/models_computation/moving_scale_hubs/evidence/_index|evidence]]
checks the explicit witnesses through horizon 12; the unbounded family is
proved by the argument above.

## Roadmap

The stated fixed-horizon one-step spatial cancellation obstruction is closed at author standing (tier 0; no independent review or Lean formalization). Developing variable-length forward cancellation and merger constructions in [[research/models_computation/moving_scale_hubs/signed_cancellation|the signed-cancellation construction]] remains open.
