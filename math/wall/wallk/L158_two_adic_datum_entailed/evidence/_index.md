---
name: wall/wallk/L158_two_adic_datum_entailed/evidence
desc: |
  Machine evidence for L158: closure equality and exact orders of 3
  mod 2^k, the dichotomy (-1 excluded), the LTE cap and ruler with
  exact parity laws, sigma-variance of the own-map sentence, the
  Catalan-face cell inventory, and the no-port-axioms marker.
tags: []
sources: []
created: 2026-07-23T20:35:43Z
updated: 2026-07-23T20:35:43Z
---

# wall/wallk/L158_two_adic_datum_entailed/evidence

[[wall/wallk/L158_two_adic_datum_entailed/_index|..]]

[[wall/wallk/L158_two_adic_datum_entailed/evidence/main.py|main.py]]:
Exact-integer closure equality and orders of 3 mod 2^k, the -1
dichotomy, the LTE cap and ruler, the sigma-variance contrast, the
Catalan-face inventory, and the no-port-axioms marker.

***

`main.py` (shared tools harness, exact integer arithmetic,
deterministic, exit 0 = green; `--quick` ~0.1 s at k <= 10,
N <= 500; full ~0.2 s at k <= 14, N <= 3000) checks, in order: the
closure equality <3> mod 2^k = units == 1, 3 mod 8 with the exact
order 2^(k-2) at every level; the dichotomy (-1 outside, +1
inside); the cap v_2(3^N + 1) <= 2 with its parity law and the
ruler v_2(3^N - 1) = 2 + v_2(N) on even N over the exponent sweep,
plus unboundedness along N = 2^j; the sigma-variance of the own-map
sentence with the first minus-side violation exhibited (N = 2,
v_2 = 3); the Catalan-face inventory (unit cells (1, 2) versus
(1, 1), (2, 3) over m, A <= 12, and no solution of 3^m + 1 = 2^A
with m >= 2 in range); and the marker that the whole file consumes
no chain, cycle, orbit, or port instance.
