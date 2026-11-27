---
name: theory/g2_divergence/L4511_refined_ternary_source_pullbacks
title: "Refined ternary guards for original-source pullbacks"
desc: "Two literal pullbacks inside n=0 mod729 reach B-transformed targets and give conditional descent at the original source."
tags: []
sources: []
id: L4511
statement: |
  Let T(x)=(3x+1)/2 for odd positive integers and x/2 for even ones,
  and B(x)=x+T(x)+T^2(x)-T^4(x)-T^5(x). In each of the following
  two cases m is an integer with 0<m<n and has the stated literal
  parity word, whose endpoint is B(T^k(n)).
  (i) If n has parity prefix 11111011011 and n=37502676 mod43046721,
  let m=(35651584n-69920577)/43046721. Its word is
  11111111111101110001100010100110, of length 32, and k=6.
  (ii) If n has parity prefix 11111011011011 and n=32076 mod177147,
  let m=(139264n-270459)/177147. Its word is
  111111101101110001011110010, of length 27, and k=9.
  If, in either case, the whole future from T^6(n) is a concatenation
  of 110 and 1110, then m has a divergent H2 orbit. Hence a least
  positive divergent H2 source cannot satisfy these hypotheses.
status: proved
tier: 0
depends_on: [L4500]
created: 2026-10-26T20:22:08Z
updated: 2026-10-26T20:22:08Z
---

# Refined ternary guards for original-source pullbacks

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4511_refined_ternary_source_pullbacks/_proof|_proof]]: Exact source congruences and branch identities prove two strict original-source contractions; a whole D23 future supplies transfer.

***

**Standing.** Author-recorded proof, tier 0. Exact symbolic identities and
ordinary positive replay support the finite statements; no independent
review is asserted.

Both guards lie inside $n=0\pmod{729}$, whereas the nontrivial guard of
[[theory/g2_divergence/L4509_arithmetic_later_target_pullback/_index|L4509's later-target formula]]
is $n=558\pmod{729}$. These formulas therefore cover additional
conditional source classes. They compare against the original $n$.

The entire-tail condition, through
[[theory/g2_divergence/L4500_restricted_return_phase_descent/_index|L4500's literal B operation]],
supplies divergence and H2. The finite parity prefix alone supplies neither.

## How to verify

The [proof](_proof.md) gives the affine identities, the ordinary congruences,
and the finite-to-infinite implication. Run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/_index|shared evidence for both source formulas, eight ordinary fixtures and the signed and quinary controls]].

## Roadmap

The stated conditional formulas are complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/prefix_coverage|joint prefix and ternary refinement problem]]
still lacks a source-height argument eliminating all residual paths.
