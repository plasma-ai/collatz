---
name: theory/wall/chains/L234_wall_datum_point
desc: |
  L234 (the wall datum is a point): for the family M_{q,c},
  p_{q,c} := -c/q is a point of Z_2 presented by four faces
  (displacement, ray accumulation, closed-chain cocycle
  evaluation, sigma-ray attractor), with the coordinate identity
  |x - p_{q,c}|_2 = |qx + c|_2 -- distance to the pole is the
  next letter -- and the corollary point = channel: R(w) =
  q^{r-1} P_w(1/q). Selector adjudication: blind, port depth
  zero; sigma-variant confirmed, sign-consuming not established.
  Proved; map: charter family.
tags: []
sources: []
id: L234
statement: |
  CONVENTIONS (fixed for the whole statement). Work in the family
  M_{q,c}, q odd >= 3, sign c in {+1, -1}: on odd x the block step
  is x -> (q x + c)/2^{e_{q,c}(x)} with e_{q,c}(x) = v_2(q x + c)
  >= 1 (full extraction; (3, +1) is the Syracuse block map, and
  interleaving the halvings gives the charter form C -- the shared
  tools package fixes both). Letters are the exponents e_j along
  an orbit; along a forward segment y_0 -> ... -> y_r with word
  w = (e_0, ..., e_{r-1}) write E = e_0 + ... + e_{r-1} and S_i =
  e_0 + ... + e_{r-2-i} (S_{r-1} = 0, an empty sum). The additive
  sign datum of M_{q,c} is the coupled value -c/q (L146). THEN:
  (D) THE POINT. p_{q,c} := -c/q is a point of Z_2 (q is a 2-adic
  unit). The same rational is a 3-adic pole at q = 3; that 3-adic
  face is charted elsewhere and is NOT claimed here. Instances:
  p_{3,+1} = -1/3, p_{3,-1} = +1/3, p_{5,+-1} = -+1/5, pairwise
  distinct in Z_2. (COORD) COORDINATE IDENTITY. For every x in
  Z_2 and every (q, c): v_2(x - p_{q,c}) = v_2(q x + c); on odd x
  the right side is the next letter -- DISTANCE TO THE POLE IS
  THE NEXT LETTER. Shell: S_q := {odd x : v_2(q x + 1) = 1} is
  the 1/2-sphere of p_{q,+1}; at q = 3, S_3 = the odd points of
  3 + 4 Z_2. Pole separation: |p_{q,+1} - p_{q,-1}|_2 = |2/q|_2 =
  1/2, so the 1/2-shell of either pole lies inside the 1/4-ball
  of the other; on S_q this forces the letter flip e_{q,+1} = 1
  vs e_{q,-1} >= 2 with no dynamics. The climb anchors x =
  2^t (2w + 1) - 1, t >= 2, all lie on S_3. (F1-F4) FOUR FACES,
  stated at (3, +1) (p = -1/3), each transporting to the twin by
  (TWIN): F1 (displacement) -- the odd backward step u =
  (z - c)/q satisfies u - z/q = -c/q: each odd preimage is
  displaced from the scaled parent by exactly the point. F2 (ray
  accumulation) -- pointwise, v_2(3u + 1) >= j iff u == -1/3
  (mod 2^j); hence, by L29(iv), the odd terms of a positive orbit
  accumulate 2-adically at the point iff their letters are
  unbounded (iff 0 lies in the omega-limit set). F3 (closed-chain cocycle evaluation; scoped to closed
  chains) -- on a closed chain (y_r = y_0) the cocycle numerator
  is the word polynomial evaluated at the point: (2^E - q^r) y_0
  = c R(w). F4 (sigma-ray attractor) -- sigma(x) = 4x + 1
  satisfies sigma^N(x) + 1/3 = 4^N (x + 1/3), i.e.
  v_2(sigma^N(x) + 1/3) = 2N + v_2(x + 1/3): every sigma-ray
  converges 2-adically to -1/3 at exact rate 4^{-N}. (CHAN)
  POINT = CHANNEL. Along any forward segment of M_{q,c}:
  q^r y_0 = 2^E y_r - c R(w) with R(w) = sum_{i=0}^{r-1} q^i
  2^{S_i}, and R(w) factors through evaluation at the point's
  magnitude: R(w) = q^{r-1} P_w(1/q) where P_w(X) = sum_i 2^{S_i}
  X^{r-1-i}; alternating-sign conventions of the same identity
  correspond to X -> -X. At q = 3, R(w) = rho, the sign-free
  margin integer of the INTO-1 theory. (CONS) CONSUMPTION. A
  statement schema consumes the datum iff its truth value flips
  under the swap M_{q,c} <-> M_{q,-c} with the point held fixed.
  An ARGUMENT consumes the datum iff some conclusion it draws
  about integral orbits changes under the anchor swap p_{q,c} ->
  p_{q,-c} while every sign-blind input it reads (word/letter
  grammar, class labels, magnitudes) is held fixed rather than
  regenerated. The swap's domain is the ANCHORING POLE-CHOICE at
  a fixed acting map: swapping the acting map's own c is
  incoherent for letter-reading arguments, because the letter
  field derives from the datum -- swapping the pole regenerates
  the letters, and the regenerated system transports covariantly.
  (ADJ) SELECTOR ADJUDICATION. On S_q the two-sided order flip
  [every +1 step ascends] and [every -1 step descends] holds iff
  q < 4; it factors exactly as [c-free letter geometry from pole
  separation] AND [the order arithmetic q < 4, with e = 2 ascent
  witnesses at every q >= 5] AND [definitional pole ownership:
  which sign owns e = 1 says only which pole centers the shell].
  Both legs are derivable at port depth zero (shell congruences
  plus the single comparison q vs 4; no dynamics), and the
  first-exit comparison is reproducible blind from the letter
  field plus the sign-blind per-letter order law (letter-1 steps
  ascend under both signs for x >= 3; letter->=2 steps descend
  under both at q = 3 for x > 1). The flip survives at exactly
  the two point-fixed anchorings, as mirror images swapped by the
  twin involution, and dies at both non-point anchorings. Hence:
  the selector is BLIND -- sigma-variant CONFIRMED (a point-fixed
  cross-map truth-flip exists), sign-consuming NOT ESTABLISHED
  (the exhibit is a faithful reader of the point's location,
  priced by [q < 4] smallness plus definitional pole ownership).
  (PROD) ANCHOR-PRODUCT LAW (second exhibit, same verdict). On
  INTO-a chains (a = +-1, chains ending at the fixed value a)
  every inventory/attainment datum reads only the product s =
  c a: q^r v_0 = a 2^E - c rho; the class is attained iff
  -s (q - 2)^{-1} lies in the subgroup <2> mod q^r; and (c, a) ~
  (-c, -a) is chain-bijective. Sigma-variant confirmed; not
  sign-consuming alone. (TWIN) TWIN TRANSPORT. iota(x) = -x
  conjugates the odd steps, -T_{q,c}(-x) = T_{q,-c}(x), and
  carries p_{q,c} to p_{q,-c} = -p_{q,c}; all four faces
  transport, so the content is LOCALIZATION -- sign lives at a
  named point, and every identity knows which point. FENCES: the
  3-adic pole face is not claimed here; F3 enters only in its
  closed-chain form; no Archimedean/canonical-coordinate claim is
  made; nothing here establishes sign consumption -- the
  pole-choice-at-fixed-integers face is open (doors) [map:
  charter family M_{q,c}, full extraction, both signs]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T21:25:00Z
updated: 2026-10-07T21:51:49Z
---

# theory/wall/chains/L234_wall_datum_point

[[theory/wall/chains/_index|..]]

[[theory/wall/chains/L234_wall_datum_point/_proof|_proof]]: Proof of L234: the point mint; the coordinate lemmas (distance
to the pole is the next letter, shell, pole separation forcing
the letter flip, anchors); the four faces; the tower identity
with the point = channel evaluation and the alternating-sign
bridge; the calibration closed forms; the K1-K4 adjudication
(selector blind, port depth zero, blind exit reconstruction)
with the anchor-product second exhibit; twin transport; and the
exact statement of what is not proved.

[[theory/wall/chains/L234_wall_datum_point/evidence/_index|evidence/]]: Machine evidence for L234: the coordinate identity at precision
2^200, the sigma-ray closed form and exact rate, pole separation
and the forced letter flip, the full selector truth table with
q >= 5 witnesses, the anchoring census, the port-depth-zero
legs, the blind first-exit reconstruction, the ord/sigma-phase
calibration, the twin involution, the anchors-on-the-shell law,
the tower identity with point = channel evaluation, and the
closed-chain specialization.

***

**Significance.** The additive sign datum of the family M_{q,c} — the coupled
value -c/q whose three presentations are equated by L146 — is minted here in its
geometric form: a POINT of Z_2. The four faces (displacement, ray accumulation,
closed-chain cocycle evaluation, sigma-ray attractor) all present the same
point, and the coordinate identity |x - p_{q,c}|_2 = |qx + c|_2 makes the
point a chart: the 2-adic distance from any odd integer to the pole IS its next
letter. The corollary "point = channel" closes a naming question: the channel
integer R(w) — the one integer that anchored attainment arithmetic reads — is
the word polynomial evaluated at the point's magnitude, so "a consuming
mechanism must be built on the channel" and "a consuming mechanism must read the
point" are the same statement in two charts. The adjudication half prices the
sharpest known sign-flip exhibit: the first-letter/order flip on the fixed shell
is a faithful READER of the point's location, not a consumer of the pole choice
— the residual open face is exact and lives on this claim's door.

**Conventions.** The family M_{q,c} acts on odd integers by the block step x ->
(qx + c)/2^{v_2(qx+c)} (full extraction); (3, +1) is the Syracuse block map, (3,
-1) its 3n - 1 twin, and the charter form C interleaves the halvings — the
shared `tools` package fixes all of them (`syr_step` with parameters (q, c)).
Letters are the extraction exponents; words are ORBIT-ordered (e_0 applies to
y_0). The shell S_q and the anchors are 2-adic sets; congruences mod 2^j are
checked as exact integer statements. The upstream datum equality (the three
presentations P1/P2/P3 of -c/q) is
[[theory/wall/sign_datum/L146_additive_sign_datum/_index|L146's]]; the omega-limit
context of face F2 is
[[theory/wall/foundations/L29_divergence_dichotomy/_index|L29 (iv)'s]]; the tower
identity that face F3 specializes is part of this page's own corollary (CHAN),
proved in [_proof.md](_proof.md). At q = 3 the channel integer R(w) coincides
with rho, the sign-free margin integer of the INTO-1 chain theory (as in L212's
chain frame).

**Scope.** Everything 2-adic; the 3-adic pole face of the same rational (at q =
3 the denominator collapses 3-adically) is charted elsewhere and no 3-adic claim
is made here. F3 is scoped to closed chains — the open-chain content is exactly
(CHAN), no more. The adjudication (ADJ)/(PROD) prices the two known exhibits; it
does not assert that NO sign-consuming argument exists — that question is the
open door. The calibration face (the first-cell law l = ord_{2^j}(3) and the
sigma-phase closed form) reads the cell geography that L50 records in point
coordinates; it adds a reading, not a new claim on that data. The first-cell
law's depths ord_{2^j}(3) = 1, 2, 2, 4, 8, 16 are L50's clause (3), proved
there for every j; the deviation cells they are matched against are L50's
clause (2), which stands in the open part of its statement, not proved in
this tree.

**How to verify.** Re-run [evidence/main.py](evidence/main.py): twelve
exact-arithmetic checks — the coordinate identity on a 2-adic grid to precision
2^200, the sigma-ray closed form and exact rate, pole separation and the forced
letter flip, the full selector truth table over q in {3, 5, 7, 9, 11, 13} with
ascent witnesses at every q >= 5, the four-anchoring census, the port-depth-zero
legs, the blind first-exit reconstruction against the dynamics, the
ord/sigma-phase calibration, the twin involution and instance distinctness, the
anchors-on-the-shell law, the tower identity and point = channel evaluation at q
in {3, 5, 9} both signs, and the closed-chain specialization on the three small
cycles. Every load-bearing identity in the statement is recomputed, never
pinned. The proof is on [_proof.md](_proof.md).

**Area frame.** [[theory/wall/_index|The wall chapter frames the wall-datum point as
the wr2 family's coordinate mint: the pole -c/q whose 2-adic chart the known
letter-reading exhibits are adjudicated against]].

**Standing.** Proved (see [_proof.md](_proof.md)); recorded by its author, tier
0\. Machine evidence green in quick and full modes. The claim is an assembly
with owned legs: the datum equality is L146's, the omega-limit context is L29's,
and the cell geography read by the calibration is L50's, whose order arithmetic
(clause (3)) is proved there and whose deviation cells (clause (2)) are open —
what is proved here is the point mint, the coordinate lemmas, the four-face
assembly, the point = channel corollary, and the adjudication verdicts. What is
NOT established anywhere in this claim: a sign-CONSUMING argument in the sense
of (CONS). Both known exhibits (the shell flip and the anchor-product law) are
sigma-variant and adjudicated blind; the exact residual — pole-choice
consumption at fixed integers — is recorded as this claim's open door. On
2026-10-07 the statement's F2 dynamical clause was corrected from "the odd terms
of a divergent orbit accumulate 2-adically exactly at the point" to L29 (iv)'s
equivalence: the odd terms of a positive orbit accumulate at the point iff their
letters are unbounded (iff 0 lies in the omega-limit set), L29 (iv) asserting no
accumulation for divergent orbits. On 2026-10-07 the proof's F2 paragraph was
repaired to match: it had claimed that a divergent orbit's odd-term omega-limit
set consists of points of unbounded letter and accumulates exactly at -1/3,
which L29 (iv) does not give.

## Roadmap

- [x] Proved ([_proof.md](_proof.md)): the point mint, the coordinate lemmas,
  the four-face assembly, the point = channel corollary, and the adjudication
  verdicts; machine evidence green in both modes, every load-bearing identity
  recomputed.

- [x] Both known exhibits (shell flip, anchor-product law) are adjudicated:
  sigma-variant confirmed, sign-consuming not established, port depth zero.

- [ ] Pole-choice consumption at fixed integers — the exact residual of the
  sign-consumption program —
  [[research/wall/chains/wall_datum_point_l234/doors/pole_choice_consumption/_index|pole_choice_consumption]].

- [ ] Tier 0 — author-recorded; independent fresh-context adversarial
  verification is what a tier-1 assertion would need.

- [ ] No kernel surface — tier-gated: the corpus law (`docs/anatomy.md`) sends a
  claim to the kernel only after it has earned its tier, and this claim stands
  at tier 0, so no Lean declaration may be minted for it yet. The gate is the
  verification above, not the content — though a rendering would also need a
  2-adic vocabulary layer (Z_2, valuations) beyond the corpus's present
  integer-arithmetic kernel surfaces.

**Next:**

1. Push the consumption door: produce an integral-orbit conclusion that changes
   under the anchor swap without regenerating the letter field — or a no-go
   showing every letter-reading argument is a faithful reader of the point.
2. Obtain the independent fresh-context verification the tier
   ladder requires; the twelve exact-arithmetic legs replay directly.

## Research

Approaches and exploratory work concerning L234 are collected in
[[research/wall/chains/wall_datum_point_l234/_index|its research collection]].
