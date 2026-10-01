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
Their audited subject is frozen at
`30cb19ae82bde6635850e2bb28df26d5979295f3`. Mathematical calculations use
standard-library integers and `fractions.Fraction`.

## Rerun

From the repository root, extract the exact author input while preserving its
historical path within the frozen tree. The only executed frozen input is
the keyhole-ladder-rigidity `evidence/main.py` shown here.

```sh
mkdir -p tmp/l693-verification/frozen tmp/l693-verification/output
git archive 30cb19ae82bde6635850e2bb28df26d5979295f3 \
  math/spine_potential/L315_reaching_one_iff_kills/leads/keyhole_ladder_rigidity/evidence/main.py \
  | tar -x -C tmp/l693-verification/frozen

L693_VERIFY=collatz/theory/spine_potential/L693_bare_spine_fiber_enumeration/derivation/evidence/verify/harness
L693_FROZEN=tmp/l693-verification/frozen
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

The frozen input must remain available if repository history is replaced.
Retain its exact bytes and historical relative path; the current repaired
claim is not a substitute for the subject of this audit.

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
