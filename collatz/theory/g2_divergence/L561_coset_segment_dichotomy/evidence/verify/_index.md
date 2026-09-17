---
name: theory/g2_divergence/L561_coset_segment_dichotomy/evidence/verify
desc: |
  Independent dyadic-reverse attack on the whole L561 coset-segment row:
  first-return order discovery, set-equality of the cube subgroup, the
  membership-built coset and its exact mod-9 image, unique full-period
  minima, and the carry identity solved from the dyadic side alone.
tags: []
sources: []
created: 2026-07-27T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/L561_coset_segment_dichotomy/evidence/verify

[[theory/g2_divergence/L561_coset_segment_dichotomy/evidence/_index|..]]

[[theory/g2_divergence/L561_coset_segment_dichotomy/evidence/verify/independent_nuclei.py|independent_nuclei.py]]: ...

[[theory/g2_divergence/L561_coset_segment_dichotomy/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** `main.py` is adopted byte-for-byte from the isolated
fresh-context verifier's delivered `independent_check.py` for the whole row
frozen at pin `55465184a61da3df2b34fbb9dcf21524001ec3bf`.  The checker is
unedited; only this claim-local index and path give it a durable corpus home.
`independent_nuclei.py` is the commissioner's own second corroboration leg,
adopted byte-for-byte from the grading battery.  Revision
`55465184a61da3df2b34fbb9dcf21524001ec3bf` is not in the repository's history.
The reviewed pages at it are preserved as plain files under
`../assets/frozen_subject_55465184/`: `_index.md.txt`, `_proof.md.txt`,
`evidence__index.md.txt`, `evidence_main.py.txt`, `leads__index.md.txt`,
`leads_coset_is_full_mod9_fibre__index.md.txt`,
`leads_coset_is_full_mod9_fibre_evidence__index.md.txt` and
`leads_coset_is_full_mod9_fibre_evidence_main.py.txt`, each mapped to its
original path in `provenance.json` there.

**Disposition.** The verifier verdict is refutation-failed, and the
commissioning grade records the report contract-complete; the filing promotes
L561 to tier 1.

**Why this is a second route.** The author's `../main.py` is triadic-forward:
units filtered from a range by `u % 3`, `M_n(k)` from builtin three-argument
`pow`, the subgroup walked a fixed `P_n` steps against prime-divisor
certificates, and the carry derived *from* `M`.  This checker is
dyadic-reverse and set-theoretic: units constructed as `3i+1, 3i+2` without
filtering, the order of `8` *discovered* by a first-return orbit walk, the
cube subgroup compared as sets against that orbit, the coset built
inverse-free by the membership predicate `2x mod 3^n in <8>`, `M_n(k)` solved
by a hand-written extended Euclid, and clause (e) computed dyadic-first —
`t` from `egcd(3^n, 2^e)` with no reference to `M`, divisibility by bitmask,
`M` rebuilt by right shift and only then compared with the triadic value.  A
sign-site negative control asserts `2^e` never divides `3^n t`.  The two legs
share no primitive, no plumbing, and no sampling formula, so a single
implementation defect cannot produce matching wrong answers on both.

**Running it.** From this directory run

```sh
python main.py --quick
python main.py
python independent_nuclei.py
```

Quick exhausts full periods for \(2\le n\le7\) (728 positions) with duality
exhaustive to \(n=5\) and sampled at \(n=6,7\) (194 positions).  Full
exhausts full periods for \(2\le n\le12\) (177146 positions) with duality
exhaustive to \(n=9\) and boundary-plus-stride sampled at \(n=10,11,12\),
always including both window edges (6712 positions).  Every verdict-bearing
comparison is exact integer arithmetic; there is no RNG and no `assert`.  The
checker exits nonzero on the first falsifying input.  Exit 0 means the stated
finite grid passed; it does not prove the universal clauses, which rest on
`../../_proof.md`.
