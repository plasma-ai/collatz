---
name: research/spine_potential/reaching_one_iff_kills_l315/leads/kc_corner_window_weld/evidence
desc: |
  Exit-bound stdlib driver for the weld: on all 6,411 subcritical
  words through p <= 12 the composed shortcut map is
  (3^k x + c_w)/2^p with fixed point c_w/Delta; Delta | c_w fires on
  exactly the 12 trivial rotations, realizers {1, 2} closing under
  T-iteration; and the twin sign control at deposit -1 realizes
  {5, 7, 10}. Any mismatch exits nonzero.
tags: []
sources: []
created: 2026-08-05T22:36:50Z
updated: 2026-10-03T05:59:15Z
---

# research/spine_potential/reaching_one_iff_kills_l315/leads/kc_corner_window_weld/evidence

[[research/spine_potential/reaching_one_iff_kills_l315/leads/kc_corner_window_weld/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/leads/kc_corner_window_weld/evidence/main.py|main.py]]: ...

[[research/spine_potential/reaching_one_iff_kills_l315/leads/kc_corner_window_weld/evidence/verify/_index|verify/]]: Records of the lead's first blind review, dated 2026-10-03: the
independent reviewer's record, which gives every statement of the
route a verdict, and the distinct grader's grade, which re-derives
each verdict, rules on the corrections and states the outcome.

***

Run with

```sh
python main.py
```

Deterministic, stdlib + fractions, no floats — every criticality and
divisibility decision is an exact integer comparison. Runtime under
five seconds. Finite consistency support for a definitional weld;
nothing here proves \(K_C\) or promotes a tier.
