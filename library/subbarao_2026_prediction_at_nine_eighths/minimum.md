---
name: subbarao_2026_prediction_at_nine_eighths/minimum
title: "Finite words and the least start"
desc: |
  At depth sixteen the minimum height is 891711488.
  This tests finite paths with an odd shortcut endpoint.
tags: []
sources: []
created: 2026-12-25T03:28:22Z
updated: 2026-12-25T03:28:22Z
---

# Finite words and the least start

[[subbarao_2026_prediction_at_nine_eighths/_index|Source digest]]

***

**Read status: claims checked.**

In §§9–10 each word of $n$ digits gives one congruence
for $h_0$ modulo $8^n$ by iterating $8h_{i+1}=9h_i+s_i$.
The congruence implies all earlier divisibilities.
Two words must give different classes because the
input residue fixes each digit. The least positive
representative among the classes gives the smallest
starting height. At depth sixteen the $65536$ classes
give $891711488$, or shortcut start $1783422971$ under
$x=2h_0-5$. See `_least_rational_path` in
`paper/checks/elementary_checks.py` for an integer
calculation using the full congruence.

The path also tests the parity of the site after the
last block. The parity word of the first three departures
from one is $101$, but that site is even. At depth one
the least starting height is seven, with shortcut start
nine. The minima are nondecreasing. They diverge exactly
when no positive height supports an infinite path.
