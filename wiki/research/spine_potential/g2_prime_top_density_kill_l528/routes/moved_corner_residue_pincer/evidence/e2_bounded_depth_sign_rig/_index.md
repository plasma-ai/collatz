---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/evidence/e2_bounded_depth_sign_rig
desc: |
  The bounded-depth SIGN-RIG leg: the E(V) equivalence proof record
  (realizer iff Z_j = G_j 2^{-rho_j} bounded i.o. iff bounded on a
  tail, with the forced valuation identity and fixed-depth limit) and
  the exhaustive CA/CB separator search through 18 macros -- 262,144
  terminal codes, 1,048,572 letter prefixes, exact A1/(U+)/CLOSURE
  arithmetic, +M mutation rejected at every node, realizer floors 152
  and 158 bits pinned.
tags: []
sources: []
created: 2026-07-31T03:35:00Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/evidence/e2_bounded_depth_sign_rig

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/evidence/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/evidence/e2_bounded_depth_sign_rig/E_V_proof|E_V_proof]]: Candidate proof, awaiting adversarial audit: for a globally
depth-bounded plus-lane word with convergent ledger, a
positive-integer realizer is equivalent to bounded returns of the
normalized quantity G_j 2^{-rho_j} at infinitely many prefixes —
the E(V) equivalence grounding the SIGN-RIG leg's separator
frontier.

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/evidence/e2_bounded_depth_sign_rig/FORMULATION|FORMULATION]]: The bounded-depth SIGN-RIG leg's formulation, fixed before
execution: the gate falsifier separating A1's exact top-boundary
event from the inherited bare-existential reading, the normalized
bounded-depth event E_V(B) whose bounded returns are equivalent to
a positive-integer realizer (per E_V_proof.md), and the exhaustive
CA/CB separator search through all binary codes of length <= 18.
Exact integer/Fraction arithmetic.

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/evidence/e2_bounded_depth_sign_rig/gate_separator.py|gate_separator.py]]: ...

***

Contents: `E_V_proof.md` (the bounded-depth equivalence, candidate
proof: on a convergent-ledger NT word with depths `<= V`, one positive
integer realizes the word iff `Z_j = G_j 2^{-rho_j}` is bounded at
infinitely many prefixes iff bounded on a tail; the forced identities
`v_2(q_j n + c_j + M_j) - N_j = delta_j` and
`Z_j -> 2^{-delta}(n + Gamma_inf) > 0` along a fixed depth; plus the
exact separator affine survivor normal form), `FORMULATION.md` (pins
and falsification conditions, fixed before the run),
`gate_separator.py` (the exhaustive horizon-18 driver; exit 0 =
green), `assets/results.json` (the exact frontier: smallest terminal
cylinder minimum 152 bits, next-C-tied floor 158 bits, smallest
terminal `Z` fraction). Scope: the finite frontier is a realizer-free
initial range, never an asymptotic bound — horizon minimizers are
inconsistent across horizons; the exact open obligation is
`Z_j -> infinity` for every adaptive code.

`gate_separator.py` is an archived research probe with no standalone `main.py` or
`# evidence: entry` declaration and is not invoked by the parent
`evidence/main.py` or `collatz evidence`.
