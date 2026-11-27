---
name: theory/g2_divergence/L13003_unit_defect_one_reset_limit
title: "Unit-divisor defect-one resets have logarithmic savings"
desc: "The dyadic valuation of 3^j plus or minus one rules out fixed-power prices for a specific native reset family at unbounded height."
tags: []
sources: []
id: L13003
statement: |
  Let u,i,j be positive integers and R=u2^i,S=3^j be coprime,
  gcd(u,6)=1, and |R-S|=1. Set H=max(R,S) and CS=non6(RS(R-S)).
  If i>=3 then R-S=-1, j is an odd multiple of2^(i-2), and
  CS/H=(1-3^(-j))/2^i>1/(8j). If i<=2 then CS/H>=1/4.
  Consequently, for fixed K,B,delta>0, no such pair at sufficiently large
  X can satisfy both H<=K X^4 and CS/H<=B X^(-delta).
  For the exact full-period family j=2^(i-2), i>=3,
  1/(8j)<CS/H<1/(4j).
status: proved
tier: 0
depends_on: []
created: 2026-10-30T09:59:31Z
updated: 2026-10-30T09:59:31Z
---

# Unit-divisor defect-one resets have logarithmic savings

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13003_unit_defect_one_reset_limit/_proof|_proof]]: Exact dyadic orders turn this native near-equality family into an inverse-logarithmic price floor.

***

**Standing.** Author-recorded, tier 0. The elementary [proof](_proof.md)
uses only the exact dyadic valuation of powers of3. No logarithmic-form
estimate or effective numerical onset is claimed.

The scope is divisor1, defect magnitude1 and the orientation u2^i/3^j.
Proper incoming divisors, varying defects, other orientations and joint
blocks lie outside it. [[theory/g2_divergence/L12999_adaptive_source_exchange_blocks/_index|L12999 includes finite successful members and a following proper-divisor reset]].

## How to verify

Read the proof. The complete finite reset probe under
[[theory/g2_divergence/L12999_adaptive_source_exchange_blocks/evidence/_index|L12999's evidence]]
also checks the full-period inequalities for i=3,...,14. These samples
illustrate the theorem and do not replace its asymptotic proof.

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/adaptive_native_blocks|The variable-block mechanism]]
must select timely nontrivial incoming divisors or different supported
defects. Full H2/global-leastness forcing of that selection is open.
