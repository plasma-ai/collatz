---
name: theory/g2_divergence/L13005_canonical_native_endpoint_prices
title: "Canonical comparison prices retain both native endpoint factors"
desc: "An exact endpoint-content formula replaces a raw ordinary-gcd criterion, with a completely paid positive full-H2 counterexample and scoped canonical-insertion tests."
tags: []
sources: []
id: L13005
statement: |
  Let x=2^r3^h a and y=2^r'3^h' b be positive integers, with a,b
  prime to6, g=gcd(a,b), L,O nonnegative integers and
  C=2^L y-3^O x!=0. For the comparison between3^O x/2^L and y,
  put m2=min(r,L+r'), m3=min(O+h,h'), G=2^m2 3^m3 g.
  Its complete price is Jstar=(G/2^L)(ab/g^2)non6(C/G).
  If x to y is an actual L-step positive shortcut-three interval
  containing O>0 odd steps, then h'=0,L>r,v2(C)=r,3 does not divide C,
  and Jstar=abC/(2^L g^2)>=(3^O x/2^L)b/(3^(h+1)g^2).
  For n=85(2^54-1)/81, the canonical pair born at cuts0 and6 pays
  at6 and7 with C_a=1,C_v=2,c=1/2,C_J=1,eta=15/16 and4Jstar<X.
  Its endpoints are prime to3 with ordinary gcd85, full pd depth2
  at the source, first descent7 and arrival at1 at62.
status: proved
tier: 0
depends_on: [L12988]
created: 2026-10-30T12:18:36Z
updated: 2026-10-30T12:26:40Z
---

# Canonical comparison prices retain both native endpoint factors

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13005_canonical_native_endpoint_prices/_proof|_proof]]: Complete author-recorded proof of L13005, with the finite and source-conditioned scopes separated.

[[theory/g2_divergence/L13005_canonical_native_endpoint_prices/evidence/_index|evidence/]]: Regenerating exact checks for the declared scope of L13005.

***

**Standing.** Author-recorded, tier0. The [proof](_proof.md) includes all binary
and ternary endpoint factors. The finite witness is checked directly, with
both current leadings and the terminal leading; it is convergent and does not
satisfy the least-divergent-source hypothesis.

**Dependency roles.** [[theory/g2_divergence/L12988_paid_source_schedule_compactness/_index|L12988 gives the complete primitive price for the two transported original values]].

## How to verify

From the repository root run
`uv run --no-sync python -O wiki/theory/g2_divergence/L13005_canonical_native_endpoint_prices/evidence/main.py`.
Default and `--quick` have the same finite coverage:63764 actual interval
checks, the displayed full-H2 witness,46 small primitive CF controls and the
11220 indexed canonical-insertion tests on the fixed large source. The
entry point usually takes a few seconds and uses exact Python arithmetic.

## Roadmap

The price identity and counterexample are complete at author standing.
[[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/native_canonical_prices|The source-sensitive selection of endpoint cores and a useful common divisor]]
remains open, as does acquisition from a noncanonical incoming row.
