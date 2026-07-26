---
name: wall/wallb/value_law/L253_margin_collatz_comparison/evidence/verify
desc: |
  Second-route checks for L253 from the wall steward's adversarial
  adjudication: leg A reproduces the load-bearing numerics on WIDER
  fences (loop-iff census to q <= 201 both signs, append law WALKED
  letter-for-letter on 104 chains, corner family t = 1..16, ladder
  census re-derived); leg B (original design) proves the append-law
  wording gap with the witness v_0 1 -> 113 and pins the repaired
  machine-check note against the committed sources. Exit 0 =
  confirmed.
tags: []
sources: []
created: 2026-07-24T07:19:39Z
updated: 2026-07-24T07:19:39Z
---

# wall/wallb/value_law/L253_margin_collatz_comparison/evidence/verify

[[wall/wallb/value_law/L253_margin_collatz_comparison/evidence/_index|..]]

[[wall/wallb/value_law/L253_margin_collatz_comparison/evidence/verify/leg_a_reproduction.py|leg_a_reproduction.py]]:
independent reproduction on wider fences: own backward walker/enumerator,
loop-iff on odd q in 3..201, append law walked on 104 realized chains, corner
family t = 1..16, ladder census equality exactly 21/41 and 9/34; ~2 s.

[[wall/wallb/value_law/L253_margin_collatz_comparison/evidence/verify/leg_b_wording_probes.py|leg_b_wording_probes.py]]:
original design: the unpinned append-law reading refuted (witness (2)+8 at
(3,+1) rethreads v_0 1 -> 113), rho transform proved letter-blind, INTO-1
preservation admitting-only; the repaired t-range note pinned against both
committed sources; <1 s.

***

**Provenance.** Both legs were written by the wall verification
steward during the adversarial adjudication that returned NOT
REFUTED on L253 and sharpened the append-law wording concern to a
provable defect -- the letter-pinned rewording and the repaired
machine-check note are folded into the statement, and leg B's
staleness pin was re-adjudicated to hold the REPAIRED agreement
(it fails again if either surface drifts). Committed here verbatim
(modulo that re-adjudication), runnable, stdlib-only.

**What they check.** `leg_a_reproduction.py` -- loop-iff on odd q
in 3..201 both signs with exact admitting sets (composite 15
included); the append law walked letter-for-letter on 104 realized
chains at the admitting pairs; the (5, -1) repair witness
rho' = 69; margin fixed point s = c; corner family t = 1..16 with
all walk and pairing identities exact; the ladder census re-derived
with an independent enumerator. `leg_b_wording_probes.py` -- the
unpinned reading's counterexample family (39 rethread witnesses;
v_0 preserved exactly at e = s on every fenced chain); the
letter-blind rho transform via the v_end-general margin identity
(82 appends incl. non-admitting pairs); the forced append lands
INTO-1 exactly at loop-admitting pairs; the note-range pin.

**Runtime.** ~2 s (leg A) + <1 s (leg B); no flags.
