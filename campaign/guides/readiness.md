---
name: readiness
desc: |
  Validate a settled station configuration with reproducible deployment,
  runtime and bounded live checks before commissioning substantial work.
tags: []
sources: []
created: 2026-09-07T00:00:00Z
updated: 2026-09-07T07:04:12Z
---

# readiness

Validate the configuration that will actually run. [[commissioning]] selects a
station and removes unnecessary steps; this page checks the resulting launch and
its operating boundaries. Keep executed receipts, runtime trees, accounting and
active decisions in the private locations described by [[runtime]]. This is
acceptance of a station configuration, not a battery to repeat for every child.
Ordinary launches reuse applicable receipts and perform the commissioning checks
for their own values, exclusions and subject.

## Fix the candidate being tested

Record the source tree, station values and exclusions, installed Fractal/wiki
revisions, toolchain pins and resolved provider routes. If the source has
reviewed uncommitted edits, a child created from main HEAD will not contain
them. Materialize those exact candidate bytes in an external validation clone
and commit only there. Preserve the source index and exclude private runtime
content. Use the candidate's own tools and hooks.

Record the candidate's Git tree ID as well as its commit. A later commit of the
same complete tree can inherit those source-dependent checks; changed source,
configuration or execution environment requires the affected checks again.
Station acceptance and the final Lean-inclusive repository battery may have
separate receipts when the mathematical corpus is still changing.

## Deployment and runtime checks

From a Fractal development environment with `tomli_w` installed, run the durable
deployment helper with explicit external destinations:

```sh
python campaign/scripts/validate_stations.py \
  --repo /path/to/candidate \
  --output /path/to/private/receipts \
  --runtime-root /path/to/private/runtime
```

The helper renders the six supersets, documented recipes and selected cut
interactions through real node initialization and dispatch, stopping at the
provider boundary. Its checks cover routes, efforts, detachment, configuration,
work ceilings, setup and validation hooks, reading-path existence, pin refusals
and reviewer channel/descendant restrictions. It creates a fresh receipt
directory and refuses optimized Python execution, which would disable its
assertions. No model is called.

The expected chains, core duties and routing rules are an independent test of
the intended design, not values inferred from the templates under test. A
mismatch means the template or expectation needs correction against the agreed
design. An intentional route or step change updates both together. The helper
uses private Fractal APIs and records the consumer-module hashes it depends on;
changes to those APIs may require updating the helper before accepting a result.

Read the surviving steps against the commission as well: rendering cannot
establish that a removed producer's useful duties survive or that a model will
perform them. Match distinct changed runtime behavior to real engine tests:
within-lap sessions and next-lap reset, failure/timeout tails, force-save and
recovery, child-state visibility, and final returns after the last intake point.
Reuse adequate engine tests. Scripted providers can exercise transitions, but
cannot certify mathematical judgment, adoption or an honest pending handoff.

Tests that replace HOME need a runtime tree outside the real home's global wiki
configuration ancestry. Also test initialization in the intended operational
workspace and environment; an isolated temporary-directory pass does not
establish that separate path. Never remove a global trust store to make a
fixture initialize.

## Cache and final checks

Match the Lean toolchain and dependency lock before cloning `lean/.lake` from a
validated checkout. Exercise the configured `clone_dirs=lean/.lake` path into a
child; inspect the actual compiled cache and private validated-tree receipt. A
source-only mathlib checkout is not a compiled cache. A cold-cache case must
fail with the cache-get/clone remedy before it begins compiling mathlib.

From the candidate root, run its full battery through a station's wrapper:

```sh
bash campaign/stations/crew/scripts/validate.sh
```

The wrapper selects that checkout's tools and runs `tools gate --lean --strict`.
Then a prose-only conditional node gate should visibly skip the unchanged,
previously validated Lean inputs while still running the other checks. Missing,
invalid or mismatched receipts must not grant that skip. Input changes during
Lean validation must fail and leave no new receipt. Parent merge validation
remains full; check the actual final bytes after hooks.

## Bounded live acceptance

Use harmless disposable material, explicit spending and work-time bounds, and
the exact settled station prompts. Confirm effective Fable availability once per
unchanged route/environment with a bounded low-effort request before paying for
a mixed launch. That check establishes availability only. A short work ceiling
is set with `--set 'work_timeout="20m"'`; inspect the rendered steps to confirm
it took effect.

Three useful cases cover different obligations:

- **Pruned scout:** two short sources differ in scope. Require justified
  synthesis, truthful reporting of excluded probes/advice and ordinary checked
  delivery, without a successor prompt repair or operator reminder.
- **Mixed crew over two laps:** require actual mathematical work in Fable's
  INVADE handoff and Astra's reasoned adoption, repair or replacement. Observe
  current-lap advice headers, one Claude session within each lap, separate Astra
  context and next-lap reset. Schedule harmless children to settle during work
  and before the next PREPARE; inspect exact eligible intake, updated private
  frontier, final checking and commit. A return after the last intake point
  needs an honest pending disposition.
- **Frozen surveyor:** use the explicit whole-node Fable route on a tiny pinned
  subject while upstream moves. Check pin validation, frozen extracted bytes,
  read-set behavior, report/evidence custody and exact parent adoption. The pin
  does not choose checkout HEAD. See [[verification]] for the review boundary.

Stop on a decisive defect, repair its owner and repeat the affected case. These
receipts establish observed behavior on their identified subjects; they do not
grant mathematical tiers or certify every possible research judgment. Broaden
coverage when a concrete unresolved concern calls for it, rather than running
every station, model and failure combination.
