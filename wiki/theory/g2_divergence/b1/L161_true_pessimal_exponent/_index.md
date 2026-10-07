---
name: theory/g2_divergence/b1/L161_true_pessimal_exponent
desc: |
  L161 (true pessimal exponent -- REFUTED AS STATED): the claim that
  theta*_min in (293/1024, 147/512) is the true pessimal faces-only
  critical exponent. The claim's shift menu {4, 6, 8, ...} is not the
  map's backward technology (menus start at shift 1 or 2), so its
  f_min = (z^6+z^8)/(1-z^6) is an unrealized sub-inventory and the
  true any-placement floor is L150's (407/1024, 51/128), strictly
  above. The certificate layer survives; successor: L173.
tags: []
sources: []
id: L161
statement: |
  Charter map C on the positive integers: C(n) = n/2 for even n,
  C(n) = 3n + 1 for odd n; backward C-chains of odd values from a
  fertile root (3 not dividing the root). Over the faces-only
  inventory WITH ADMISSIBLE PER-STEP SHIFTS {4, 6, 8, 10, ...} and
  the 2-of-3 sterility rule applied to the consecutive triples
  T_j = {6j-2, 6j, 6j+2} (kill one shift per triple, placement
  function P unrestricted), write M_P(theta) = 3^theta f_P(z),
  z = 2^(-theta), f_P the survivor generating function. CLAIMED:
  (i) [placement minimum] for every placement P and z in (0, 1),
  termwise per triple, f_min(z) <= f_P(z) <= f_max(z) with
  f_min(z) = (z^6 + z^8)/(1 - z^6) (kill-smallest) and
  f_max(z) = (z^4 + z^6)/(1 - z^6) (kill-largest); (ii) M_min is
  continuous, strictly decreasing, crosses 1 at a unique theta*_min,
  and M_min(293/1024) > 1 > M_min(147/512), so the TRUE pessimal
  faces-only critical exponent lies in
  theta*_min in (293/1024, 147/512); (iii) [atlas arithmetic] with
  the ceiling bracket (407/1024, 51/128) and theta_3 = 149/256:
  placement value-add (113/1024, 115/1024); genuine-k3 vs pessimal
  (151/512, 303/1024); genuine-k3 vs ceiling (47/256, 189/1024);
  (iv) [robustness] M_min(27/64) < 1 and M_min(21/32) < 1. REFUTED
  AS STATED: the headline denotation of (ii) is false -- the map's
  backward menus start at shift 1 or 2, never 4, so this inventory
  is not the faces-only technology and the true pessimal
  (any-placement floor) crossing is (407/1024, 51/128). [map: C]
status: refuted
tier: 0
depends_on: [L150, L40]
created: 2026-07-23T21:50:00Z
updated: 2026-10-07T22:47:23Z
---

# theory/g2_divergence/b1/L161_true_pessimal_exponent

[[theory/g2_divergence/b1/_index|..]]

[[theory/g2_divergence/b1/L161_true_pessimal_exponent/_proof|_proof]]: Refutation of L161's headline (the start-4 shift fence is
unrealized: menus start at shift 1 or 2, witness 13 -> 17; the
claimed f_min sits below every realizable placement by the gap
z^4(1-z^4)/(1-z^6) > 0, so the true floor is L150's bracket) and
the self-contained re-derivation of the surviving certificate
layer: placement-minimum mechanism, six mass certificates, exact
atlas identities, robustness NOs.

[[theory/g2_divergence/b1/L161_true_pessimal_exponent/_refutation|_refutation]]: The refutation of the headline as stated: Lemmas R1 and R2 and the
witness at 13 -> 17, extracted per the corpus's refutation-file law.

[[theory/g2_divergence/b1/L161_true_pessimal_exponent/evidence/_index|evidence/]]: Machine evidence for L161: the fence-failure witness (13 -> 17
shift-2) and never-start-4 menu census to 10^6, the gap identity,
the six surviving mass certificates by exact rational brackets
(q-th-power verified: the two canonical floor endpoints and the four
f_min certificates),
the placement-minimum mechanism over both groupings, the atlas
identities, and the killed friendliest-placement consequence.

***

## Standing

Refuted as stated. The claim priced the faces-only inventory over
the shift menu {4, 6, 8, ...} grouped as {4,6,8}, {10,12,14}, ....
That menu is not the charter map's backward technology: for every
fertile odd w the admissible backward shifts are k0(w) + 2Z with
k0(w) in {1, 2} (since 2^k is congruent to (-1)^k mod 3), so no
menu starts at 4 -- the witness 17 = (2^2 * 13 - 1)/3 realizes a
shift-2 backward odd step outright. Under the realized fence --
[[theory/g2_divergence/b1/L150_faces_only_pessimal_exponent/_index|L150]], whose
restored reading this refutation consumes as the canonical
inventory -- the pessimal (kill-smallest, any-placement floor)
generating function is (z^4 + z^6)/(1 - z^6), the crossing is
certified in (407/1024, 51/128), and this claim's
f_min = (z^6 + z^8)/(1 - z^6) sits strictly BELOW every realizable
placement, per-period gap z^4 (1 - z^4)/(1 - z^6) > 0. The bracket
(293/1024, 147/512) is therefore the certified crossing of an
unrealized sub-inventory, disjoint from and strictly below the true
pessimal bracket -- the headline word "true" is exactly what fails.

What survives, at certificate grade (all re-checked in
[[theory/g2_divergence/b1/L161_true_pessimal_exponent/evidence/_index|evidence]]):
the placement-minimum MECHANISM of (i) -- a grouping-agnostic
termwise per-triple argument which, applied to the realized fence,
re-derives L150's reading; the four mass certificates of (ii) and
(iv) as facts about the sub-inventory function f_min, beside the two
re-certified canonical floor endpoints (six certificates in all);
the exact rational atlas identities of (iii), of which only the third channel
survives with honest semantics (149/256 minus the faces-only FLOOR
bracket = (47/256, 189/1024)) -- the labels of channels 1-2 named
the refuted denotation and do not survive relabeling. The
consequence sentence claiming the faces-only counter stays bounded
away from 27/64 "even at its friendliest placement" also falls: the
realized friendliest placement is supercritical at 27/64
(M > 1.66), so it certifies no NO there at all.

The canonical-fence successor content -- the placement-minimum
mechanism plus the floor bracket, the corrected channel arithmetic,
and this page's bracket fenced as the unrealized sub-inventory
crossing -- is carried by
[[theory/g2_divergence/b1/L173_canonical_pessimal_fence/_index|L173]], the rowed
successor claim; this page keeps only the refuted reading and the
surviving certificates.

The refuted-as-stated filing is recorded by its author (tier 0) in
exactly that standing; the refutation certificate
([_refutation.md](_refutation.md) and the evidence) is the author's
own. This card describes a fresh-context refutation review, honesty
scrutinized hardest -- the filed statement restates the original
claim (i)-(iv) faithfully against the row of record with every atlas
endpoint identity re-verified by hand and REFUTED AS STATED embedded
in-statement, nothing refuted reading as proved anywhere on the
page; the refutation re-derived (the 13 -> 17 shift-2 witness, the
gap identity verified as a polynomial identity in Q[z] rather than
pointwise, the disjointness inequality) alongside the surviving
certificate layer (the grouping-agnostic sandwich applied to both
groupings, the six mass certificates); the Standing checked against
the erratum and the then-filed verdict record (neither retained
here) in every particular, including the channels 1-2 fall / channel
3 relabeled-survival split and the successor routing to L173; both
evidence modes green with red mutation teeth; and five original
attacks (all six mass facts re-certified with an independent bracket
engine; the gap identity lifted to an exact coefficient identity; an
exhaustive placement sandwich over all 3^9 placements of the first
nine triples -- one deeper than the evidence -- both groupings and
both endpoints; theta*_min independently pinned to width 2^-13
inside the claimed sub-inventory bracket; the strict ordering of the
two pinned crossings reconfirmed from independent pins) -- that
failed to overturn either the refutation or the surviving layer. The
review's harness (sibling to L150's, shared engine) is retained
verbatim under
[[theory/g2_divergence/b1/L161_true_pessimal_exponent/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade; no record of the
review (subject revision, paths read, verdict, grade) is retained,
so it confers no tier.

Dependencies:
[[theory/g2_divergence/b1/L150_faces_only_pessimal_exponent/_index|L150]] supplies
the realized canonical fence and the true floor bracket the
refutation compares against;
[[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|L40]]
supplies the 2-of-3 sterility rule that defines every placement
inventory in play.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L161 as the ladder's standing refuted-as-stated record: the unrealized
sub-inventory crossing kept beside its successor fence L173]].

## Roadmap

Nothing mathematical is open: the refutation, the surviving
certificate layer, and the described refuted-as-stated scrutiny are
folded into Standing, and every successor-grade fact is
carried by [[theory/g2_divergence/b1/L173_canonical_pessimal_fence/_index|L173]].
Open:

- [ ] Tier 1 for the refuted-as-stated filing needs a retained
  record under `evidence/verify/`: a report of an independent
  fresh-context review of the refutation and its surviving
  certificate layer, naming its subject revision, paths and verdict,
  graded by a separate grader. The review described in Standing has
  none; its retained harness is a leg, not a report.
