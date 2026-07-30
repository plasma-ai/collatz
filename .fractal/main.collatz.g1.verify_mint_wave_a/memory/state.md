---
name: state
desc: Durable verification-docket state and next required action.
tags: []
sources: []
created: 2026-07-30T03:48:09Z
updated: 2026-07-30T04:32:00Z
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
- **L592: refuted-as-stated.** Its proof reports
  \(K_M(200C_M)=3\), but at \(M=3\) exact elementary bounds give
  \(K_3(200C_3)=2\). The evidence substitutes `C_M_lower()` for the
  displayed \(C_M\). Its `H0_M` helper independently returns the search cap
  400 while the defining inequality remains true at 401 for
  \(Q=10^{200}C\). Its load-bearing dependency floor also fails. The endpoint
  laws, H-REC/H-DROP, both threshold inequalities, import split, spacing-only
  scope, and four blockers survived.
- **L593: refuted-as-stated.** The evidence description says every tested
  anchor receives the first-attainer cross-check, but the code constructs
  `first_arg` only for \(Q>0\). At seed 259, anchor time 0, \(Q=0\): the
  wrong immediate anchor also clips to zero, the true first attainer is at
  time 7, `first_arg` is `None`, and the frozen analyzer returns no failure.
  L577 is also a load-bearing citation below the live dependency floor. The
  four identities, both repairs, TENDING equivalence, L578(e) scope
  correction, and L305 join survived.

The verdict-bearing draft is `report.md`. The display audit is
`../harness/L591_SOURCE_AUDIT.md`. Author reruns, independent green legs,
frozen-code attacks, and deliberately red mutation runs are under
`../harness/` and `../harness/logs/`.

## Next required action

Adjudicate L598 next, then L597. They are mutually independent but retain that
binding docket order. L598's three rungs and N1/N2 fence language, then L597's
claimed walling strength, are the next attack surfaces. A final live-ledger
read, report assembly, report-ready radio, authorized commit, and
`node finish` remain required before the full docket is discharged.

## Budget snapshot

The node cost command reports \(\$31.3261\) spent from the \(\$150\) run cap,
with \(\$118.6739\) remaining. No child-agent spend exists because spawning is
forbidden and none occurred.

## Isolation invariants

The merge-base remains the frozen pin, the subscription table is empty, and
the inbox is sealed except for a commissioning-parent KILL/STOP directive.
See `isolation.md`.

***
