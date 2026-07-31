# Lot 6 corner re-scope audit

This stdlib-only harness compares the six frozen 2.11 re-scope surfaces with
the line-anchored license in pool #4's frozen report. It uses exact text,
integer arithmetic, exact subprocess exits, and SHA-256; no float decides a
result.

From the repository root:

```sh
NODE=.fractal/main.collatz.g0.verify_corner_pool7
bash "$NODE/harness/extract.sh"
git show main.collatz.g0:math/lemmas.md > /tmp/lot6_live_lemmas.md
python3 -m venv /tmp/lot6_venv
PYTHON=/tmp/lot6_venv/bin/python \
  timeout 2400 bash "$NODE/harness/lot6_corner_rescope/rerun.sh" \
  "$NODE/tmp/frozen" /tmp/lot6_live_lemmas.md /tmp/lot6_corner_rescope
```

The audit has eight legs: the report license, L575, L573, L574, L618,
M21-X static and dynamic checks, and live dependency standing. The dynamic
M21-X leg runs three bounded copies:

- pristine: 146,008 sites and the certified five base failures, exit 0;
- pool4's 104-new-failure mutation: exit 1;
- deletion of all 64,754 \(j=13\) checks: only 81,254 sites, but exit 0.

The last run is the verdict-bearing witness. The pinned failure-set gate is a
real partial repair, but it does not gate the exact advertised coverage totals
that pool4's control required. A second refutation is textual: L573's roadmap
attributes a quoted “conditional-clear” to pool4 which does not occur in the
report and conflicts with its explicit whole-row ruling.

Eight planted controls flip the report-license, broader-scope,
missed-repair, false-attribution, L574, L618, repaired-prose, and replacement
gate dimensions. The last control adds the missing exact-total predicate; it
makes the deletion witness exit 1 and therefore removes that refutation.
