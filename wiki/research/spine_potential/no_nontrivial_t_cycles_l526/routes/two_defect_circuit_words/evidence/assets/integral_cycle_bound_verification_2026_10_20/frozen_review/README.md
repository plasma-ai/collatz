# Rebuilding this examination

[report.md](report.md) states the exact subject, scope, independence facts,
dependencies and verdicts. [derivations.md](derivations.md) contains the
independent mathematical argument and counterexample attempts. The programs
below verify finite assertions and numerical constants; they do not prove
the infinite theorem by enumeration.

## Files and exact inputs

- `independent_checks.py`: standard-library integer/Fraction calculations,
  inverse circuit compositions, rational Gaussian elimination, backward
  integer segments, cyclic boxes, width sweep, constants and the two ray
  examples. All input domains and controls are literal source definitions;
  there are no external data files, seeds or generated input caches.
- `census_checks.py`: imports only `independent_checks.py` from this folder
  and the standard library. It generates normalized two-defect tuples first
  and then their raw preimages, reconstructing all declared census tables.
  It also checks the fixed witness tuples embedded in `check_fixed`.
- `run_controls.py`: starts each of those two programs both normally and
  under `-O`, then reruns every deliberate mutation in both modes. A control
  succeeds only if the child exits 1 at the exact expected mathematical
  diagnostic. A crash, timeout or different diagnostic fails the runner.
- `assets/subject/integral_cycle_bound.md`: the complete selected frozen
  subject, with the supplied `[cut]` markers unchanged.
- `assets/evidence/`: byte-preserved supplied evidence index and four
  programs. `assets/runtime/` holds their frozen repository import closure.
- `assets/premises/L328.md` and `L328_proof_interface.md`: the supplied
  complete premise statement, selected metadata/rows and consumed proof
  interface.
- `assets/source_map.json`: maps each preserved input to its original
  repository path and exact extraction scope. Runtime-only files were
  imported, not source-read, in this examination.
- `replay_author.py`: ordinary-clone launcher for the preserved supplied
  evidence, with checkout import-path removal and a check that every
  repository import resolves inside the preserved runtime.

The independent checks require only the standard library. They were run
with CPython 3.14.6. The preserved supplied runtime additionally needs the
repository's already-prepared locked dependencies; no installation step
is part of these rerun instructions.

The primary-source fidelity reading concerns the JIS article 23.3.5,
printed pages 1, 2, 3 and 16, identified in the report. Held primary images
and the copyrighted source extracts are not copied into this fileable
package. They are not inputs to any numerical program here. The report
records the consumed source assertion and its qualification; it does not
claim to reproduce the external computation behind it.

## Independent checks

After filing, from an ordinary repository root, set:

```sh
review_dir=wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/evidence/verify/integral_cycle_bound
```

Run:

```sh
uv run --no-sync python -I "$review_dir/independent_checks.py"
uv run --no-sync python -I "$review_dir/census_checks.py"
uv run --no-sync python -I "$review_dir/run_controls.py"
```

If the review is stored elsewhere, set `review_dir` to that folder; keep
the files together. The programs resolve their own sibling inputs and do
not depend on a private checkout or previous execution.

The first program prints these exact coverage figures:

- 336 patterns, 208 positive whole conductors, repeated-conductor signs
  176/32, and 707 cyclic readings.
- 2,048 positive odd entrances and three expanding repeated runs.
- Cyclic-box counts 40, 640 and 8,320, with positive whole cells split
  2,776/578 by repeated-conductor sign.
- 8,191 first positive width cells; maximum at \((K,A)=(7621,12079)\),
  with \(1024<B<2048\).
- Endpoint comparisons for \(r=1,\ldots,17\), 153 mixed-exponent pairs
  and relaxation examples at \(k=200,400\).

Its last line is `INDEPENDENT CHECKS PASS`. The census program reports
44,100 raw tuples, 35,280 normalized tuples, 21,826 positive normalized
cells, the two negative integral hits stated in the report, and the
fixed witnesses. Its last line is
`ALL FULL-CENSUS FIGURES REPRODUCED`.

The control runner's final line must be:

```text
ALL 30 FAILURE CONTROLS REJECTED; ALL FOUR BASELINES PASS
```

Individual negative controls can be inspected directly, for example:

```sh
uv run --no-sync python -I "$review_dir/independent_checks.py" --control run_index
uv run --no-sync python -I "$review_dir/census_checks.py" --control conductor
```

These two commands must exit **1**, respectively printing
`CHECK FAILED: negative Q recurrence / preceding-run index` and
`CHECK FAILED: full-conductor rejection`. The report lists every other
control and its false mathematical input. Their expected nonzero status
is distinct from a successful baseline.

All checks are deterministic and use exact integers or Fractions.
They write no result files, read no cached success summaries and use no
`assert` for mathematical obligations. The control runner is sequential.
The finite domains require no long search.

## Preserved supplied evidence

The original supplied evidence was executed during the examination through
the commission's mandatory isolated launcher. The code and runtime retained
here are byte-identical copies of those inputs. The portable
`replay_author.py` below is provided for later ordinary-clone execution:
its runtime preflight and false-Checker control were exercised during this
review, while mathematical executions used the mandatory examination
launcher. This distinction avoids representing an unexecuted launch route
as an observed mathematical run.

```sh
uv run --no-sync python -I "$review_dir/replay_author.py" --preflight
uv run --no-sync python -I "$review_dir/replay_author.py"
uv run --no-sync python -I -O "$review_dir/replay_author.py"
uv run --no-sync python -I "$review_dir/replay_author.py" --quick
uv run --no-sync python -I "$review_dir/replay_author.py" --entry integral_cycle.py
uv run --no-sync python -I "$review_dir/replay_author.py" --tuple 1 3 3 2 5 3 0 1
uv run --no-sync python -I "$review_dir/replay_author.py" --tuple 5 2 5 4 2 1 0 1
```

The preflight checks twenty-five repository modules and does not check
mathematics. The corresponding observed mathematical runs returned,
in order, 1,770, 1,770, 1,739, 1,539, 18 and 25 checks, all with exit
0. A fresh replay must reproduce the obligations, not merely compare
those final counts. Both tuple modes intentionally omit the width,
cyclic-box and general integral-bound modules.

The shared-Checker negative control is:

```sh
uv run --no-sync python -I "$review_dir/replay_author.py" --checker-control
```

It must exit nonzero and identify `deliberate false obligation` as failed.
The launcher refuses a repository import outside the preserved runtime;
it does not silently use the checkout's current `tools` package.

The preserved source index's original direct-root command is historical
input, not a request to bypass this import isolation. No broad repository
gate, source acquisition, external computation or Lean build is needed to
rerun the retained evidence.

## Mathematical limits of a rerun

The exact finite domains and expected figures are assertions that these
programs can refute. They are not an enumeration of every tuple below the
general fixed-\(r\) height bound. The positive finite boxes contain no
nontrivial integral cycle; actual finite integer segments test local
entrance identities instead. The six-defect ray examples do not prove its
eventual statement; the derivation does. L328's published input and
Hercher's published floor remain qualified premises as stated in the
report, regardless of any successful execution here.
