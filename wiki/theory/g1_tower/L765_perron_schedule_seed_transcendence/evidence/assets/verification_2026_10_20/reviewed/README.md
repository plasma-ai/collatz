# Reconstructing the examination

Read [report.md](report.md) for the scoped verdict, source defect, conditional
arithmetic assumptions and isolation qualification. Read
[derivations.md](derivations.md) for the three mathematical derivations, and
[source_counterexamples.md](source_counterexamples.md) for the exact infinite
counterexamples. Those mathematical arguments require no finite experiment.

The subject selections were frozen on 2026-10-20 at 05:02:43 UTC. Their exact
project-authored contents are retained under `assets/`, including the
`[cut]` markers. The originals' repository-relative paths and selection
boundaries are recorded in the report. No uncut author page, source theorem,
later correction or later edit is silently substituted.

## Independent finite checks

From this directory, run:

```sh
python3 -I -B independent_check.py
python3 -I -B control_check.py
```

Both programs use only the Python standard library, write no files and perform
no network access. They were tested with Python 3.14.6. The paths of the input
files are resolved relative to the keeper, so moving this whole directory
does not change the mathematical inputs. An explicit alternative input path
can be supplied with `--inputs PATH`.

The first command runs the full 16,384-bit computation. A quick run is:

```sh
python3 -I -B independent_check.py --quick
```

Quick mode uses 2,048 bits; it retains the same 80-value recurrence window
and 20-block comparison against a 22-block finite future. It is not equivalent
to the full prefix check. The full run reported 132 explicit checks and the
case details in the report. Expected carrier term counts in full mode are
39, 34 and 24; in quick mode they are 25, 21 and 11. These are observations
about the exact retained cases, not a universal truncation prescription.

The control runner starts optimized quick runs sequentially. It requires
each of eleven named bad calculations to exit 1 at the expected obligation,
then requires a positive unmutated run to exit 0. It does not accept an
unrelated crash as a successful control. Each individual control is also
available directly, for example:

```sh
python3 -I -B -O independent_check.py --quick --fault normalization
python3 -I -B -O independent_check.py --quick --fault clearance
```

Both example commands are supposed to **fail with exit 1**. All names are
listed by `--help` and their exact changes are in the keeper. Every check
remains active under `-O`; no mathematical obligation uses a bare `assert`.
A window or cutoff failure raises instead of reporting a capped computation
as a certificate.

The independent routes are reverse affine composition, polynomial-ring
exponent generation, graph paths, fraction-free elimination, a polynomial gcd,
and interval-maximum queries. The report contrasts them with the supplied
driver's routes and states the limits of their independence.

## Exact input inventory

`assets/inputs.json` contains:

- the full \(5\times5\) matrix, in row order;
- the witness, double and nonproportional initial columns;
- the displayed six positivity rows and three carrier exponent columns for
  the witness.

The keeper computes all remaining data. It reads no result cache. The word
starts at the first displayed run, the seed sign is negative, and the carrier
division retains \(N_0\) extra bits. These conventions are part of the input,
not choices left to the person rerunning it.

The finite controls do not prove spectral asymptotics, functional or value
independence, a source theorem, infinite future-maximality, or transcendence.
Their exact mathematical scope is finite identities and prefixes. The
derivations state which infinite claims follow separately and under which
arithmetic assumptions.

## Supplied-program reproduction

`assets/author_main.py` is the exact frozen supplied program. It depends on the
repository's `tools.Checker` and `tools.evidence_parser`; it is not the
standalone independent keeper. The review executed it with its declared
frozen runtime closure through the required isolation launcher, obtaining
44/44 checks in full mode and 44/44 in optimized quick mode.

In an ordinary prepared clone, the same mathematical program can be run from
the repository root using the retained snapshot path:

```sh
uv run --no-sync python -I -B \
  wiki/theory/g1_tower/L765_perron_schedule_seed_transcendence/evidence/assets/verification_2026_10_20/reviewed/assets/author_main.py
uv run --no-sync python -I -B -O \
  wiki/theory/g1_tower/L765_perron_schedule_seed_transcendence/evidence/assets/verification_2026_10_20/reviewed/assets/author_main.py --quick
```

These commands require the clone's already installed shared tooling; they
do not request an installation or synchronization. A later change to that
tooling is not retroactively covered by this review. The independent keeper
above avoids that dependency entirely. A blind rerun must use its own
commissioned isolated runtime instead of importing an unrestricted checkout.

To test the failure behavior of a specifically authorized shared runtime, use:

```sh
python3 -I -B -O checker_failure.py --runtime DIRECTORY_CONTAINING_TOOLS
```

This deliberately submits \(1=0\) to `Checker`. Expected behavior is a printed
failure and **exit 1**. In an ordinary clone that directory may be its root;
in a sealed review it must be the authorized frozen runtime placement.
The helper verifies the origin of imported repository modules, executes but
does not inspect them, and writes nothing. This is a harness test, not a
second proof of any mathematical assertion.

## Source and portability limits

The published-source witness cites the journal PDF at
`library/corvaja_zannier_2005_ens/corvaja_zannier_2005_ens.pdf`,
specifically the sections listed in the report. The primary print and the
source extracts were checked during this examination; copyrighted source
pages are not copied into this delivery. The mathematical counterexample
is fully specified in the retained prose and does not require those images
to recompute its identities.

The original separate arithmetic sources behind the conditional exact-unit
argument were not supplied. This package supplies no proof of those imported
inputs and makes no claim about later source corrections.

No private revision identifier, machine-local path, run log, cached verdict
or personal credit is needed to reconstruct the mathematical assessment.
The private operational custody and disclosure records remain separate.
