---
name: wall/wallb/d2_d3/L246_chain_ledger/evidence/verify
desc: |
  Candidate independent verification code: forward-affine chain-ledger reproduction
  and finite-exhibit horizon control. Deterministic, exact arithmetic, exit 0 = all
  named checks pass. The source report was graded void on a reporting-ceremony
  omission, so this code carries no tier or refutation warrant unless a
  contract-complete pass later adopts it. Distinct wallb_verify2 keeper legs are now
  adopted below; adoption is custody only and asserts neither tier nor refutation.
tags: []
sources: []
created: 2026-07-26T08:17:53Z
updated: 2026-07-26T15:41:46Z
---

# wall/wallb/d2_d3/L246_chain_ledger/evidence/verify

[[wall/wallb/d2_d3/L246_chain_ledger/evidence/_index|..]]

[[wall/wallb/d2_d3/L246_chain_ledger/evidence/verify/l246_chain_leg.py|l246_chain_leg.py]]:
wallb_verify2's forward-only chain-ledger reproduction.

[[wall/wallb/d2_d3/L246_chain_ledger/evidence/verify/leg_a_forward_affine.py|leg_a_forward_affine.py]]:
attacks the chain-ledger law on a route disjoint from the author's: chains are
found FORWARD by hop-orbit sampling from seeded starts (300/1000/3000 bits) and
every hop is computed by the one-shot affine window identity hop(x) = (3^o x +
c_w) / 2^k, where the author builds chains backward and streams k-fold
T-iteration. Checks shallow pinning with negative controls, the hop primitive
against a direct T-fold control, the ledger with seeded rational beta/gamma
fixtures at m in {0, 2, 4} (m = 2 exercised nowhere in the author leg)
including interior sub-chains, the corollary-(i) arithmetic, and three negative
controls that must fail; exact integer/Fraction arithmetic, ~0.1 s, exit 0 =
green.

***

**Provenance and grade fence.** Written from the frozen statement by the Wallb
Verify steward and copied byte-for-byte into this corpus location by the
commissioning manager, Stress Root. The steward's report was graded **void**
because it omitted the named vehicle/full claim paths and its Independence
section omitted required merge-base/clean-state facts. This executable is useful
computational evidence, but its adoption alone must not assert tier 1, a
refutation, or a completed verification channel. A later contract-complete pass
may cite it only after independently checking provenance and rerunning it.

The companion `leg_b_rerun.sh` is declined: it only archives and reruns the
claim's existing author evidence and adds no maintained independent primitive.


**wallb_verify2 keeper adoption.**  The commissioning manager
`stress.root` copied `l246_chain_leg.py` byte-for-byte from the isolated
`stress.root.wallb_verify2` vehicle (report commit `f7460d0`, frozen
claim pin `c4f63274ec2969223b6bda01b5f6321a74d6e370`) after grading the report.
Each adopted executable was run from this in-tree directory.  This adoption
is a custody/provenance act only: it asserts no tier and no refutation.
Those verdicts live on the claim card and derive from the whole report,
not from possession of code.

The vehicle's author-code rerun products are declined: they only rerun the
claim's existing `evidence/main.py` and add no maintained independent
primitive.
