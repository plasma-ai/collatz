---
name: theory/models_computation/pair_trace/L9191_exponential_trace_cycle_bound/_proof
desc: "Complete argument and scope for L9191."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L9191_exponential_trace_cycle_bound/_proof

***

Let a positive odd cycle have length ell and minimum z. Put
Pi=product_cycle(1+1/(3x)). The contribution from source z at time m*ell
is z^(-p)*Pi^(-pm). An exponential bound therefore implies
Pi^(-p/ell)<=r. Since every cycle point is at least z,

    -log(r)/p <= (1/ell)log Pi <= log(1+1/(3z)),

which proves the minimum bound. For arbitrary r it does not by itself
exclude all nontrivial cycles.

For p_*=log_2(5/2), p_*<4/3, because (5/2)^3<2^4. Also
Z_*=(2/3)*3^(p_*-1)<(2/3)*3^(1/3)<29/30, the latter inequality
following from (29/20)^3>3. If all odd points of a cycle were at least
21, every one-step trace ratio would satisfy

    (3x/(3x+1))^p_* >= (63/64)^p_*
                    > (63/64)^2 > 29/30 > Z_*.

Its periodic contribution could not be bounded by C*Z_*^k. Every odd
integer at most 19 reaches 1, as witnessed by the following complete
odd paths (shared suffixes are repeated only where useful):

    1; 3,5,1; 5,1; 7,11,17,13,5,1; 9,7,11,17,13,5,1;
    11,17,13,5,1; 13,5,1; 15,23,35,53,5,1;
    17,13,5,1; 19,29,11,17,13,5,1.

Thus no nontrivial cycle remains. The assumed bound also gives H->0;
[[theory/models_computation/pair_trace/L9188_source_exhaustion_balance/_index|L9188 identifies this with no divergence at retained finite-completion scope]].
So this particular rate proves the whole conjecture and is stronger than
the no-divergence objective. It is not asserted as an available estimate.

For the finite-atom remainder, every remaining source is at least 65 and
its first-step trace ratio is (3y/(3y+1))^p_*. Therefore

    Q_1/Q_0 >= (195/196)^p_* > (195/196)^2 >29/30>Z_*.

This is an actual-source counterexample, not an auxiliary residue law.
It does not refute accumulated slack, a more detailed state, or a bound
on the total normalized trace. Subtracting entire residue classes instead
of these 32 physical source atoms would be a different remainder.

The proof uses positive cycle points and their actual original weights.
For 3x-1 the carry sign reverses. For 5x+1 the relevant normalizer is
not subcritical, and no divergence conclusion or exclusion of its
ordinary cycle is imported. A uniform rate is an unproved hypothesis,
not a consequence of strict trace loss.
