---
name: theory/spine_potential/paid_excursion/L12961_bounded_rational_tail_shadow
title: "L12961: A bounded rational literal tail with nonrational carry series"
desc: "A bounded rational literal tail with nonrational carry series."
tags: []
sources: []
id: L12961
statement: |
  Start c_0=5/4. Choose epsilon_u=1 when c_u<2 and zero otherwise,
  and set c_(u+1)=(3c_u-1)/2 at an odd letter and c_u/2 at an even letter.
  Let lambda_0=1 and lambda_(u+1)=3^epsilon_u lambda_u/2. Then
  1<c_u<5/2, the reduced denominator is 2^(u+2), every coefficient prefix
  satisfies lambda_u>=1, and lambda_u grows exponentially. With formal
  original m=27, Gamma=113/4, the positive real path x_u=Gamma lambda_u-c_u
  follows these literal affine branches and has normalized limit Gamma.
  Its odd and even carry sums are respectively 5/4 and 1/4, but its literal
  four-block series G(z)=sum b_n z^n/3^O_(n+1) is nonrational. The word is
  not admitted by the displayed ordinary original: it prescribes odd at
  time 2, when the actual orbit of 27 is at 62. It is a formal control,
  not an integer survivor or a refutation of L12956.
status: proved
tier: 0
depends_on: [L8999, L12958]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T04:53:20Z
---

# L12961: A bounded rational literal tail with nonrational carry series

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12961_bounded_rational_tail_shadow/_proof|_proof]]: A bounded rational literal tail with nonrational carry series.

***

The [complete author argument](_proof.md) is recorded at tier 0.
There is no independent review or formal verification.

[[theory/spine_potential/paid_excursion/L8999_survivor_future_tail_bound/_index|L8999 supplies the shifted-tail convention]]; [[theory/spine_potential/paid_excursion/L12958_critical_energy_divergence/_index|L12958 consumes the nonrational summable control]].

## Verification

[[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/evidence/_index|The exact evidence and its finite scope]] retain
the required original sources, vectors, endpoints and controls. The analytic
proofs are textual; finite checks do not prove an asymptotic estimate.

## Roadmap

The stated assertion is proved at author scope. It supplies no native
asymptotic upper payment. [[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/_index|The full source-payment argument]]
states the remaining gap and the tested repairs.
