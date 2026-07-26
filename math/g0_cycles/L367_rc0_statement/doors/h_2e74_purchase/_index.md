---
name: g0_cycles/L367_rc0_statement/doors/h_2e74_purchase
desc: |
  Open door: raise the external verification floor from 2^71 to
  2^74 - 1. The executed ROI leg makes this one purchase retire
  three targets at once -- the k-side singleton {R*} (dead at
  ratio 4.33), the m-side m = 92 clearing threshold, and the
  all-upper subclass through m = 98 -- twice as cheap as the
  recorded 2^75 - 1 line.
tags: []
sources: []
status: open
created: 2026-07-23T21:30:00Z
updated: 2026-07-23T21:30:00Z
---

# g0_cycles/L367_rc0_statement/doors/h_2e74_purchase

[[g0_cycles/L367_rc0_statement/doors/_index|..]]

***

**The approach.**
[[g0_cycles/L367_rc0_statement/_index|RC-0 clause (C1)]] is the one
external premise:
every element of a residual cycle exceeds the verified convergence
floor. The dead-test criterion ([_proof.md](../../_proof.md)
section 4) converts a floor raise into cycle kills: an odd count K
dies at floor V once its diophantine margin delta(K) exceeds
K log2(1 + 1/(3V)). The certificate computed on this claim shows
R* = 72,057,431,991 — the unique live silent-regime odd count at
the current floor — dies at V = 2^74 - 1 with ratio 4.33, and
already at V = 2^72 - 1 with ratio 1.08.

**What one purchase buys.** A verified floor at 2^74 - 1
simultaneously (i) retires the k-side singleton {R*}, emptying the
silent regime below q_23; (ii) meets the m = 92 clearing threshold
of
[[g0_cycles/L230_w92_closing_price/_index|L230's corner-cell closing
map]] (clause (C3) route (a) — the recorded certified threshold lies
in (2^73 - 1, 2^74 - 1]); and (iii) clears the all-upper subclass
through m = 98 by
[[g2_divergence/cyc/L237_exact_firing_map/_index|L237's exact firing
thresholds]]. The recorded
alternative at 2^75 - 1 buys the same set at roughly twice the
compute; the 2^74 - 1 line is the efficient frontier.

**Cost model and status.** This is a verified-computation purchase
(distributed convergence verification of the class that produced
the current 2^71 floor), not new mathematics. It stays open until
such a computation exists in published, semantics-pinned form; the
claim's certificate fixes exactly what the purchase discharges and
at what margin. The
[[library/collatz/cycles/_index|cycles shelf's Barina verification
card grounds the semantics of the present computational floor]].
