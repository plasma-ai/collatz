---
name: theory/spine_potential/L13699_uniform_mordell_collatz_curves_and_syracuse_triples/evidence
desc: |
  Exact integer and Fraction verification suite (10 checks) for L13699:
  carry ceiling 3^m - 2^m and affine root separation, 4-square genus-5
  Jacobian smoothness and 3-way genus agreement, degree-8 plane model
  G_tilde with L^1 norm <= 9921 M_0^4 on x = 1 and nontrivial hit
  x = 4489 = 67^2, K = 3 plateau-parity sum and x = 2 odd-offset witness,
  superelliptic genus g(r, s) >= 2 classification, and L13656 Syracuse
  OffLines kills, exact heights, height-0 controls, and degree-D scaling
  with Q(3^(1/7)) ramification witness.
tags: []
sources: []
created: 2026-12-08T06:00:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13699_uniform_mordell_collatz_curves_and_syracuse_triples/evidence

[[theory/spine_potential/L13699_uniform_mordell_collatz_curves_and_syracuse_triples/_index|..]]

[[theory/spine_potential/L13699_uniform_mordell_collatz_curves_and_syracuse_triples/evidence/main.py|main.py]]: Executable verification suite (10 checks) for `L13699`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/spine_potential/L13699_uniform_mordell_collatz_curves_and_syracuse_triples/evidence/main.py

Exit status 0 means all 10 checks passed. Both the default run and `--quick`
complete in under one second using exact Python `int`, `Fraction`, and `math`
arithmetic. The program reads no external files and writes no files.

**What is checked.**

1. **Carry ceiling and affine root separation (1 check).** Verifies
   `rho(w) <= 3^m - 2^m` (exact on `1^m`) and `r_(t_i) != r_(t_j) iff o_(t_i) < o_(t_j)`.
2. **Clause (a) 4-square genus-5 curve, plane model, and plateau-parity sum (3 checks).**
   Verifies Jacobian nonvanishing minors and 3-way genus agreement
   (`Koszul = Adjunction = RH = 5`), constructs exact degree-8 `G_tilde`
   with `L^1 <= 9921 M_0^4` vanishing on all 16 sign tuples for `x = 1` and
   the nontrivial positive hit `x = 4489 = 67^2`, and checks the `K = 3`
   plateau-parity word-sum (`16`) and `x = 2` odd-offset `(1, 3, 5, 7)` hit.
3. **Clause (b) superelliptic genus classification (2 checks).** Verifies
   `g(r, s) >= 2` outside the 6 exceptional pairs across `[2, 19]^2` and
   `L13649` `SuperellipticCondition(N, m)` plus the
   non-`Special` `(5, 7)` fallback comparison where `L13648.Plane`/`L13661` beat `L13649.AllDegrees.Mordell`
   over `Q`.
4. **Clause (c) `L13656` 2-step Syracuse triples (4 checks).** Verifies the
   exact 4-term identities for `a = 1` and `a >= 2`, all 6 `OffLines`
   `v_2`/`v_3` kills, exact projective `logHeight(c^-1)`, exact height-0
   classification `[(-1, -1, -1) @ (1, 1), (1, 1, 1) @ (2, 2)]`,
   degree-`D` scaling on `Q(sqrt(5))` and `Q(sqrt(73))`, and the ramified collision
   witness `(1/3, 1, 1)` on `Q(3^(1/7))`.

**What the run cannot show.** The provisional statements-only imports
`L13673`, `L13672`, `L13649`, `L13648`, `L13661`, `L13665`, `L13646`, and
`L13656` are assumed as hypotheses; this script verifies all geometric,
polynomial, valuation, and scaling steps of the proof.
