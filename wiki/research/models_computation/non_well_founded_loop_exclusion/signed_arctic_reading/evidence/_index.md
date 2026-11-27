---
name: research/models_computation/non_well_founded_loop_exclusion/signed_arctic_reading/evidence
desc: "Standard-library independent checks and the preserved extraction for the focused scalar reading."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T21:05:08Z
---

# research/models_computation/non_well_founded_loop_exclusion/signed_arctic_reading/evidence

[[research/models_computation/non_well_founded_loop_exclusion/signed_arctic_reading/_index|..]]

[[research/models_computation/non_well_founded_loop_exclusion/signed_arctic_reading/evidence/main.py|main.py]]: ...

***

The independent [entry point](main.py) checks exact finite identities and
instances described in the [report](../report.md). It uses Python integers
and rational arithmetic, a fixed sampling seed for two explicit segments, and
only the standard library. It imports neither supplied checker nor repository
mathematics. Explicit exceptions report failed obligations even under optimized
Python. It requires `-I -S` and checks that no checkout is on `sys.path`.

From the repository root, run:

```sh
env -u PYTHONPATH uv run --no-sync python -I -S wiki/research/models_computation/non_well_founded_loop_exclusion/signed_arctic_reading/evidence/main.py
```

The entry point is marked manual because it requires the isolated interpreter
flags in this command. The full run takes a few seconds and prints reproducible
finite results. No saved output is required. There is no reduced mode. The script
declares its four-state automaton and all finite domains directly, regenerates
the two positive integer witnesses, and replays every edge. These declarations
are the exact inputs. The code also gives the complete large integers in its
output; their displayed summaries in the report are not substituted for a
fresh computation.

Meaningful failure cases include a changed adjacent-swap sign, an incorrect
overlap subgroup, a lost finite automaton path, treating an ineligible fast
component as an output contributor, a wrong support phase, a broken affine
endpoint formula, a shift subtracted at only one length, or a broken control
cycle edge. The all-dimension support proof and probability limits are
mathematical arguments in the report and are not inferred from these tests.

The [manifest](assets/manifest.json) records source paths, frozen date and
extraction cuts. The files under `assets/frozen/` preserve the examined text.
The manifest's revision identifier is omitted and its extract paths are rebased
into `frozen/`; no mathematical extract is edited. The two supplied evidence
files there are retained as inspected source, not enrolled or authorized runtime
dependencies.

The L5354 program occupies its proof's relative target, `frozen/evidence/main.py`.
The combined premise and ledger excerpt is a literal text asset at
`frozen/premises.md.txt`, preserving its source-ledger link as printed. Both
arrangements retain the exact examined bytes.
