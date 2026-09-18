---
name: theory/g1_tower/L596_coset_minimum_duality_lemma
desc: |
  L596 (the duality lemma): THEOREM U at gap 1 and L561(e) are the
  same integer identity under the slot renaming (e, n, M, t) ↔
  (d'+1, d, m', m) — the coset-minimum results and the G1 demand
  stream sample one object, with shared extremal realizers and
  two-sign completeness on the real stream; the family crossing is
  walled (L557(c)) and nothing transports across conductor faces.
  Map: T.
tags: []
sources: []
id: L596
statement: |
  THE COSET-MINIMUM DUALITY LEMMA. THEOREM U at gap 1 reads
  `m'·2^{d'+1} = 3^d·m + 1` (L379, tier 1); L561(e) (tier 1) reads
  `2^e·M_n(k) = 1 + 3^n·t`. These are the SAME integer identity with slots
  renamed, `(e, n, M, t) ↔ (d'+1, d, m', m)`: the current mantissa is a
  representative of the address `(−, −d)` mod `2^{d'+1}`, and the next
  mantissa is a representative of `2^{−(d'+1)}` at conductor `3^d` — the
  exact floor form `m' = r + q·3^d` with `r` the least positive
  representative of `2^{−(d'+1)}` mod `3^d` and `q ≥ 0` an integer, with
  the genuine iff `m' = r ⟺ m' < 3^d` (equivalently `q = 0`; in this
  form the floor implication's converse is tautologically true).
  Two-sign completeness on the real stream, both next-modulus exclusions
  printed (a bare congruence means valuation at least the displayed
  level, never exactly it): the plus-side event `m ≡ +3^{−d} (mod 2^g)`
  TOGETHER WITH `m ≢ +3^{−d} (mod 2^{g+1})` is exactly the gap `g`, and
  at a gap-1 hop the minus-side event `m ≡ −3^{−d} (mod 2^{d'+1})`
  TOGETHER WITH `m ≢ −3^{−d} (mod 2^{d'+2})` is exactly the `g ≡ 1`
  depth demand at target depth `d'` — deep demands and deep gaps are the
  two signs of one address family, so the two cells of L579's surviving
  face are one object.
  Shared-realizer exhibit (the weave made an integer):
  `2^13·59 = 3^6·663 + 1` is simultaneously the kernel-side
  proper-segment minimum event `M_6(4) = 59`, the G1-side windowed
  least-representative event `R2(6,1,12) = 663`, and a realized THEOREM U
  hop `(6, 663, 1, 12, 59)`; a second instance at scale is
  `2^28·1768513 = 3^16·11028287 + 1` with `M_16(9) = 1768513` the
  minimum of `M_16` on the segment `7 ≤ j ≤ 9` ONLY (the maximal such
  segment ending at `j = 9`: it is NOT the minimum over `0 ≤ j ≤ 9`,
  where `M_16(6) = 1497515` is smaller).
  WHAT DOES NOT TRANSPORT (the fence): the family crossing is walled by
  L557(c) (tier 1) — the two-prime coset minimum operates within ONE
  conductor, never across families; the raw converse dies on disjoint
  quantifier domains; the surviving object ranges over the conductor
  CLASS with three faces never transported across them (`2^K` with
  `s = 3`, this front; `3^n` with `s = 8`, the kernel stratum; the S-unit
  rungs with `s = 2`, L568). [map: T]
status: proved
tier: 0
depends_on: [L379, L561, L557, L568, L579]
created: 2026-07-30T02:32:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g1_tower/L596_coset_minimum_duality_lemma

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L596_coset_minimum_duality_lemma/evidence/_index|evidence/]]: Exact-integer verification of the duality lemma: both
shared-realizer identities asserted whole, M_6(4) and M_16(9)
recomputed from L561(e)'s definition (the proper-segment and
stated-segment minima by direct enumeration), R2(6,1,12) recomputed
from the windowed least-representative definition, the hop
(6, 663, 1, 12, 59) replayed on the actual orbit, and the two-sign
check (both next-modulus exclusions) with the exact floor form's
genuine iff on a small anchor stream.

***

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames the demand
program whose arithmetic leg this claim's duality carries]].

## Significance

One purchase, both horns: THEOREM U's `g ≡ 1` face
([[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]]) is
[[theory/g2_divergence/L561_coset_segment_dichotomy/_index|L561]](e) with orbit
slots, so the G1 demand stream and the coset-minimum results sample ONE
object with shared extremal realizers — deep demands and deep gaps are the
two signs of one address family, fusing the two cells of
[[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579]]'s surviving face.
The fence is load-bearing:
[[theory/g2_divergence/L557_any_defect_pointwise_identity/_index|L557]](c) walls
the family crossing, the raw converse dies on disjoint quantifier domains,
and the three conductor faces (`2^K`/s = 3 this front, `3^n`/s = 8 the
kernel stratum, the S-unit rungs/s = 2 —
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]) never transport
across each other. The source route
([[research/g1_tower/shared_break_ledger_l428/routes/coset_minimum_duality/_index|coset_minimum_duality]])
stays as the route: the bad-set law, proper-segment floor, and cross-block
rigidity remain posed there, gated behind the linear-forms import row.

## How to verify

The identity is a slot renaming checked whole in exact integers.
`evidence/main.py` asserts both shared-realizer identities, recomputes
`M_6(4) = 59` (with its proper-segment minimality, by direct enumeration)
and `M_16(9) = 1768513` (with its stated-segment minimality: the minimum
over `7 ≤ j ≤ 9` by direct enumeration, and `M_16(6) = 1497515 < 1768513`
witnessing the segment maximal) from L561(e)'s definition, recomputes
`R2(6,1,12) = 663` from the windowed least-representative definition,
replays the hop `(6, 663, 1, 12, 59)` on the actual shortcut-T orbit with
THEOREM U checked at the hop and the run law at every odd step, and runs
the two-sign check with both next-modulus exclusions and the exact floor
form's genuine iff on a small anchor stream. Deterministic, standard
library only, under a second.

## Current standing

Proved as repaired, tier 0 — the tier-1 mark came off at the second
independent cycle and stays off; the statement above is the repaired
statement, and the refuted verdict attaches to the pre-repair statement
only. A second fresh-context adversarial pass (a batch pass
structurally disjoint from the first
cycle's vehicle) refuted the PRE-REPAIR statement on three surface defects,
each re-verified arithmetically at grading: (1) the parenthetical "its
iff-form false" is wrong — the floor implication's converse is
tautologically true (`m' = r + q·3^d` with `q ≥ 0`, so `m' = r ⟺
m' < 3^d`); (2) the two-sign "exactly" sentences omit the next-modulus
exclusions — a bare congruence means valuation AT LEAST the displayed
level (`d = 1, m = 3` satisfies the plus congruence at `h = 1` with
actual gap 3; `d = 1, m = 5` satisfies the printed minus congruence for
`r = 1` with actual target depth 3); (3) `M_16(9) = 1768513` is not the
minimum over `0 ≤ j ≤ 9` (`M_16(6) = 1497515` is smaller), so "shared
extremal realizers" cannot cover the second exhibit as printed. The CORE
survives: the identity, the slot renaming, the no-converse fence (the
second pass confirmed it load-bearing), and the first exhibit's three
readings all held both cycles. Repair falls to the owner: state the
exact `m' = r + q·3^d` form with its genuine iff, print both
next-modulus exclusions, and state a segment for the large exhibit.
The repair executes exactly that shape: the statement states the exact
floor form `m' = r + q·3^d` with its genuine iff `m' = r ⟺ m' < 3^d`,
prints both next-modulus exclusions in the two-sign characterization
(each refusing its recorded counterexample level — `d = 1, m = 3` fails
the plus exclusion at level 1 and meets both plus parts exactly at its
actual gap 3; `d = 1, m = 5` fails the minus exclusion at level 1 and
meets both minus parts exactly at its actual target depth 3), and
scopes the large exhibit to the exact segment `7 ≤ j ≤ 9` on which
`M_16(9)` is the minimum. Tier motion restarts on the repaired
statement surviving a fresh independent pass; this row stays tier 0.
The paragraph below records the FIRST cycle's result, kept for the
record; its refutation-failed verdict attaches to attack angles the
second cycle did not repeat, never to the three clauses above.

First cycle: the pinned statement survived an independent
fresh-context adversarial verification charged to refute it — an isolated
fresh-context pass reading only bytes extracted by `git archive` from pin
`70354aa19b6aa4987e52373e1a79f5f6dce4df49`, isolated from the author from
orientation to filing and sharing no code with the author leg. Its verdict
is refutation-failed: the face condition
matches the evidence once the unmodulated `g ≡ 1` is read as identity
notation (constantly one, exactly the evidence's branch — the parity
reading was attacked and rejected), all three transport prohibitions are
respected by the claim's own uses, and the strongest domain and exactness
attacks failed — forcing the slot renaming into a bijection of quantifier
domains dies on 28,232 gap-1 tuples outside L561(e)'s `n ≥ 2, e = 3k+1`
face, including the actual hop `(d, m, g, d′, m′) = (3, 1, 1, 1, 7)`,
`7 → 13`, and deleting the raw-converse fence turns the verifier leg red,
so the fence is load-bearing. Both shared realizers reproduced on a
structurally disjoint route (a quotient recurrence, not modular
inversion, giving `M_6(4) = 59` as the unique minimum of
`[365, 319, 131, 472, 59]` and `M_16(9) = 1768513`; a forward scan giving
`R2(6,1,12) = 663`), with 65,536 anchors checked exactly and zero
two-sign errors. Any tier is asserted on independent verification, never
by the author; the validity premises read live (L379 THEOREM U at tier 1
on its own filed record, L561(e) and L557(c) author-recorded at tier 0);
L568 and L579 are terminology/identification-target citations only, not
validity premises. The statement's glosses "L379, tier 1", "L561(e)
(tier 1)" and "L557(c) (tier 1)" record the standing those rows held
until they were lowered: 5155ab64 lowered L379, and L561 and L557 read
tier 1 through a9fa24a6a. L379 has since returned to tier 1 on the record
filed under its `evidence/verify/refutation_review_a9fa24a6a/`; L561 and
L557 read tier 0 in the live ledger for want of a retained record of
their own. Adoption history: adopted onto L428's ladder after a challenge
pass of record (the identity machine-walked, both exhibits verified,
two-sign completeness held), same-chain.

## Roadmap

- [x] Statement and runnable evidence filed; the source route points here.
- [x] Independent fresh-context verification: refutation-failed at the
  pin above; tier 1 asserted on that pass, since withdrawn (see standing).
- [x] Statement repair per the second-cycle verdict (by the owner): the
  exact `m' = r + q·3^d` floor form with its genuine iff; both
  next-modulus exclusions in the two-sign characterization; a stated
  segment for the `M_16` exhibit.
- [ ] Tier motion restarts on the repaired statement surviving a fresh
  independent pass.
- [ ] The posed mint the route carries (bad-set law, proper-segment floor,
  cross-block rigidity) — gated behind the linear-forms import row, on the
  route's own ladder.

**Next:**

1. The route's go/no-go probe (`Bad_M(H)` at `M = 3^6..3^16`) ahead of any
   funded work on the posed mint.
