---
name: theory/g2_divergence/b1/L173_canonical_pessimal_fence
desc: |
  L173 (canonical pessimal fence): the four-leg canonical-fence
  packaging of the pessimal faces-only inventory -- placement-minimum
  mechanism over the full placement inventory; the any-placement
  FLOOR crossing certified in (407/1024, 51/128); channel arithmetic
  149/256 minus the floor bracket = (47/256, 189/1024); and the
  (293/1024, 147/512) crossing of (z^6+z^8)/(1-z^6) fenced as a fact
  about an UNREALIZED sub-inventory. Successor packaging of L161's
  surviving certificate layer.
tags: []
sources: []
id: L173
statement: |
  Charter map C on the positive integers: C(n) = n/2 for even n,
  C(n) = 3n + 1 for odd n; backward C-chains of odd values from a
  fertile root (3 not dividing the root). FENCE: the canonical
  faces-only inventory -- worst-case p = 2 parity forcing with
  admissible per-step shifts {2, 4, 6, ...}, the 2-of-3 sterility
  rule applied to the consecutive triples {2,4,6}, {8,10,12}, ...
  (kill one shift per triple, placement function P unrestricted),
  upper-face membership counting; per-step mass
  M_P(theta) = 3^theta f_P(z), z = 2^(-theta), f_P the survivor
  generating function. (1) [placement minimum] kill-smallest is the
  termwise per-triple minimum of f_P over the FULL placement
  inventory (grouping-agnostic mechanism), giving the canonical
  floor f(z) = (z^4 + z^6)/(1 - z^6); (2) [floor bracket] the
  canonical pessimal -- any-placement FLOOR -- critical exponent is
  certified in (407/1024, 51/128), with
  M(407/1024) > 1.00233473 > 1 > 0.99924336 > M(51/128);
  (3) [channel arithmetic] with theta_3 = 149/256:
  149/256 - 51/128 = 47/256 and 149/256 - 407/1024 = 189/1024, so
  the genuine-k3 margin over the faces-only pessimal FLOOR is
  (47/256, 189/1024); (4) [fenced sub-inventory crossing] the
  crossing of M(theta) = 3^theta g(2^(-theta)) for
  g(z) = (z^6 + z^8)/(1 - z^6) is certified in (293/1024, 147/512),
  and this is a fact about an UNREALIZED sub-inventory: every
  canonical placement's series dominates (z^4 + z^6)/(1 - z^6),
  per-period gap z^4 (1 - z^4)/(1 - z^6) > 0, and z^6 + z^8 is not
  a fence placement. [map: C]
status: proved
tier: 0
depends_on: [L40, L148, L150]
created: 2026-07-23T21:55:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/b1/L173_canonical_pessimal_fence

[[theory/g2_divergence/b1/_index|..]]

[[theory/g2_divergence/b1/L173_canonical_pessimal_fence/_proof|_proof]]: Thin assembly proof of the four legs: the grouping-agnostic
placement-minimum mechanism applied to the canonical fence, the
certified floor endpoints (exact rational brackets), the two exact
channel identities, and the sub-inventory gap identity fencing the
(293/1024, 147/512) crossing as unrealized.

[[theory/g2_divergence/b1/L173_canonical_pessimal_fence/evidence/_index|evidence/]]: Thin machine evidence for L173: re-certifies the four legs'
certified endpoints only -- placement minimality over 3^8
canonical placements, the floor endpoints at safe margins
(1.00233473 / 0.99924336) by exact rational brackets, the two
channel identities, and the sub-inventory crossing endpoints with
the gap identity. The full refutation-and-survivor estate lives
with L161's evidence and is not duplicated.

***

## Standing

Proved. This claim is the canonical-fence successor packaging of
[[theory/g2_divergence/b1/L161_true_pessimal_exponent/_index|L161]]'s surviving
certificate layer: L161's headline -- that the (293/1024, 147/512)
crossing is the TRUE pessimal faces-only exponent -- is refuted as
stated (its start-4 shift fence is realized by no fertile root), but
its placement-minimum mechanism and all of its mass certificates
survive re-fenced, and this page states exactly the re-fenced,
re-labeled reading. Leg (1) applied to the canonical grouping
re-derives the restored reading of
[[theory/g2_divergence/b1/L150_faces_only_pessimal_exponent/_index|L150]], whose
floor bracket leg (2) restates; leg (3) is the one channel of L161's
atlas arithmetic whose semantics survive relabeling (genuine-k3
minus the faces-only pessimal floor). L161's atlas channels 1-2 --
"placement value-add" and "genuine-k3 vs pessimal baseline", both
measured against the unrealized crossing -- do NOT survive
relabeling and are deliberately not carried here. Leg (4) keeps the
(293/1024, 147/512) bracket citable in its only honest form: a
certified crossing of the sub-inventory function
(z^6 + z^8)/(1 - z^6), which no canonical placement realizes.

Statement repair, explicit: the floor-bracket margins are stated
here as certified bounds -- M(407/1024) > 1.00233473 and
M(51/128) < 0.99924336. An eight-decimal display of the second mass
as "0.99924335" is a truncation, not a safe upper bound (the mass
exceeds it by about 2.4e-9); the evidence harness certifies the
bounds as stated here by exact rational arithmetic.

The claim is recorded by its author (tier 0). This card describes a
fresh-context refutation review that matched all four legs to the
successor row of record with the relabeling honesty carried
exactly; scrutinized the declared statement repair hardest and
certified it SHARP with its own 2^-120 dyadic enclosure machinery
(M(51/128) - 0.99924335 = +2.35e-9 -- the old display was genuinely
unsafe, the repair necessary, the repaired bound safe); re-derived
all four legs by hand; confirmed the evidence green both modes with
two mutation probes convicting red and fast (reverting the repaired
bound to the old truncation makes the evidence fail -- the repair is
load-bearing in the harness, not cosmetic); and mounted original
attacks (independent enclosures of all four mass endpoints, a q =
2048 midpoint probe localizing theta* to the bracket's upper half,
and a 500-placement random extension of the termwise domination)
that failed to refute the claim. The review's harness is retained
verbatim under
[[theory/g2_divergence/b1/L173_canonical_pessimal_fence/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade; no record of the
review (subject revision, paths read, verdict, grade) is retained,
so it confers no tier.

Dependencies:
[[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|L40]]
supplies the 2-of-3 sterility rule that defines the placement
inventory; [[theory/g2_divergence/b1/L148_kl_ladder_rung3/_index|L148]] supplies
the comparison exponent theta_3 = 149/256 consumed by leg (3);
[[theory/g2_divergence/b1/L150_faces_only_pessimal_exponent/_index|L150]] supplies
the canonical fence and the floor reading that legs (1)-(2) package
(its endpoints are independently re-certified in this claim's
evidence, so the arithmetic is closed under this page's own
harness).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L173 as the ladder endgame's canonical fence: the certified pessimal
margin that survives L161's refutation, re-fenced and citable]].

## Roadmap

Nothing mathematical is open: a thin successor packaging whose four
legs, declared statement repair, and described scrutiny are folded
into Standing. Open:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a
  report of an independent fresh-context refutation review naming
  its subject revision, paths and verdict, graded by a separate
  grader. The review described in Standing has none; its retained
  harness is a leg, not a report.
