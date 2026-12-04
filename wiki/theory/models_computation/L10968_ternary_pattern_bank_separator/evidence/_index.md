---
name: theory/models_computation/L10968_ternary_pattern_bank_separator/evidence
title: "L10968 exact certificate replay"
desc: "Solver-free exact replay of all columns, all ordinary paths, the steering boundary and complete native cycles."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-12-04T04:00:12Z
---

# L10968 exact certificate replay

[[theory/models_computation/L10968_ternary_pattern_bank_separator/_index|..]]

[[theory/models_computation/L10968_ternary_pattern_bank_separator/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L10968_ternary_pattern_bank_separator/evidence/main.py
```

`--quick` has the same scope. Expected runtime is a few seconds. The driver
uses only Python's standard library and the shared Checker, with exact
integers and explicit exceptions that remain active under `python -O`.

`assets/certificate.json` retains the complete ordered feature list, eleven
row indices and integer weights, and the exact finite steering/control
inputs. It is an input witness, not a cached solver success. The original
1294 rows are read by repository-relative path from L10953's
`evidence/assets/joint_rows.json`; every intermediate unit and endpoint is
recomputed. All 1561 column prices are computed afresh. No floating-point
solver, network, private scratch input or Lean build is used.

The steering checks use L=33,65,129 and t=4,8,16 with block width two.
The four complete native cycles include all their even vertices. These
checks certify the finite bank and the stated finite instances; they do
not prove a general ternary-reader obstruction or a full rank.

`assets/README.md` and `util/README.md` describe the files in those
folders.
