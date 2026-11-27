---
name: research/spine_potential/g1_tower_kill_l527/fixed_source_windows/pade_flags/evidence
desc: |
  Exact retained witnesses and portable checks for Padé image ideals, profile barriers and native source prices.
tags: []
sources: []
created: 2026-10-29T16:10:00Z
updated: 2026-10-29T16:19:55Z
---

# research/spine_potential/g1_tower_kill_l527/fixed_source_windows/pade_flags/evidence

[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/pade_flags/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/pade_flags/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/fixed_source_windows/pade_flags/evidence/main.py
```

The default run checks the entire declared finite domain in
[main.py](main.py), using exact integers, rational arithmetic and
verified unimodular transforms. It requires the project's existing
python-flint and tools packages. Expected runtime is under three
minutes; there is no quick subset. Explicit checks remain active under
`python -O`.

The mathematical owners are
[[theory/g1_tower/L11704_pade_flag_ternary_content/_index|L11704]], [[theory/g1_tower/L11705_fixed_source_profile_twin/_index|L11705]], the
[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/pade_flags/_index|homogeneous-price sketch]], and the
[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/pade_flags/two_state|native two-state argument]].

Required inputs:

- [unit_vectors.json](assets/unit_vectors.json): 26 exact cofactor
  vectors, their cut, support endpoint and necessary binary multiplier.
- [profile_twin.json](assets/profile_twin.json): 82 algebraic rows and
  all their banks, constructed from the same source seven.
- [contact_vectors.json](assets/contact_vectors.json): complete integer
  bases and primitive pairs for eleven finite modules, including
  seed21819, grouped native carries, control cycles and the profile twin.
- [two_state_vectors.json](assets/two_state_vectors.json): all rational
  coefficients and complete primitive pairs for the sixteen specified
  native Padé tests. Their original source is the earlier
  [alternating-gap fixture](../../native_profiles/evidence/assets/alternating_gaps.json).

These are exact witness inputs from their specified constructions,
not cached success reports. The checker reconstructs the data and
verifies every congruence, saturation transform, full denominator,
entire gcd, original source and both complete residuals. Contact bases
are compared with the whole reconstructed lattice in HNF. Weighted
LLL is a way to find other finite witnesses; its unimodular transform
and every reported consequence are checked exactly. Logarithms in the
display are not acceptance conditions.

The small saturated-kernel calculations, the larger rank-30 cut and
the failed coordinate/exterior bounds are recomputed, rather than
accepted from a stored table. The negative-toll cycle, literal
multiplier-five chart 2^d u=1 modulo 3, and Delta(7)=0 fixture are
checked through the retained complete-source helper.

Verification standing: author-recorded finite arithmetic. These checks
do not prove the all-order image-ideal theorem or the infinite-source
counterexample; their proofs are on the owning claim pages. Nor do
the checks establish a cofinal useful price, native H1 acquisition,
independent verification or formal standing.
