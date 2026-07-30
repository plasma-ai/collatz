# Verification docket record

## Iteration 57.1

- **Lot 1 — `floor_forced_word_law`:** `refuted-as-stated`.
  Verdict-bearing section:
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md:77`.
  Exact verdict:
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md:739`.
- **Lot 2 — `dual_completion_demand_law`:** `refuted-as-stated`.
  Verdict-bearing section:
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md:753`.
  Exact verdict:
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md:1402`.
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
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md:39` and
  `.fractal/main.collatz.verify_transfer_ladder/tmp/execute/independence.txt`.

Delivered this iteration: complete contract sections (a)–(e), checklist
verdicts, weakest-step re-derivations, frozen evidence reruns, disjoint
reproductions, exact failing inputs, live dependency checks, independence
facts, and full-word verdicts for Lots 1 and 2.

Open in the five-lot mission: Lots 3, 4, and 5 remain to be attacked in
docket order in later iterations. The node is not finished.
