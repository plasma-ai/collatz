---
name: theory/spine_potential/L693_bare_spine_fiber_enumeration/derivation/evidence/verify/harness/README
title: Independent composition verification instruments
desc: |
  Exact reruns, frozen input, finite coverage, and negative controls for the
  independent bare-spine and anchor-transport verification instruments.
tags: []
sources: []
created: 2026-09-05T00:54:50Z
updated: 2026-09-05T00:54:50Z
---

# Independent composition verification instruments

***

These instruments support the component assessments in `../report.md`.
Their audited subject is frozen on 2026-07-31. Mathematical calculations
use standard-library integers and `fractions.Fraction`.

## Rerun

From the repository root, the exact author input is retained under the
derivation's `evidence/assets/frozen_subject/` at its historical path within
the frozen tree. The only executed frozen input is the keyhole-ladder-rigidity
`evidence/main.py` shown here.

```sh
mkdir -p tmp/l693-verification/output

L693_VERIFY=collatz/theory/spine_potential/L693_bare_spine_fiber_enumeration/derivation/evidence/verify/harness
L693_FROZEN=collatz/theory/spine_potential/L693_bare_spine_fiber_enumeration/derivation/evidence/assets/frozen_subject
python3 "$L693_VERIFY/verify_l315.py" \
  --artifact-root "$L693_FROZEN" --max-k 3000000 \
  --output tmp/l693-verification/output/l315_result.json
python3 "$L693_VERIFY/verify_l568.py" \
  --output tmp/l693-verification/output/l568_result.json
python3 "$L693_VERIFY/mutation_audit.py" \
  --artifact-root "$L693_FROZEN" \
  --output tmp/l693-verification/output/mutation_result.json
```

The L315 and L568 instruments must report `INDEPENDENT HARNESS: PASS` and
exit zero. The mutation result must report `all_killed: true`; each corrupted
variant must fail its mathematical check. Without `--output`, each program
writes its result into the ignored `derivation/evidence/output/` directory.
The `--artifact-root` option is a frozen repository root, not a claim directory.

The frozen input is retained under the derivation's
`evidence/assets/frozen_subject/` with its exact bytes and historical relative
path (`main.py` as it stood on 2026-07-31); the current repaired claim is not
a substitute for the subject of this audit.

## Independent methods and scope

The L315 instrument uses positive series for `ln(2)` and `ln(4/3)`, certified
interval endpoints, a 300-bit interval scan with exact-power checks, symbolic
two-point extension, and residue checks modulo 16 and 64. The L568 instrument
uses a CRT inverse, direct residue buckets, and forward powers. The report
distinguishes these finite checks from its universal mathematical arguments.

The six negative controls invert the compatibility filter, replace the
Theorem-6 block `Q'-1` by `Q'-2`, shift the canonical-wrap threshold, reverse
the CRT sign, replace label 27, and corrupt the zero-budget count.

The adjacent `l315_result.json`, `l568_result.json`, and
`mutation_result.json` retain the assessed finite witnesses and coverage.
Rerun the instruments to establish their conclusions; cached success fields
alone warrant nothing. New output belongs in ignored temporary storage.
