---
name: theory/g2_divergence/c2/L162_pin_graft_calculus/evidence
desc: |
  Machine evidence for L162: fresh Perron certificate for the
  transpose of L89's steered-schedule matrix (corroborates the
  Perron bound, not a cap constant), cap-composition arithmetic at
  roots 907/1814, forest-box R1 law and count-additivity checks,
  anchor and pin, G1 stability instances with the <=-constant
  inflation exhibit, and the G2 integrality dichotomy data. Exact
  arithmetic; ~0.1 s quick, ~1 s full.
tags: []
sources: []
created: 2026-07-23T21:27:04Z
updated: 2026-10-07T22:40:20Z
---

# theory/g2_divergence/c2/L162_pin_graft_calculus/evidence

[[theory/g2_divergence/c2/L162_pin_graft_calculus/_index|..]]

[[theory/g2_divergence/c2/L162_pin_graft_calculus/evidence/main.py|main.py]]: ...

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

Orientation caveat. `transfer_apply` computes (T v)_a = (1/2) v_{2a} +
(3/2) v_{sigma*(a)}, the transpose of L89's T (rows children, columns
parents). A matrix and its transpose share their spectral radius, so the
fresh vector does corroborate the Perron bound rho <= 191/250. For the
transposed certificate, however, the cap form needs C0 = v_root/min(v),
not sum(v)/v_root, so the checks K <= 894 and K <= 907 certify nothing
about M*: the 907 floor rests on L89's evidence and the 894 floor on the
sharper certificate displayed in _proof.md section 5, which this script
does not check.
