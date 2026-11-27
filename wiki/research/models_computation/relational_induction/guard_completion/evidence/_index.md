---
name: research/models_computation/relational_induction/guard_completion/evidence
desc: "Exact runnable checks for guard completion, native merger macros, finite prefix exclusion, and controls."
created: 2026-10-28T04:55:00Z
updated: 2026-10-28T04:57:44Z
---

# research/models_computation/relational_induction/guard_completion/evidence

[[research/models_computation/relational_induction/guard_completion/_index|..]]

[[research/models_computation/relational_induction/guard_completion/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python`.
The program uses exact standard-library integers and fractions plus the
repository Checker. Its only external mathematical data are the seven
companion words and merger words in the retained paired_refill evidence.
All paths resolve from the script. No cached result or scratch input is used.

The complete default run checks the three-block finite exclusion and an
independent unpruned E<=18 calibration; native prefix guards and odd runs
through length 1000; exact original-price CRT lifts and the unpaid repair;
conditional coverage and guard avoidance; first-crossing sums through length
300; the finite depth-20 helper census; the explicitly bounded two-run
631-bit calculation; and the disjoint-cycle controls. Expected runtime is
under a minute on one CPU and memory below 2 GiB. The --quick option retains
the full coverage. Failed checks exit nonzero even under Python optimization.

These checks calibrate unbounded formulas but cannot establish infinite
coverage or convergence. The proof pages supply every infinite quantifier.
There is no independent verification or formal warrant.
