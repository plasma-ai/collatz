---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic
desc: "One-source burst arithmetic for L529, with exact primitive-lattice results and the remaining all-conductor gap."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-12-09T06:46:49Z
---

# research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic

[[research/models_computation/exact_invariants_and_burst_ranks/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/evidence/_index|evidence/]]: Exact integer and rational checks of burst products, relation lattices, conductors, repetitions and native controls.

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/quantitative_scope|quantitative_scope]]: The large-Q product charge, a small-Q quantifier counterexample and an elementary finite cover.

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/_index|rectangular_images/]]: Cofinal rank two, positive paid integral descent for all conductors, and the open joint input-height and escape estimate.

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/repair_tests|repair_tests]]: Signed and two-prime repairs, fully guarded finite tapes and the exact limits of their evidence.

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/source_hankel/_index|source_hankel/]]: A one-original Hankel construction with cofinal nonvanishing and an open primitive-height estimate.

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/_index|terminal_lifts/]]: Exact weighted propagation, integer terminal restrictions, native source images and the missing cofinal price.

***

The target is [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]:
exclude every divergent positive Collatz trajectory. This argument remains
open. Its established results describe precisely what several arithmetic
constructions retain; none supplies the growing one-source estimate.
All new results are author-recorded, tier 0. Cycles remain a separate problem.

## Complete sketch and its open implication

Use complete bursts of one fixed positive odd n_0, with

\[
n_i+1=2^{k_i}v_i,\quad e_i=v_2(3^{k_i}v_i-1),\quad
n_{i+1}=(3^{k_i}v_i-1)/2^{e_i}.
\]

Put alpha=log_2(3), H_i=log_2(n_i+1), A_r=sum_{i<r}k_i and
E_r=sum_{i<r}e_i. The exact identity is

\[
H_r=H_0+(\alpha-1)A_r-E_r+\kappa_r,\qquad
\kappa_r=\sum_{i<r}\log_2\left(1+\frac{2^{e_i}-1}{3^{k_i}v_i}\right).
\tag{1}
\]

Each summand lies strictly between zero and one. A divergent integer orbit
has no repeated states: any repeated state would start a cycle. Conversely
an infinite orbit without repeats tends to infinity, since a bounded
subsequence would revisit an integer in a finite set. Every odd run and
even tail of a positive integer is finite.

On such a distinct path the reciprocal bound in
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]
limits kappa_r by K/ln(2), where K=8/(1-2^{-1/40}). This uses that claim
at author standing, not as an independently verified premise. To see the
connection directly, shift literal states to n+1: odd steps multiply by 3/2,
while an even step adds the multiplicative correction 1+1/(n+1).
Its base-two logarithm is at most 1/(n ln 2), and the literal states are
distinct. Thus divergence implies

\[
(\alpha-1)A_r-E_r\longrightarrow\infty. \tag{2}
\]

The converse follows already from (1) and kappa_r>=0: the odd endpoints
tend to infinity, and every intermediate state in a burst is at least the
smaller of its odd endpoints. This statement concerns one positive original,
not a density or a family of separately realized words.

A bound A_r<=C H_0+c r+C' with c<1/(alpha-1) would contradict (2),
since E_r>=r. A corresponding bound with cE_r in place of cr also suffices.
Likewise a cofinal deficit (A_r+E_r)-alpha A_r tending to infinity would
contradict (1) and the bounded carry. **[GAP 1]** No such paid bound on the
fixed original is established. A sufficient bound asserted only on divergent
originals is equivalent to L529: the bound excludes those originals, and
L529 makes its premise empty. No strict weakening or keystone status is claimed.

The critical version also suffices: if A_r<=(1+epsilon)H_0+C_r and
(alpha-1)C_r-E_r stays bounded above cofinally, then (2) is impossible.
In particular C_r<=r/(alpha-1)+O(1) is enough. A strict subcritical
slope is not necessary. The
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/source_hankel/_index|signed-basis and affine-Hankel continuation]]
pays a different fixed-dimensional entry cost and gives cofinal nonvanishing,
while leaving its original coefficient-height estimate open.
The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/_index|rectangular-image construction]]
gives a stronger algebraic operation: cofinal affine image rank two for
every admissible aspect and arbitrary conductors, enabling a fully paid
positive quadratic. Selected image height remains the unknown input.

## Fixed-dimensional arithmetic and the growing gap

[[theory/models_computation/sparse_transport/L5196_fixed_burst_arithmetic_budget/_index|L5196]]
gives A_r<=(1+epsilon)H_0+C_{r,epsilon} for each fixed r and epsilon>0,
uniformly over positive odd sources. Its constants are ineffective and their
growth in r is uncontrolled. Its
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|published finite-place Subspace Theorem premise]]
keeps dimension, forms and epsilon fixed; none may silently vary inside the
conclusion. The exceptional-space argument uses the exact partial-sum
valuations, not a statement that the offset coefficients are units.

The coordinates X,U_j, positions a_h and partial sums Sigma_h are defined
in [[theory/models_computation/growing_burst_arithmetic/L8170_nested_burst_relation_lattice/_proof|L8170]].
They give the product

\[
P_r=\frac{w_0}{2^D}\prod_{j<r-1}
 \frac{2^{e_j}-1}{3^{v_3(2^{e_j}-1)}},\qquad
w_0=\frac{v_0}{3^{v_3(v_0)}}.
\]

With sigma(e)=e-log_2(2^e-1)+alpha v_3(2^e-1),

\[
-\log_2 P_r=A_r-H_0+\alpha v_3(v_0)+\sum_{j<r-1}\sigma(e_j). \tag{3}
\]

Also log_2||z_r||<=alpha A_{r-1}+H_0-k_0+kappa_{r-1}.
Consequently the lower limit of (-log_2 P_r)/log_2||z_r|| is at least
1/(alpha+1) for every fixed original, and at least 1/alpha under divergence
and L6000. The cycle at 1 also satisfies the first assertion. Smallness
itself does not distinguish divergence.

For a fixed integer relation with coefficients of absolute value at most M,
rewrite X,U_j in partial sums. The resulting coefficient differences have
absolute value at most 2M. If every connecting gap e_j+k_{j+1} is at least g
and M<2^{g-1}, the lowest nonzero term has strictly smaller 2-adic valuation
than all later terms, contradicting cancellation. This excludes those
coefficients only. **[GAP 2]** No suitable bound on the exceptional
coefficients across nested dimensions, or an equivalent native conductor
restriction, follows from L5196. L5196 gives log(H_r)/r tending to zero;
it does not give H_r=O(r) or a frequency of bounded gaps.

## Repairs and exact failure points

The [quantitative analysis](quantitative_scope.md) pays both dimension and
primitive content. In the large-Q range a necessary condition is
P_primitive<=d^{-d}. Small Q still has a finite cover; its mere existence
does not control the fixed original's compatible exceptions.

[[theory/models_computation/growing_burst_arithmetic/L8171_primitive_positive_grouping_bounds/_index|L8171]]
proves a positive floor for one full group on every fixed source. For all
positive partitions on a hypothetical divergent source with e_i=1 and
bounded k_i, it also defeats the stated large-Q application eventually.
This does not exclude small-Q, signed or different form constructions.

The complete compatible relation flag in
[[theory/models_computation/growing_burst_arithmetic/L8170_nested_burst_relation_lattice/_index|L8170]]
is automatic, source-bearing and integral. Its primitive-row index is
exactly one whenever the intervening e_i lie in {1,2}; with bounded k_i
its non-anchor coefficients are bounded. Adding these conditions to an
exception count supplies no new arithmetic restriction. A formal fixed
anchor n_0=3 with nonperiodic labels even has all those properties but
fails its first conductor. This refutes the flag-only implication, not
an implication retaining every native positive-integer guard.

A unimodular repair also preserves the obstruction exactly. Send a primitive
z to e_0 by U in SL_d(Z), and write V=U^{-1}. Its first column is z.
Then (L composed with V)(e_0)=L(z) at each place. Products and twisted
heights are unchanged; every joint determinant is multiplied by det(V)=1,
so the joint determinant height remains one too. The word is carried in
V and the transformed forms. Restriction to the axis leaves dependent
forms and gives no nontrivial one-dimensional Subspace conclusion.

[[theory/models_computation/growing_burst_arithmetic/L8172_real_completion_product_floor/_index|L8172]]
shows that the real completion gap exceeds one, and its natural two-form
product exceeds one even after granting algebraicity of the limit. Under
divergence, the bounded logarithmic carry makes (n_t+1)/theta_t have a
finite positive limit, so its hypothesis is available with L6000.
Taking the floor of the gap does not repair the orbit: on the long OOE
prefix the limiting gaps are 5,7,10, approached from below by the finite
completions, whose floors 4,6,9 have the wrong parities.

[[theory/models_computation/growing_burst_arithmetic/L8174_repeated_word_conductor_charge/_index|L8174]]
adds real native content: t repetitions of a word with denominator 2^s
force 2^{ts} to divide its fixed source defect. **[GAP 3]** No occurrence
and amortization theorem forces enough such repeated words on every
nonperiodic trajectory, with their distinct defects charged once to the
original. The local flag does not force that input. This is the best
remaining repetition repair, rather than an inferred frequency law.

The [additional repair tests](repair_tests.md) preserve signed elimination,
two-prime prefix forms, the long-gap panel and the exact short-chain guards.
They distinguish failed applications from untested general possibilities.

## Minimal hard instance and successor input

For K_h=sum_{i<h}k_i define

\[
F_h=3^{K_h}v_0+
 \sum_{j<h}(2^{e_j}-1)2^{a_j}3^{K_h-K_{j+1}}. \tag{4}
\]

The full native conductor requirement is

\[
v_2(F_h)=a_h\quad\hbox{for every }h,\quad
v_0\hbox{ one fixed positive odd integer}. \tag{5}
\]

Conversely, (5) makes v_h=F_h/2^{a_h} positive odd. The identity
F_{h+1}=3^{k_h}F_h+(2^{e_h}-1)2^{a_h} then reconstructs
3^{k_h}v_h-1=2^{e_h}(2^{k_{h+1}}v_{h+1}-1), with each valuation exact.
Thus these are necessary and sufficient conductors, not a relaxed congruence.

Already e_i=1 and k_i in {2,3} is an unexcluded test class here. Every
burst expands positive endpoints by at least 9/8, and its formal flags are
saturated with bounded rows. Each finite label tape has a positive realizer,
but the least realizers can change with its length. An exclusion must show
that no fixed positive v_0 satisfies all of (5), or derive a restriction
strong enough to pay the drift. Settling that subclass would still leave
unbounded k or longer tails. It is not asserted to contain every divergent
trajectory, to exist as an infinite positive trajectory, or to be an
independently confirmed weaker win.

The useful successor question is a source-sensitive restriction outside the
automatic relation lattice: either an occurrence theorem that amortizes
L8174, or new forms with a gain even on these e=1 tapes. Merely counting
subspaces, adding the word's source anchor, or subtracting a lattice-index
logarithm without changing and paying the forms does not supply it.

## Interfaces and controls

| Interface | Content supplied here |
|---|---|
| content_crosslevel | Exact primitive gcd and row-index formula; no cumulative cross-level supplier. |
| variable_gap | Exact valuation-gap lemma at fixed coefficient height; no sourcewise drift bound or assumed compression input. |
| pair_trace_r5 | Full literal replay on finite original/companion fixtures; no all-source continuation or occupation estimate. |

The native controls retain q and c in (qn+c)/2: positive 3x-1 cycles
through 5 and 17, and 5x+1 cycles through 13 and 17. The relation flag
exists on them; its index can be one or larger. The repeated-word defect
is zero on their actual periods, so the positive expanding-word exclusion
does not remove them. The 5x+1 prefix from 7 is only a finite carry test,
never evidence establishing divergence. Positive offset grouping and the
completion gap explicitly use the positive-one carry and native multiplier.

## Evidence and standing

Read the five linked author proofs for their universal statements. The
[evidence entry](evidence/_index.md) checks the finite arithmetic with exact
integers and fractions; decimal logarithms are diagnostic only. From the
repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/evidence/main.py
```

The command runs in about one second in the prepared Python environment,
without network, Lean or a private source path. It proves no infinite
trajectory statement and awards no independent verification tier.
