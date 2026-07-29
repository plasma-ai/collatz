20.1

# Execute record

## AUDIT orientation

- Central product: `REPORT.md`, especially
  `## Lot 1 (L581) — verdict`.
- Detailed incremental ledger and printed-output paths:
  `tmp/execute/RECORD.md`.
- Preserved harness: `harness/lot1_l581/`; command and falsifier contract:
  `harness/lot1_l581/README.md`.

## Exact rerun commands

From the worktree root, after the frozen-input bootstrap in the harness README:

```sh
NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
PY="$NODE/tmp/venv/bin/python"
H="$NODE/harness/lot1_l581"
AUTHOR="$NODE/tmp/artifact/math/g2_divergence/div/L581_supercritical_count_escape"

"$PY" "$H/walk_attack.py" \
  --exhaustive-length 14 --random-cases 10000 --random-length 200 \
  --periodic-length 600 --seed 581326 --widths 0 1 2
"$PY" "$H/mechanical_attack.py" \
  --horizon 8192 --periodic-control-length 600 \
  --minimum-records 10 --minimum-last-s-floor 100
"$PY" "$H/citation_fit.py" \
  --seeds 27 703 6171 77031 --max-shortcut-steps 200000 \
  --max-odd 256 --minimum-distinct-odd 20
"$PY" "$H/scope_audit.py" \
  --author-root "$AUTHOR" --timeout-seconds 30
"$PY" "$AUTHOR/evidence/main.py"
"$PY" "$AUTHOR/evidence/capped_stream.py"
```

## Delivered versus open

Delivered whole against the stamped plan: the report has the header,
independence record, all six required L581 sections, the complete 16-item
checklist, one full verdict, the live dependency check, and the harness index.
All verifier legs are preserved and freshly rerun.  The frozen author outputs
were rerun and their printed counts recorded.

Open by design: Lots 2–5 remain on the pooled docket for later iterations.
They were outside this plan and no empty report stubs were created.
