# Verification docket record

## Iteration 57.1

- **Lot 1 — `floor_forced_word_law`:** `refuted-as-stated`.
  Verdict-bearing section:
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md:99`.
  Exact verdict:
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md:761`.
- **Lot 2 — `dual_completion_demand_law`:** `refuted-as-stated`.
  Verdict-bearing section:
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md:775`.
  Exact verdict:
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md:1424`.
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
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md:650` and under
  `.fractal/main.collatz.verify_transfer_ladder/tmp/execute/harness/57.1/reproducibility/`.
- **Independence record:**
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md:58` and
  `.fractal/main.collatz.verify_transfer_ladder/tmp/execute/prev/from_57.1/independence.txt`.

Delivered this iteration: complete contract sections (a)–(e), checklist
verdicts, weakest-step re-derivations, frozen evidence reruns, disjoint
reproductions, exact failing inputs, live dependency checks, independence
facts, and full-word verdicts for Lots 1 and 2.

## Iteration 57.2

- **Lot 3 — `band_to_digit_transfer`:** `refuted-as-stated`.
  Verdict-bearing section:
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md:1442`.
  Exact verdict:
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md:2510`.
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

## Iteration 57.3

- **Lot 4 — `repetition_length_rigidity`:** `refuted-as-stated`.
  Verdict-bearing section:
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md:2541`.
  Exact verdict:
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md:3223`.
- **Exact refuting input:** the arithmetic-tail defect gaps contain the two
  distinct consecutive intervals
  \(5+6+7=18\) and \(18\), refuting the page's gap-sum
  nonrepetition sentence.
- **Structurally disjoint keeper:**
  `.fractal/main.collatz.verify_transfer_ladder/harness/repetition_rigidity_audit.py`.
  Exact rerun command:

  ```sh
  timeout 300s \
    .fractal/main.collatz.verify_transfer_ladder/tmp/venv-57.3/bin/python -u \
    .fractal/main.collatz.verify_transfer_ladder/harness/repetition_rigidity_audit.py \
    --max-length 7 --max-copies 5
  ```

  Command and printed output:
  `.fractal/main.collatz.verify_transfer_ladder/tmp/execute/harness/57.3/lot4/`.
- **Frozen evidence outputs:**
  `.fractal/main.collatz.verify_transfer_ladder/tmp/execute/evidence_outputs/lot4/`.
- **Independence record:**
  `.fractal/main.collatz.verify_transfer_ladder/memory/isolation.md`
  (`Iteration 57.3`) and the Lot 4 `Independence` subsection.

Delivered for Lot 4: whole-statement restatement, sixteen checklist verdicts,
three weakest-step re-derivations, all frozen evidence reruns, a disjoint exact
keeper and red control, live dependency check, repair shape, the four
isolation results, surviving core, and the full-word verdict.

- **Lot 5 — `escape_time_complexity_floor`:** `refuted-as-stated`.
  Verdict-bearing section:
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md:3255`.
  Exact verdict:
  `.fractal/main.collatz.verify_transfer_ladder/REPORT.md:4002`.
- **Exact refuting inputs:** CAP fails at
  \((\gamma,h,K)=(1/4,1,1)\), where
  \(\Phi(2)^4=64<256=(2^1+2)^4\). The cited post-FLOOR family also contains
  the period-11 word \((10)(110)^3\), for which \(p_w(K)\le11\), refuting
  the claimed memberwise exponential-complexity premise.
- **Structurally disjoint keeper:**
  `.fractal/main.collatz.verify_transfer_ladder/harness/escape_complexity_audit.py`.
  Exact rerun command:

  ```sh
  timeout 300s \
    .fractal/main.collatz.verify_transfer_ladder/tmp/venv-57.3/bin/python -u \
    .fractal/main.collatz.verify_transfer_ladder/harness/escape_complexity_audit.py \
    --max-word-n 12 --max-seed 300 --max-n 12 --max-worst-e 2000
  ```

  Command and printed output:
  `.fractal/main.collatz.verify_transfer_ladder/tmp/execute/harness/57.3/lot5/`.
- **Frozen evidence output:**
  `.fractal/main.collatz.verify_transfer_ladder/tmp/execute/evidence_outputs/lot5/main/`.
- **Independence record:**
  `.fractal/main.collatz.verify_transfer_ladder/memory/isolation.md`
  (`Iteration 57.3`) and the Lot 5 `Independence` subsection.

Delivered in iteration 57.3: complete contract sections for Lots 4 and 5,
each with whole-statement restatement, sixteen checklist verdicts,
weakest-step re-derivations, every frozen evidence rerun, a structurally
disjoint exact keeper and loud red control, live dependency check, precise
defect and repair shape, all four isolation results, surviving core, and a
full-word verdict.

Delivered against the five-lot mission: all five lots are closed, in docket
order, `refuted-as-stated`. No mathematical or report obligation remains.
Final gates, authorized commit, commissioning-parent announcement, and node
finish are the only operational closure steps still open.
