---
name: research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence
desc: |
  Exact stdlib-only drivers for the digit-forcing/alignment bridge
  package. Two mutually independent engines — bridge_driver.py (the
  primary dictionary battery, 15 checks) and
  dictionary_deficit_driver.py (rebuilds w* from THEOREM T's own rule,
  32 checks) — plus r2_wedge_driver.py (THEOREM R2's battery, 20
  checks), all exit-determining, zero failures. deficit_trend.py walks
  the deficit to block 20 but is display-only (no failure gate; its
  repair is the standing OPEN ITEM).
tags: []
sources: []
created: 2026-07-31T17:21:44Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/bridge_driver.py|bridge_driver.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/bridge_report.json|bridge_report.json]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/deficit_trend.py|deficit_trend.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/dictionary_deficit_driver.py|dictionary_deficit_driver.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/independent_report.json|independent_report.json]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/r2_wedge_driver.py|r2_wedge_driver.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/digit_forcing_alignment_bridge/evidence/verify/_index|verify/]]: Two records. (1) The package's first COMPLETED independent
verification cycle, graded ASSERTED by a non-author grader: six keeper
legs adopted verbatim, named for what they reproduce (subjects 1/2/4/6
refutation-failed; 3/5 refuted-as-stated, repaired on the page).
(2) A verifier-filed, UNGRADED verdict on the M-plus component and
N-family: refuted-as-stated, carrying the N1(5) limit correction the
page now displays; N1(1)-(4), N2's recursion and the toll rent-floor
upgrade survived.

***

Two engines, deliberately independent. `bridge_driver.py` is the attack-side
battery. `dictionary_deficit_driver.py` shares no code with it and rebuilds `w*`
from the corpus rule (`THEOREM T`'s `W(L,κ)` recursion, `L_i = 2^{i+4}`,
`κ_i = 25(i+1)`), so agreement between them is agreement of two constructions,
not of one construction with itself. `deficit_trend.py` extends only the two
purely combinatorial functionals, which is what lets it reach block 20.
`bridge_report.json` records, as `wstar_word_prefix_sha256`, the digest of the
computed `w*` prefix the battery measured (its letters through the last
reported block).

Exact integer arithmetic throughout; no floating point enters a decision. The
one floating-point number printed (`log₂3`) is display only — every sign
decision is an integer comparison, and `⌊k log₂3⌋` is computed either as
`(3^k).bit_length() − 1` or by fixed-point multiplication by
`⌊log₂3 · 2^{64}⌋`, exact for `k < 2^{60}`.

Reproduce (from the repository root, any Python ≥ 3.11):

    python3 <evidence>/bridge_driver.py /tmp/bridge_report.json
    python3 <evidence>/dictionary_deficit_driver.py /tmp/independent_report.json
    python3 <evidence>/deficit_trend.py 20
    python3 <evidence>/r2_wedge_driver.py /tmp/r2_wedge_report.json

Scopes, stated so they are not over-read: every `w*` and `w_R` table is a
**finite-prefix measurement**. The nine `w*` anchor packets and the 25 `w_R`
anchor packets are nonzero at the tested range and nothing is claimed beyond it;
neither word is shown unrealized. The deficit trend is measured to block 20 and
the `4log₂3 − 5` and `4` limits are read off that range against the analytic
statements of `THEOREM T`'s T5, not substituted for them. The one exception is THEOREM R2's
endpoint family `w**`, whose unrealizability is a **theorem** (candidate proof,
own chain), not a finite measurement — `r2_wedge_driver.py`'s 12-block audit
verifies the proved inequalities and the pd inventory on the built range; the
proof, not the audit, carries the infinite statement. Its `w_R` trend rows and
the sub-critical control's β values remain finite measurements.

The Python scripts in this folder are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
