---
name: docket_audit_state
desc: Durable verification state for the frozen five-row spine-pass docket.
tags: []
sources: []
created: 2026-07-30T10:14:02Z
updated: 2026-07-30T11:40:00Z
---

# docket_audit_state

Frozen subject: author branch `main.collatz.g1`, commit
`3b0c8dd015a468cb76a32bcfa4713e108c2b27e6`. Binding order is
L577, L578, L579, L580, L428. **All five rows are discharged**; the
report-ready signal is sent (UUID `10B3082B`, priority 7, all five verdicts
in the subject).

## Verdicts of record

- **L577 — refutation-failed.** Clauses (A)–(F) survived. The inclusive
  recursion's reset/carry tie is realized by seed 27 at anchor time 18 and is
  correctly fenced. The hop's carry is \(2^g-1\). No L577(C)/(D) tripwire
  finding landed anywhere in the docket. Verdict radio UUID `FA4F9B60`.
- **L578 — refuted-as-stated.** Mathematical clauses (a)–(f) survived proof
  and the endpoint-telescope/LOCK leg. The pinned card's claimed S2 evidence
  coverage did not: `evidence/main.py` makes `eq21_pinch` tautological with
  `or True`, while the raw exact predicate fails at seed 145 on window
  `[218,109,164,82,41,62]` (sides `833018802383289932262728` versus
  `8417477703957894660096`). Finding UUID `A9EB6D9E`; verdict UUID
  `47782AD2`.
- **L579 — refuted-as-stated.** The finite mathematical core of (i)–(vi)
  survived the disjoint route, but the pinned package failed twice on its
  evidence surface: the `N3_carry_plus_one` mutation control has inverted
  polarity (fires on `(2^g+1) % gcd == 0`, never on a failing input; the
  genuine falsifier is seed 23's first hop `(m,m',g)=(3,3,4)`, gcd 3), and
  the keeper's promised byte-identical `results.json` is structurally
  unsatisfiable (committed `bounds.output` embeds a foreign verifier-node
  path). A third, statement-side finding: (v)'s fixed-odd-\(B\)
  constant-\(2\) inversion needs \(B\ge2k-1\), not \(B\ge2k\). Finding UUIDs
  `F7BF9CD7`, `4744D461`; verdict UUID `D27F4759`.
- **L580 — refuted-as-stated** on the carried card-note surface only: the
  sources note promises the Evertse primary-pass lead "arrives with the next
  scout merge" while the lead exists at the same pin, and Current standing
  calls L580 the pooled docket's fifth row against the binding fourth. The
  mathematical S-unit exclusions, Evertse locator/hypothesis audit,
  ineffectivity fence, and three novelty contacts all survived. Finding UUID
  `B5EBEB0D`; verdict UUID `98EB1A8C`.
- **L428 — refuted-as-stated.** The repaired mathematical spine survived
  (equivalence as clearance tending along pd anchors; schedule-law
  non-entailment; cofactor/LOCK fences; named missing object). The package
  fails (e) through its batch-internal L579 dependency (`depends_on` lists
  L579; "FIRST FRAGMENT IN HAND") and carries contradictory pooled-docket
  rosters (Current standing five rows; `Next` four rows omitting L580).
  Finding UUID `DE341341`; verdict UUID `EB0CAF25`.

Dual (e) readings are filed where classification was doubtful: L579 through
L578, L580 through L579 (actual-premise reading passes; conservative
all-citations reading fails). No tier is asserted anywhere.

## Artifacts

- Report: `REPORT.md` and byte-identical `report/verdict_report.md`.
- Harness law and reruns: `harness/README.md`; disjoint legs
  `harness/l577_disjoint.py` … `l428_disjoint.py` with preserved runs under
  `harness/runs/`.
- Frozen extraction: `tmp/frozen-3b0c8dd0/`.
- Live dependency snapshots: `tmp/live_ledger_L{577,578,579,580,428}_filing.md`
  (parent ref `4baa7f02…`, lemmas SHA-256 `9931272d…`).
- Inbox stayed sealed throughout; sole arrival `B2ADA3C7` (the commission).
  Subscriptions empty at every check.

***
