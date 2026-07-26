---
name: g2_divergence/b1/L40_root_uniform_predecessor_pressure/evidence
desc: |
  Machine evidence for L40: the two integer certificates and the
  29/128 certificate-frontier failure, exhaustive inverse-step /
  ray / mod-9 window lemma checks with the 3n-1 mirror control,
  the embedded binary subtree to depth 12, the end-to-end floor at
  real-x resolution on odd/even/trivial-cycle fertile roots, and
  the sterile-root failure control. Exact integers only.
tags: []
sources: []
created: 2026-07-23T20:12:28Z
updated: 2026-07-23T20:37:26Z
---

# g2_divergence/b1/L40_root_uniform_predecessor_pressure/evidence

[[g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|..]]

[[g2_divergence/b1/L40_root_uniform_predecessor_pressure/evidence/main.py|main.py]]:
Exact-integer verification of the two load-bearing certificates 2^14 <= 3^9 and
22^9 <= 2^80 with the frontier rejection at exponent 29/128, Lemmas A, B, D,
and E exhaustively against brute predecessor sweeps, and the theorem's floor
P_m(x) >= (1/4)(x/m)^(9/40) at real-x resolution over a battery of fertile
roots via the arrival-point reduction. `--quick` ~0.2 s, full ~3 s.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~0.2 s, full ~3 s) checks, in order: the two certificates
Cert-1 (2^14 <= 3^9) and Cert-2 (22^9 <= 2^80) as pure integer
comparisons; the certificate frontier (9/40 passes, 29/128 must and
does fail the tree-rate certificate); Lemma A's preimage formula
exhaustively against a brute forward scan; Lemma B's k0 table,
2-progression, and exact sterile-ray count; Lemma D's mod-9 window
exhaustively at every branch node in range, plus the 3n-1 mirror of
the same window algebra (sign-blind fertility split); Lemma E's
designated-children tree to depth 12 (2^d distinct values per level,
integer size bound 3^d V <= 64^d r, forward-orbit membership); the
theorem end-to-end at real-x resolution by the arrival-point
reduction on roots {1, 4, 5, 7, 8, 11, 25} (even roots and
trivial-cycle members included); the sterile-root violation of the
claimed floor at x = m 2^60 for m = 3, 9; and the trivial-cycle
sanity pair Pred(4) = Pred(1), P_8(X) = X - 3.
