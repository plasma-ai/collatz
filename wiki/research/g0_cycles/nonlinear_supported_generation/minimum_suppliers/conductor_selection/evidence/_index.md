---
name: research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/conductor_selection/evidence
desc: "Exact arithmetic for transfer reach, polynomial lifts, binary charge selection and native controls."
tags: []
sources: []
created: "2026-10-29T13:26:56Z"
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/conductor_selection/evidence

[[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/conductor_selection/_index|..]]

[[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/conductor_selection/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/conductor_selection/evidence/main.py` from the repository root. The default recomputes all declared finite panels and the retained witnesses. It uses Python integer and Fraction arithmetic and the repository Checker, with no scratch dependency. The helper checks remain active under optimization. Use one CPU and a 4-GiB ceiling; the full check takes a few minutes. `--quick` explicitly omits the large panels. The written proofs establish the unbounded statements; finite success proves no ordinary source selector. Generated logs and data go only to ignored `output/`.

`assets/README.md` and `util/README.md` describe the files in those
folders.
