---
name: state
desc: Final verification state — six-row docket and all five spares discharged, with preserved attacks and radio UUIDs.
tags: []
sources: []
created: 2026-07-31T03:58:00Z
updated: 2026-07-31T05:17:38Z
---

# state

## Frozen world

- Subject commit:
  `879fe71bb18eb0f708ab72ddedf2da16f55613b9`.
- Parent live-ledger branch: `main.collatz.g1`, read only through
  `git show main.collatz.g1:math/lemmas.md`.
- Independence reference merge-base:
  `b40581bb2e675df61fb426d9d386d31a85b0c12b`.
- Subscription table empty; inbox sealed; no arrival UUIDs through the final
  verdict.

## Docket filed

The full report is `report/report.md`; the exact independent harness is
`harness/`, with aggregate output `harness/output/run_all.out`.

- **C0CHAIN — refuted-as-stated.** The all-\(N\) coding inequality fails at
  \(N=1,R_1=0\); add \(O(1)\), use \(\log(N+1)\), or fence \(N\ge2\).
  Its filed proof also consumes live `proved|0` L601.
- **PROPW — refuted-as-stated.** The two-zero factor fence needs
  \(K\ge2d+3\), not \(K\ge2d+2\), and \(0.3/8=1/26.7\) is false.
  The theorem repairs by adding the \(K+1\) at-most-one-zero factor family;
  the repaired count is \(>K^2/8\) for every \(K\ge13\).
- **PSILOCK — refuted-as-stated.** The pointwise lock inequality reproduces
  exactly, but the filed cylinder step consumes live `proved|0` L601 and
  Observation Z's “exactly” closure exceeds L579's bounded-gap,
  bounded-bank consecutive-tail scope.
- **THMQ — refuted-as-stated.** The displayed \(1.04\) coefficient is below,
  not above, \((9/8)^{1/3}\), and its error is not lower order. The final
  \(3.05\) bound repairs directly; an exact all-\(K\) summation also repairs
  \(p_w(K)\le25K^2\).

Parent findings radios: `6C27FD67`, `8591C46C`.

## Wave 2 filed

- **FIDELITY — refutation-failed.** The target preserves the W-star/Pi-only
  carrier scope, withdrawal, corrected sharp window and labeled relaxation,
  B1-only partition discipline, and conditionality.
- **THMACD — refuted-as-stated.** “ANY event” includes the empty event,
  making its conditional probability undefined; the unqualified five-percent
  atom summary is contradicted by its own G2@V=5 row; load-bearing L600 also
  fails the live dependency gate. Finding radio: `5635BC27`; dependency
  correction: `E9D532EB`.

## Spares filed

- **S1-UNDERCUT — refutation-failed.** Source conventions, delta_13, and all
  scope fences survived.
- **S2-L614 — refuted-as-stated.** The corollary splices finite-prefix
  realizers with the global tail of the separate word; its missing
  exists-n/forall-W bridge is the open integrality question. Radio:
  `0D5F2251`.
- **S3-POSTTAPE — refuted-as-stated.** Lemma S, Theorem W, and q=1183
  survived; load-bearing L600 fails part (e). Radio: `B8D04648`; correction
  removing the erroneous extra L601 attribution: `F0B17E7C`.
- **S4-CLEARWALL — refuted-as-stated.** Restricted theorem and BANK note
  survived; load-bearing L600/L601 fail part (e). Radio: `D4A9E948`.
- **S5-WELDESCAPE — refuted-as-stated.** Proposition Delta survived in the
  reverse enumeration; its filed L600 premise fails part (e). Radio:
  `F760C756`.

The aggregate independent output is `harness/output/run_all.out`,
`LEGS=11 FAILURES=0`. All author reruns and exact commands are under
`harness/author_reruns/`. Report-ready radio: `C877F812` (priority 7). No
row or spare remains open. The only remaining lifecycle actions are the
gate-clean commit and `fractal node finish` at COMMIT.

***
