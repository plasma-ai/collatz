---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/evidence
desc: "Exact selected-cylinder identities, rational grid enclosures, original-interval census and arithmetic repair controls."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T10:18:27Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/evidence

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/_index|..]]

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/evidence/main.py
```

The default run checks every
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/finite_windows|stated finite window and control]],
1,272 complete cylinder identities, the nonzero arbitrary-cut boundary,
1,377 exact grid comparisons, rational-center payments and ten constructive
source-lattice bases. It evaluates all 2,044 selected terms in the large
window. Exact inputs for the small windows and repairs are in `main.py`.
The large-window witness and guarded C enumeration are reused, without
modification, from
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence/literal_survival/_index|the literal-survival evidence]]
at `assets/survivors231.txt` and `assets/census.c` in that folder.

Full mode recompiles that C enumeration and visits every integer in
(2^27,2^28], comparing all survivor rows and the total with the retained
witness. Each row is also replayed using Python integers. Thus completeness
comes from replay of the entire interval, not from the saved survivor list.
Quick mode omits only that census and explicitly discloses the omission.

The grid uses integer branch brackets and exact fair-word counts; no
floating-point comparison certifies a bound. Its horizon is restricted to
at most 61 so the uint64 counts cannot overflow. Python-integer source
orbits and Fraction arithmetic are used elsewhere. Decimal fields are
displays only. The implementation guards remain active under `python -O`,
and a failed obligation exits nonzero. A failed limit guard is an error,
never a numerical approximation.

Dependencies are the repository Python environment, NumPy, the shared
tools harness, and a C compiler supporting `__uint128_t`. Expected runtime
is seconds to a minute. Disposable JSON files in ignored `output/` contain
every selected signed term, its partner enclosure and the aggregate values;
rerunning recomputes them rather than trusting a saved success result.

These are author finite checks, not an independent examination of L7500--L7503.
The mathematical justifications for the enclosures and
their limits are on the finite-window page. No finite experiment proves
either all-horizon signed supplier.
