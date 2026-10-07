---
name: theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/_refutation
desc: |
  Refutation of L573 as stated: the all-member consequence "every
  member's x lies in one of 25 unit intervals" is false — member
  (h, t, r) = (2, 2, 16) has rear tail > 1, so x = b_2 + tail
  exceeds n_2 + 1, the largest listed endpoint. The primary
  nonintegrality theorem is untouched.
tags: []
sources: []
created: 2026-07-29T19:48:53Z
updated: 2026-10-07T20:26:59Z
---

# theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/_refutation

***

## The false clause

The statement asserts, after the exceptional-progression enclosure:

> Every member's x therefore lies in one of 25 unit intervals

The enclosure argument proves this only for the exceptional
progressions (whose representatives have r >= 154, hence rear tail
< 1/100). Nothing in the proof encloses a nonexceptional member with
small r, and the "therefore" upgrades the exceptional-only enclosure
to the whole family.

## The counterexample

Take the admissible member (h, t, r) = (2, 2, 16) (the family allows
2 <= t <= 26, max(16, t+2) <= r). Its rear tail is positive and, with
q = 2/3 and floor(T) = 11235001691093021257301,

```
tail = 2 T q^16 SUM_{i=0}^{89} (2 q^2)^i
     > 2 floor(T) (2/3)^16
     = 2 * 11235001691093021257301 * 2^16 / 3^16
     = 1472594141654944482236956672 / 43046721
     > 3.4e19  >  1 .
```

The certified base satisfies b_2 > n_2 + 1/100 (the row's own
certificate, n_2 = 16228335776023252927213), so
x = b_2 + tail > n_2 + 1. Since the certified bases b_t strictly
decrease in t, n_2 + 1 is the largest upper endpoint among the 25
listed intervals: this member's x lies in none of them. Re-verified
in exact integer arithmetic at adjudication, before this label moved
(the displayed fraction is exact:
2 * 11235001691093021257301 * 65536 = 1472594141654944482236956672
and 3^16 = 43046721).

## Scope of the refutation

Only the all-member interval consequence falls. The primary theorem —
every one of the 69431718702602833040578557 family members has
nonintegral fixed point — survived the independent pass's strongest
attacks: the crossing expansion, the conductor reduction (all 337650
affine classes recovered by a full forward-log permutation, first
admissible exceptional representative 154 at (5846, 11)), and the
exceptional-progression separation all re-derived independently. The
member above is NONexceptional: it dies by the conductor prime
(Delta does not divide S), not by interval enclosure — its escape
refutes the consequence sentence, not the exclusion. The repair
scopes the interval sentence to the exceptional progressions
(r >= 154) and awaits independent verification as the restated whole.
The statement's candidate-relevance clause consumes L575's corner
caps; L575's predecessor statement was refuted as stated with the
caps surviving as a fragment, and the strict batch rule made that
citation a defect, which the repair restates against L575's repaired
statement (proved, tier 0).
