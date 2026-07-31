---
name: state
desc: Current verification state — wave-1 verdicts, preserved attack legs, and the binding wave-2 queue.
tags: []
sources: []
created: 2026-07-31T03:58:00Z
updated: 2026-07-31T03:58:00Z
---

# state

## Frozen world

- Subject commit:
  `879fe71bb18eb0f708ab72ddedf2da16f55613b9`.
- Parent live-ledger branch: `main.collatz.g1`, read only through
  `git show main.collatz.g1:math/lemmas.md`.
- Independence reference merge-base:
  `b40581bb2e675df61fb426d9d386d31a85b0c12b`.
- Subscription table empty; inbox sealed; no arrival UUIDs through wave 1.

## Wave 1 filed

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

## Next queue

Continue in binding order:

1. FIDELITY — surface-only carrier-weld/strata quotation and conditionality.
2. THMACD — fresh structurally disjoint adversarial cycle on the dictionary
   package; this is the heavy row.
3. Only after both: s1 undercut-clearance dictionary, s2 L614, s3
   post-tape-entry theorem, s4 clearance-conditioned wall, s5
   whole-history-weld-escape Proposition Δ.

Do not send the report-ready radio or finish the node until FIDELITY and
THMACD are discharged. Remove any new `tmp/pin` extraction before the next
commit, and preserve exact author reruns and independent legs under `harness/`.

***
