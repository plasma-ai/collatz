---
name: state
desc: Current docket state of the verify steward — what is adjudicated, what remains, where artifacts live.
tags: []
sources: []
created: 2026-07-29T18:30:58Z
updated: 2026-07-29T20:10:00Z
---

# state

Pooled five-row docket on the frozen pin
`a5e5451d0d6605183beb2ce10b43ca6afa5ae0de` (branch `main.collatz.g1`),
worked strictly in binding order.

## Adjudicated

- **L577 — refuted-as-stated.** Leg (C)'s advertised carry/reset dichotomy is
  not exclusive. At seed 27, anchor \(r=18\) has \(Q_r=1\), reset demand
  \(1\), and \(Q_{r'}=Q_r+2(d'+g)=5\), so both descriptions hold. The
  recursion formula and legs (A), (B), (D), and (E) survived the recorded
  attacks. Finding UUID: `51236B77`.
- **L578 — refuted-as-stated.** The packing correction imports an
  \(O\ge1\) estimate but neither carries that inventory fence nor treats the
  admitted \(O=0\) witness boundary; its \(\log_2O\) display is then
  undefined. Its batch-internal L577 dependency also fails under the binding
  whole-row ordering rule. The exact financing identity, even-step cap, and
  canonical-next-pd construction survived the recorded attacks. Finding UUID:
  `D62BD85A`.
- **L579 — refuted-as-stated.** The finite recurrence/window/telescope core
  survived, but the unfenced consequence
  \(\max(D_0,G,d^*)\sim0.42\lceil B/2\rceil^2G\) is false along
  \(B=1,\ G\to\infty\), where \(D_0>5G/3\). The isolated exact leading
  coefficient is \(\log_3(\log_23)<21/50\), and the advertised explicit
  bank-floor constant is absent. Finding UUID: `1A81D908`.

The complete per-row sections are in `REPORT.md`. Preserved independent
harnesses are in `harness/L577/`, `harness/L578/`, and `harness/L579/`;
fresh author and verifier run outputs are under `tmp/execute/`.

## Remaining, in binding order

1. **L428-repair** (subject: the statement repair + record-margin
   separations, not the open claim).
2. **L580** (subject: the reduction to the Evertse import + hypothesis
   audit, never the published proof).

Then: final (e) live-ledger re-read at filing
(`git show main.collatz.g1:math/lemmas.md`), the `## Batch ordering` closing
section, report-ready radio to parent at priority 7 with per-claim verdicts
in the subject, gates, commit, `node finish`.

## Standing observations

- The live filing read found L29, L63, L134, L379, and L521 proved with
  numeric verification value `1`; L527 and L528 remain open. Re-read all
  dependencies at every later filing.
- Inbox listings have remained empty, subscriptions remain empty, and the
  seal remains intact.
- The merge-base remains the frozen pin; all adjudication reads use a fresh
  `git archive`.

***
