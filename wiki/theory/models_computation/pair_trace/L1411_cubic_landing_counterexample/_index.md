---
name: theory/models_computation/pair_trace/L1411_cubic_landing_counterexample
desc: "An exact very close near-return refutes the zero-allowance landing correction 8(log x)^3."
tags: []
sources: []
id: L1411
statement: |
  For the shortcut map T(x)=x/2 at even x and T(x)=(3x+1)/2 at odd x,
  let tau_m=min{t>=1:T^t(m)<m} and c_t(m)=A_t(m)-t/2, where A_t
  counts odd inputs. There are positive integers L>10^100 and m with
  2^L<=m<7*2^L, tau_m=L, and y=T^L(m), such that
  c_L(m)-8*((log m)^3-(log y)^3)>L/400.
  The witness can have (v_2(m+1),v_3(m+1))=(2,0) and
  (v_2(y+1),v_3(y+1))=(0,0). All logarithms are natural.
status: proved
tier: 0
depends_on: [L1409]
created: 2026-10-25T00:00:00Z
updated: 2026-10-25T01:18:53Z
---

# theory/models_computation/pair_trace/L1411_cubic_landing_counterexample

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L1411_cubic_landing_counterexample/_proof|_proof]]: A rational log certificate and one finite parity residue give an explicit symbolic counterexample to the cubic coefficient eight.

[[theory/models_computation/pair_trace/L1411_cubic_landing_counterexample/evidence/_index|evidence/]]: Exact rational-series certificates for the exponents and constants of the symbolic cubic-payment counterexample.

***

This is an author-recorded counterexample to the particular finite-landing
rule c_tau(m)<=8*((log m)^3-(log T^tau(m))^3). The
[[theory/models_computation/pair_trace/L1411_cubic_landing_counterexample/_proof|proof]]
defines one ordinary positive integer by a finite parity residue. A short
rational-series certificate verifies the two very large exponents, without
expanding their parity word or the witness's binary representation.

**Dependency role.**
[[theory/models_computation/pair_trace/L1409_first_descent_obstruction/_proof|L1409's
expanding-prefix word and residue construction]] supplies the actual first
descent. Its size estimate is sharpened using the certified lower bound
on the logarithmic multiplier gap.

This refutes neither every cubic coefficient with an arbitrary fixed
allowance nor every full-unit correction. It does not give a divergent
orbit. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/arithmetic_profile|arithmetic
profile repair]] pays the canonical near-return chains while leaving the
general landing and prefix obligations open.

## Controls and integrality

The finite congruence lift, its positive affine intercept and all its
proper prefixes refer to the same ordinary positive integer. The huge
length does not replace that integer by an infinite word or a 2-adic
realizer. This is a supplier obstruction; no convergence statement is
transferred to the 3x-1 or 5x+1 controls.

## How to verify

Read the proof and run
`uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L1411_cubic_landing_counterexample/evidence/main.py`.
The evidence checks exact rational intervals and the constants used in
the symbolic construction. It does not enumerate the enormous orbit.

## Roadmap

The stated supplier failure is proved at author standing. A uniform
arithmetic landing rule and an all-prefix bound remain open.
