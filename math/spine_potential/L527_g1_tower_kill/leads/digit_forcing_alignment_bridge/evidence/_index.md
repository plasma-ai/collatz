---
name: spine_potential/L527_g1_tower_kill/leads/digit_forcing_alignment_bridge/evidence
desc: |
  Exact stdlib-only drivers for the digit-forcing/alignment bridge package,
  in two mutually independent engines. bridge_driver.py is the primary
  dictionary battery: the two-coordinate identities on all 2,044 words of
  lengths 2..10 (4,097 maximal runs), an independent brute forward-T
  recovery of all 2,046 word/seed cylinder pairs through length 10, 24
  deterministic abstract words of length 512 (2,764 runs), every positive
  seed 1..128 for 384 steps (23,739 runs) with all late finite-seed packets
  zero as proved, the nine w* anchors with the beta table reproduced, the
  first 25 anchors of the literal rent schedule w_R, and three mutation
  families (carry-bit flip, deletion of the sign-site, off-schedule shift)
  rejected 9/9 each -- 15 checks, 0 failures.
  dictionary_deficit_driver.py is the independent second engine: it rebuilds
  w* from THEOREM T's own window rule rather than from any stored word,
  cross-checks the least prefix representatives against brute-force
  enumeration over residues for every word of length <= 9, verifies (6),
  (7), the digit reading and the strict-past XOR law on all 32,766 words of
  length <= 14 (114,688 maximal runs), counts the tracking lifts to certify
  the alignment index as exactly 2^D and 2^(D+1) with the exit zero, and
  then certifies THEOREM N1 (the unconditional seed bound, the pinned
  forcing constant, the vacuity threshold, the exact lacunary-gap identity,
  and the reproduction of THEOREM T's nine published T5 lock margins) and
  THEOREM N2 (the run-coordinate toll congruence over 10,397 run triples of
  integer orbits plus the w* and w_R prefixes) -- 32 checks, 0 failures.
  deficit_trend.py walks the deficit and lacunary-gap functionals to tower
  block 20, word length 83,883,691, using word combinatorics only (its
  floor of k log2 3 is a certified-exact Decimal enclosure with an
  exact-power fallback; a previous 64-bit fixed-point constant was wrong
  from k = 790 and was replaced); it confirms the per-block gap maximum
  equals -deltahat exactly on blocks 1..19 (block 20 flagged as the range
  edge), deltahat/L -> 4 log2 3 - 5 = 1.33985... (1.33974 at block 20),
  t/L -> 4 and one-density -> 1. r2_wedge_driver.py is THEOREM R2's battery (20
  checks): the endpoint family's pd inventory audited positionwise by
  suffix maxima from the word (605 pd positions, zero symmetric difference
  against the claimed inventory), the H1 depth floor and linear K(V)
  measured, DIV* margins, the forcing bounds as exact integer inequalities
  per block with least realizers audited by brute forward T, the sign-site
  (+1 deletion) rejected at every anchor, the sub-critical c = 1/2 control
  vacuous as N1(3) requires, the corridor-cell wedge algebra in exact
  fractions, and the w_R deficit trend to block 44 (schedule-only). The
  three battery drivers take their output-report path as argument and are
  exit-determining in the content sense; deficit_trend.py is NOT -- it is
  display-only (no report path, no assertion accumulator; a corrupted floor
  routine survives it), a defect found by the first independent cycle. OPEN
  ITEM (exact repair shape, ~30 min): give deficit_trend.py an output path,
  exact expected landmarks incl. the range-edge block, assertions that
  control termination, and a mutation test firing per asserted quantity.
created: 2026-07-31T17:21:44Z
updated: 2026-08-05T00:15:40Z
---

# spine_potential/L527_g1_tower_kill/leads/digit_forcing_alignment_bridge/evidence

[[spine_potential/L527_g1_tower_kill/leads/digit_forcing_alignment_bridge/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/digit_forcing_alignment_bridge/evidence/bridge_driver.py|bridge_driver.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/digit_forcing_alignment_bridge/evidence/bridge_report.json|bridge_report.json]]: ...

[[spine_potential/L527_g1_tower_kill/leads/digit_forcing_alignment_bridge/evidence/deficit_trend.py|deficit_trend.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/digit_forcing_alignment_bridge/evidence/dictionary_deficit_driver.py|dictionary_deficit_driver.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/digit_forcing_alignment_bridge/evidence/independent_report.json|independent_report.json]]: ...

[[spine_potential/L527_g1_tower_kill/leads/digit_forcing_alignment_bridge/evidence/r2_wedge_driver.py|r2_wedge_driver.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/digit_forcing_alignment_bridge/evidence/r2_wedge_report.json|r2_wedge_report.json]]: ...

[[spine_potential/L527_g1_tower_kill/leads/digit_forcing_alignment_bridge/evidence/verify/_index|verify/]]: Two records. (1) The package's first COMPLETED independent
verification cycle, graded ASSERTED at a non-author seat: the
sealed steward's six keeper legs adopted verbatim as
lot1..6_reproduce.py (lots 1/2/4/6 refutation-failed on the package
core; lots 3/5 refuted-as-stated with the two-scalar defect
repaired on the page), each leg stdlib-only, exit-determining, with
a named failing input; README carries verdicts, the dependency
audit, rerun commands, and the grading-seat re-run record. (2) A
steward-filed, UNGRADED verdict on the commissioned M-plus
component and, as its designated plausible referent, this lead's
N-family: refuted-as-stated, carrying the N1(5) limit correction
(the true limit 4·log2(3) − 5, not 4/3, strictly above by
3^12 > 2^19) that the page now displays; N1(1)-(4), the nine exact
delta values, N2's recursion, the pure-zero-gap identity, and the
toll rent-floor upgrade survived. Steward-filed standing only; no
grading iteration ran.

***

Two engines, deliberately independent. `bridge_driver.py` is the attack-side
battery. `dictionary_deficit_driver.py` shares no code with it and rebuilds `w*`
from the corpus rule (`THEOREM T`'s `W(L,κ)` recursion, `L_i = 2^{i+4}`,
`κ_i = 25(i+1)`), so agreement between them is agreement of two constructions,
not of one construction with itself. `deficit_trend.py` extends only the two
purely combinatorial functionals, which is what lets it reach block 20.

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
