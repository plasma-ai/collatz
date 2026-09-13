---
name: theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner
desc: |
  Exact C/GMP DIP/BUDGET scanner and separate Python checker for the complete
  2^50 and 2^54 corner slices. Retained per-candidate witnesses replay forced
  orbits; distinct enumeration geometries check exact coverage and whole-slice
  accounting. No 2^58 or 2^60 kill scan is included.
tags: []
sources: []
created: 2026-09-11T23:36:59Z
updated: 2026-09-13T04:56:25Z
---

# theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/_index|..]]

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/contract|contract]]: Computational contract for the bounded corner scanner: exact finite domains,
certified constants, certificate semantics, complete candidate and interval
accounting, independent checker implementation, and larger-rung limitations.

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/_index|h55_inputs/]]: Complete ordered h55 PINCH-complement inputs with 3,841,302 exact DIP/BUDGET
witnesses, a separately computed congruence census, rejection controls,
reproducible construction, and explicit incomplete-input semantics.

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/main.py|main.py]]: ...

***

This probe supplies complete finite certificates for the two smaller slices of
the L369 corner cell. Its consumer can check each exclusion and the exact
coverage from the retained witnesses, without trusting a success summary or
repeating certificate discovery. These are author checks with no change to
the claim's verification tier.

The [contract](contract.md) defines the domains, constants, file formats,
acceptance property, independent implementation boundaries, and the missing
inputs at the 2^60 rung. The scanner is [C with GMP](util/scanner.c); the
[separate checker](util/checker.py) uses Python integers and the canonical odd
orbit map. The [driver](main.py) generates and checks exactly its declared
scope, and the [fault controls](util/controls.py) exercise rejection of bad
coverage and certificates.

Run from the repository root with its local uv environment:

```sh
uv run --no-sync python collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/main.py
uv run --no-sync python collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/main.py --replay
```

The default builds the scanner, freshly scans both complete cases, checks both
outputs in separate processes, and runs the supplied reference engine with
`--full`. It compares the reference enumeration with every actual candidate
record, then exercises invalid-input and depth-cap controls. `--replay` checks
both retained witness files and checker fault controls; it performs no scanner
discovery or reference kill run. Either mode with `--quick` checks only the
complete 2^50 case, containing 332 candidates. Expect seconds for the quick
mode and a few minutes for either full mode, depending on the machine.

Fresh scanning needs a C11 compiler, GMP development files, and `pkg-config`;
`CC` may select the compiler. The driver resolves GMP flags through pkg-config
and builds under ignored `output/`, or an explicit `--output-dir`. Replay
requires only the repository Python environment. `--metrics` can record
measurement details at a caller-selected private path; they are not evidence.

Retained checker inputs are paired manifests and compressed certificate
streams under `assets/`: `case_2e50.json` with `case_2e50.tsv.gz`, and
`case_2e54.json` with `case_2e54.tsv.gz`. Each stream contains the complete
case, not a sample. The default driver does not overwrite retained assets.

To check one supplied pair directly, state the expected domain explicitly:

```sh
uv run --no-sync python collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/util/checker.py --height-log2 54 --manifest collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/assets/case_2e54.json --certificates collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/assets/case_2e54.tsv.gz
```

No mode runs the billion-candidate 2^58 kill scan or any 2^60 candidate range.
The reference engine's larger-rung *closed-form census calculations* do not
scan those candidates. The
[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/_index|2^60 door records the missing endpoint and remainder-witness inputs]];
the bounded certificates do not settle that door.
