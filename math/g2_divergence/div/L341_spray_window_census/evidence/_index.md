---
name: g2_divergence/div/L341_spray_window_census/evidence
desc: |
  Machine evidence for L341's census core: exhaustive orbit-free
  per-block down-window census at j = 10, 12 (--full adds j = 14),
  exact integers -- the pin, word rigidity and the per-word cap, the
  Theorem T3 bound, cheap-E confinement, and the no-skip return,
  checked on every returned window.
tags: []
sources: []
created: 2026-07-24T12:16:04Z
updated: 2026-07-27T15:38:40Z
---

# g2_divergence/div/L341_spray_window_census/evidence

[[g2_divergence/div/L341_spray_window_census/_index|..]]

[[g2_divergence/div/L341_spray_window_census/evidence/main.py|main.py]]:
Exhaustive orbit-free census of every down-exit window of B_j = [2^j, 2^{j+1})
at j = 10, 12 (--full adds 14): exact-integer verdicts C1-C5 on every returned
window -- the pin 2^(E+1) > 3^g, word rigidity mod 2^E with the per-word exit
cap, the Theorem T3 per-(g, E) cell bound, cheap-E confinement, and no-skip
first returns. Seconds; j = 14 under a minute.

[[g2_divergence/div/L341_spray_window_census/evidence/verify/_index|verify/]]: Independent second-route attack on the whole L341 spray-window census row.

***

`main.py` (deterministic, exact integer arithmetic, exit 0 =
green; seconds quick, under a minute with `--full`) enumerates
every odd exit in B_j with a downward Syracuse step, follows the
excursion to first return, and checks C1-C5 of the census core on
every window, per word class and per (g, E) cell.
