---
name: research/g0_cycles/source_context_carries/profile_selection/nonlinear_spans
desc: "All-shift tests of ordered triples and two hinges reject both constructors on the large native guards."
tags: []
sources: []
created: 2026-10-30T12:02:00Z
updated: 2026-10-30T12:02:00Z
---

# research/g0_cycles/source_context_carries/profile_selection/nonlinear_spans

***

[[theory/g0_cycles/L13140_complete_triple_profile_tests/_index|L13140]]
records the complete finite result. Its
[[theory/g0_cycles/L13140_complete_triple_profile_tests/_proof|proof]]
reduces all integer shifts and real coefficients to finite exact
pivots; no coefficient bound or chosen shift box is used.

For rotations put $E_r(i)=e_i+\cdots+e_{i+r-1}$,
$h_i^r=E_r(i)-\min_jE_r(j)$ and $Z_i^r=2^{h_i^r}X_{i+r}$.
Then $M_gZ^r=c2^{h^r}$. The first constructor sorts three independently
dyadically shifted rotations and takes the real span of their lower,
middle and upper profiles. The second takes the span of
$A,\min(A,B),\min(A,C)$, including every distinguished profile $A$.
Both allow signed coefficients.

| Source | Ordered spans | Two-hinge spans | Strict rational target |
| --- | ---: | ---: | --- |
| $122$ | 1 | 1 | native minimum $23\to19$ |
| $11222$ | 6 | 6 | none |
| $1^7 2^{10}$ | 120 | 120 | none |
| bad40 | 1161 | 1036 | none |
| relation40 | 1161 | 1036 | none |
| $5x+1$ through $17$ | 1 | 1 | native minimum $17\to13$ |
| $5x+1$ through $13$ | 1 | 1 | none |

The forty-letter words are explicit in
[the input asset](evidence/assets/profiles.json).
Each uses 29,025,000 normalized pivots for ordered spans and
25,707,000 for hinges. These are spans and pivots, not distinct
cycle counts. A separate exact row-space check covers 2430
shift-menu comparisons, including rank-deficient cases.

Enlarging a coefficient or shift box within these constructors
cannot repair the failure on these guards. This does not extend
[[theory/g0_cycles/L13116_two_rotation_envelope_bound/_index|the ordinary
two-envelope theorem]] to all triples, or exclude other signed
operations. The [integer-closure repair](integer_closure.md)
changes the operation from a real span to integral inequalities.
