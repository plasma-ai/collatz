---
name: wall/wallk/L165_distinct_chain_refinement/evidence
desc: |
  Machine evidence for L165: the plain-reading and odd-root witness
  families across q <= 199 with the exact degeneracy locus, the
  open-set bookkeeping, the structural identity and window
  equivalence in exact rationals on an enumerated chain battery,
  the q = 9 depth-<=2 exclusion facts, and the four search legs
  with their loud counts (q = 3 exhaustive with cap count 0, q = 5
  fence-bounded with cap count 97010, q = 9 and q = 17
  depth-capped).
tags: []
sources: []
created: 2026-07-23T22:27:09Z
updated: 2026-07-23T22:27:09Z
---

# wall/wallk/L165_distinct_chain_refinement/evidence

[[wall/wallk/L165_distinct_chain_refinement/_index|..]]

[[wall/wallk/L165_distinct_chain_refinement/evidence/main.py|main.py]]:
Exact verifier (exit 0 = green, ~0.4 s --quick, ~18 s full): the
plain-reading witness family (q - 1, 1) at every odd q in [3, 199] and
the odd-root family at the 92 nondegenerate q with the exact degeneracy
locus (q - 1 a 2-power), the open-set bookkeeping, the structural
identity 2^E v_0 = q^r v_r PROD(1 - 1/(q v_j)) in exact rationals on an
enumerated segment battery with window equivalence and strictness, the
q = 9 depth-<=2 exclusion facts, and the four search legs with loud
fence counts -- q = 3 exhaustive (zero violations, zero cap hits), q = 5
fence-bounded (cap fires on exactly 97010 seeds), q = 9 and q = 17
depth-capped, all with zero violations.

***

`main.py` (shared tools harness, exact integer and rational
arithmetic, deterministic, exit 0 = green; `--quick` ~0.4 s with
reduced seed bounds; full ~18 s, the q = 5 fence leg dominating)
checks, in order: the plain-reading witness family (q - 1, 1) at
every odd q in [3, 199] with the named instances; the odd-root
witness family (oddpart(q - 1), 1) at the 92 odd q in [7, 199]
with oddpart(q - 1) > 1, degenerating exactly at q - 1 a 2-power;
the open-set bookkeeping ({3, 5, 9, 17} on [3, 31], the 2-power
equivalence, S(1) = 1 at q = 2^m + 1); the structural identity
2^E v_0 = q^r v_r PROD(1 - 1/(q v_j)) exact on 2943 enumerated
odd-root segments with the window equivalence and strictness; the
q = 9 depth-<=2 exclusion facts; and the four search legs -- q = 3
exhaustive (odd seeds <= 2*10^5, segment cap 500, zero violations,
zero cap hits), q = 5 fence-bounded (odd seeds <= 2*10^5, zero
violations, cap hits exactly 97010 of 10^5 -- the loud fence),
q = 9 (odd seeds <= 10^5, depth cap 40, zero violations), q = 17
(odd seeds <= 2*10^4, depth cap 20, zero violations). Nothing is
written to `output/`.
