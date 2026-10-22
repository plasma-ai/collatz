---
name: theory/g1_tower/L765_perron_schedule_seed_transcendence/evidence/verify/rerun
desc: |
  Portable finite reproduction of the exact L765 review keepers and frozen author entry, with adverse-proof limits intact.
tags: []
sources: []
created: 2026-10-20T17:13:08Z
updated: 2026-10-20T17:44:40Z
---

# theory/g1_tower/L765_perron_schedule_seed_transcendence/evidence/verify/rerun

From the repository root use its already prepared interpreter:

```sh
package=wiki/theory/g1_tower/L765_perron_schedule_seed_transcendence/evidence/assets/verification_2026_10_20
.venv/bin/python -I -B "$package/reviewed/independent_check.py"
.venv/bin/python -I -B "$package/reviewed/control_check.py"
```

The first expects 132 explicit checks at 16384 bits on the three exact
retained inputs, using 80 recurrence values and twenty blocks against a
twenty-two-block future. The second requires all eleven optimized quick
faults to exit 1 at the correct obligation, followed by an unmutated
quick run exiting zero. Neither an unrelated crash nor a stored PASS
string substitutes for these predicates.

The exact frozen author entry and runtime can be replayed by:

```sh
.venv/bin/python -I -B "$package/replay_subject.py"
.venv/bin/python -I -B -O "$package/replay_subject.py" --quick
```

The expected finite counts are 44 checks in each mode, respectively
16384 and 2048 bits. This newly filed adapter was not executed in the
historical review or grade; the parent integrator records its own
current result. It changes no mathematical input or predicate and
requires every imported repository module to belong to the retained
path-only runtime manifest.

The independent shared-runtime negative control is:

```sh
.venv/bin/python -I -B -O "$package/reviewed/checker_failure.py" --runtime "$package/runtime"
```

Its expected result is the named false obligation \(1=0\) and exit 1.
The standalone programs and the frozen shared runtime require no
installation, network or cached output. Original exact keeper directions
and domain details remain in the
[reviewer README](../assets/verification_2026_10_20/reviewed/README.md)
and [grade README](../assets/verification_2026_10_20/README.md).

These runs check finite identities, normalization, prefixes and failure
signaling. They do not prove transcendence, an infinite future maximum,
or any source theorem. The infinite source refutation is specified in
the retained mathematical witness. The exact-unit alternative remains
conditional on its two unexamined arithmetic assumptions.
