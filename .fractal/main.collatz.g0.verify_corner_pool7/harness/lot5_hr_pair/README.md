# Lot 5 HR-pair verifier harness

This harness reads only a `git archive` extraction of
`95fc8d11302a29f2171f09b9a0c0d9e8fedb5c4d`.  It uses exact integers and
`fractions.Fraction`; decimal text is display-only.  Python 3.13 and the
standard library are the complete dependency set.

From the repository root, with an absolute Python interpreter:

```sh
NODE=.fractal/main.collatz.g0.verify_corner_pool7
python3 -m venv "$NODE/tmp/lot5_hr_venv"
PY="$NODE/tmp/lot5_hr_venv/bin/python"
timeout 1800 env PYTHONPATH="$NODE/harness/lot5_hr_pair" \
  "$PY" "$NODE/harness/lot5_hr_pair/audit.py" \
  --root "$NODE/tmp/frozen" --scratch /tmp/lot5_audit
timeout 1800 env PYTHON="$PY" bash "$NODE/harness/lot5_hr_pair/controls.sh" \
  "$NODE/tmp/frozen" /tmp/lot5_controls
timeout 1800 env PYTHON="$PY" bash "$NODE/harness/lot5_hr_pair/rerun.sh" \
  /tmp/lot5_author
```

Use fresh, nonexistent `/tmp` destinations for each invocation.

`audit.py` runs six adjudicating legs: frozen-page/label fidelity; independent
CF/reframing/sharpness; norm/crossover; secondary (F)/(G2)/(S); false-content
engine screening; and the recorded live-ledger dependency inventory.  It
prints `AUDIT PASS legs=6 findings=10 ...` and
`VERDICT refuted-as-stated`.

`controls.sh` plants thirteen failures, covering every one of the six legs.
It prints `CONTROLS PASS fired=13 legs_covered=6`.

`rerun.sh` archives fresh committed copies of all four author engines, requires
four byte-identical regenerated JSON payloads, and requires all seven
advertised author controls to return nonzero.
