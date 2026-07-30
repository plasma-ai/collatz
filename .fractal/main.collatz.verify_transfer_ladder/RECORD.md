# Verification docket record

## Iteration 57.1

- **Lot 1 — `floor_forced_word_law`:** `refuted-as-stated`.
  Verdict-bearing section:
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md:89`.
  Exact verdict:
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md:751`.
- **Lot 2 — `dual_completion_demand_law`:** `refuted-as-stated`.
  Verdict-bearing section:
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md:765`.
  Exact verdict:
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md:1414`.
- **Structurally disjoint keeper for both lots:**
  `.fractal/main.collatz.verify_transfer_ladder/harness/exact_transfer_audit.py`.
  Exact rerun command:

  ```sh
  NODE=.fractal/main.collatz.verify_transfer_ladder
  timeout 300s python3 "$NODE/harness/exact_transfer_audit.py" \
    --max-n 6000 \
    --output "$NODE/tmp/execute/harness/57.1/exact_transfer_audit.json"
  ```

  Printed-output record:
  `.fractal/main.collatz.verify_transfer_ladder/tmp/execute/harness/57.1/stdout.txt`.
- **Reproducibility keeper:**
  `.fractal/main.collatz.verify_transfer_ladder/harness/reproducibility_audit.py`.
  Its full exact rerun command and printed output are recorded at
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md:627` and under
  `.fractal/main.collatz.verify_transfer_ladder/tmp/execute/harness/57.1/reproducibility/`.
- **Independence record:**
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md:47` and
  `.fractal/main.collatz.verify_transfer_ladder/tmp/execute/prev/from_57.1/independence.txt`.

Delivered this iteration: complete contract sections (a)–(e), checklist
verdicts, weakest-step re-derivations, frozen evidence reruns, disjoint
reproductions, exact failing inputs, live dependency checks, independence
facts, and full-word verdicts for Lots 1 and 2.

## Iteration 57.2

- **Lot 3 — `band_to_digit_transfer`:** `refuted-as-stated`.
  Verdict-bearing section:
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md:1432`.
  Exact verdict:
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md:2500`.
- **Exact refuting inputs:**
  CAP fails at `(gamma,h,K)=(1/4,1,1)`; the every-real-theta strictness
  clause fails at
  `theta=log_3(7 log_2(3)-10), (a,x,A,B)=(4,3,7,10)`.
- **Structurally disjoint keeper:**
  `.fractal/main.collatz.verify_transfer_ladder/harness/band_digit_transfer_audit.py`.
  Exact rerun command:

  ```sh
  NODE_DIR=.fractal/main.collatz.verify_transfer_ladder
  "$NODE_DIR/tmp/venv-57.2/bin/python" \
    "$NODE_DIR/harness/band_digit_transfer_audit.py"
  ```

  Command record:
  `.fractal/main.collatz.verify_transfer_ladder/tmp/execute/harness/57.2/lot3/COMMAND.txt`.
  Printed-output records:
  `.fractal/main.collatz.verify_transfer_ladder/tmp/execute/harness/57.2/lot3/stdout.txt`
  and the byte-identical `rerun.stdout.txt`.
- **Frozen evidence outputs:** all three archived scripts' stdout is under
  `.fractal/main.collatz.verify_transfer_ladder/tmp/execute/evidence_outputs/lot3/`;
  the exact commands and terminal prints are in the report section.
- **Independence record:**
  `.fractal/main.collatz.verify_transfer_ladder/memory/isolation.md`
  (`Iteration 57.2`) and
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md`
  (Lot 3 `Independence`).

Delivered this iteration: the full Lot 3 contract section, sixteen checklist
verdicts, four weakest-step re-derivations, three frozen evidence reruns, a
structurally disjoint exact reproduction, named red inputs, loud-failure
oracle mutation, live dependency check, exact defect/repair locations, and
all isolation results.

Open in the five-lot mission: Lots 4 and 5 remain to be attacked in docket
order. No partial Lot 4 section was begun. The node is not finished.
