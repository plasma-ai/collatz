---
name: theory/g2_divergence/L9341_biased_pair_merger_bound
title: "A biased two-adic pair has a bounded merger probability"
desc: "A predictable thinning of one input parity sequence bounds merger probability for a random two-adic half-source pair, with no individual ordinary-source conclusion."
tags: []
sources: []
id: L9341
statement: |
  Fix odd integers q>1 and c, and the two-adic shortcut map with
  branches z/2 and (qz+c)/2. Prescribe input parity e_0=1 and let
  e_1,e_2,... be independent Bernoulli(p) bits, where 1/2<p<1.
  Let n be their unique two-adic source and m=(n-1)/2. The
  probability that T^t(n)=T^s(m) for some nonnegative integers
  t,s is at most (1-p)/p. All individual rational two-adic
  sources form a measure-zero exception in the argument; no
  merger exclusion for an ordinary integer is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:33:01Z
---

# A biased two-adic pair has a bounded merger probability

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9341_biased_pair_merger_bound/_proof|_proof]]: The odd-count discrepancy is a predictably thinned biased walk; nonidentity finite-word mergers pin a rational source.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The
[proof](_proof.md) uses a stopped nonnegative martingale and the countable
set of rational pointwise coincidences. It does not assign a probability
model to ordinary divergent orbits.

## Roadmap

The probability statement is complete. Its null exceptional set contains
every ordinary integer, so it does not close any ordinary supplier or
coasting gap. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/two_adic_models|paired-model account]]
records exact cylinder checks, unrestricted-clock qualifications, and
finite tests after the original source bits end. The linked
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/evidence/_index|evidence entry point]]
checks the finite transducer identities and controls without interpreting
them as an ordinary asymptotic law.
