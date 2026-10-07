---
name: research/g2_divergence/realization/level3_density_barrier_l113/doors/strict_rise_2_to_3
desc: |
  Open door: does the barrier strictly rise from level 2 to level 3
  (gamma-model_2 < gamma-model_3)? The certified caps rise (0.6118
  -> 0.7875) but caps are upper bounds; the certified level-3 floor
  3881/10000 sits below the level-2 cap, and Lemma P gives only
  non-strict monotonicity. Routes: a level-3 floor above
  log2(191/125), or per-schedule LOWER bounds on rho at k = 3 (a
  rise only as certified by stationary witnesses).
  Bears on the sup question sup_k gamma*_k = 1.
tags: []
sources: []
status: open
created: 2026-07-23T22:00:00Z
updated: 2026-10-07T22:33:19Z
---

# research/g2_divergence/realization/level3_density_barrier_l113/doors/strict_rise_2_to_3

[[research/g2_divergence/realization/level3_density_barrier_l113/doors/_index|..]]

***

**Status: open.**

**The question.** Remark S of
[[theory/g2_divergence/realization/L113_level3_density_barrier/_index|L113]]
establishes that the level-1 to level-2 rise is genuine
(gamma-model_1 = 0 < 283/1000 <= gamma-model_2, by
[[theory/g2_divergence/c2/L15_congruence_counting_class/_index|L15]]'s
certified floor) and that the CERTIFIED CAP sequence rises at level 3
(0.7875 > 0.6118). What it does not establish is a genuine rise
2 -> 3: gamma-model_2 < gamma-model_3.

**Why it is open.** Two gaps compose. First, the certified values are
minima of certified UPPER bounds on rho over stationary schedules; no
per-schedule lower bounds exist, so the true level-3 optimum could sit
at or below the level-2 one. Second, the certified level-3 floor
(3881/10000, L15's row) is below the level-2 cap log2(191/125), so the
floors do not separate the levels either. Lemma P with its Corollary P1
(L113's _proof.md section 6) gives gamma-model_2 <= gamma-model_3 --
non-strict only.

**Routes in.** (1) Raise the level-3 floor past log2(191/125): a
stronger level-3 certificate row would separate the levels
unconditionally. (2) Lower-bound the steered optimum at k = 3: a
per-schedule LOWER bound on rho(T_sigma) over all 19683 schedules
(e.g. by trace or cycle-mass arguments on the 27-state automaton)
exceeding 191/250 would show no level-3 stationary witness can match
the level-2 cap -- a rise of the model-barrier as certified by
stationary witnesses. (3) Non-stationary schedules: the swept subclass
is stationary; whether schedule freedom beyond stationarity changes any
optimum is unexplored at every level.

**Stake.** A proven strict rise pattern k -> k+1 feeding the Lemma P
chain is the natural mechanism route toward sup_k gamma*_k = 1; a
proven non-rise (some level where the optimum stalls) would be the
first evidence the sup stalls below 1. Either answer moves the decisive
open question of the counting program.
