---
name: spine_potential/L528_g2_prime_top_density_kill/routes/face_freeze_anchor_form/evidence
desc: |
  Machine evidence for the anchor-form route: exact-integer checks of
  the (x+1)-clock transfer identity, tameness as a value bound against
  the even-step bank, the anchor-coordinate slope form with its
  lossless boundary restriction, an independent re-implementation of
  the clearance recursion, the H2 hop inequality with antecedent-true
  witness counts, the joint NT/H2 witness stream, and the anchor-layer
  lift realizing its finite prefixes by honest orbit segments -- each
  with a mutation control.
tags: []
sources: []
created: 2026-07-29T12:20:00Z
updated: 2026-07-29T12:38:02Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/face_freeze_anchor_form/evidence

[[spine_potential/L528_g2_prime_top_density_kill/routes/face_freeze_anchor_form/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/face_freeze_anchor_form/evidence/main.py|main.py]]: two suites, no arguments, stdlib only, exact `int`/`Fraction`
arithmetic throughout — no floating point anywhere, so every reported equality
and inequality is exact.

***

**Suite A — the reformulation.** Nine checks over 14 seeds and 160 `T`-steps.

1. The odd-point/full-clock identification `3^{O(q_p)}/2^{q_p} = R_p/2^s` —
   1183 exact identities; mutation dropping the `2^s` offset is convicted.
2. `Tame_W` propagates forward through even steps — 3521 instances; the mutation
   claiming odd-step propagation is convicted.
3. L325(e)'s base time `s_0` shifts tameness by a `k`-independent constant —
   8806 identities, so the `exists W` cofinal predicate is `s_0`-independent.
4. The `(x+1)`-clock transfer identity — 2254 exact identities; the mutation
   moving the bank onto the odd steps is convicted.
5. `Tame_W(k) <=> x_k + 1 <= 2^W (n+1) Q_k` — 9016 exact equivalences; the
   mutation dropping the bank is convicted.
6. The anchor-coordinate form `3^{sum d} <= 2^{sum d + sum g + W}` against the
   raw form, with `O = sum d` and elapsed `= sum d + sum g` asserted inside —
   3520 equivalences; the `d`/`g` swap is convicted.
   6b. The lossless boundary restriction: every `W`-tame odd time pulls back
   to its run's anchor and every `W`-tame even time advances to the next
   anchor, same `W` — 3709 pullbacks and 3509 advances; **two** mutations are
   convicted (forward run propagation fails at 68 instances, even-retreat at
   25), so the direction of each transfer is load-bearing.
7. The clearance one-block recursion `Q_r = max(0, 3d' - 2g, Q_{r'} -
   2(d'+g))`, re-implemented independently of the route that states it — 492
   instances; the wrong-shift mutation is convicted.
8. `Q_r <= 5V` implies `3 d' - 2 g <= 5V` — 2460 block/`V` pairs of which
   **1947 have the antecedent true**, so the check cannot pass vacuously; the
   reverse implication is convicted.
9. A tame time with a large value forces bank growth `Q_k >= (x_k+1)/(2^W(n+1))`
   — 7334 tame times, of which 83 force `Q_k > 1`. This is the finite-prefix
   form of the L393(b) engine; the asymptotic step is proof-only and the script
   prints that warning.

**Suite B — the fence.** The stream `g_j = 1` for all `j`, `d_j = 2` except
`d_j = 1` at `j = 2^t`, over 400 blocks: NT holds for every `W <= 12` with
definite stabilisation indices `I(W) = 18, 24, 29, 39, ...`; H2 holds with
`V = 1` at all 358 tested blocks; the hop inequality holds at every hit. Two
mutations convict — all `d_j = 1` kills NT, all `d_j = 3` kills H2.

**Suite B, second layer — the anchor-layer lift.** The same stream's first 48
blocks are lifted to an honest orbit segment: block by block, all
`2^{gamma+delta'}` candidate refinements of the mantissa class are tested by
direct `v2` computation of the hop chain, and **exactly one survives at every
block** (the one-class claim is checked, not assumed), ending at one class mod
`2^139`; the witness mantissa `m_0` (139 bits) gives `x_0 = 4 m_0 - 1` whose
honest `T`-orbit realizes all 48 prescribed `(d, g)` blocks on the nose. The
mutation prescribing `d' = 0` — impossible, since the anchor-clearance route's
(D) proves `d' >= 1` — dies with zero survivors at its block.

**What the evidence does not do.** Finite prefixes cannot witness divergence,
cofinality, or convergence of an infinite reciprocal sum, and Suite B's stream
is a grammar object carrying no mantissa datum and satisfying no THEOREM U hop
constraint. No output here supports any asymptotic claim about orbits; Suite A
guards the identities the route's arguments run on, and Suite B fences a route.
