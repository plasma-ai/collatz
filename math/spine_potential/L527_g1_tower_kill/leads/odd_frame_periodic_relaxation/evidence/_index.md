---
name: spine_potential/L527_g1_tower_kill/leads/odd_frame_periodic_relaxation/evidence
desc: |
  Exact-arithmetic re-derivation of the received object's arithmetic
  layer: the owned primes and their partition, the per-prime label
  identity, the two product unions with F2 the smaller, the payment
  margins against the received tower-family demand, the arena frame's
  factorization, denominator shape, trio, and poor-over-rich ordering,
  the absence of any named elementary relation between the two demands,
  and a 4096-subset negative-control sweep. Eighteen checks, fractions
  only, under a second.
tags: []
sources: []
created: 2026-09-04T07:54:41Z
updated: 2026-09-04T07:54:41Z
---

# spine_potential/L527_g1_tower_kill/leads/odd_frame_periodic_relaxation/evidence

[[spine_potential/L527_g1_tower_kill/leads/odd_frame_periodic_relaxation/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/odd_frame_periodic_relaxation/evidence/main.py|main.py]]: Exit-determining driver: eighteen named exact-arithmetic checks over
the label identity, the partition, both unions and their ordering, the
margins, the two recorded demands and the arena trio, and the
label-subset negative controls; exit 0 only when all pass.

***

`main.py` (`python3 main.py [--quick]`, under a second, `Fraction`
arithmetic plus the shared `tools.Checker`, deterministic; the full run is
the default) prints one line per named check and the `ALL CHECKS PASS`
summary, and exits 0 exactly when every one of the eighteen checks passes.
Every verdict path is integer or `Fraction` arithmetic; no floating point
and no decimal display anywhere. The default run sweeps all `4096` label
subsets of `Q12` for the negative controls; `--quick` sweeps the `792`
seven-element subsets only. Exit 0 certifies the arithmetic layer the lead
card states — never the received construction's covering-system semantics
(label legality, the single-use discipline, the fibre-demand derivation,
`R*`, `s_p`, `Π`, `margin`), which the driver does not reconstruct.
