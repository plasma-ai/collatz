---
name: theory/models_computation/tao_power_rate/L1178_fixed_height_fourier_window
title: "L1178: a fixed-height Fourier window"
desc: "A uniform Fourier bound on a fixed composition window around mean two is equivalent to existence of a positive joint mixing rate."
tags: []
sources: []
id: L1178
statement: "For the geometric Syracuse joint law, hypothesis (H) holds with some positive exponential rate if and only if there exist 1<s0<2<R and C,c>0 such that every uniform positive composition of height h into n parts, s0 n<=h<=R n, has primitive Fourier coefficients of modulus at most C exp(-c n). A window rate c implies an (H) rate min(c,I(s0),I(R)), where I(s)=s log 2-s log s+(s-1)log(s-1). Conversely an (H) rate gamma implies every window rate less than gamma-max(I(s0),I(R)) when that difference is positive. The entropy window L1177 implies the corresponding Fourier window with half its exponent."
status: proved
tier: 0
depends_on: []
created: 2026-10-24T23:46:32Z
updated: 2026-10-24T23:46:32Z
---

# L1178: a fixed-height Fourier window

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1178_fixed_height_fourier_window/_proof|_proof]]: Height inversion and a binomial mode bound transfer positive rates in both directions.

***

## Statement and scope

Use the joint law and negative-character convention in
[[theory/models_computation/tao_power_rate/notation|the offset-size definitions]].
For a uniform positive composition of h into n parts put

$$f_{n,h}(\xi)=\mathbb E[e(\xi X_n/3^n)\mid A_n=h].$$

The window estimate in the statement is uniform in n, integer h in the
specified window, and primitive frequencies modulo $3^n$.
The equivalence concerns existence of positive rates, not equality of their
optimal values. Neither the window estimate nor (H) is established.

The [proof](_proof.md) uses exact height inversion and geometric tails.
The implication from
[[theory/models_computation/tao_power_rate/L1177_composition_window_balance/_index|the proposed entropy window]]
is conditional on that open estimate; it does not consume its truth.
Its entropy threshold is not proved necessary for the Fourier window.

## Standing and verification

**Proved, author-recorded (tier 0).** The proof is analytic and has no
numerical premise. No independent review or Lean verification is retained.
Negating the frequency preserves every bound. The result concerns finite
composition laws and does not constrain an individual integer orbit.

## Roadmap

There is no gap in the stated equivalence. The
[[research/models_computation/tao_power_rate/fixed_height_fourier|fixed-height route]]
keeps the actual marked majorant and its unresolved global probability
estimate. A positive rate would feed the conditional density theorem L1150.
