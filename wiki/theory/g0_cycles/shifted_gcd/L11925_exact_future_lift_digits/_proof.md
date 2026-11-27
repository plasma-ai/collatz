---
name: theory/g0_cycles/shifted_gcd/L11925_exact_future_lift_digits/_proof
title: "Proof: Exact future lift digits"
desc: "Exact future lift digits."
tags: []
sources: []
created: "2026-10-29T18:15:00Z"
updated: 2026-10-29T18:20:58Z
---

# Proof: Exact future lift digits

***

Each prescribed input has odd core. The last image at an odd offset is
even, so Y/2 is an integer. Lifting beta by M*e changes Y by 2P*e.
The next input has exact valuation s precisely when

    Y/2+P*e = 2^(s-1) modulo 2^s.

P is odd, so there is exactly one residue e in [0,2^s). It gives the
least representative in the extended dyadic class. In particular e=0
means the same ordinary source continues, not a freely selected carry.

The CRT formula for t is immediate. If beta' is the least extended
dyadic representative, write beta'=beta+2^F*delta, 0<=delta<2^E.
The source rho belongs to that class iff t=delta modulo 2^E. Under
2^E>=3^R both t and delta lie in [0,2^E), so the congruence is equality.
Without the exponent comparison, equality is not justified.

At actual K the additional invariant physical class is 5|Z and Z=K
modulo a=3^266. Combine the future class with K modulo a, then with
zero modulo five, to obtain its least member modulo 5*a*2^F. For a full
past retain alpha modulo 3^R instead. Lifting such a source by
5*3^R*2^F changes the endpoint by 10*3^R*P. This preserves the past
and five filter, but an original zero source still requires Z below its
original complete-context modulus. No estimate for the accumulated digits
or for the lifetime of that one source follows from these identities.
