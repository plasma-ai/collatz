---
name: research/models_computation/exact_invariants_and_burst_ranks/sourced_resets/evidence
desc: "Exact residence, complete-path decomposition, CRT reset and control tests, with a proved bound on omitted local occupation."
tags: []
sources: []
created: 2026-10-26T09:44:12Z
updated: 2026-10-26T10:00:14Z
---

# research/models_computation/exact_invariants_and_burst_ranks/sourced_resets/evidence

[[research/models_computation/exact_invariants_and_burst_ranks/sourced_resets/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/sourced_resets/evidence/main.py|main.py]]: ...

***

From the repository root:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sourced_resets/evidence/main.py

The only mode runs the full finite test. Inputs and witness parameters
are embedded in the program. It uses integer and Fraction arithmetic,
the standard library and tools.Checker, with explicit failures that also
remain active under Python optimization. Runtime is a few seconds or
less. It needs no solver, network access or cached output. Disposable
results are written to output/results.json and never read as premises.

The test covers all 16,379 nonroot states with 1<=j<=12 and
1<=v<=4095 prime to 6. It follows their entire kept block, including
targets outside that panel, and checks exact valuation consumption and
the integer enclosure of the residence bound. There are 1,031 kept
edges in these paths; the longest tested block has six states.

For the 343 source states with j<=8 and v<128, it builds the exact
local occupation and its rational squared norm, approximately
0.08407446984094355. L5114 bounds the norm of all omitted complete
source paths by 13/64. This is a local-occupation tail estimate, not
a boundary convention for the full dynamics. For these same 343
sources it also checks that the concatenation of maximal kept blocks
and actual reset edges equals the entire native path to the root:
3,884 reset edges in total, with maximum path length 40.

The reset tests use h=3,...,9 and one through six repetitions of each
2,h,2 itinerary, with positive CRT starts. A seven-polynomial example
tests simultaneous binary and ternary valuation preservation. The
four-burst itinerary 2,3,2,4,2 is tested with one through six repetitions.
Its vector is checked explicitly for h=3,...,100, and the exact
valuation-dominance identities giving the entire h>=5 tail are checked
separately. General four-burst returns 2,h,2,h+1,2 are also tested for
h=3,...,12, with the exact composite center, positive CRT path, complete
finite exceptional valuation list and infinite-tail dominance identities.
Their slopes grow without bound with h, as used for arbitrary finite
edge-loss factors. The mathematical proof, not this finite h range, establishes
the infinite-vector statement. Pair-center resultants are checked for
3<=g<=14 and g<h<=19.

The four actual 3x-1 and 5x+1 burst cycles retain quadratic occupation
energy. The positive minus-map fixed point has the zero residual that
blocks binary reserve consumption. A directed ray with one-state local
blocks retains linear total occupation energy.

The program reports 77,112 checks. It supports the author-recorded
proofs of
[[theory/models_computation/L5114_transient_burst_block_occupation/_index|L5114]]
and
[[theory/models_computation/L5115_valuation_corrected_flow_obstruction/_index|L5115]]
and the exact decomposition in the
[[research/models_computation/exact_invariants_and_burst_ranks/sourced_resets/_index|owning sketch]].
It does not establish the global reset-survival or occupation bound.
