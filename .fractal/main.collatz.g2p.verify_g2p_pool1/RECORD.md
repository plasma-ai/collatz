20.4

# Execute record

## AUDIT orientation

- Central product: `REPORT.md`, especially
  `## Lot 4 (L563) — verdict`.
- Detailed incremental ledger and printed-output paths:
  `tmp/execute/RECORD.md`.
- Preserved harness: `harness/lot4_l563/`; exact reruns, disjointness,
  exact-arithmetic discipline, and every falsifier:
  `harness/lot4_l563/README.md`.
- Primary refutation: with \(c=-1,w=(1)\), the frozen definitions give
  \(A=1,c_w=-1,r_w=x_{\rm end}=1,Q_w=-2,\gamma_w=1\).  This contradicts
  clause (b)'s nonnegative plus-side telescope and makes clause (c)'s
  signless peel return 2 instead of 1.
- Independent consequence refutation: retaining entries whose normalized odd
  part of \((x+5)/8\) is \(1\) or \(3\bmod8\) halves every departure
  \((k,\mathrm{class})\) cylinder and preserves the full kernel, contrary to
  “the law survives no refinement.”
- Filing-time dependency input:
  `tmp/execute/live_lemmas_parent_l563.md`, read from parent commit
  `dc7eab8c759a9aad567565a1301e03056373abae`.

## Exact rerun commands

From the worktree root, run the bootstrap and five bounded commands in
`harness/lot4_l563/README.md`.  The executed bounds were:

```sh
NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
PY="$NODE/tmp/venv_l563_20.4/bin/python"
H="$NODE/harness/lot4_l563"

"$PY" "$H/transfer_attack.py" \
  --binary-depth 14 --wide-depth 7 --max-letter 6 --large-cases 256
nice -n 5 "$PY" "$H/tail_attack.py" \
  --binary-depth 20 --wide-depth 7 --max-letter 6
"$PY" "$H/departure_attack.py" \
  --bits 26 --max-run 7 --measure-cutoff 64
nice -n 5 "$PY" "$H/gibbs_attack.py"
```

The full scope command and frozen author rerun are in the README because they
name all nine extracted input paths explicitly.

## Delivered versus open

Delivered whole against the stamped plan: `REPORT.md` has all six required
L563 sections, a 16-item checklist, one full Lot 4 verdict word, the
filing-time live-ledger check, the continued independence record, and Lot 4
harness index.  Five independent legs and the frozen full author driver were
freshly run; every verdict-bearing count is in a named printed artifact and
every verifier leg executes named failing inputs.

Open by design: Lot 5, the independent 18-point L568 windowed-table
recomputation, remains the final pooled docket item.  It was outside this plan
and no table or generator was started.
