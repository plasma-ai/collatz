---
name: g0_cycles/L136_q7_ladder_anatomy/evidence
desc: |
  Machine evidence for L136: the seven-round calibration gate
  reproduced exactly, the Part A floor, the corrected flip-vs-ceiling
  band, the Lemma-22 mechanism against Stern--Brocot, the m = 92
  stall replay, witness checks W1-W3 with the m = 91 negative
  control, the Part D transfer leg, four coverage tails certified
  minimal, the F' boundary M_1 = 18823 two-sided, and mutation
  falsifiability. Certified interval arithmetic, no floats; ~3 s
  (--full ~7 s).
tags: []
sources: []
created: 2026-07-23T17:02:57Z
updated: 2026-07-28T10:09:56Z
---

# g0_cycles/L136_q7_ladder_anatomy/evidence

[[g0_cycles/L136_q7_ladder_anatomy/_index|..]]

[[g0_cycles/L136_q7_ladder_anatomy/evidence/main.py|main.py]]: The full check
battery in certified exact arithmetic (dyadic intervals with outward rounding,
util/exactreal.py); exits 0 iff every check passes; default ~3 s, --quick ~2 s,
--full ~7 s.

***

The load-bearing check is the calibration gate: the re-authored Q7
engine must reproduce all seven printed rounds exactly before any
claim-supporting run is relied on. Everything downstream (stall
replay, witness checks, coverage tails, the F' boundary) is
certified interval arithmetic over that gated engine; the committed
transcript has zero evidentiary weight -- re-run main.py.
