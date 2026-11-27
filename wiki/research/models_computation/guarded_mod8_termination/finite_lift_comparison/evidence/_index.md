---
name: research/models_computation/guarded_mod8_termination/finite_lift_comparison/evidence
desc: "Re-runnable exact evidence for the joint comparison, finite lift, large-order transfer and fixed-denominator obstruction."
tags: []
sources: []
created: 2026-10-25T02:32:00Z
updated: 2026-10-25T02:39:20Z
---

# research/models_computation/guarded_mod8_termination/finite_lift_comparison/evidence

[[research/models_computation/guarded_mod8_termination/finite_lift_comparison/_index|..]]

[[research/models_computation/guarded_mod8_termination/finite_lift_comparison/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/finite_lift_comparison/evidence/main.py
```

The default run reconstructs the K6/K8 complete joint counts, all four
additional walls, every attained coset in the four declared families,
their exact brackets, the finite kernel and group identities, and the
finite-state normality checks. It compares reconstructed counts with
the retained exact witnesses in `assets/`, and fails on any obligation
even with Python optimization enabled. NumPy and the repository Python
environment are required; no network, solver installation or Lean is used.
Run single-threaded; a 5 GiB ceiling is sufficient. Runtime is on the
order of a minute. `--quick` omits complete-tail reconstruction and says
so; it does not verify the computational claims in full.

`assets/inputs.json` declares the walls, coset families and cyclic controls.
`joint_counts.json` and `coset_counts.json` retain all exact raw count
arrays. `coset_inputs.json` retains each actual parity word, numerator,
denominator and orbit representative; the default run reconstructs these
as well. Outputs and summaries are disposable under ignored `output/`.

The evidence checks exact integer and rational calculations. It does
not certify universal asymptotic or matrix-comparison arguments; those
depend on their written proofs. The positive cyclic controls remain
uncertified. No independent examination or termination certificate is claimed.
