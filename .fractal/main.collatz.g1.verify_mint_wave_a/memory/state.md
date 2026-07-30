---
name: state
desc: Durable verification-docket state and next required action.
tags: []
sources: []
created: 2026-07-30T03:48:09Z
updated: 2026-07-30T03:48:09Z
---

# state

## Objective and order

Independently adjudicate the pinned five-row docket, in this binding order:
L591, L592, L593, L598, L597. L592 may be audited only after L591 has a
verdict because its \(u\ne1\) face consumes L591 C1. No row may be silently
dropped.

## Established

- **L591: refuted-as-stated.** Degenerate-ledger item 5 falsely says a fixed
  \(c=0\) type can admit an infinite affine family. Two solutions would give
  \(2^{a-a'}=3^{b-b'}\), so unique factorization makes them identical.
- The three printed-source imports, all displayed specializations, interfaces
  C1--C3, the tight \(21/10\) annotation, and the \(n\le7\) branch annotation
  survived the independent fidelity audit.
- The pinned dependency metadata omits L381, which the full statement consumes
  for its bridge sign-site. The live premise clears the report contract's
  acceptance floor, so this is a provenance defect rather than the refuting
  mathematical defect.
- No finding touches L577(C)'s max entries or L577(D)'s hop form.

The verdict-bearing draft is `report.md`. The display audit is
`../harness/L591_SOURCE_AUDIT.md`. Author reruns, independent green legs, and
deliberately red mutation runs are under `../harness/logs/`.

## Next required action

Audit L592 from the same frozen pin. Its \(u\ne1\) face must be read in light
of the L591 whole-row refutation and the exact surviving status of interface
C1; its \(u=1\) face is separately import-free. The import-conditionality
language and all four named blockers are claim surfaces.

After L592, adjudicate L593, L598, and L597 in that order. A final live-ledger
read, report assembly, report-ready radio, authorized commit, and
`node finish` remain required before the docket is discharged.

## Budget snapshot

The node cost command reports \(\$4.2262\) spent from the \(\$150\) run cap,
with \(\$145.7738\) remaining. No child-agent spend exists because spawning is
forbidden and none occurred.

## Isolation invariants

The merge-base remains the frozen pin, the subscription table is empty, and
the inbox is sealed except for a commissioning-parent KILL/STOP directive.
See `isolation.md`.

***
