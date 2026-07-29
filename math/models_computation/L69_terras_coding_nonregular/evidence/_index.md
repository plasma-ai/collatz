---
name: models_computation/L69_terras_coding_nonregular/evidence
desc: |
  Machine evidence for L69: state machine vs orbit ground truth
  (with the all-integer-shift prefix identity), mod-2^j saturation
  caps and first-attainment lengths, exact depth-j separation on
  all bounded-length state pairs, the all-ones infinitude family,
  the C2 lift-sweep assembly at every target, the min-DFA(R_k)
  table k <= 16 by two independent computations, and two mutation
  probes. Exact integers; quick ~0.1 s, full ~3.5 s.
tags: []
sources: []
created: 2026-07-23T17:15:38Z
updated: 2026-07-28T10:09:56Z
---

# models_computation/L69_terras_coding_nonregular/evidence

[[models_computation/L69_terras_coding_nonregular/_index|..]]

[[models_computation/L69_terras_coding_nonregular/evidence/main.py|main.py]]:
Exact-integer verifier: the extension-state machine against orbit-derived
ground truth with the prefix identity (negative t included), saturation counts
attaining the ord_{2^j}(3) 2^j cap first at the predicted lengths, exact
depth-j Nerode resolution over all live-prefix state pairs, the all-ones
family separating at exactly depth v_2(3^{m'-m} - 1) + 1, the C2 saturation
construction executed verbatim, min-DFA sizes of R_k for k <= 16 by two
independent computations, and mutation falsifiability. ~0.1 s quick, ~3.5 s
full.

[[models_computation/L69_terras_coding_nonregular/evidence/verify/_index|verify/]]:
Second-route check for L69, preserved from the fresh-context adversarial
verification round: an independent min-DFA(R_k) table k = 1..16 by a third
construction (trie over live residues + alphabet-generic Moore refinement)
diffed row-by-row against the page's table, plus the verifier's core legs:
well-definedness, saturation identity to j = 64, LTE ladder, reachable-state
saturation, exact depth-j Nerode partitions, and Lemma B tightness witnesses.
Exit 0 = all legs green, 16/16 rows identical.

***

Run `python3 main.py` (full, about 3.5 s) or
`python3 main.py --quick` (about 0.1 s); exit 0 means green. The
state machine lives in `util/coding.py`; both files use exact
integer arithmetic only and are fully deterministic.
