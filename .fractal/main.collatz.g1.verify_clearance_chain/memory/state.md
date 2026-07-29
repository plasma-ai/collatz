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
- **L428-repair — refuted-as-stated.** The exact equivalence between H1 and
  clearance tending to infinity along pd anchors survived. The card's
  record-margin sentence nevertheless promotes two abstract schedule
  countermodels to actual-orbit implication failures, while its own ladder
  states that neither schedule is a \(T\)-orbit and arithmetic realizability
  is open. Finding UUID: `877694FD`.
- **L580 — refuted-as-stated.** Conditional on the cited Evertse theorem, the
  S-unit forms, nondegeneracy arguments, place sets, bridge identity,
  exponent-word recovery, and visit-once reduction survived. The pinned card
  falsely promises that a frozen-copy SHA-256 is present in `_proof.md`; the
  proof has no hash and the frozen archive has no copy of the cited 1984
  paper. Finding UUID: `3B1FE6B6`.

The complete per-row sections are in `REPORT.md`. Preserved independent
harnesses are in `harness/L577/`, `harness/L578/`, `harness/L579/`,
`harness/L428_repair/`, and `harness/L580/`; fresh author and verifier run
outputs are under `tmp/execute/`.

## Remaining

No docket row remains. `REPORT.md` contains every required section in binding
order and closes with `## Batch ordering`. The final live-ledger and isolation
refresh is preserved under `tmp/execute/`. The node surface is ready for its
independent AUDIT seat, followed by COMMIT and `node finish`; those later seats
must not alter an unaudited mathematical verdict.

## Standing observations

- The final live filing read found every outside load-bearing dependency used
  by the docket proved with numeric verification value at least `1` and no
  stale mark. Batch-internal whole-row dependencies failed exactly where the
  report records the dual reading.
- Inbox listings have remained empty, subscriptions remain empty, and the
  seal remains intact.
- The merge-base remains the frozen pin; all adjudication reads use a fresh
  `git archive`.

***
