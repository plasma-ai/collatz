20.2

# Execute record

## AUDIT orientation

- Central product: `REPORT.md`, especially
  `## Lot 2 (L571) — verdict`.
- Detailed incremental ledger and printed-output paths:
  `tmp/execute/RECORD.md`.
- Preserved harness: `harness/lot2_l571/`; exact reruns, disjointness, and
  falsifiers: `harness/lot2_l571/README.md`.
- Load-bearing finding: L571 imports the arbitrary-finite-\(U\) MARF scope
  from L167, but its off-density-zero-set proof establishes AP survival only
  for the standard four/five families.  L167 explicitly requires per-form
  augmentations for window-tuned \(u=x+2^K\); L571 supplies no survival
  argument for them.

## Exact rerun commands

From the worktree root, after the frozen-input bootstrap in the harness README:

```sh
NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
PY="$NODE/tmp/venv/bin/python"
H="$NODE/harness/lot2_l571"
ART="$NODE/tmp/artifact"

"$PY" "$H/affine_attack.py" \
  --depth 24 --radius 4095 --lift-depth 12
"$PY" "$H/ledger_attack.py" \
  --representative 1 7 --representative 2 8 --representative 4 10 \
  --max-layer-depth 12
"$PY" "$H/citation_fit_attack.py" \
  --l571-index \
    "$ART/math/wall/wallb/d4_d5/L571_affine_collapse_repair/_index.md" \
  --l571-proof \
    "$ART/math/wall/wallb/d4_d5/L571_affine_collapse_repair/_proof.md" \
  --l167-proof \
    "$ART/math/g0_cycles/L167_marf_no_decrease_certificate/_proof.md" \
  --max-k 12 --t-count 4 --w-count 64
PYTHONPATH="$ART/tools" "$PY" \
  "$ART/math/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/main.py"
PYTHONPATH="$ART/tools" "$PY" \
  "$ART/math/g0_cycles/L167_marf_no_decrease_certificate/evidence/main.py"
```

## Delivered versus open

Delivered whole against the stamped plan: `REPORT.md` has all six required
L571 sections, the complete 16-item checklist, exactly one full verdict word
within the lot, the filing-time live-ledger check, and the harness index.  The
three independent legs and both frozen author baselines were freshly rerun;
every displayed count in the report is carried by a named output and every
verifier leg executes mutation controls.

Open by design: Lots 3–5 remain on the pooled docket.  They were outside this
plan and no partial report stubs or harnesses were started.
