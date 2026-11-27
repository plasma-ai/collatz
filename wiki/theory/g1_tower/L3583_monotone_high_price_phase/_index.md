---
name: theory/g1_tower/L3583_monotone_high_price_phase
desc: A complete positive-integer interval between deep pd runs refutes monotonicity of the maximizing high-price binary-energy exponent.
tags: []
sources: []
id: L3583
statement: |
  Put E_8(z)=sum_R (length(R)-8)_+ over the maximal binary one-runs of
  z>=0, and let a_lambda(B) be the least maximizer over integers a>=0 of
  E_8(3^a B-1)-(161/100)a, for a positive odd B. For the shortcut
  3x+1 map, call a time t present-dominated (pd) when
  3v2(x_t+1)-2t=max_{u>=t}(3v2(x_u+1)-2u). Suppose positive integers
  d0,d,G,m give m odd, x=2^d m-1, B0=2^G x+1 divisible by 3^d0,
  n=2^d0(B0/3^d0)-1, and B1=3^d m. Suppose n and its iterate
  x=T^(d0+G)(n) are pd, every pd time from n through x has depth
  greater than 8, and d>2(G+d)/5. Then a_lambda(B1)<=a_lambda(B0).
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:07:17Z
---

# theory/g1_tower/L3583_monotone_high_price_phase

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3583_monotone_high_price_phase/_refutation|_refutation]]: Exact CRT prefixes and certified price maxima exhibit high-price phase renewal on a complete deep pd interval.

[[theory/g1_tower/L3583_monotone_high_price_phase/evidence/_index|evidence/]]: Deterministic integer reconstruction, global pd certificates, and exhaustive high-price maxima for two retained CRT witnesses.

***

**Standing.** Refuted at author standing, tier 0, by the exact positive
integer construction in the [refutation](_refutation.md). The high-price
phase rises from 0 to 128. The proof and executable certificates have not
been independently reviewed or formally verified.

The two banks are exits of actual odd runs of one positive integer.
The counterexample has minimum pd depth 13 through its second anchor.
It is a terminating finite witness, not an H1 orbit. It refutes the
displayed local monotonicity assertion, not an eventual or accumulated
bound along an orbit whose pd depths tend to infinity.

**How to verify.** Read the refutation and run the
[[theory/g1_tower/L3583_monotone_high_price_phase/evidence/_index|exact integer and exhaustive high-price certificates]].
Every reported high-price maximum includes a decreasing upper-tail proof.
Low-price values are only candidate lower bounds.

## Roadmap

The stated monotonicity assertion is refuted. The
[[research/spine_potential/g1_tower_kill_l527/price_transport/_index|signed-energy supplier]]
still needs low-price finiteness and a bound that pays for upward phase
changes on one actual H1 orbit; no local phase credit supplies that bound here.
