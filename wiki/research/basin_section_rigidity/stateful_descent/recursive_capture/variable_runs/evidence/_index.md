---
name: research/basin_section_rigidity/stateful_descent/recursive_capture/variable_runs/evidence
desc: "Re-runnable exact evidence for L5853--L5857, guard certificates and explicitly finite continuation tests."
tags: []
sources: []
created: 2026-10-28T04:44:00Z
updated: 2026-10-28T05:02:06Z
---

# research/basin_section_rigidity/stateful_descent/recursive_capture/variable_runs/evidence

[[research/basin_section_rigidity/stateful_descent/recursive_capture/variable_runs/_index|..]]

[[research/basin_section_rigidity/stateful_descent/recursive_capture/variable_runs/evidence/main.py|main.py]]: ...

***

Run the full check from the repository root:

```sh
uv run --no-sync python wiki/research/basin_section_rigidity/stateful_descent/recursive_capture/variable_runs/evidence/main.py
```

The default executes all sections: compiler, families, reserve, guards,
repairs and probes. `--section` selects exactly one of these scopes.
Use the same command with `python -O` to confirm that optimization cannot
disable obligations. The implementation uses exact Python integers and
Fractions, the repository Checker API, and no external service, Lean build
or convergence oracle. Typical full runtime is several minutes with memory
below 2 GiB. Every failed comparison produces a nonzero exit.

`util/` contains the finite count decoder, positive-offset recursions,
literal word replayers, finite-domain probes and separate comparisons by
direct forward-word enumeration. `main.py` runs required dependencies before
reading their output. Generated JSON goes only to ignored `output/`.

Required inputs are retained by mathematical role:

- `assets/power_cover.json.gz` is a losslessly compressed JSON list of every
  accepted binary-depth16 cylinder and the unclassified complement. The
  constructor regenerates it, and a separate arithmetic checker verifies all
  8859 certificates without importing the constructor or decoder.
- `assets/zero_head_replays.json` holds 216 original-index parameters for the
  conditional zero-absorption supplier. Cached success flags are not premises;
  every literal meeting and exact endpoint formula is recomputed.
- `assets/joint_stress.json` holds the 30 symbolic mixed-obstruction inputs,
  any paying supplier, and their final reduced zero-head words. Every row is
  regenerated; the 27 unclassified rows are not noncapture certificates.

The [[research/basin_section_rigidity/stateful_descent/recursive_capture/variable_runs/finite_domains|finite-domain account]]
specifies all ranges. The infinite conclusions require the reductions in
the corresponding L5853--L5857 proofs. Separate implementations here remain
author checks, not independent verification or a higher tier. The full suite
passes with optimization enabled. No whole-target conclusion is claimed.
