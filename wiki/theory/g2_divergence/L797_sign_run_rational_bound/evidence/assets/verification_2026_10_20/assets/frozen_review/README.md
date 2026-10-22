---
desc: "Contents and rerun instructions for the independent L797 examination"
---

# Retained examination

Read [report.md](report.md) for the mathematical findings, exact scopes,
independence facts and verdicts. [read_account.md](read_account.md) identifies
the actual frozen inputs and their provenance.

The mathematical conclusions received **refutation-failed** verdicts.
Two finite-evidence coverage assertions received **refuted-as-stated**
verdicts. The report also distinguishes an integer bit-length proxy from
the exact minimum slack. No tier is asserted by the reviewer.

## Files

- `report.md`: the complete mathematical examination and canonical checklist.
- `read_account.md`: source paths, selected sections and read depth.
- `independent.py`: independent finite checks and negative controls.
- `assets/inputs.json`: all input ranges, conventions, deterministic choices
  and control names used by the keeper.
- `assets/subject/inventory.json`: provenance of the exact supplied text
  snapshots, with their original source selections.
- `assets/subject/mathematics/`: all eight mathematical subject slices.
- `assets/subject/context/`: the three supplied definition, standing and
  finite-evidence context slices.
- `assets/subject/evidence/`: the three complete author drivers and the exact
  selected U A/B prefix. These remain unchanged.
- `assets/l601_at_examination.md`: the narrow dependency reading at verdict
  filing, stripped only of private operational identity lines.

The snapshots identify the reviewed text even if the corresponding original
source pages later change. A `[cut]` marker records a supplied omission;
it is not permission to reconstruct or consume the omitted material.

## Independent rerun

Use Python 3.10 or later; the examination executed the code with Python 3.14.6.
The keeper has no third-party or repository-package dependency. It reads only
its adjacent input file and the named retained pure author functions used in
comparisons. It writes no files.

From the folder containing this README:

```sh
python3 -I independent.py
python3 -I -O independent.py
```

Both commands must exit 0 and emit the same JSON result. The examination
observed this agreement. A complete run takes a few seconds on the examined
environment. The important result fields include:

- `rational.cases = 210`;
- `rational.right_runs = 245550`;
- `rational.relation_checks = 227274`;
- `seed.periodic_codes = 510`, `seed.periodic_sources = 510`;
- `seed.modular_instances = 42`;
- `splice.constructor_comparisons = 13`;
- `splice.anti_checks = 121`;
- `splice.finite_extensions = 33`;
- `splice.copied_flips_in_eight_AC_choices = 0`;
- `coverage.seeded_positive_omission = [1,16,2]`;
- `coverage.ap_omission = [1,6,1]`;
- `slack.strict_log2_bracket = [10,11]`.

These fields state finite domains and observations. No cached JSON output is
needed or read, and none constitutes the proof of an infinite claim.
The exact minimum ratio and its witness are recomputed, not accepted from
an expected digest or an output fixture.

Individual legs can be selected:

```sh
python3 -I independent.py --leg rational
python3 -I independent.py --leg seed
python3 -I independent.py --leg splice
python3 -I independent.py --leg coverage
python3 -I independent.py --leg slack
python3 -I independent.py --leg controls
```

The `coverage` leg succeeds only when it reconstructs the documented omissions
and validates the omitted runs against the actual definition. Its success
therefore corroborates the coverage defect, not the author's exhaustive-scan
wording.

## Deliberately failing controls

Each of these commands must exit **1**, including with optimization:

```sh
python3 -I -O independent.py --control value
python3 -I -O independent.py --control valuation
python3 -I -O independent.py --control seed_constant
python3 -I -O independent.py --control alpha
python3 -I -O independent.py --control pairs
python3 -I -O independent.py --control splice
python3 -I -O independent.py --control endpoint
python3 -I -O independent.py --control coverage
python3 -I -O independent.py --control copied_flip
python3 -I -O independent.py --control slack
```

The report states the exact false obligation in each command. The default
run catches these expected failures internally and reports their names;
the individual commands expose the nonzero failure path. A failure on a
normal leg, or success on an individually requested false control, is
an error. If an individual control's false predicate is unexpectedly
accepted, the command exits 0 and prints `CONTROL ACCEPTED unexpectedly`;
it does not manufacture a failure status after acceptance.

## Supplied programs and execution scope

The four retained author programs were executed in their full supplied modes
using the commissioned frozen import closure and its installed environment.
Their observed outputs and limitations are stated in the report. The U file
is deliberately only the supplied A/B prefix and exits silently on success.
The other three accept `--quick`; no quick-only result is substituted for
the full executions in this report.

The original three drivers import the repository's `tools.Checker` and
`tools.evidence_parser`; the U prefix is standard-library-only. The complete
runtime import inventory is recorded in `read_account.md`. The ordinary
repository environment and those module paths are needed to replay the
original full drivers. Such a replay against later tools is a new execution,
not the historical frozen-runtime observation.

The retained independent rerun above avoids that dependency completely:
all verdict-bearing independent calculations, exact witnesses and source
function comparisons are reconstructible from this folder and the standard
library. No private checkout, branch, launch script, message record, cached
result, or newly acquired source is required.

## Mathematical coverage

Finite samples test the actual definitions and numerical implications, and
expose the evidence defects. The proofs of I.1, U, L797, AP/AC aperiodicity
and unbounded anti-run scores, and the Bernoulli coverage theorem are in
the report. Neither the finite tests nor their agreement with the author
programs prove those universal statements.

This is one independent examination, not a purported second independent
cycle. It does not supply its own grade, kernel verification or tier
promotion. The out-of-scope conclusions are listed explicitly in the report.
