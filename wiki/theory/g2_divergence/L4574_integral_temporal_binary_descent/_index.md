---
name: theory/g2_divergence/L4574_integral_temporal_binary_descent
title: Conditional binary descent by an integer temporal filter
desc: "An integer linear combination of one source's actual future pays integrality automatically; a positive contracting multiplier and an entirely binary output give a smaller original source. An explicit degree-eight domain has aperiodic tapes."
tags: []
sources: []
id: L4574
statement: |
  Put P=243, Q=128, D=115, lambda=P/Q and F(Qa+s)=Pa+s
  for s in {0,1}. Let y>=107, y=107 mod D, have an infinite
  ordinary integer F-future y_n with digits s_n. For any integer
  polynomial H(X)=sum_(i=0)^d h_i X^i, put
  Y_n=sum h_i y_(n+i), t_n=sum h_i s_(n+i), alpha=H(lambda).
  Then all Y_n are ordinary integers and
  QY_(n+1)=PY_n-Dt_n. If sum h_i=1, 0<alpha<1/2 and every
  t_n is in {0,1}, Y_0 is an original-class integer with
  107<=Y_0<y and its entire F-future is Y_n. The polynomial
  H=-1-X^2+X^4+X^5+X^6+X^7-X^8 satisfies these coefficient and
  slope conditions; its binary-output input language contains
  uncountably many tapes, including aperiodic tapes, witnessed by
  the four branch paths in the proof. No ordinary infinite source
  in that language, or coverage of a least source, is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:44:31Z
updated: 2026-12-04T02:12:50Z
---

# Conditional binary descent by an integer temporal filter

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4574_integral_temporal_binary_descent/_proof|_proof]]: The real shadow controls a fixed integer linear combination of the same actual future; four explicit graph paths provide aperiodic formal inputs for a degree-eight contraction.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
the conditional integer theorem and an explicit branching domain.
It does not prove that a hypothetical least integer source belongs
to this or any other successful filter domain. No independent
review is recorded.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_source_maps/temporal_filters|The source-map analysis records failed coverage and iteration repairs, complete primitive content, and the exact ordinary-prefix image comparison]].
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_source_maps/native_recodings|Native recodings test the remaining arbitrary-return alignment gap]].

**How to verify.** From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py --source-maps-only`.
This rebuilds the graph, replays three fixed ordinary source pairs,
checks full content and the eventual zero line, and enumerates all
integer sum-one second filters through degree19. The infinite
conditional implication is the mathematical proof, not these finite tests.

## Roadmap

The conditional descent and branching example are proved at author
standing. A theorem forcing the entire output to be binary on a
least original source, or a different minimum-dependent construction,
remains open.
