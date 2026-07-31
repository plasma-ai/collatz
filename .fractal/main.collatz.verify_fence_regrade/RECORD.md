# Verification record pointers

- Blind attack list fixed before audit/grading reads:
  `.fractal/main.collatz.verify_fence_regrade/ATTACK_LIST.md`.
- Incremental execute ledger:
  `.fractal/main.collatz.verify_fence_regrade/tmp/execute/RECORD.md`.
- Lot 1 verdict: **refutation-failed**. Full contract section:
  `.fractal/main.collatz.verify_fence_regrade/REPORT.md`, “Lot 1 —
  schedule-family section of pd_ladder_and_h1_reach.” Disjoint keeper:
  `.fractal/main.collatz.verify_fence_regrade/harness/lot1/disjoint_schedule_space.py`;
  its named red input is `--mutate-head`.
- Lot 2 verdict: **refuted-as-stated**. Full contract section:
  `.fractal/main.collatz.verify_fence_regrade/REPORT.md`, “Lot 2 —
  positional_height_complexity_fence (whole).” Disjoint keeper:
  `.fractal/main.collatz.verify_fence_regrade/harness/lot2/disjoint_lp_and_automaton.py`;
  its named red input is `--drop-hereditary`.
- The shared-edge check is in `.fractal/main.collatz.verify_fence_regrade/REPORT.md`,
  “Cross-lot — Theorem A import vs repaired escape_time_complexity_floor.”
- Open completion gate: the pinned shared ETCF evidence index lacks the
  generated `main.out` link. `wiki update --path math --check` and
  `wiki lint --path math` return 1; the verifier did not repair `math/`.
