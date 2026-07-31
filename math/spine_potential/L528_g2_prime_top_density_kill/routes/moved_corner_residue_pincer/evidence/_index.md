---
name: spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence
desc: |
  Exit-determining leg for the pincer's arithmetic and the pooled
  identity audit: (MASTER), the deposit recursion, the anchor
  factorisation and the pinch on all 147/140 transient blocks; A1 with
  the Gamma law and strict Phi-monotonicity on 323,847 prefixes; the
  projected mantissa display (U) with its exact-cylinder
  counterexample; CLOSURE, the B1 display, the jaw; the wrap-proximity
  pin; the cylinder bridge; defect localization; the coherence-enemy
  chain; the 3x-1 twin break-site exhibit. Exit 0 = green; every check
  count-pinned and mutation-audited.
tags: []
sources: []
created: 2026-07-30T13:21:05Z
updated: 2026-07-30T13:21:05Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/main.py|main.py]]: ...

***

## Mutation audit

Every check fails under a deliberate mutation of the object it checks; each
mutation was run on a scratch copy and its nonzero exit read from the printed
`FAIL` line:

- C4 Phi-monotonicity: flip the Gamma sign in `phi = n_min + gamma` →
  `FAIL C4-phi-mono`.
- C5 mantissa display: shift the projected cylinder's modulus one bit
  (`cylinder_min(Q, C, H)` → `H + 1`, the wrong convention) → `FAIL C5-mu`.
- C6 CLOSURE: drop the seed's `+1` (`(n + 1) * Q` → `n * Q`) →
  `FAIL C6-closure`; dropping the `+1` inside the bank factor
  (`(x + 2)/(x + 1)` → `(x + 1)/(x + 1)`) kills the factorisation upstream
  (`FAIL C2-factorisation`), so the bank's `+1` is load-bearing twice.
- C7 wrap margin: perturb the pinned proximity numerator by one →
  `FAIL C7-ratio`.
- C8 cylinder bridge: delete the parity requirement (odd-guard `!= 1` →
  `< 0`) → `FAIL C8-class`.
- C9 localization: read the threshold at `L_{N+1}` instead of `L_N` →
  `FAIL C9-localization`.
- C10 coherence enemy: perturb `d_2 = 17` → `18` → `FAIL C10-G`.
- C11 twin break site: use the plus-lane bank on the twin →
  `FAIL C11-signs`.

The pre-audit checks C1–C4 keep their original teeth: every count in
`main()` is pinned against an independently recomputed expectation, and the
first failing check exits nonzero naming itself.
