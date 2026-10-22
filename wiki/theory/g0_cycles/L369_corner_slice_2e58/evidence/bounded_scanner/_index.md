---
name: theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner
desc: |
  Exact C/GMP DIP/BUDGET scanner and separate Python checker for the complete
  2^50 and 2^54 corner slices, with the complete 2^55 witness record under
  h55_inputs/. Retained per-candidate witnesses replay forced orbits; distinct
  enumeration geometries check exact coverage and whole-slice accounting. No
  2^58 or 2^60 kill scan is included.
tags: []
sources: []
created: 2026-09-11T23:36:59Z
updated: 2026-10-22T06:18:22Z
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

This probe supplies complete finite certificates for the 2^50 and 2^54 slices
of the L369 corner cell; its
[[theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/_index|h55_inputs/ child retains the complete 2^55 record, an exact DIP/BUDGET witness for each of its 3,841,302 candidates, with its own generator, checker and replay command]].
Its consumer can check each exclusion and the exact coverage from the
retained witnesses, without trusting a success summary or repeating
certificate discovery. These are author checks with no change to the claim's
verification tier; all three slices lie inside the 2^58 exclusion L369 holds
at tier 0 (author-recorded).

The [contract](contract.md) defines the domains, constants, file formats,
acceptance property, independent implementation boundaries, and the missing
inputs at the 2^60 rung. The scanner is [C with GMP](util/scanner.c); the
[separate checker](util/checker.py) uses Python integers and the canonical odd
orbit map. The [driver](main.py) generates and checks exactly its declared
scope, and the [fault controls](util/controls.py) exercise rejection of bad
coverage and certificates.

Run from the repository root with its local uv environment. The default and
`--quick` runs also need a C compiler (`cc`, or the command in `CC`) and GMP,
which `pkg-config` locates; `--replay` needs neither:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/main.py
uv run --no-sync python wiki/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/main.py --replay
```

The default builds the scanner, freshly scans the complete 2^50 and 2^54
cases, checks both outputs in separate processes, and runs the supplied
reference engine in its default full mode (with `--quick` under `--quick`).
It compares the reference enumeration with every actual candidate record,
then exercises invalid-input and depth-cap
controls. `--replay` checks both retained h50/h54 witness files and checker
fault controls; it performs no scanner discovery or reference kill run. Either
mode with `--quick` checks only the complete 2^50 case, containing 332
candidates. Expect seconds for the quick mode and a few minutes for either
full mode, depending on the machine. Neither mode reaches the 2^55 record.

Fresh scanning needs a C11 compiler, GMP development files, and `pkg-config`;
`CC` may select the compiler. The driver resolves GMP flags through pkg-config
and builds under ignored `output/`, or an explicit `--output-dir`. Replay
requires only the repository Python environment. `--metrics` can record
measurement details at a caller-selected private path; they are not evidence.

Retained checker inputs are paired manifests and compressed certificate
streams under `assets/`: `case_2e50.json` with `case_2e50.tsv.gz`, and
`case_2e54.json` with `case_2e54.tsv.gz`. Each stream contains the complete
case, not a sample. The default driver does not overwrite retained assets.
The 2^55 pair, `case_2e55.json` with `case_2e55.tsv.gz`, lives under
`h55_inputs/assets/` and is replayed by `h55_inputs/main.py` (about a minute
for all 3,841,302 witnesses); it is also the input pair the symbolic h55
manifest is bound to.

To check one supplied pair directly, state the expected domain explicitly:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/util/checker.py --height-log2 54 --manifest wiki/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/assets/case_2e54.json --certificates wiki/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/assets/case_2e54.tsv.gz
```

No mode runs the billion-candidate 2^58 kill scan or any 2^60 candidate range.
The reference engine's larger-rung *closed-form census calculations* do not
scan those candidates. The
[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/_index|2^60 door records the missing endpoint and remainder-witness inputs]];
the bounded certificates do not settle that door.
