# L582 verification-record audit

This is an independent audit of the frozen L582 **adoption record**, not a
re-verification of the row's mathematics. It uses:

- `git cat-file` committed-object resolution for the card's durable references;
- last-letter-first inverse branch reconstruction from each certified
  power-of-two endpoint; and
- direct integer replay of all 2,036 committed completion certificates.

That route neither rebuilds the pooled verifier's residue-cylinder tables nor
uses its baby-step/giant-step generator. The source-shape check separately
confirms the card's claim that the author and pooled verifier use different
generation algorithms.

All arithmetic is exact Python integer arithmetic. There are no floats,
random choices, numerical tolerances, network reads, or capped enclosures.
Tested with Python 3.13.12; Python 3.11 or newer is sufficient. The environment
uses only the standard library, so `pip freeze` is empty.

From this worktree root, reconstruct the frozen input entirely from committed
bytes and run:

```sh
NODE_DIR=.fractal/main.collatz.g2p.verify_g2p_pool4
FROZEN="$NODE_DIR/tmp/l582_record_frozen"
VENV="$NODE_DIR/tmp/l582_record_venv"
mkdir -p "$FROZEN"
git archive 97dee8c3ceefca73a2079e4a4250a6d240d02449 | tar -xf - -C "$FROZEN"
python3 -m venv "$VENV"
"$VENV/bin/python" "$NODE_DIR/harness/l582_record/audit_record.py" \
  --repo-root . \
  --root "$FROZEN" \
  --commit 97dee8c3ceefca73a2079e4a4250a6d240d02449
```

The normal run must print three record findings, `EXPECTED_FINDINGS=3`, and
`L582_RECORD_AUDIT_PASS`.

Sensitivity teeth (each must exit nonzero):

```sh
"$VENV/bin/python" "$NODE_DIR/harness/l582_record/audit_record.py" \
  --repo-root . --root "$FROZEN" --tooth corrupt_first_E
"$VENV/bin/python" "$NODE_DIR/harness/l582_record/audit_record.py" \
  --repo-root . --root "$FROZEN" --tooth ignore_adoption_gap
"$VENV/bin/python" "$NODE_DIR/harness/l582_record/audit_record.py" \
  --repo-root . --root "$FROZEN" --tooth ignore_recipe_gap
"$VENV/bin/python" "$NODE_DIR/harness/l582_record/audit_record.py" \
  --repo-root . --root "$FROZEN" --tooth ignore_grader_gap
```

The first corrupts a completion certificate. The other three suppress one
record finding apiece; the expected-finding-set gate must then fail. Thus the
leg does not pass regardless of either the certificate data or the adoption
defects it reports. A genuinely complete corpus-local adoption bundle, a named
second grader, or a self-contained literal rerun recipe would likewise remove
the corresponding finding and force a re-adjudication rather than silently
passing this frozen-record audit.
