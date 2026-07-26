---
name: wall/wallb/d1/L322_reentry_toll/evidence
desc: |
  Machine evidence for L322: the closed form c_u = 28*3^O -
  10*2^N with the exact anchor image, the 48-word corridor with
  every core negative and non-integral (denominators pinned),
  the (19, 30) toll ladder m = 1..4 with exact
  rungs and the pointwise no-self-funding compares, the 61-letter
  double-entry verification, the bit-ledger certificates, the
  second-germ reads and exclusion scan, and the horizon-700 D3_7
  data legs. Exact arithmetic everywhere. Quick ~0.15 s, full
  ~0.2 s, exit 0 = green.
tags: []
sources: []
created: 2026-07-24T03:04:37Z
updated: 2026-07-24T07:23:15Z
---

# wall/wallb/d1/L322_reentry_toll/evidence

[[wall/wallb/d1/L322_reentry_toll/_index|..]]

[[wall/wallb/d1/L322_reentry_toll/evidence/main.py|main.py]]: Exact
integer/rational verifier (30 checks, ~0.2 s): the TL0 closed form
c_u = 28 * 3^O - 10 * 2^N with the exact anchor image and a perturbed
control, the 48-word TL1 corridor with every core negative and non-integral
(reduced denominators pinned) plus the killed (17, 27) positive control, the
TL2 toll ladder at (19, 30) with exact rungs r_1..r_4, the floor identity,
pointwise no-self-funding, and the 61-letter double-entry audit, the TL3
price-vs-growth brackets and deficit ledger, the second-germ shift exclusion
to 10^5 with the mod-64 interlock and tight-entry reads, and the horizon-700
D3_7 data legs on the anchor and jump grids.

[[wall/wallb/d1/L322_reentry_toll/evidence/verify/_index|verify/]]: Second-route
checks for L322 from the wall steward's adversarial adjudication, sharing no
code with the primary: leg A reproduces all five acts with fresh machinery (TL0
widened to odd O = 3..45, TL1 sign law with rotation controls, TL2 ladder with
the ride letters-audited, TL3 certificates, SG exclusion); leg B (original
design) derives TL2's prefix-rigidity pin WITHOUT consuming L261 via a bit-lift
cylinder solver (two-route agreement m = 1..4, deep rungs letter-audited). Exit
0 = green.

***

Run `python main.py` (full) or `python main.py --quick`; exit 0 with
30 checks in either mode is green. Quick ~0.15 s; full ~0.2 s,
running the complete 30-member anchor grid (t up to 241), the 27-
and 18-member jump grids, and the 10^5 shift-exclusion scan (quick
fences these to 9/8/8 members and 2 * 10^4). Every D3_7 value is
horizon-capped at 700, stated loud in the transcript -- the cap is
a fence, not a finiteness claim. The transcript in `output/` is a
courtesy snapshot of one full run -- every check is cheap to re-run
and the bytes carry no evidentiary weight. The census enumerator and
the jump-family constructor are this file's own re-derivations (no
cross-claim imports); the 13/14/15 census counts are checked against
L298's committed census as data, and the toll rungs r_1..r_4 are
pinned as exact integers.

`verify/` preserves, verbatim and runnable, the adversarial legs of the
wall steward adjudication of this claim (see the claim's standing and the
verify card).
