---
name: theory/g2_divergence/b1/L150_faces_only_pessimal_exponent
desc: |
  L150 (faces-only pessimal exponent): the faces-only
  predecessor-counting inventory (worst-case p = 2 parity forcing,
  2-of-3 sterility at kill-smallest placement, upper-face counting
  only) has a unique critical exponent theta*, certified in
  (407/1024, 51/128); M(21/32) < 0.5003 and M(27/64) < 1 -- no
  faces-only floor at any exponent above 51/128. Kill-smallest is
  the termwise-minimum placement, so the bracket is the
  any-placement floor. Proved; map: C.
tags: []
sources: []
id: L150
statement: |
  Charter map C on the positive integers: C(n) = n/2 for even n,
  C(n) = 3n + 1 for odd n; backward C-chains of odd values from a
  fertile root (3 not dividing the root). The FACES-ONLY INVENTORY
  is exactly the following predecessor-counting scheme and nothing
  more: (1) parity-forced shift menus with worst-case minimal shift
  p = 2 at every backward odd step (menu {2, 4, 6, ...}); (2) the
  2-of-3 sterility rule (one shift of each consecutive admissible
  triple killed) at worst-case placement, the smallest shift of
  each triple killed; (3) upper-face membership counting only: a
  depth-r word of total shift E certifies its predecessor <= x when
  2^(E - r*alpha) v_0 <= x, alpha = log2 3, v_0 the root. Its
  per-step Perron mass at counting dimension theta is
  M(theta) = 3^theta f(2^(-theta)) with
  f(z) = (z^4 + z^6)/(1 - z^6) (the kill-smallest placement's
  generating function). Then: (1) M is continuous and strictly
  decreasing on (0, infinity), so the critical exponent theta* with
  M(theta*) = 1 is unique; (2) certified sign change:
  M(407/1024) > 1 > M(51/128), hence
  theta* in (407/1024, 51/128) = (0.39746..., 0.39843...);
  (3) certified subcriticality at the question points:
  M(21/32) < 0.5003 (a factor-2 miss) and M(27/64) < 1;
  (4) whenever M(theta) < 1 the inventory certifies no counting
  floor at any exponent strictly above theta -- on the
  pessimal-consistent instance the certified count obeys the
  geometric-sum bound N(x) <= (x/v_0)^theta / (1 - M(theta)) --
  which with (2) bars every faces-only floor at exponents above
  51/128: 21/32-grade floors and the class-certified 27/64 are
  unreachable faces-only.
  Moreover f is the termwise MINIMUM of the three placements of the
  fence, so theta* is the pessimal -- kill-smallest, any-placement
  FLOOR -- critical exponent of the faces-only baseline. [map: C]
status: proved
tier: 0
depends_on: [L40]
created: 2026-07-23T21:20:00Z
updated: 2026-10-07T20:02:12Z
---

# theory/g2_divergence/b1/L150_faces_only_pessimal_exponent

[[theory/g2_divergence/b1/_index|..]]

[[theory/g2_divergence/b1/L150_faces_only_pessimal_exponent/_proof|_proof]]: Proof of L150 (faces-only pessimal exponent): backward odd-step
algebra and the realization lemma, the exact 2-of-3 sterility
phase rule, the three placements and termwise minimality of
kill-smallest, the per-step Perron mass, monotonicity and
uniqueness of theta*, the exact-bracket certificates, and the
geometric-sum barrier with its quantifier spelled out.

[[theory/g2_divergence/b1/L150_faces_only_pessimal_exponent/evidence/_index|evidence/]]: Machine evidence for L150: the four mass certificates by exact
rational brackets (q-th-power verified), the realization and
sterility-phase censuses to 10^6, the placement structure with
kill-smallest termwise minimality, supercritical certificates for
the two alternative placements, and the struck-recipe controls.

***

**Significance.** The certified zero point of the pessimal-pair
decomposition [faces-only baseline + placement value]: it prices exactly
what the crudest predecessor-counting technology -- parity forcing at the
worst-case menu, sterility at the worst-case placement, upper-face
membership only -- can ever certify, and thereby prices what every richer
technology adds. The bracket theta* in (407/1024, 51/128) sits far below
the class-certified ladder exponents
([[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52]]'s 27/64
is already certified unreachable faces-only by part (3)): the exact
value-add of the mod-3^k class systems built on
[[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|L40]] is
the sterile-PLACEMENT information the pessimal kill discards.

**The inventory fence is load-bearing.** The critical exponent is a
property OF THIS INVENTORY -- backward C-chains counted with the three
faces-only ingredients named in the statement -- and says nothing about
richer technologies. The fence is what makes the claim a precise
inventory-pricing theorem rather than a vague "elementary methods cap
out" slogan. The 2-of-3 sterility rule is the elementary consequence of
the mod-9 fertility window of
[[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|L40]]
(Lemma D territory): of any three consecutive admissible shifts, exactly
one produces a sterile (divisible-by-3) predecessor. The parity forcing
consumed here is only the worst-case assumption that each step's
admissible shifts form the menu {2, 4, 6, ...} -- the realization lemma
in [_proof.md](_proof.md) proves the true per-step menus have least
element 1 or 2 and spacing 2, of which the p = 2 menu is the worst case.
(The size law packaging this forcing lives at L105, this area; the
refuted real-W Cap-2 face of that claim is nowhere consumed here.)

**Standing honesty: the correction that was itself corrected.** This
claim's history carries a full correction-of-the-correction, recorded
here so no reader re-walks it. An intermediate correction asserted the
displayed f = (z^4 + z^6)/(1 - z^6) was the placement most FAVORABLE to
the counter (reading the triples as {4, 6, 8}, {10, 12, 14}, ...), and
proposed relabeling the bracket as a ceiling with a
f_min = (z^6 + z^8)/(1 - z^6) successor recipe for the "true" pessimal
floor. That correction was itself REFUTED with exact certificates and
the ORIGINAL
reading restored: the start-4 triple grouping has no map realization
(every fertile odd value has least admissible shift 1 or 2 -- the
realization lemma); under the fence's own p = 2 menu the three 2-of-3
placements are kill-{2, 8, ...}, kill-{4, 10, ...}, kill-{6, 12, ...};
the displayed f is the kill-smallest placement and the termwise MINIMUM
of the three; and the other two placements are supercritical at all
three question points (exact lower bounds in `evidence/main.py`, e.g.
M_2(51/128) > 1.46 and M_3(51/128) > 1.73). The f_min successor recipe
is STRUCK for cause: it kills both 2 and 4 in the first triple, which is
not a 2-of-3 placement of this fence. The
[[research/g2_divergence/b1/faces_only_pessimal_exponent_l150/doors/_index|doors/]]
folder walls the relabel approach with the full argument.

**How to verify.** [_proof.md](_proof.md) is the complete self-contained
argument: the fence, the derivation of f and M, monotonicity and
uniqueness, the exact-bracket certificate method, the geometric-sum
barrier with its quantifier spelled out, and the realization lemma.
`evidence/main.py` re-certifies all four mass inequalities by exact
rational brackets (decimal seeds propose, exact q-th powering decides;
no floating point in any decided inequality), certifies the
supercriticality of the two alternative placements, checks the
kill-smallest termwise minimality, runs the realization census, and
confirms the struck recipe is not a placement of the fence.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L150 as the ladder-endgame pricing theorem: the faces-only pessimal
exponent bracket behind the L161/L173 fence claims]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md); machine evidence green in quick and full modes.
A sharpening once claimed to locate the TRUE pessimal
exponent of the richer placement-aware inventory; it is L161 in this
area, refuted as stated under this page's restored reading, and its
surviving certificate layer is repackaged as the canonical successor
fence L173 (proved, tier 0).

The claim is recorded by its author (tier 0). This card describes a
fresh-context refutation review -- the filed statement matched
clause-for-clause to the restored row of record (fence ingredients with the
realization lemma, f as the termwise minimum of the three placements, the
bracket, the two NOs via the pessimal-instance route with the
quantifier-subtlety closure of the promotion record (not retained here), the
any-placement floor as a proved lemma), everything re-derived hostilely (Lemmas
1-3, the mass algebra, monotonicity, the q-th-powering bracket method, the
Chernoff geometric-sum barrier, the pointwise-domination floor), the walled
placement_relabel door checked against the record in every particular (all three
refutation bricks, the f_min malformation, the correction-of-the-correction told
honestly), both evidence modes green with position-sensitive mutation teeth, and
four original attacks (independent certification of all eleven mass facts with a
different-architecture bracket engine; theta* independently tightened to width
2^-13 strictly inside the claimed bracket; a geometric-sum stress test by
exhaustive word enumeration at x = 2^30; a realization and phase census deeper
than the filed evidence, including an off-parity-shift refutation scan) -- that
failed to refute the claim. The review's independent bracket engine and census
are retained verbatim under
[[theory/g2_divergence/b1/L150_faces_only_pessimal_exponent/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade; no record of the review (subject
revision, paths read, verdict, grade) is retained, so it confers no tier.

## Roadmap

Nothing mathematical is open: the inventory-pricing theorem, the walling of
its one approach door
([[research/g2_divergence/b1/faces_only_pessimal_exponent_l150/doors/placement_relabel/_index|placement_relabel]],
three independent refutation bricks), and the described scrutiny are folded
into the standing prose; the successor claims are
[[theory/g2_divergence/b1/L161_true_pessimal_exponent/_index|L161]] and
[[theory/g2_divergence/b1/L173_canonical_pessimal_fence/_index|L173]]. Open:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The review
  described in Standing has none; its retained harness is a leg, not a
  report.

## Research

Approaches and exploratory work concerning L150 are collected in
[[research/g2_divergence/b1/faces_only_pessimal_exponent_l150/_index|its research collection]].
