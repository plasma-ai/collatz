---
name: wall/wallb/d1/L244_first_letter_dichotomy/evidence
desc: |
  Machine evidence for L244: bounded exact-arithmetic recheck of
  the first-letter dichotomy (explicit-disjunction form) and the
  mod-4 owner congruence over odd q in [3, 199] and odd v in
  [-20001, 20001], both ownership classes realized. Quick < 1 s,
  full ~2 s, exit 0 = green.
tags: []
sources: []
created: 2026-07-24T00:42:20Z
updated: 2026-07-24T00:42:20Z
---

# wall/wallb/d1/L244_first_letter_dichotomy/evidence

[[wall/wallb/d1/L244_first_letter_dichotomy/_index|..]]

[[wall/wallb/d1/L244_first_letter_dichotomy/evidence/main.py|main.py]]: Bounded
exact-arithmetic recheck of the two kernel-checked displays: the
exactly-one dichotomy between v_2(qv + 1) = 1 and v_2(qv - 1) = 1
and the mod-4 owner congruence, over odd q in [3, 199] and odd v in
[-20001, 20001] (quick trims the window), with both ownership
classes realized and the q = 3, v = 1 witness.

***

Run `python main.py` (full) or `python main.py --quick`;
exit 0 with 4 checks is green. Quick < 1 s, full ~2 s. The
kernel anchor (the two Lean declarations) is recorded on the
claim page; this leg is an independent finite recheck.
