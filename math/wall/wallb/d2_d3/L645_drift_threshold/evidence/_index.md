---
name: wall/wallb/d2_d3/L645_drift_threshold/evidence
desc: |
  Machine evidence for L645, three legs: main.py (the original
  pre-event/original-horizon legs: T1-T3 on agreed rows, 243 events
  fired, gap-0 evaluation, crossing sups); event_law_driver.py (the
  repaired law: (GT) + drop ledger + repaired T4 at every checked
  transition incl. 972 post-event transitions, the
  forward-from-event-state sweep of 501 prefixes / 55 first events,
  the pool-7 counterexample and the head-free collision, with a
  registered drop-term mutation that must exit 1);
  event_pair_main.py (T7-T9, the T5 exact scope, T8'(ii) deciding
  all 963 mismatch rows, the T8'(iv) quarter-cut leg, and L644(I)'s
  exact scope). Exact int/Fraction arithmetic, standard library
  only; exit 0 = green.
tags: []
sources: []
created: 2026-07-30T11:30:29Z
updated: 2026-07-31T19:45:37Z
---

# wall/wallb/d2_d3/L645_drift_threshold/evidence

[[wall/wallb/d2_d3/L645_drift_threshold/_index|..]]

[[wall/wallb/d2_d3/L645_drift_threshold/evidence/event_law_driver.py|event_law_driver.py]]:
The repaired-law leg: (GT), the exponent/drop ledger, T2/T3 and
repaired T4 at every checked transition (391727 total, 972
post-event), the forward-from-event-state sweep (501 legal
prefixes, 55 genuine first events, every event successor), the
pool-7 counterexample row and the head-free collision pair; takes
its JSON output destination as an argument; registered mutation
`--mutate-omit-drop` deletes the drop term and must exit 1; ~30 s;
exit 0 = green.

[[wall/wallb/d2_d3/L645_drift_threshold/evidence/event_pair_main.py|event_pair_main.py]]:
The event-pair leg: T7-T9 and the T5 exact scope at horizon
3*bitlen + 12 (535150 transitions, 963 mismatch rows, corrected
head-free recurrence matched at 534678 epochs), T8'(ii) deciding
every mismatch row, the T8'(iv) quarter-cut hypothesis at all 481
run-opening rows, and L644(I)'s exact scope
(518524/5236/472-fail); ~12 s; exit 0 = green.

[[wall/wallb/d2_d3/L645_drift_threshold/evidence/main.py|main.py]]:
Self-contained all-assert leg for the original-horizon clauses
(T1-T3 on agreed rows, gap-0 T6, crossing sups); ~5 s; exit 0 =
green.

***

Run from the repo root:

```sh
python3 math/wall/wallb/d2_d3/L645_drift_threshold/evidence/main.py
python3 math/wall/wallb/d2_d3/L645_drift_threshold/evidence/event_law_driver.py --output /tmp/event_law_results.json
python3 math/wall/wallb/d2_d3/L645_drift_threshold/evidence/event_pair_main.py
```

Mutation tooth (must exit 1):

```sh
python3 math/wall/wallb/d2_d3/L645_drift_threshold/evidence/event_law_driver.py --mutate-omit-drop --output /tmp/event_law_mutation.json
```

main.py and event_pair_main.py write nothing; event_law_driver.py
writes only to the destination passed on its command line. Any
assertion failure exits nonzero.
