---
name: theory/g1_tower/L3859_original_unit_toll_mass/_proof
desc: Proof and exact scope of L3859.
tags: []
sources: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:40:00Z
---

# theory/g1_tower/L3859_original_unit_toll_mass/_proof

The [[theory/g1_tower/L3859_original_unit_toll_mass/_index|claim card]] states the complete hypotheses and standing.

The least binary exponent in the suffix is b_i, and its least q exponent
is zero. Every toll is supported only at these two primes, so d_i=2^b_i.
For i<m, the tail sum_(j>i)t_j has binary valuation exactly b_(i+1):
its first term is the unique term with that valuation. Since z has
larger valuation, P_i=z-sum_(j>i)t_j has the same exact valuation.
All terms in P_i are divisible by q^p_i, including the source. Hence

    2^b_(i+1)q^p_i divides P_i,
    0 < 2^b_(i+1)q^p_i <= |P_i| <= V_0.

This is the i-th summand of B. Summing proves the bound. A zero prefix
is already excluded by the endpoint-clock hypothesis. Without it,
(X_0,t_1,t_2)=(1,-1,2^20) has P_1=0; its endpoint clock equals the
last toll clock. That example refutes pointwise prefix payment without
the hypothesis, not the stated theorem or even the coarser V_0 bound.

The toll ideal is d_1=1. By L3858 every integer output tuple is feasible,
and its continuous mass is at most 2V_0+sum |Y_j|. Its integer excess
is at most 2(r-1)(m-1)V_0. The polynomial assertion follows.

## Actual source charts

For the shortcut qx+c map, q in {3,5}, c in {-1,1}, use
y=(q-2)x+c. An odd letter gives y'=qy/2; an even letter gives
y'=(y+c)/2. The complete length-n identity is therefore

    2^n y_n=q^O y_0+sum_even_letters c 2^t q^(O-O_t),

where O_t counts preceding odd letters. These tolls have strictly
increasing binary clocks and weakly decreasing q phases. Divide by
the complete common smooth factor, including the initial odd-run
factor and any final common q phase. When the endpoint and source
are nonzero, the displayed hypotheses hold. Nothing replaces y_0
by a new starting bank for successive prefixes.

The number of even letters is at most n. For a fixed ordinary initial
source with a fixed finite initial odd run, the normalized binary
endpoint exponent N is at least n minus that fixed initial length.
Thus m=O_source(N). Positive inputs have V_0=z; signed controls require
V_0 itself. The negative-toll chart is y=x-1, and the five-map chart is
y=3x+1. They satisfy the algebra without an H1 conclusion.

All shallow original letters remain. There can be O(N) of them, so this
does not give ell=o(N) comparison nodes. A grouped-row norm can only
be replaced by the raw-row norm after pricing that conversion.
