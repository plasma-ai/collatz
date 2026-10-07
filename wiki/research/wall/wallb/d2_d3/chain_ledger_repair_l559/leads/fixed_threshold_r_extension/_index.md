---
name: research/wall/wallb/d2_d3/chain_ledger_repair_l559/leads/fixed_threshold_r_extension
desc: |
  Lead: the backward constructor's per-exhibit threshold is
  independent of chain length. At a fixed chain end z the validity
  minimum M'_r is one integer for every r >= 2, with M'_1 = 2 M'_2,
  so lengthening a chain sharpens the osc(gamma)/r budget at no
  threshold cost. Seeded near 2^100 the same construction reaches
  r = 20 with the threshold pinned at bit-length 160: the region
  above 2^85 is untouched because the fixture hardcodes its seed at
  2^60, not because the construction fails there.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-27T13:28:23Z
updated: 2026-10-07T21:14:38Z
---

# research/wall/wallb/d2_d3/chain_ledger_repair_l559/leads/fixed_threshold_r_extension

[[research/wall/wallb/d2_d3/chain_ledger_repair_l559/leads/_index|..]]

***

**Where it points.** L559 pins each committed exhibit at the minimum of its
\(r\) validity points, and records that those seven minima all lie below
\(2^{85}\). That inventory bound is a property of the *committed fixture*,
not of the construction: the constructor's ladder wrapper starts its chain-end
search at a hardcoded \(2^{60}+6\) and steps upward only on failure (the
committed end \(z=1351079888211148762\), about \(1.17\cdot2^{60}\), is its
eleventh step), so every committed exhibit terminates just above \(2^{60}\).
Driving the same backward construction from a chain end near
\(2^{100}\) produces both-ends-shallow chains immediately, with every horizon
link verifying.

Two structural facts emerge, and the second is the one worth chasing:

1. **The threshold is set by the chain end alone.** For a fixed admissible end
   \(z\), the validity minimum \(M'_r=\min(x_1,\dots,x_r)\) is *the same
   integer* for every \(r\ge2\), and \(M'_1=2M'_2\) exactly. The reason is
   visible in the constructor: the final doubling is applied only at the last
   backward stage, so \(x_2,\dots,x_r\) stay odd and \(x_r\) is always the one
   odd predecessor of \(z\) that the first stage builds, independent of how many
   further stages are placed above it — unless a later stage falls back to
   replacing its head by \(4^{b}\) times itself, which would raise \(x_r\); the
   committed and probed minima show no such bump at \(x_r\), and the
   explanation does not show that \(x_r\) is the minimum.
2. **Therefore length is free.** Because \(M'_r\) does not move with \(r\),
   lengthening a chain sharpens the budget \(\delta\le\operatorname{osc}
   (\gamma)/r\) while the admissible threshold \(n_0\le M'_r\) stays put. Budget
   and threshold are not in tension, which is what makes the direction
   attractive.

**What it rests on.** A raised-floor probe of the tracked constructor at floor
\(2^{100}\), from the chain end \(z=1267650600228229401496703205382\): chains
exist at \(r\in\{1,2,3,5,8,12,16,20\}\), every horizon link independently
re-verified, both endpoints \(\equiv2\pmod4\), start bit lengths
\(161,240,339,736,2192,10278,48379,225551\), and the validity minimum pinned at
\[
  M'_{r\ge2}=809337809518771380812758362264825584319267066433
\]
(bit length 160) for every \(r\ge2\), with \(M'_1=2M'_{r\ge2}\). This is
computational evidence at a single seed and \(r\le20\) — it is not a proof of
existence at every floor, and it establishes no unbounded-length statement.

**What would upgrade it.** A proved construction supplying, for every \(n_0\),
both-ends-shallow hop chains with all validity points at or above \(n_0\) *and
arbitrarily large \(r\)*. That is exactly the obligation L559's statement
declines to assert and its roadmap defers, and it is the obligation the
backward-construction lane
([[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/_index|L247]]) would have to
discharge. The observations here narrow that obligation usefully: per-floor
existence at moderate \(r\) is cheap, so the whole difficulty concentrates in
making \(r\) unbounded at a fixed end — and fact 1 says the threshold will not
degrade while that happens. The start bit lengths above grow steeply
(\(161\to225551\) by \(r=20\)), so the first real obstruction to probe is
whether that growth stays finite-but-fast or jams at some length.

**What it does not say.** Nothing here changes what L559 states. L559 pins the
seven committed exhibits at their actual thresholds, and those thresholds are
what they are. A per-floor probe at finitely many lengths is not an
all-\(n_0\) conclusion, and this lead asserts none.
