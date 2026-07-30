---
name: g1_tower/L594_exit_regime_r1_r2/evidence
desc: |
  The witness family and the exit census, carried from the rank-1
  door: bar_currency_witness.py (the near-critical family's exact
  bracket and pd flags) and exit_price_probe.py (THEOREM U and the
  cofactor identity on every census anchor hop, the regime/exit
  classification, schedules, mutations), with the entry point pinning
  R-1's full-corpus census counts.
tags: []
sources: []
created: 2026-07-30T02:55:00Z
updated: 2026-07-30T02:57:02Z
---

# g1_tower/L594_exit_regime_r1_r2/evidence

[[g1_tower/L594_exit_regime_r1_r2/_index|..]]

[[g1_tower/L594_exit_regime_r1_r2/evidence/bar_currency_witness.py|bar_currency_witness.py]]:
The near-critical witness family (single-anchor pd hop, gap 1,
near-critical landing depth): for d = 6, 10, 20, 40, 80 the constructed
seed's first two anchors are both globally pd, E = 1, and the exact
bracket m_0 < 4·m_1 certifies |Δlog2 m| < 2 while Q_0 = 3d' − 2 grows —
every verdict an exact integer comparison, floats only in printed
renderings bracketed by exact inequalities.

[[g1_tower/L594_exit_regime_r1_r2/evidence/exit_price_probe.py|exit_price_probe.py]]:
The exit census (default bounds --seed-max 100000 --step-cap 500000, the
door's corpus): THEOREM U and the cofactor identity checked on every
anchor hop, the near-critical regime and generalized-exit classification,
the mandatory schedules, the height composition, and eight planted
mutations that must fire — exact integers or Fraction in every verdict.

[[g1_tower/L594_exit_regime_r1_r2/evidence/exit_price_results.json|exit_price_results.json]]: ...

[[g1_tower/L594_exit_regime_r1_r2/evidence/main.py|main.py]]: The entry point: runs bar_currency_witness.py and
exit_price_probe.py (default census bounds) and requires, beyond
both probes' own green verdicts, that R-1's full-corpus census
counts reproduce exactly — 1,888,645 anchor hops with zero
failures, 1,354,874 generalized exits, the exit classification, and
a firing wrong-divisor mutation.

***

Both probes are carried from the rank-1 door
(math/spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/evidence/,
their home of origin, where the door's census block still runs them
together with its independent re-implementations); this claim's copies are
the claim's own runnable record, and `main.py` is the claim's gate. The
statement's 152,980-hop wild sub-corpus stratification is a recorded
census fact of the 3.4 exit census; its corpus generation is not part of
the committed probes, and `main.py` pins the full-corpus counts instead.
Expected runtime: minutes, dominated by the census sweep.
