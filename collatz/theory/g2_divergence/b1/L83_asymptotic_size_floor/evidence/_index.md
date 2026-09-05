---
name: theory/g2_divergence/b1/L83_asymptotic_size_floor/evidence
desc: |
  Machine evidence for L83: exhaustive witness arithmetic (oddness
  forcing, m'' == 2 mod 3, m'' = T(m) = C^2(m), parity coverage),
  the T-in-C bridge law, the trivial cycle, exact-integer brackets
  for gamma_11 and the display constant, and the exponent-ladder
  ordering. Documents the not-machine-checkable legs (ineffective
  Thm 6.1 threshold, numeric-LP feasible point, conditional B-side).
tags: []
sources: []
created: 2026-07-23T21:18:13Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/b1/L83_asymptotic_size_floor/evidence

[[theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|..]]

[[theory/g2_divergence/b1/L83_asymptotic_size_floor/evidence/main.py|main.py]]: ...

***

`main.py` checks everything on this side of the literature
interface with exact integer arithmetic: the Step 1 witness
arithmetic exhaustively (including the parity-coverage fact that
m'' takes both parities), the local bridge law T(n) = C(n) or
C(C(n)), the trivial cycle, the bracket
0.84175 < gamma_11 < 0.84176 by cross-powered integers, the ladder
ordering gamma_11 > 0.84 > 27/64 > 9/40, and the display-constant
bracket 1/394 < 1/(4 C_max) < 1/393. It does NOT re-prove the K-L
theorems, re-solve the k = 11 LP (numeric-LP grade as flagged), or
touch the conditional B-side inequality; the module docstring
documents each exclusion. Runtime ~0.1 s (--quick), ~0.4 s (full);
exit 0 = green.
