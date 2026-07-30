20.5

# Execute record

## AUDIT orientation

- Central product: `REPORT.md`, from
  `## Lot 5 (windowed table) — restatement` through
  `## Lot 5 (windowed table) — product`.
- Machine-readable 18-row table:
  `harness/lot5_windowed_table/windowed_table.csv`, SHA-256
  `0a54b76dee8e9d2e541540b56c2757ad07b8fb58300a670d391c037e9684b126`.
- Aggregate and two structurally disjoint legs:
  `harness/lot5_windowed_table/main.py`,
  `leg_a_doubling_scan.py`, and `leg_b_reverse_halving.py`.
- Frozen-convention audit:
  `harness/lot5_windowed_table/convention_ledger.json`.  It records why the
  step-error chain forces the degenerate first rung `(3,2)`, why the primary
  table uses direct doubling offsets, and why the 18 rows are an anchored
  `b=0` slice rather than the full index-carrying family.
- Dual readings:
  `harness/lot5_windowed_table/alternative_halving.csv` and
  `indexed_b1_alternative.csv`.
- Falsifiers:
  `harness/lot5_windowed_table/mutation_results.json`.
- Exact finite consistency rider:
  `harness/lot5_windowed_table/consistency_riders.py` and
  `consistency_riders.json`.  It records the window-sieve scope
  counterexample \(39/3=13@202742\) and all ten exact deep-row \(mW/D\)
  ratios.
- Exact bootstrap, rerun command, arithmetic discipline, and disjointness:
  `harness/lot5_windowed_table/README.md`.
- Detailed printed-output ledger:
  `tmp/execute/RECORD.md`; contract checks:
  `tmp/execute/report_contract_checks.out`.
- Filing-time dependency input:
  `tmp/execute/live_lemmas_parent_lot5.md`, read from parent commit
  `dc7eab8c759a9aad567565a1301e03056373abae`.

## Exact rerun command

From the worktree root, first run the fresh `git archive` and scratch-venv
bootstrap in `harness/lot5_windowed_table/README.md`, then:

```sh
H="$NODE/harness/lot5_windowed_table"
OUT="$(mktemp -d "$NODE/tmp/lot5_rerun.XXXXXX")"
nice -n 5 "$PY" "$H/main.py" \
  --artifact "$ART" \
  --window-offset 0 --window-length 200000 \
  --anchor-three-exponent 0 \
  --expected "$H/windowed_table.csv" \
  --expected-b1 "$H/indexed_b1_alternative.csv" \
  --expected-alternative "$H/alternative_halving.csv" \
  --expected-convention "$H/convention_ledger.json" \
  --expected-mutations "$H/mutation_results.json" \
  --output-dir "$OUT"
"$PY" "$H/consistency_riders.py" \
  --table "$H/windowed_table.csv" \
  --max-modulus 6000000 --max-steps 6000000 --deep-rung-min 5 \
  --output "$H/consistency_riders.json"
```

The final fresh aggregate printed `LOT5_AGGREGATE PASS` in 1.33 seconds.  Both
independent legs emitted byte-identical 18-row tables; the report-to-CSV
comparison printed `REPORT_TABLE_MATCHES_CSV PASS rows=18 empty_rows=2`.
The separate bounded rider printed
`CONSISTENCY_RIDERS PASS subgroup_rows=8 scale_rows=10`.

## Gates read from final output

- The report contract checker printed: lots 1--4 byte-untouched; six unique
  Lot 5 headings; zero Lot 5 claim-verdict words; 18 report/CSV-identical rows;
  two explicit empty rows; exactly one full claim-verdict word in each earlier
  lot.
- AST/JSON/CSV parsing and 15-file Lot 5 Harness-index coverage all printed
  `PASS`; `git diff --check` printed nothing before the explicit pass marker.
- Node memory update printed `Nothing to update`; memory and node lint printed
  no issues (one empty-index note only).
- `scripts/test.sh` printed `lemmas.md is up to date`,
  `No reference issues found`, and `gate battery: all green`.  Its six wiki
  messages are pre-existing notes on untouched frozen project paths.
- `git status --short -- math wiki helm lean tools` printed nothing; there is
  no active Lot 5 process, no `MERGE_HEAD`, no subscription, and no inbox UUID.

## Delivered versus open

Delivered whole against the stamped plan: all five docket products are filed.
`REPORT.md` has Lot 5's six product-adapted sections, its itemized 16-mode
checklist, full 18-row inline table, convention limitations, live dependency
read, fifth isolation result, sealed empty inbox UUID log, and a five-lot
Harness index.  The canonical CSV has one row per rung/sign point, including
two explicit empty `D=1` rows.  Lots 1--4 remain byte-identical to their
audited text.  The non-gating sieve and scale riders required by the plan are
also filed with exact bounds and output.

Open only for the later AUDIT/COMMIT profiles: independent audit of this
EXECUTE state, the priority-7 five-lot summary to the commissioning parent,
the audited-state fingerprint, commit, and finish signal.  EXECUTE sent no
radio and performed no merge or push.
