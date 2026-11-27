---
name: theory/models_computation/pair_trace/L7790_six_weight_summary_propagation/_refutation
desc: "Refutation of L7790: Full parent windows, source packing, fixed top layers and six-step suffix multiplicities do not form an invariant six-weight phase class."
tags: []
sources: []
created: 2026-10-28T04:29:02Z
updated: 2026-10-28T04:29:02Z
---

# theory/models_computation/pair_trace/L7790_six_weight_summary_propagation/_refutation

The witness is the record with `suffix: 6` in
[the retained integer profiles](../../../../research/spine_potential/fixed_source_phase_discrepancy/six_weight/evidence/assets/formal_profiles.json).
Each listed quadruple is $(r,3^o,o,c)$ for a variable cell with $o<8$.
Append the literal depth-ten word phases of heights $8,9,10$, each with
its actual multiplicity. This specifies the whole finite profile.

The [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/evidence/_index|executable checker]]
reconstructs the fixed layers by the exact even/odd phase recurrence.
It checks the binomial histogram, the positive coprime lifts, full parent
bit bounds, and all six suffix multiplicity bounds. Sorting the first
realizers $t_1\le\cdots\le t_{1024}$ and checking $t_i\ge i$ verifies
all real source-packing cuts: at a cut containing $i$ jobs,
$t\ge t_i\ge i$, hence $\lfloor t\rfloor\ge i$.

The four parent normalized hinges, for $h=7,8,9,10$, are

$$
\frac{42563}{306110016},\quad
\frac{16529672495}{33059881728},\quad
\frac{57395497}{114791256},\quad
\frac{168501829807}{1190155742208}.
$$

Every value is strictly below $1/2$. Under the exact child transport,
the depth-eleven window $h=9$, $j=4$ has normalized value

$$
\frac{16759064767}{16529940864}>1>\frac12.
$$

The comparisons are reconstructed directly from the positive endpoint
progressions, summing both endpoint parities and every lift before the
rational cut. Thus this is a counterexample to the stated implication.
The perturbed cells are not asserted to be the actual phases of any
assignment of the original integer sources. In particular no
counterexample to the literal Collatz statement follows.
