---
name: g2_divergence/c2/L162_pin_graft_calculus/evidence
desc: |
  Machine evidence for L162: fresh Perron certificate for the
  steered schedule, cap-composition arithmetic at roots 907/1814,
  forest-box R1 law and count-additivity checks, anchor and pin,
  G1 stability instances with the <=-constant inflation exhibit,
  and the G2 integrality dichotomy data. Exact arithmetic;
  ~0.1 s quick, ~1 s full.
tags: []
sources: []
created: 2026-07-23T21:27:04Z
updated: 2026-07-25T00:56:51Z
---

# g2_divergence/c2/L162_pin_graft_calculus/evidence

[[g2_divergence/c2/L162_pin_graft_calculus/_index|..]]

[[g2_divergence/c2/L162_pin_graft_calculus/evidence/main.py|main.py]]:
Exact int/Fraction verifier (no floats, exit 0 = green, ~1 s full /
~0.1 s --quick): a fresh Perron certificate T v <= (191/250) v for
the steered schedule, the cap constant K against the 894/907 floors
and the 1814 cap-composition instances, sigma*-unfolding forest boxes
with per-element R1 laws and exact count additivity, the anchor ray
and pin element, the G1 stability instances including the
<=-constant inflation exhibit (2q > q), and the G2 integrality
dichotomy data ((64, 73), (2, 11), and the (64, 73, 82) triple).

***

`main.py` (exact integer/Fraction arithmetic, deterministic, exit 0 =
green; `--quick` ~0.1 s, full ~1 s) checks, in order: a fresh Perron
certificate for the steered schedule sigma* = {1 -> 4, 4 -> 0, 7 -> 2}
(own power iteration to the entrywise inequality T v <= (191/250) v);
the fresh vector's cap constant K = C0/(1 - 191/250)^2 against the
roots 894 and 907 and the cap-composition instances at 1814; two
sigma*-unfolding component boxes with per-element R1 law verification,
exact forest count additivity, and monotonicity; the anchor ray (all
six unit classes within five doublings) and the pin element; the G1
stability instances (homogeneous atom depth-safe through the forest,
anchor atom, and the <=-constant inflation exhibit 2q > q); and the
G2 integrality dichotomy (rational sub-9 same-class spacings in the
box, the integer spacing lemma, the true-tree pairs (64, 73) and
(2, 11), and the triple (64, 73, 82)).
