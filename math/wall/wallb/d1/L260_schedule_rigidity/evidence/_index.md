---
name: wall/wallb/d1/L260_schedule_rigidity/evidence
desc: |
  Machine evidence for L260: the composite/realizer algebra and the
  words<->residues bijection (two independent evaluators), the full
  p <= 12 census (positives {1, 2}; negatives = the three 3n-1
  cycles), tight defect-floor witnesses to l = 180 with the exact
  growth ledger and the 1447-block window exhibit, the q in {5, 9}
  censuses, and the sigma block. Exact arithmetic everywhere.
  Quick < 1 s, full ~2 s, exit 0 = green.
tags: []
sources: []
created: 2026-07-24T01:11:16Z
updated: 2026-07-24T05:00:59Z
---

# wall/wallb/d1/L260_schedule_rigidity/evidence

[[wall/wallb/d1/L260_schedule_rigidity/_index|..]]

[[wall/wallb/d1/L260_schedule_rigidity/evidence/main.py|main.py]]: Exact
verification of the T1 composite formula and residue bijection, the exhaustive
p <= 12 realizer census, the T3 tight-witness family with the 2^60 - 5 window
exhibit, the q in {5, 9} censuses, the sigma involution and sign law, and
depth-26 parity consistency.

[[wall/wallb/d1/L260_schedule_rigidity/evidence/verify/_index|verify/]]:
Independent second verification route for L260: a blind statement-only
reproduction of every pinned numeric — the 8190-word census with both realizer
sets and own-rotation closure, the tight defect-floor witnesses by 2-adic and
letterwise legs, the 1447-block window exhibit, the q in {5, 9} censuses, the
sigma block, parity consistency to depth 26 — on two independent word
evaluators. Shares no code with main.py; same law (deterministic, exact
arithmetic, exit 0).

***

`main.py` covers every load-bearing numeric of the claim in exact
integer/rational arithmetic (27 checks): the T1 composite identity
(letter recursion vs closed formula vs per-letter application), the
odd denominator and fixed point on the full p <= 12 census, the
words<->residues bijection (l <= 14 full, l <= 11 quick) with two
independent word evaluators cross-checked, the T2 kill and both
census realizer sets (positives {1, 2}; the 15 negatives = the three
3n-1 cycles, each realizing its own word and closing in p steps),
the worked core (1,1,0) <-> -5, the T3 tight family (l in [3, 60]
and l = 180 full; a [3, 24] + {60} subset quick) with attained
equality, both floor legs and the phase-uniform form, the 3000-step
window exhibit from 2^60 - 5 (per-block floor, exact growth ledger,
1447 blocks, maximal block 60 exactly once), the q in {5, 9}
censuses at p <= 8 with their qn-1 cycles, the full sigma block
(involution by independent c = -1 composition, sign law, kill +
inhabitation both signs, the -139 denominator at the 17-cycle cell,
the (1, 0, 0) non-existence witness), and parity consistency of
every census realizer to depth 26. Runtimes: --quick < 1 s, full
(default) ~2 s; exit 0 = green. The full p <= 12 census runs in
BOTH modes (the census realizer sets are load-bearing statement
numerics; only the bijection depth and the tight-witness range
shrink in quick mode).

Two disclosures on the window exhibit. (1) The 1447 block count is
a GREEDY-TILING figure: blocks are maximal agreement runs consumed
left to right, the convention _proof.md's prose and this code fix.
Other reasonable conventions count the same window differently
(consume-to-defect gives 739; per-position run-starts gives 1456) —
the statement pins 1447 under the greedy convention it now names.
(2) The segment-split step of the per-window corollary carries
_proof.md's bare-position caveat: a window position can lie in no
agreement block only for profiles all of whose rotations start with
the same parity (e.g. all-ones), and such positions only ADD
defects — checked empirically on the all-ones profile, where the
floor holds verbatim with bare positions present.

[[wall/wallb/d1/L260_schedule_rigidity/evidence/verify/_index|verify/]]
carries the verification campaign's blind statement-only
reproduction leg, adopted runnable under the anatomy's second-route
provision — a frozen verification record, re-run at the ceremonies
that touch this claim (the per-commit battery runs the primary
main.py only).
