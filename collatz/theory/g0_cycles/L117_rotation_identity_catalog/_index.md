---
name: theory/g0_cycles/L117_rotation_identity_catalog
desc: |
  L117 (rotation identity catalog): the exact, word-universal
  identity system of a T-cycle traversal -- rotation action mod
  D = 2^n - 3^K with one-divisibility propagation, product identity,
  polynomial/resultant form, elementary-symmetric linear relation,
  and the two-sided margin link |3 Lambda - e_{K-1}/e_K| <=
  (e_{K-1}/e_K)^2/6 -- plus the re-aim: the linear-forms input is
  already m-independent, and the catalog is profile-blind. Proved;
  map: T.
tags: []
sources: []
id: L117
statement: |
  Let a T-cycle traversal (shortcut map T; period n, K >= 1 odd
  steps; integer cycle or the forced rational solution of any cyclic
  parity word) have odd elements y_1, ..., y_K in cyclic order, gaps
  g_j >= 1 (T-steps from odd position j to odd position j+1,
  cyclically; sum g_j = n), D := 2^n - 3^K, and rho^(j) := y_j D.
  (A) Identity catalog, exact: (R1) rotation action
  rho^(j+1) = (3 rho^(j) + D) / 2^{g_j}, whose mod-D form
  rho^(j+1) == 3 * 2^{-g_j} * rho^(j) (mod D) makes the rotation
  orbit a multiplicative <2,3>-orbit mod D and propagates the single
  divisibility D | rho^(j) from any one j to all; (R2) product
  identity prod_j (3 rho^(j) + D) = 2^n prod_j rho^(j); (R3)
  polynomial form 3^K P(-1/3) = 2^n P(0) for
  P(X) := prod_j (X - y_j); (R4) elementary-symmetric relation
  sum_{t=0}^{K-1} 3^t e_t(y) = D e_K(y); (R5) for solutions with all
  y_j > 0, the two-sided margin link p_1/3 - p_2/18 <= Lambda <=
  p_1/3 with p_1 = e_{K-1}/e_K = sum_j 1/y_j, p_2 = sum_j 1/y_j^2,
  Lambda := n ln 2 - K ln 3; hence
  |3 Lambda - e_{K-1}/e_K| <= (e_{K-1}/e_K)^2 / 6; (R6) scaling
  e_t(rho^(1), ..., rho^(K)) = D^t e_t(y). (R1)-(R4) and (R6) are
  sign-uniform (they hold verbatim on the negative-side cycles,
  where D < 0). (B) Re-aim of the uniform-cancellation approach: the
  linear-forms-in-logarithms input of the SdW/Hercher ceiling line
  is applied once, to the single form Lambda, whose input heights
  are m-independent ([SdW] Lemma 12's bound depends on K alone); the
  m-dependence of the ceiling sits entirely in the
  realizable-profile side. The catalog holds for the forced rational
  solution of every parity word, hence is profile-blind: no
  combination of (R1)-(R6) alone excludes tower profiles (explicit
  ascending-minima witness). Consequently the approach must
  constrain realizable profiles or supply an m-aware margin lower
  bound, not re-package the linear-forms application. The rotations
  y_1, ..., y_K are not algebraic conjugates over any number field
  (no Galois structure on the rotation orbit): the naive norm-form
  reading is closed; making the rotations conjugate in another
  structure (a functional equation) remains open. [map: T]
status: proved
tier: 1
depends_on:
  - L116
created: 2026-07-23T16:30:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L117_rotation_identity_catalog

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L117_rotation_identity_catalog/_proof|_proof]]: Proof of L117: the six identities (R1)-(R6) derived from the
circuit map alone, and the part-(B) re-aim argued from the
catalog's word-universality, the tower witness, and the printed
[SdW] Lemma 12 input.

[[theory/g0_cycles/L117_rotation_identity_catalog/evidence/_index|evidence/]]: Machine evidence for L117: the full identity catalog in exact
arithmetic on the trivial cycle, the three negative-side integer
T-cycles, hundreds of seeded random parity words on both sign
sides (with certified ln 2 / ln 3 enclosures for the margin link),
and the tower-shaped profile-blindness witness.

***

**Significance.** The catalog is the exact algebraic skeleton of the
rotation system that any cancellation-based cycle exclusion has to
work with. A T-cycle's K odd elements are dynamical rotations of one
another; the catalog records every identity that coupling induces --
the one-step affine action and its mod-D multiplicative form (R1),
the closed product (R2), its polynomial and coefficient avatars
(R3)-(R4), and the bridge (R5) between the top coefficient ratio of
P and the Baker/Rhin linear form Lambda = n ln 2 - K ln 3 that the
ceiling machinery of [[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|L116]]
estimates. Part (B) is the load-bearing negative that re-aims the
whole approach: since the linear-forms input is already applied once
with m-independent input heights, no re-packaging of that
application can remove the exponential-in-m character of the ceiling
family -- the m-dependence lives in the realizable-profile side
(the object L116 isolates), so progress must come from profile
constraints or an m-aware margin lower bound.

**Profile-blindness (sharp negative, load-bearing).** (R1)-(R4) and
(R6) hold for the forced rational solution of every cyclic parity
word -- they are word-universal identities. No combination of them
alone can exclude ascending-minima (tower) profiles: the evidence
exhibits tower-shaped words on which every identity holds while the
solution's odd elements ascend through eight orders of magnitude.
Any exclusion must therefore combine the catalog with integer-only
inputs -- the one propagating divisibility D | rho^(1) of (R1), the
2-adic run conditions of L116's anatomy, or positional structure of
rho. The blindness of the local layers to profiles, and the fact
that they couple only through the closure divisibility, is
established jointly by this claim, L5 (the Archimedean layer, the
real relaxation barrier of the cycle equation), and
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118]] (the
2-adic-positional layer).

**Absorption note (registry adjudication).** (R1)'s
divisibility-propagation leg is the cycle-rotation specialization of
the general orbit law the old valuations survey recorded as its F10
finding: writing the g-step composite as S^g(x) = (3^g x + C_g)/2^{V_g}
with C_{i+1} = 3 C_i + 2^{V_i}, a hit p | x recurs at lag g iff
p | C_g — the same affine recurrence, the same propagation through
invertibility of 2 mod the odd modulus, with (D, rho^(j)) replaced by
(p, C_g). That open-orbit form is a corollary of the standard
parity-vector formalism (the offsets C_g are the literature's
Syracuse random variables) and is presumed folklore; the finding's
remaining content — a lag-recurrence Markov model over
(C mod p, V mod ord_p(2)) checked against orbit data — was a
calibration test of the stochastic model, not corpus mathematics,
and is not refiled. This sentence is that finding's committed
disposition: absorbed here in its deterministic content, rejected as
a filing in its model remainder.

**Kinship, not dependency.** (R2) is the cycle product identity (L3,
the cycle algebra of the cycle equation) cleared of denominators,
and the rotated rho^(j) are the rotation values of the cycle
equation's affine calculus (L1/L2 territory); the proof here derives
everything from the circuit map directly, so the claim stands
self-contained. The catalog is a re-coordinatization: it has more
unknown integers (the e_t), not fewer, and excludes nothing by
itself. In particular it never re-enters the S-unit dead end (no
elimination of the unknown integer, no finitely-generated-group
frame): the y_j stay first-class unknowns sharing the single
denominator D, and the only new leverage is their coupling.

**Height bookkeeping (why no cancellation is exhibited).** The
coefficients e_t have log-height growing with K and with the profile
heights -- not m-independent. The ratio e_{K-1}/e_K is numerically
small (it is 3 Lambda to second order, by (R5)), but as a rational
number its height is as large as e_K: smallness of value is not
smallness of height. (R6) records the exact scaling between the
e_t of the rotations and of the odd elements; distinctness-based
spread bounds and the discriminant of P are contentless at current
floors (a relative spread of order 10^{-11}).

**How to verify.** [_proof.md](_proof.md) derives (R1)-(R6) from the
circuit map alone. `evidence/main.py` re-verifies the whole catalog
in exact arithmetic (integers and fractions; certified rational
enclosures of ln 2 and ln 3 for (R5), no floats): the trivial
positive cycle, the three negative-side integer T-cycles (sign
uniformity, D < 0), hundreds of seeded random parity words on both
sign sides, mod-D orbit and divisibility propagation on the integer
cycles, and the tower-shaped profile-blindness witness. Runtime is
seconds (`--quick` trims the random-word count).

**Standing.** Proved: every identity is re-derived in
[_proof.md](_proof.md) and machine-verified by the evidence. Holding
at tier 1: an independent fresh-context refutation review -- all
six identities re-derived by hand, degenerate all-odd words and
sign/zero coverage probed, 300/300 arbitrary tuples failing the
sign-uniform relations, and an extreme word at y ~ 4.3e-12 --
failed to refute the claim. Part (B)
rests additionally on one printed input -- [SdW] Lemma 12 (the
linear-forms bound whose input heights depend on K alone; SdW = the
Simons--de Weger ceiling lineage, as consumed by Hercher,
arXiv:2201.00406v3 = JIS 26 art. 23.3.5) -- consumed as printed, not
re-proved here. Within the catalog, (A) is a theorem of this page;
(B) is the argued consequence of (A), the profile-blindness witness,
and that printed input. The doors record the two residual algebraic
directions (functional equation: open; norm-form reading: closed)
and the joint-local profile question, since answered by
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118]]. No record
of that verification (revision, scope, verdict) is retained in this
repository; the tier rests on this card's assertion until a record is
filed under `evidence/verify/` or the tier is revised.

**Literature.** Part (B)'s one printed input is shelf-held:
[[library/simons_de_weger_2010_mcycles_bounds/_index|the linear-forms shelf's
Simons-de Weger card grounds Lemma 12, consumed as printed -- the
linear-forms bound whose input heights depend on K alone, the fact
the re-aim turns on]].

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim in the ladder-anatomy stratum: the exact algebraic skeleton of
the rotation system, and the load-bearing negative that kills the
uniform-cancellation route]].

## Roadmap

- [x] Part A proved: all six identities (R1)-(R6) re-derived in
  [_proof.md](_proof.md) from the circuit map alone,
  machine-verified in exact arithmetic on both sign sides.
- [x] Part B on record: the linear-forms input is m-independent and
  the catalog is profile-blind (tower witness), so the re-aim
  stands -- profile constraints or an m-aware margin bound, never a
  re-packaged linear-forms application.
- [x] Tier 1: an independent fresh-context refutation review
  survived.
- [x]
  [[research/g0_cycles/rotation_identity_catalog_l117/doors/norm_form_reading/_index|norm_form_reading]]
  walled (prose judgment);
  [[research/g0_cycles/rotation_identity_catalog_l117/doors/joint_local_profile_constraint/_index|joint_local_profile_constraint]]
  walled by L118.
- [ ]
  [[research/g0_cycles/rotation_identity_catalog_l117/doors/functional_equation/_index|functional_equation]]
  -- the one unexplored algebraic direction: a structure making the rotations
  conjugates of a single algebraic quantity.

**Next:**

1. Probe the functional-equation door: conjugacy in some structure
   would give resultants and norms genuine content beyond the
   product identity (R2)/(R3).
2. Combine the catalog with integer-only inputs -- the propagating
   divisibility D | rho^(j) of (R1), the 2-adic run conditions --
   per the layer map: any exclusion must consume the closure
   congruence.

## Research

Approaches and exploratory work concerning L117 are collected in
[[research/g0_cycles/rotation_identity_catalog_l117/_index|its research collection]].
