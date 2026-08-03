---
name: spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence
desc: |
  Exit-determining leg for the pincer's arithmetic, the pooled identity
  audit, and the lane-B probe: (MASTER), the deposit recursion, the
  anchor factorisation and the pinch on all 147/140 transient blocks;
  A1 with the Gamma law and strict Phi-monotonicity on 323,847
  prefixes; the projected mantissa display (U) with its exact-cylinder
  counterexample; CLOSURE, the B1 display, the jaw; the wrap-proximity
  pin; the cylinder bridge; defect localization; the coherence-enemy
  chain; the 3x-1 twin break-site exhibit; the g-parity separation
  criterion (930 pairs) with 1,296 alternating dodgers; the height
  ceiling h_j <= D_j and the exact hugging-domain verdict; the counting
  kill on both macro families; the constructed separator enemy
  exhaustive to 20,480 prefixes (max deviation 4); the middle band
  (h unbounded, ratio decaying); the unified display (U+) with the weld
  on 199,287 words; the locality identities (RUN)/(SWITCH). Exit 0 =
  green; every check count-pinned and mutation-audited.
tags: []
sources: []
created: 2026-07-30T13:21:05Z
updated: 2026-07-31T03:37:04Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/e1_top_window_same_event/_index|e1_top_window_same_event/]]: The repaired same-event leg: the five-way equivalence tying A1's
top-window boundary (R_j = q_j - 1) to the EXACT wrap
Gamma_j + 2^{-rho_j} in Z_{>0}, the impossibility of the strict
tied event at every prefix, the one-block countermodel refuting the
bare-existential sentence, and the rigidity corollary (the boundary
recurs i.o. on a corner word only if Gamma_inf is a positive
integer).

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/e2_bounded_depth_sign_rig/_index|e2_bounded_depth_sign_rig/]]: The bounded-depth SIGN-RIG leg: the E(V) equivalence proof record
(realizer iff Z_j = G_j 2^{-rho_j} bounded i.o. iff bounded on a
tail, with the forced valuation identity and fixed-depth limit) and
the exhaustive CA/CB separator search through 18 macros -- 262,144
terminal codes, 1,048,572 letter prefixes, exact A1/(U+)/CLOSURE
arithmetic, +M mutation rejected at every node, realizer floors 152
and 158 bits pinned.

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/e3_pade_r2/_index|e3_pade_r2/]]: The r=2 Pade determinant leg: the page's asserted machine results
made re-runnable (4,032 regime pairs, raw ratio -1/24, cleared -6,
266,240-triple rescaling sweep, v_3(alpha) = 0 identically), plus
the sharpening -- the ratio is a polynomial identity
det = -(1/24)(a1 a2 (a1-a2))^3, so r=2 nonvanishing is free at
every distinct nonzero parameter pair and the finite sweep is a
corollary.

[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/evidence/e4_anchor_rate_dict/_index|e4_anchor_rate_dict/]]: The DICT/anchor-rate dictionary leg: the exact augmented-minimum
shift checked by the producer driver and two further
implementations (7,172 separator + 179 band prefixes; a
2,372,088-check independent sweep with orbit realization and brute
minimality), the exact c-range certificates, the individual-code
complexity dictionary (4,036 identities), the seed-window digit
checks with the t = 0 censuses and N8 stress runs, and the
Theorem P periodic-class certificates (15,812 words at per-period
clock <= 18, 0 undecided; the three joint-period-unwalkable
separator words decided COVERED). main.py exit 0 = green.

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

The lane-B probe extension (C12–C19) was mutation-audited the same way,
one constant flip per check, each run on a scratch copy with the nonzero
exit read from the printed `FAIL` line:

- C12 separation criterion: negate the parity predicate (`% 2 == 1` →
  `% 2 == 0`) → `FAIL C12-shared`.
- C13 alternation dodge: replace the odd-`g` letter `(4,3)` by the
  even-`g` `(4,2)` (breaking alternation) → `FAIL C13-h` (`h 8 != d 4`).
- C14 height ceiling: tighten the ceiling by one (`h > D` → `h > D - 1`)
  → `FAIL C14-ceiling` (the ceiling is attained — sharpness is what the
  mutation confirms).
- C15 counting kill: perturb the pinned macro carry `3500387` → `3500388`
  → `FAIL C15-digits`.
- C16 separator enemy: swap the half-macro to `AC` (making adjacent
  letters repeat across boundaries) → `FAIL C16-h` (`max h 8 != 4`).
- C17 middle band: lengthen the `C`-stage by one → `FAIL C17-endB`.
- C18 unified display: flip the weld sign (`c_L - (3^D - 2^N)` →
  `c_L + (3^D - 2^N)`) → `FAIL C18-weld`.
- C19 locality: scale the (RUN) identity (`3^d M_prev` → `2 · 3^d
  M_prev`) → `FAIL C19-run`.

The pre-audit checks C1–C4 keep their original teeth: every count in
`main()` is pinned against an independently recomputed expectation, and the
first failing check exits nonzero naming itself.
