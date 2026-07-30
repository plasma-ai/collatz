---
name: spine_potential/L528_g2_prime_top_density_kill/leads/aggregate_clearance_is_ledger_visible/evidence
desc: |
  Machine evidence for the ledger-visible aggregate: the exact
  financing equality and the aggregate cancellation on 6,969 honest
  positive-clearance consecutive-pd windows in 2,514 chains (Q
  computed from the orbit's attained D3, never assumed; both
  mutations fail on every window); 6,335 O=0 boundary windows; 4,096
  blocks of the equality enemy grammar with exact NT stabilization
  witnesses; 4,096 rows of the positive rational c=1 branch
  relaxation (exact financing, not an integer orbit); ten honest
  power-of-two completions in five height pairs; 502 exhaustive
  short-word completions; the grammar-inapplicability and
  affine-creature controls. A second driver independently
  reconstructs all ten completion seeds by reversing the parity word.
  Exact int/Fraction, stdlib only; both drivers exit 0 = green.
tags: []
sources: []
created: 2026-07-30T00:07:18Z
updated: 2026-07-30T00:07:18Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/aggregate_clearance_is_ledger_visible/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/aggregate_clearance_is_ledger_visible/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/aggregate_clearance_is_ledger_visible/evidence/independent_completion.py|independent_completion.py]]: Independent reverse reconstruction of the completion seeds; full-orbit clearance replays.

[[spine_potential/L528_g2_prime_top_density_kill/leads/aggregate_clearance_is_ledger_visible/evidence/independent_run.log|independent_run.log]]: Printed output of independent_completion.py, fresh run.

[[spine_potential/L528_g2_prime_top_density_kill/leads/aggregate_clearance_is_ledger_visible/evidence/main.py|main.py]]: The full probe — all battery legs, exact int/Fraction, standard library only.

[[spine_potential/L528_g2_prime_top_density_kill/leads/aggregate_clearance_is_ledger_visible/evidence/run.log|run.log]]: Printed output of main.py, fresh run.

***

## How to run

```sh
python3 -u evidence/main.py /tmp/agg_out
python3 -u evidence/independent_completion.py /tmp/agg_out
```

The positional argument is a scratch output directory for the
structured JSON records (defaults to `output/` beside the script —
point it elsewhere to keep the tree clean). Exit 0 on each = green.
Committed logs carry zero evidentiary weight; re-run to verify.
