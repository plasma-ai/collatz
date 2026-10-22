---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/interpretation_tests
desc: |
  A positive expanding block defeats finite-residue polynomial value
  ranks. An exact rational dual certificate forces every weak additive
  affine-prefix cost at depth two to be invariant under every rule.
  Noncommutative word interpretations remain outside both tests.
tags: []
sources: []
created: 2026-10-21T06:46:04Z
updated: 2026-10-21T06:46:04Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/interpretation_tests

These tests decide which interpretations can carry the termination
link of the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/_index|SAT
sketch]]. Both negative results below are author-recorded. They
concern specified ranks on all valid positive words. They do not
exclude a proof confined to a divergent orbit, nor every matrix
interpretation of a word.

## Fixed-residue polynomial value ranks

[[theory/g2_divergence/L918_fixed_residue_polynomial_rank_obstruction/_index|L918]] rejects every finite lexicographic
natural-valued rank whose coordinates are polynomials in the value
selected by any fixed residue modulo 2^k, k>=3. Its
[[theory/g2_divergence/L918_fixed_residue_polynomial_rank_obstruction/_proof|proof]] uses the actual positive 110 family
2^(k+3)m-5, which returns to its residue with a larger value. The local
steps respect depth two. This is a finite positive control, not an
infinite positive realization of the negative cycle.

**Post-mortem.** Increasing degree, finite dimension or fixed binary
modulus cannot repair this class: the first nonconstant polynomial
must eventually increase on the expanding return. Retain positions or
substantive information about the actual future instead.

## Additive affine costs of actual prefixes

[[theory/g2_divergence/L919_affine_prefix_rank_rigidity/_index|L919]] rejects every additive cost at B=2
that is affine in each exact incoming prefix and nonnegative at each
individual digit. A cost weakly decreasing on every valid rewrite is
invariant on every rewrite. Its
[[theory/g2_divergence/L919_affine_prefix_rank_rigidity/_proof|proof and retained rational certificate]]
reduce the class to 207 homogeneous inequalities in 80 real variables.
The exact nonnegative dual identity forces all 127 rule-slack rows
to vanish. It therefore also rejects finite lexicographic stacks and
relative rule removal within the class, without any coefficient bound.

**Post-mortem.** Sound finite labels do not supply dissipative additive
accounting. Enlarging coefficients or choosing a smaller set of strict
rules cannot repair this cone. A replacement must escape additive
composition or local nonnegativity, or use other positive-integer
information. Signed local costs with separately positive total,
nonlinear costs, refined labels and noncommutative word maps are not
excluded. Neither result covers an unproved restriction to a divergent
future.

## A matrix class outside the obstruction

One explicit remaining sufficient certificate uses, for each labeled
digit `s`, an affine map `F_s(z)=M_s z+v_s` on `N^d`, with
`M_s,v_s` nonnegative integer arrays. Compose a word in the order
`F_(s_1) o ... o F_(s_l)`, opposite to numerical evaluation of
digits, and use the scalar rank

\[
 R(w)=e_1^T F_w(0).
\]

For exchanges require both matrix and vector differences to be
componentwise nonnegative. For terminal rules require the vector
drop at zero to be componentwise nonnegative. For a left conversion
require only its first matrix row to be nonincreasing and its first
constant coordinate to drop by at least one. These exact inequalities
make every rewrite weakly decrease `R`, and every left conversion
strictly decrease it. Nonnegative prefix matrices preserve the
weak inequalities; a left conversion has no prefix context.

After only finitely many left conversions, the remaining system
terminates: each dynamic rule reduces the number of binary digits
by one, and after finitely many such rules only exchanges remain,
which decrease inversions. Hence such a certificate would prove
termination on the valid positive language. The argument supplies
its own context justification and uses no unread interpretation
theorem.

A four-dimensional coefficient-box experiment with entries in
`{0,1,2}` produced no depth-two certificate. No proof object for
its infeasibility is retained, so this is only an unsuccessful
discovery test, not an additional obstruction theorem. The same
box at depth one exhausted its allotted search without a verdict;
the depth-one calibration is the explicit rank on the linked page,
not a claimed matrix success. The source's Section 4.3/Table 1
reports different finite searches and gives no exhaustive
nonexistence result for this class.

The open construction is such a word interpretation, or another
actual-positive-orbit mechanism, for every finite `B`. A successful
fixed dimension or coefficient box at one `B` would not give that
parameterized construction. The local finite inequalities are a
concrete algebraic route, but neither their solvability nor an
induction in `B` is established here.

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/typed_word_bounds|typed terminal-boundary construction]]
retains a two-coordinate depth-one natural certificate and develops
the weaker coercive-bound alternative. L921 rejects the additive
affine-terminal template, including affine storage certificates;
L922 proves the conditional boundedness consumer. General coupled
maps remain open in both versions.

## A bare precedence order already fails calibration

Another attempt orders the labeled digits by a strict total precedence
and uses the following recursive comparison of unary words, with a
common variable as their final argument. The comparison `A u > B v`
holds if `u >= B v`, or if `A` has higher precedence than `B` and
`A u > v`, or if `A=B` and `u>v`. A nonempty word is larger than its
final variable. The test seeks to orient every rule strictly by this
comparison; it is narrower than a general well-founded word order.

At `M=4`, use the following names for distinct symbols:

\[
 A=f_1,\ B=1_2,\ C=0_1,\ D=t_3,\ E=t_1,
 \ F=2_3,\ G=2_1,\ H=t_2.
\]

Six actual auxiliary rules suffice:

```text
A B -> C D       E F -> G E       H C -> B D
D F -> F D       L C -> L E       L G -> L A H
```

The last three force `D>F`, `C>E`, and `G>A,H` in precedence.
The rule `E F -> G E` forces either `E>G` or `F>G,E`.
For words with disjoint symbol sets, the recursive comparison also
requires the largest left symbol to outrank the largest right symbol.

If `E>G`, then `C>E>G>A,H`. The first rule forces `B>C`, after
which neither `H` nor `C` can outrank `B`, contradicting the third
rule. Otherwise `F>G,E`, so `D>F>G>A,H`. The first rule forces
`B>D`, the third forces `C>B`, and the first then cannot hold.
This proves the precedence conflict without trusting a solver verdict.

**Post-mortem.** The failure uses no terminal dynamics and already
occurs at the proved depth-one calibration. It is a limitation of
this stipulated symbol-precedence comparison, not a depth-two or
all-depth obstruction. The auxiliary count order in L917 escapes it,
as do the typed affine calibrations. A repair must change the order's
structure, rather than choose another total precedence. The surviving
coercive word-bound route does not consume this comparison or an
external theorem about its well-foundedness.
