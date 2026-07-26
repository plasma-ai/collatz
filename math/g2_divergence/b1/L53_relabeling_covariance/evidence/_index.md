---
name: g2_divergence/b1/L53_relabeling_covariance/evidence
desc: |
  Machine evidence for L53: distortion certificates for the two
  ledger relabelings, the exact-pullback identity, the interval
  bound L(N) >= N/(2 lambda), the sample hypothesis floor
  (squares, c = 1/2, theta = 1/2), and the end-to-end transferred
  floor at arrival-point resolution -- all exact integers.
tags: []
sources: []
created: 2026-07-23T21:22:33Z
updated: 2026-07-23T21:22:33Z
---

# g2_divergence/b1/L53_relabeling_covariance/evidence

[[g2_divergence/b1/L53_relabeling_covariance/_index|..]]

[[g2_divergence/b1/L53_relabeling_covariance/evidence/main.py|main.py]]: Exact
integer verifier (no floats; exit 0 = green): distortion certificates for the
two ledger relabelings (lambda = 5/4, Delta = 1 and lambda = 5, Delta = 0)
exhaustively to n = 50000, the exact-pullback identity and the interval bound
L(N) >= N/(2 lambda) at every integer N in range, the squares' hypothesis
floor for all real x via count values k <= 10^6, and the end-to-end
transferred floor at arrival-point resolution for both relabelings.

***

`main.py` exercises every inequality of the three-step proof on
concrete instances (the order isomorphism onto non-multiples of 5
and the dilation by 5, applied to the squares), in exact integer
arithmetic at arrival-point resolution so all real N in range are
covered. Runtime ~0.1 s (--quick), ~1.5 s (full); exit 0 = green.
