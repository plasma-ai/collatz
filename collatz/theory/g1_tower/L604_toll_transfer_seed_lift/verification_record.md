---
name: theory/g1_tower/L604_toll_transfer_seed_lift/verification_record
desc: |
  Adopted verdict of record for the first independent adversarial cycle
  on this card, graded accepted: refuted-as-stated on the EVIDENCE
  surface alone (three ungated computed results), while the seed-lift
  law, the exact four-face lift dichotomy, the adjacent-gap lemma, and
  the generalized odd-K_0(v) form survived independent mathematical
  attack in full and mint fidelity was clean. No tier move: tier 0 in,
  tier 0 out.
tags: []
sources: []
created: 2026-08-04T23:27:19Z
updated: 2026-08-04T23:27:19Z
---

# theory/g1_tower/L604_toll_transfer_seed_lift/verification_record

***

An isolated fresh-context reviewer audited this card whole at
commit `aca633b3f2da7d2e677e98f97ccf10bf3372f157`; the verdict was
graded accepted after the grader's own harness spot-check (baseline
exit 0; negative control fires exit 1). No tier move: the row entered
and left at tier 0.

**Verdict: refuted-as-stated on the EVIDENCE surface alone.** Three
computed results are ungated — `orbit_pairs` (6,618) and
`two_hop_pairs` (6,126) each accept doubling, and the schedule
activity predicate accepts reversal — while the evidence still exits 0
and prints PASS. The regating repair is the OPEN ITEM on the card's
roadmap.

**The mathematics survived independent attack in full:** the seed-lift
law, the exact four-face lift dichotomy, the adjacent-gap lemma
(mod 8, `d' >= 3`), and the generalized odd-`K_0(v)` form. The
independent harness re-derived them by a structurally disjoint route:
1,860 generalized hits, 5,120 adjacent-gap triples, 216
arbitrary-prefix transfers, and 281 run pairs on the saturation family
`2^N − 1`, `2^N − 3`, `2^N − 5` at `N = 32, 64, 96`; named failing
control `(d, g, d', H) = (1, 1, 3, 5)`, word `10111`.

**Mint fidelity clean:** no scope or strength inflation against the
frozen route section of
[[research/spine_potential/g1_tower_kill_l527/routes/tracking_dictionary_excess_census/_index|tracking_dictionary_excess_census]]
(checked as the mint-fidelity source, not as a mathematical premise).

The reviewer's instruments are adopted unchanged under
`evidence/verify/` (`check_l604card.py`, the independent exact leg,
green on the live tree; `audit_author_gating.py`, the pinned-defect
reproducer — it exits 0 exactly while the ungated-result defect
reproduces, and goes red once the roadmap's regating repair lands).
Rerun from the repository root:

```sh
python3 collatz/theory/g1_tower/L604_toll_transfer_seed_lift/evidence/verify/check_l604card.py
! python3 collatz/theory/g1_tower/L604_toll_transfer_seed_lift/evidence/verify/check_l604card.py --negative-control
```
