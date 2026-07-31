---
name: spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity
desc: |
  Reformulation-quarry lead, direction weaker-but-informative: the
  enemy orbit as a Borel-matrix path on the non-abelian S-arithmetic
  space PGL2(Z[1/6])\PGL2(R x Q2 x Q3); the unipotent coordinate
  b_k = rho_k/3^{a_k} survives as the +1's own coordinate, and
  integrality is finite-place smallness. The face's three defining
  properties transport to the hypotheses of positive-entropy measure
  classification; the priced bridge is two gap theorems (G1 entropy
  transport; G2 classification). Tier 0.
tags: []
sources: []
status: open
created: 2026-07-30T19:29:52Z
updated: 2026-07-30T19:29:52Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity

[[spine_potential/L528_g2_prime_top_density_kill/leads/_index|..]]

***

**Reformulation-quarry lead, tier 0 (author-recorded).** Direction:
**weaker-but-informative** until gap theorem G2 exists — a proved
instance kills the empirically-positive-entropy subface of L528's
successor face (and the same subface of L529); it does not touch
zero-entropy or non-recurrent enemies. The bridge obligation is priced
below and is the lead's standing obligation, never an assumption.

## The boarding

The orbit-affine presentation
([[wall/sign_datum/L146_additive_sign_datum/_index|L146]] P3,
tier 1, read live) writes the enemy after `k` steps as
`x_k = (3^{a_k}x_0 + ρ_k)/2^{e_k}`, i.e. the Borel matrix
`g_k = [[3^{a_k}/2^{e_k}, ρ_k/2^{e_k}], [0, 1]]` applied to `x_0`. Read
`g_k` as a point-path on the S-arithmetic homogeneous space

    X = PGL2(Z[1/6]) \ PGL2(R) x PGL2(Q_2) x PGL2(Q_3)

(equivalently, work at `S = {∞, 2}` with the 3-part acting as a Hecke
correspondence). The receiver is NON-ABELIAN: the wall's categorical
erasure (L66(4)) quantifies over abelian-algebraic compactifications and
does not reach it. On `X` the diagonal part of `g_k` is the free
multiplicative sequence — all an abelian receiver keeps — but the
unipotent coordinate `b_k = ρ_k/3^{a_k}` survives as an honest second
coordinate: it converges in `R` (to the divergence shadow minus `x_0`;
convergence is
[[spine_potential/L683_garcia_tal_floor/_index|L683]] tier 1 through
[[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_residual/_index|post_floor_residual]]'s
equivalence) AND converges in `Q_2` (increments have
`|2^{e_t}|_2 → 0`), while diverging in `Q_3`. And the orbit's
integrality means the vector `(x_k, 1)` in the moving lattice has local
norms `≤ 1` at BOTH finite places — integrality is finite-place
smallness, a statement the space sees natively.

## The transport pattern

The three hypotheses of the positive-entropy classification family
(Lindenstrauss-type: positive entropy of ergodic components +
second-place recurrence implies homogeneous; with escape-of-mass costs
entropy in exactly these rank-one S-arithmetic quotients) transport to
the three DEFINING properties of the successor-face enemy of
[[spine_potential/L528_g2_prime_top_density_kill/routes/band_coordinate_end_to_end_map/_index|band_coordinate_end_to_end_map]]:

1. positive word entropy → positive fiber entropy of the empirical
   measures (GAP G1 below);
2. bounded-depth pd recurrence → quantitative non-divergence in the
   `Q_2` cusp direction — the pd cone `3d_k ≥ 3d_{k+t} − 2t` IS a
   recurrence statement (returning to a fixed compact set of 2-adic
   depth `≤ V`);
3. divergence → a DRIFT obstruction: any empirical limit of the enemy
   has mean odd-density `≥ 1/log₂3 = 0.6309… > 1/2`, while the Haar
   branch of every classification has balanced drift `1/2`.

If the transported limit object falls under a classification "positive
entropy + recurrence implies homogeneous (Haar or closed-orbit)", the
enemy is squeezed: Haar is excluded by drift, closed-orbit by
divergence (bounded integer orbits are periodic), zero entropy by the
face hypothesis. The kill would be exactly face-shaped: no divergent
orbit with empirically positive word entropy. This face was formerly
described as the foreign half of a cap-law bisection; the corrected cap on
[[spine_potential/L528_g2_prime_top_density_kill/leads/height_complexity_collision/_index|height_complexity_collision]]
only localizes transfer firing to finitely many indices and supplies no
categorical wall. The homogeneous-dynamics route is therefore independently
aimed at the positive-entropy face, not a consequence of CAP.

**The escape-shaped crude version is wrong, and the kill records why.**
"Divergence = escape of mass, apply escape-of-mass-costs-entropy" fails:
the short vectors of the moving lattice `g_k·Z[1/6]²` show the S-unit
approximation quality of the shadow governs cusp excursions and the
enemy path does NOT escape in the lattice frame — divergence is rotated
into the S-unit scaling and the path stays in (or returns to) the thick
part. What survives is the opposite reading: the enemy is a RECURRENT
positive-entropy path with non-Haar drift — the hypothesis set of
arithmetic quantum unique ergodicity, not the escape-shaped one.

## The priced bridge (the reformulation contract)

- **G1 (entropy transport; the first sub-problem).** A theorem taking
  one divergent orbit with positive empirical word entropy to a limit
  measure on (shift × X) with positive fiber entropy and the recurrence
  property — empirical measures of one orbit path, not an invariant
  measure given in advance. First step, cheap and exact: compute the
  empirical two-sided cylinder statistics and the finite-place return
  frequencies of long exact orbit prefixes against the transported
  hypothesis pattern (a numerical kill-or-confirm of the pattern, never
  of the theorem).
- **G2 (classification; the priced obligation).** A measure
  classification for the 3-Hecke-translated diagonal action on `X` at
  the hypothesis set G1 delivers. This is designed mathematics: no
  effective or path-empirical version is in the published record at
  this hypothesis set; the direction stays weaker-but-informative until
  it exists.

## Lens

Sign-site: the `+1` enters as the unipotent coordinate
`b_k = ρ_k/3^{a_k}` (L146 P3's additive channel verbatim), and a second
time as integrality — the finite-place norms of `(x_k, 1)`, i.e. the
cleared `3x+1` step. An abelian receiver quotients `b` away; this
receiver holds it. Twin: divergence-only — cycles land in the allowed
closed-orbit branch, no false transport; and the `5x+1` covariance
check passes structurally: there divergence needs only density
`≥ 1/log₂5 ≈ 0.43 < 1/2`, so the drift observable cannot separate Haar
— the mechanism is (2,3)-specific through exactly `3 < 4`. The
conjugation test passes: cocycle-level quantities are `c`-blind for
`3n+c` cousins; the `c`-reading lives in the lattice (which points are
integral), which is where this lead reads it. Ghost: the L34 ghost
cannot board — no arithmetic positions, no lattice vector, no cocycle
identity; the boarding pass is exact integrality at both finite
places. Creature: bounded integer orbits are periodic, hence
zero-entropy — positive-entropy-hypothesis instruments are
creature-immune as a class; the 27-cycle creature lands in the
closed-orbit branch, correctly not excluded.

## In-tree kin

[[spine_potential/L528_g2_prime_top_density_kill/routes/omega_core_reformulation/_index|omega_core_reformulation]]
reformulates on `Z_2` omega-limit sets (direction stronger, abelian
receiver);
[[spine_potential/L528_g2_prime_top_density_kill/leads/g2p_rig/_index|g2p_rig]]
is the rigidity dress of the divergence dichotomy on the orbit side.
This lead differs from both: the receiver is non-abelian and the `+1`
is a coordinate, not a perturbation.

## What would sharpen this

G1's cheap exact probe (one bounded session); then G1 as statement
work; G2 is the long obligation. A proved G1 alone already upgrades the
direction from quarry to instrument-candidate on the face's Arm R.
