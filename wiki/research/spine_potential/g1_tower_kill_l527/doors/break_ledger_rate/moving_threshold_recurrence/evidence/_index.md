---
name: research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/moving_threshold_recurrence/evidence
desc: |
  Exact geometric and exit-conditioned nulls with mutations, the complete
  exit and block censuses with independent controls, four mandatory schedules,
  saturated-coset and H2 witnesses, and endpoint-count assembly checks.
  Finite diagnostics only; no divergent-orbit rate law is certified.
tags: []
sources: []
created: 2026-10-20T01:24:19Z
updated: 2026-10-20T01:24:19Z
---

# research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/moving_threshold_recurrence/evidence

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/moving_threshold_recurrence/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/moving_threshold_recurrence/evidence/main.py|main.py]]: ...

***

Run [main.py](main.py) from the repository root:

```sh
uv run --no-sync python \
  wiki/research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/moving_threshold_recurrence/evidence/main.py
```

The default run regenerates the prescribed census on `1<=seed<100000`
with its fixed extras and cap 500000, then the payment comparison. It also
replays the four schedule controls, certifies the fresh-prime probe's finite
factor supports by trial division, and checks the normalized unit relation
and exponent recovery. The geometric reference uses exact finite residue
classes, with eight active conditioning or threshold mutations. Source-pd
checks impose the necessary next-anchor inequality and an explicit two-hop
score filter; neither computes the full suffix-conditioned distribution.

`--quick` retains all null and schedule checks, reduces the new payment
census to seed maximum 2000 and the bridge sweep to seeds below 100, and
omits the old full censuses and factor calibration. `python -O` leaves the
new checks active. `--output-dir PATH` selects disposable output; no cached
result is an input. The original block and order controls use the prepared
SymPy dependency. No installation is performed.

All verdicts use exact integers or rational numbers; displayed decimal
residuals are descriptive. Large rational summaries use hexadecimal
numerators and denominators to avoid interpreter limits on decimal output.
These are exact numbers, not checksums. The ESS import, its unbounded word
count, and the infinite schedule arguments are prose dependencies. The
finite checks test their algebra and retained witnesses; passing them does
not prove the missing recurrence-to-payment implication.
