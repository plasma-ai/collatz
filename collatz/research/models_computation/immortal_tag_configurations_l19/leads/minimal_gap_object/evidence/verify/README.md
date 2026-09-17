---
name: research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/evidence/verify/README
title: Independent verification record
desc: |
  Candidate refuted-as-stated verdict, surviving-fragment inventory, exact rerun,
  and exhibited failing inputs for the frozen package.
tags: []
sources: []
created: 2026-07-31T06:06:58Z
updated: 2026-09-05T00:54:50Z
---

# Independent verification record

**Candidate verdict: refuted-as-stated.**  The verifier worked from a frozen commit,
used a structurally disjoint exact-arithmetic leg, and exhibited inputs that
make the leg fail.  This page records that result at tier 0; it makes no tier
promotion.

Surviving inventory: Fence 2's repaired identity and scoped modulus
inventory; Fence 3's mod-Q DEC invariant and exact coupled-`6Q` closure;
`b(U_2)=270`, its four nonsingleton triples, `b(P)>=6`, and `1620>396`;
Theorem T, T-prime with valuation height and the `2^100` countermodel; and
Corollary G's sublevel/order-statistic form.  The fall was the frozen
evidence page's false all-exact-arithmetic sentence: the T3 predicate used
binary floats.  The staged repair changes that predicate to `Fraction`.
The old `b(P)>=5` helper is marked superseded rather than misrepresented as
the current endpoint.

Negative controls:

```sh
python3 collatz/research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/evidence/verify/mingap_disjoint.py --expect-b-u2 269
python3 collatz/research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/evidence/verify/mingap_disjoint.py --expect-height 99
```

Run from the repository root:

```sh
python3 collatz/research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/evidence/verify/mingap_disjoint.py
```

Exit 0 with `RESULT PASS` is the positive control.  The negative-control
commands above must exit nonzero at the named check.  The optional first
positional argument is an output directory; it defaults to `output/` beside
the verifier.

File names. The verifier's legs retained under `evidence/verify/` keep the
checks they had when frozen and are filed under names that say what they check:
`lot_c_disjoint.py` as `mingap_disjoint.py`. This is path maintenance only,
recorded in Git; no check, datum or verdict was edited.
