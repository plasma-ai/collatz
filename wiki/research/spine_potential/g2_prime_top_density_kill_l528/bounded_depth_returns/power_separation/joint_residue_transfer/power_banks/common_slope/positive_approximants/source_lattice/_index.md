---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/source_lattice
title: Guarded powers and the exact source lattice
desc: Positive gain is classified, two-place approximants pay an exact lattice index, and guarded word separation and weighted full-hit counts remain open.
tags: []
sources: []
created: 2026-10-28T10:26:06Z
updated: 2026-10-28T11:53:37Z
---

# Guarded powers and the exact source lattice

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/source_lattice/evidence/_index|evidence/]]: Reconstructs fixed powers, guarded cylinders, positive gain witnesses, switch heights, simultaneous lattices, primitive positive pairs and the signed and quinary controls.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/source_lattice/guarded_boundary|guarded_boundary]]: Exact terminal-depth congruences retain all intermediate anchors, while the last switch has the unique least three-adic valuation.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/source_lattice/limits|limits]]: The one-place certificate misses the first boundary, fixed polynomials retain a zero direction or pay their constant term, and sparse roots do not bound later hits.

***

The target is
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528's exclusion of a divergent positive orbit with a bounded-depth pd subsequence]].
The arithmetic argument below is restricted to P5 and its equal-count
macro languages. All new results are author-recorded; none is a whole
target proof, a general approximation barrier, or a strict-weakening
classification of its open link.

## The argument and its gaps

1. **[GAP 1: extraction.]** Extract an adequate positive induced system
   from unrestricted H2, paying depth-one returns, repeated evens,
   excursions and their entropy. No such extraction is supplied.
2. **Held, scoped consumer.**
   [[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|L1016 forces full joint hits in every sufficiently large band of an infinite positive P5 orbit]];
   [[theory/g2_divergence/L4751_shortcut_joint_count_consumer/_index|L4751 gives the conditional G consumer with its own count hypothesis]].
3. **Held, boundary descent.**
   [[theory/g2_divergence/L4100_good_root_boundary_reduction/_index|L4100 descends each full hit to a literal first boundary of a good root]].
   All sufficiently late hits on one hypothetical infinite positive
   P5 chain have the same first boundary, as shown in the
   [persistent-boundary argument](../polynomial_selection/boundary_scope.md).
4. **[GAP 2: separation.]** Exclude every exact-power full boundary
   by the guarded statement D_*(N) in [guarded_boundary](guarded_boundary.md),
   or prove an adequate uniform original-power estimate. The open
   [[theory/g2_divergence/L4776_uniform_paid_power_bank/_index|W6 paid-bank bound]]
   and [[theory/g2_divergence/L4780_uniform_macro_price/_index|D12 macro-price bound]]
   are possible suppliers, not consequences of the lemmas here.
5. **[GAP 3: coverage.]**
   [[theory/g2_divergence/L4758_canonical_boundary_coefficient/_index|L4758 supplies the representation of every finite past by a primitive period and its canonical coefficient]].
   It includes n=1, when the primitive period, Q and C grow. Uniform
   estimates paying those heights, slopes and all literal boundary
   guards are missing; representation alone is not the missing step.
6. **[GAP 4: count alternative.]** Prove a full-joint count giving
   cofinal empty bands or a sublinear sum over bands. The
   [weighted incidence identity](limits.md) exposes the missing
   lifetimes when trying to use
   [[theory/g2_divergence/L4782_fixed_family_boundary_sparsity/_index|L4782's fixed-family sparsity]].
7. **[GAP 6: ordinary source.]**
   [[theory/g2_divergence/L4769_uniform_run_cost/_index|The uniform run-cost target]]
   must pay arbitrary ordinary-source cores; the exact three-power
   normalization does not remove those cores.
8. **[GAP 5: final transfer.]** Carry a scoped arithmetic success through
   unrestricted H2 and
   [[theory/g2_divergence/L4753_bounded_depth_positive_joint_entropy/_index|L4753's positive marginal entropy obligation]].

The labels preserve the distinct obligations: no success on a prescribed
language or finite list silently fills another gap.

## What positive approximation supplies

[[theory/g2_divergence/L4784_positive_gain_rational_sign/_index|L4784 characterizes unbounded positive gain by exclusion of negative rational targets]].
For an actual infinite macro future, transport gives its two-adic code
value as -A_0/M<0, an ordinary negative rational. Thus the assertion
that every such actual future has unbounded positive gain is equivalent
to absence of such futures. There is no converse for arbitrary binary
codes without constructing an ordinary root and all literal guards.

This equivalence does not forbid the approximation strategy.
[[theory/g2_divergence/L4783_thue_morse_macro_exclusion/_index|L4783 supplies the required gain from explicit Thue-Morse structure]].
The finite [degree and sign repairs](../selection.md) remain valid
examples, but they do not establish a uniform supplier. The
[one-place cap](limits.md) also prevents that certificate alone from
deciding the first-boundary threshold.

## Retaining the original power at two places

For Z_N=7(3^N-1)/22 and a common-slope pair set
A_0=3^o(Qz_0+E_v), M=Q Delta, K=22E_v-7Q. Then

```text
22(A_0q+Mp)=7Q*3^(N+o)q+(3^o Kq+22Mp).
```

For all three pairs K>0. Imposing divisibility of the final
parenthesis by 3^(N+o) and keeping p>=0,q>=1 requires
H>=3^(N+o)/(3^o K+22M). The pairs of coefficients are
(531441,91080), (81310473,7368768), (470561481,96505992).
Useful reduced approximants to an integral two-adic target have
odd q, so this source cost receives no v_2(q) refund.

[[theory/g2_divergence/L4785_two_place_macro_lattice/_index|L4785 identifies the complete simultaneous lattice and constructs positive primitive pairs at its critical height scale]].
Its negative rational direction contains every actual candidate at
the available precision. In coordinates J=3^(N+o)ell, that
direction has (ell,q)=(-7Q^2,Q), independent of N; its original
p=-A retains the full source height. A finite census of these
directions therefore does not count the roots they contain.

The [nonlinear tests](limits.md) show why fixed norms and fixed
polynomials do not escape this direction with free precision.
Adaptive high-degree constructions using additional guarded word
data remain outside that failure statement. None is supplied here.

The specific remaining input is a word-sensitive inequality beyond
the two congruences, with source, coefficient, arity, denominator
and exceptional-set costs paid, or the weighted full-joint count.
No uniform supplier is established by the finite tests.
No impossibility theorem for W6, D12 or all same-frame approaches
is inferred from that lack of a construction.

The [coefficient-sensitive polynomial construction](../polynomial_selection/_index.md)
varies degree and matched order while retaining all lift costs.
Free evaluated quotienting recovers the ordinary residue lattice
in the tested full-index cases. L4786 instead gives a paid
two-approximant sign criterion; L4787 determines evaluation
rank through two row degrees and identifies the exact
zero-evaluation factor. The remaining input is a coefficient
bound for two integer quotient directions, with growing
single-row cases treated separately. The finite fixed-source
witnesses do not supply that bound or either coverage bridge.
