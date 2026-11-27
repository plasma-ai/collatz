---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/evidence
desc: Exact witnesses, finite profile checks and complete central graph enumerations for the joint and cyclic-interval construction.
tags: []
sources: []
created: 2026-10-27T23:34:10Z
updated: 2026-10-27T23:37:07Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/evidence

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O -B wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/evidence/main.py
```

The default is the full replay, normally a few minutes and less than 4 GiB.
It uses standard-library integer and rational arithmetic, `tools.Checker`,
and the retained `mixed_residual_area/evidence/util/ledger.py`, whose row
arithmetic is in `rank_lifts/evidence/util/arithmetic.py`. All required
paths are relative to retained files. No private inputs or cached success
are read, no output files are written, and all checks survive Python -O.

The fixture `assets/primitive_words.json` contains five exact words,
forcing denominators and scales found in the bounded word box. Each source
and profile is reconstructed; the fixture is an input witness, not a
verification summary. The explicit auxiliary-forcing and clearing witnesses
are retained as integer inputs in `util/witnesses.py` and `util/joint.py`.

| Check | Exact domain and obligation |
| --- | --- |
| Primitive witnesses and clearings | All five offset-871429 words; literal rows, primitive content, minimum, original floors, equal original profiles and strict repaired area. The two retained congruent clearing families and their shifted contents. |
| Rank-few absorption | All nonnegative vectors with K=1,...,4 and coordinates 0,...,9 at d=1,2,4 satisfying the support premise. |
| Joint residuals | The 17 retained literal controls and rational comparison sources, three further congruent/primitive controls, and central clearings at d=252 and d=2^239. Both blocks retain the same original forcing. |
| Joint normal forms | 33330 integer profile/scale states, K=1,...,4, coordinates 0,...,9, d=1,2,4; 4500 seeded rational states with denominators 5,7,11. |
| Unit cuts and height | 51488 directly generated integer profiles, including explicit initial jumps; nine unit rational sources. Six exact K=8 N0 witnesses at d=2^m for m=3,5,7,9,11,21. |
| Cyclic intervals | 22113 exhaustive states with K=2,...,4, coordinates 0,...,8 and d=1,2,4; 8727 seeded N0 candidates. Of these 1159 are interval-dependent and 45 also pass cuts and height. |
| Central graph | Complete simple profile cycles for d=1,2,4,8,16. The minimum-exponent-total counts at d=2,4,8,16 are 1,2,13,461, with best height slacks -4,-18,-14,-44. No enumeration guard is used. |
| Small central descent | 52 exact K/start/scale instances, K=5,...,12 and d=8,16,32,2^20. The universal-in-d conclusion uses the symbolic proof in L2608, not this sample. |
| Primitive word box | All 911100 words with K=2,...,12, e0=1, 1<=e_i<=7, and E the first through fourth integers satisfying 2^E>3^K. There are 22611 positive distinct sources above forcing whose minimum is at the first row, and 16324 eligible above-forcing primitive states. All five individual-profile central survivors fail the stricter total-residue budget. |

The primitive scale enumeration takes every positive divisor d of (q-1)/12
with 6d<=max(a), and separately checks that no ordinary source is omitted.
The scale cutoff is necessary for a nonzero separate-profile central tail.

The graph reduction uses K<=4d-5, odd nonmultiples of three in
7<=H<12d, Hmax<=2K+4d-1, the literal unit row congruence, correct
rise/fall directions, and sum(e)<2K. Every admissible central source
maps into this graph by the proof of
[[theory/g0_cycles/L2608_central_unit_localization/_index|L2608]].
Parallel exponent labels are expanded only after safe necessary filters;
no candidate is discarded using an unproved cycle assertion.

The finite checks test the stated identities and samples. Only the complete
graph test plus its mathematical reduction proves the indicated finite
exclusions. General positivity propagation, unrestricted central exclusion
and the whole cycle target remain open. This is author evidence, with no
independent verification tier.
