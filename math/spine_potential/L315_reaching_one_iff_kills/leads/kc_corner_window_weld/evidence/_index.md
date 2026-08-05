---
name: spine_potential/L315_reaching_one_iff_kills/leads/kc_corner_window_weld/evidence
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
updated: 2026-08-05T22:36:50Z
---

# spine_potential/L315_reaching_one_iff_kills/leads/kc_corner_window_weld/evidence

[[spine_potential/L315_reaching_one_iff_kills/leads/kc_corner_window_weld/_index|..]]

[[spine_potential/L315_reaching_one_iff_kills/leads/kc_corner_window_weld/evidence/main.py|main.py]]:
the single exit-bound driver. Weld block: every subcritical word
through \(p\le12\) (census asserted at 6,411) has its \(p\) shortcut
steps composed as an exact affine map over \(\mathbb Q\), compared
term-for-term against \((3^kx+c_w)/2^p\) with \(c_w\) from the anchor
card's eq (4), and the fixed point compared against the
deposit-dictionary seed \(c_w/\Delta\). Divisor census: the words
with \(\Delta\mid c_w\) are asserted to be exactly the 12 trivial
rotations (the alternating words), every trivial subcritical word
fires, and each realizer is asserted in \(\{1,2\}\) and closed by
explicit \(T\)-iteration along its own word. Twin block: the three
rotations of \((1,1,0)\) composed with deposit \(-1\) have integer
fixed points asserted equal to \(\{5,7,10\}\) and closed under the
twin iteration. All mismatch counters gate the exit code.

***

Run with

```sh
python main.py
```

Deterministic, stdlib + fractions, no floats — every criticality and
divisibility decision is an exact integer comparison. Runtime under
five seconds. Finite consistency support for a definitional weld;
nothing here proves \(K_C\) or promotes a tier.
