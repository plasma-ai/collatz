---
name: theory/g0_cycles/L10338_exact_run_valuation
desc: "The shared odd cofactor gives an exact 2-adic run law, but every finite local run type still occurs at ordinary positive sources."
tags: []
sources: []
id: L10338
statement: |
  Let m be 3 or 5 and c odd. Suppose a positive odd integer affine
  orbit has a finite run of a>=0 exponent-one steps, a step of exponent
  e>=2, then a finite run of b>=0 exponent-one steps. At the respective
  run starts n,n', define positive odd cofactors v,v' by
  (m-2)n+c=2^(a+1)*v and (m-2)n'+c=2^(b+1)*v'.
  Then m^(a+1)*v+c*(2^(e-1)-1)=2^(b+e)*v' and
  b+e=2+nu_2(a+1-alpha_c(v,e)), where
  alpha_c(v,e)=(log(c*(1-2^(e-1)))-log(v))/log(m) in Z_2;
  the 2-adic logarithm on odd units uses log(-1)=0.
  For m=3,c=1 every local type a,b>=1,e>=2 is realized by infinitely
  many positive odd ordinary sources.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T20:32:00Z
updated: 2026-10-29T20:40:27Z
---

# theory/g0_cycles/L10338_exact_run_valuation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10338_exact_run_valuation/_proof|_proof]]: The shared odd cofactor gives an exact 2-adic run law, but every finite local run type still occurs at ordinary positive sources.

***

**Standing.** Proof recorded at author tier 0. No independent verification
or formal verification is claimed.

[[theory/g0_cycles/L10338_exact_run_valuation/_proof|The argument]] supplies the exact hypotheses, derivation
and limitations.

## Roadmap

The logarithmic coordinate preserves exact run valuations. A global
use must additionally constrain the same ordinary cofactor at both
incidences. The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/repeated_blocks/_index|research account]]
keeps that compatibility gap separate from the local identity.

## How to verify

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/repeated_blocks/evidence/_index|shared exact evidence]] states the default-full
command, explicit inputs, complete finite domains and compression arguments.
Finite checks do not replace the symbolic proofs or establish the open
ordinary-cycle assertions.
