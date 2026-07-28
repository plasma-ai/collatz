---
name: wall/wallb/d2_d3/L559_chain_ledger_repair/evidence
desc: |
  Exact evidence for L559: shallow pinning and the plus sign-site;
  seven rebuilt shortcut-map chains with every hop, endpoint, bit
  length, and validity minimum checked; the ledger and oriented
  budget; the finite threshold gap; a charter-map negative control;
  and forward cross-validation. Quick (~0.1 s) checks r <= 5; full
  (~1.1 s) checks all exhibits through r = 16. Exit 0 means every
  named finite check passes.
created: 2026-07-27T12:57:21Z
updated: 2026-07-27T19:29:21Z
---

# wall/wallb/d2_d3/L559_chain_ledger_repair/evidence

[[wall/wallb/d2_d3/L559_chain_ledger_repair/_index|..]]

[[wall/wallb/d2_d3/L559_chain_ledger_repair/evidence/main.py|main.py]]:
Self-contained exact-integer/Fraction checker for the finite clauses of L559.
Default mode rebuilds all seven chains; `--quick` restricts the constructor
inventory to \(r\in\{1,2,3,5\}\). Both modes check every clause they announce
and exit nonzero on any mismatch.

[[wall/wallb/d2_d3/L559_chain_ledger_repair/evidence/verify/_index|verify/]]:
Adopted independent keeper legs from the fresh-context whole-row
verification of L559: raw-chain forward re-verification with an
affine-fold hop engine, exact threshold/minimum recomputation, and
a separate algebra plus non-fixture DFS attack. The clean report
verdict is refutation-failed and warrants tier 1.

***

The executable vendors the needed shortcut-map, valuation, horizon-hop, and
backward-constructor core so that the claim's finite warrant does not import a
refuted row at run time. It checks:

- the exact integer-power enclosure used for the page's \(L_3\) convention;
- the \(x\equiv2\pmod4\) read vector, with an offset-omission negative control
  that demonstrates where the \(+1\) enters;
- for each in-scope exhibit, all \(r\) shortcut-map links, endpoint reads,
  start bit length, common endpoint and whole-chain minimum, and the minimum of
  the \(r\) validity points;
- exact telescoping, the general endpoint ledger, and shallow cancellation on
  rational beta samples for every \(m\in\{0,2,4\}\), always displaying the
  budget as gamma-start minus gamma-end;
- the per-exhibit \(\operatorname{osc}(\gamma)/r\) and
  \(([B_0]_++\operatorname{osc}(\gamma))/r\) ceilings, their strict descent
  whenever their numerators are positive (and nonincrease in the zero-budget
  case), and the fact that none of the finite exhibits is admissible at
  \(n_0=2^{100}\);
- a charter-map replay negative control: at the same horizon clock every
  committed link differs from its shortcut-map endpoint;
- forward-only cross-validation from deterministic seeded starts.

All claim-bearing arithmetic is exact. Randomness is confined to fixed-seed
fixture generation and does not change the asserted finite inventory. The
script proves no constructor totality beyond the seven listed lengths and no
all-threshold statement. The `verify/` directory preserves the independent keeper
legs whose whole-row report was graded refutation-failed with a clean
dependency clause.
