---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/finite_support_cycle_rigidity
desc: >-
  Exact polynomial fixed-vector rigidity is equivalent to L526. The
  Hardy-index supplier fails by L1130. L1131 rules out fixed-depth
  generalized-flow quotients, monotone weights fail the Fredholm test,
  and a kernel-one observation quotient leaves cycle-span faithfulness open.
tags: []
sources: []
status: open
created: 2026-10-24T09:25:00Z
updated: 2026-10-24T13:06:49Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/finite_support_cycle_rigidity

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/finite_support_cycle_rigidity/boundary_quotients|boundary_quotients]]: Fixed-flow quotients and monotone diagonal weights fail the Fredholm repair. A positive cyclic-observation quotient has kernel one but merges all normalized cycle sums; complex-span faithfulness remains essential.

***

**Target and standing.** Prove
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]: every positive
periodic point of the shortcut map `T` is `1` or `2`. The target is open.
The exact polynomial formulation below is equivalent to it; it is not
a weaker keystone. The proposed tool acting on this formulation was a
finite index for its Hardy-space transfer operator. That supplier is
false by [[theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/_index|L1130]],
an author-recorded theorem at tier 0. No independent examination or
solution of a cycle-exclusion case is claimed here.

## The whole argument and its gaps

For a word `u` of length `N` with `O` odd steps at zero-based positions
`d_0<...<d_{O-1}`, composing the shortcut branches gives

\[
T_u(x)=\frac{3^O x+c_u}{2^N},\qquad
c_u=\sum_{j=0}^{O-1}3^{O-1-j}2^{d_j}.
\]

This follows inductively by appending an even or odd step. Any positive
cycle therefore satisfies

\[
x(2^N-3^O)=c_u,\qquad 2^N-3^O>0.
\]

Integrality of `x`, rather than rational closure alone, is essential.
To retain it, encode an actual cycle `C` by `P_C(z)=sum_{n in C}z^n`.
On positive-exponent polynomials define `L(z^n)=z^{T(n)}`. Then
`LP_C=P_C`. Splitting a polynomial into its even and odd terms gives
the exact equivalent identity

\[
2P(z^2)=P(z)+P(-z)+z\bigl(P(z^3)-P(-z^3)\bigr). \tag{1}
\]

Conversely every polynomial fixed vector is a linear combination of
positive cycle indicators. The `ell^1` proof below gives this for
arbitrary real or complex coefficients. Thus L526 is equivalent to
every positive-exponent polynomial solution of (1) being a multiple
of `z+z^2`.

The attempted implication chain is:

1. The composition and polynomial identities are proved and preserve
   the actual positive integer states.
2. **[GAP 1] Polynomial rigidity.** Show that (1) has no other finite
   support. This is equivalent to L526, uniformly in degree and in the
   number `m` of maximal odd/even blocks.
3. **[GAP 2] Finite-index supplier.** Extend `L` to `ell^2`, use the
   computable adjoint fixed space, and bound `dim ker(I-L)` by one.
   This stronger premise is false: L1130 constructs infinitely many
   independent fixed vectors inside the known basin of `{1,2}`.
   Moreover `I-L` has nonclosed range, so no finite Fredholm index
   exists for this operator.
4. **[GAP 3] Repair by summability or positivity.** Restrict to `ell^1`
   or to nonnegative `ell^2` vectors. Their classification below is
   proved, but counting the surviving cycle indicators remains exactly
   the unknown in GAP 1. The `ell^1` range is also nonclosed.
5. **[GAP 4] One- and two-block calibration.** The ordering relaxation
   fails on the rational witnesses below. The exact index mechanism
   fails at GAP 2, and the repairs give no new divisibility constraint
   on the displayed one- and two-block systems. They do not reprove
   those calibration cases by this mechanism.
6. **[GAP 5] Quotient the incoming flows.**
   [[theory/g0_cycles/L1131_finite_depth_cycle_quotient_obstruction/_index|L1131]]
   proves that any closed invariant quotient by a subspace of
   `ker((I-L)^r)`, for a fixed finite `r`, still has infinite kernel
   and nonclosed range. This repair is false.
7. **[GAP 6] Change the diagonal norm.** The
   [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/finite_support_cycle_rigidity/boundary_quotients|boundary-quotient analysis]]
   proves that every monotone positive weight keeping `L` bounded
   still leaves `I-L` non-Fredholm. Literal integer balanced prefixes
   give the required weakly null approximate fixed vectors.
8. **[GAP 7] Preserve enough cycle information.** A bounded positive
   cyclic-observation quotient has a one-dimensional fixed space and
   preserves every cycle polynomial individually, yet maps all
   normalized cycle sums to the same vector. Affine cycle controls
   refute the general dimension inference from individual survival.
   For this particular quotient, faithfulness on the complex cycle span
   is equivalent to L526 and remains unproved.

If GAP 1 closed, the polynomial of any hypothetical nontrivial cycle
would give a contradiction, proving L526. No failed supplier is used
as a premise in that conclusion. Every gap is either the still-open
target-equivalent statement or has its exact failure identified.

## The Hardy-space obstruction

L1130 uses actual integer inverse branches. For every odd `y>1` not
divisible by three, two choices among `a=2,4,6` or `a=3,5,7` yield
larger odd predecessors `(2^a y-1)/3` also not divisible by three.
These give binary trees with bounded shortcut edge lengths.

Trees rooted at `r_k=(4^k-1)/3`, `k>=2`, `3` not dividing `k`, lie
in the trivial basin. Depth-`d` weights `2^{-d}` define vectors `f_k`
with `||f_k||_2^2<=2k+13` and `(L-I)f_k=e_1`. Hence `f_k-f_2`
are independent fixed vectors. They are signed and have infinite
support, not extra cycles. The complete construction, limit estimates
and nonclosed-range proof are in the
[[theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/_proof|claim's proof]].

This sharpens the specific gap in the
[[research/g2_divergence/zeta/realized_zeta_atomicity_l269/leads/neklyudov_index_twin_audit/_index|Neklyudov index lead]]:
the relevant index cannot be a finite Fredholm index. The source's
Theorem 4.4 on page seven of arXiv v9 motivates this test; no result
of that source is imported as a premise. Its
[[../library/neklyudov_2021_functional_analysis_collatz/_index|source card]]
records the limited print inspection. This is not a review of the
paper's Bergman-space or hypercyclicity arguments.

## Summability repair

On `ell^1`, `L` is a contraction. If `La=a`, then pointwise
`|a|<=L|a|`. Both sides have the same finite total sum, so equality
holds in every coordinate. Thus `|a|` is a finite invariant measure
on the deterministic graph.

For a nonperiodic vertex `n`, the sets `T^{-j}({n})`, `j>=0`, are
pairwise disjoint: any common element would give a positive return
time of `n`. Invariance gives each set mass `|a(n)|`. Finiteness
forces `a(n)=0`. On a cycle, the invariance equations now force a
constant coefficient, since all external predecessors have zero
mass. Conversely every combination of cycle indicators with
`sum_C |C| |a_C|<infinity` is fixed. This proves the polynomial
converse as well.

The repair removes incoming signed mass but does not determine which
cycles exist. It also fails to restore closed range. Put

\[
v_M=\frac1M\sum_{j=2}^{M+1}e_{2^j}.
\]

Each support vertex is transient and enters `{1,2}`, so every `ell^1`
fixed vector vanishes there. Consequently

\[
\operatorname{dist}(v_M,\ker(I-L))=1,
\qquad \|(I-L)v_M\|_1=\frac2M.
\]

If the range were closed, the bounded inverse theorem on the quotient
by the kernel would give a constant bounding the first quantity by
the second. This contradiction proves nonclosed range on `ell^1`.

## Positivity repair

For a nonnegative `ell^2` fixed vector `a`, invariance gives
`a(T(n))>=a(n)`. If the forward orbit of `n` never repeats and
`a(n)>0`, infinitely many distinct coordinates are at least `a(n)`,
contradicting square summability. If `n` enters a cycle from outside,
summing the invariance equations over that cycle shows that all
external incoming mass is zero. Monotonicity along the finite path
then forces `a(n)=0`. On cycles the coefficients are constant.

Thus the nonnegative fixed cone consists exactly of nonnegative
combinations of cycle indicators with `sum_C |C| a_C^2<infinity`.
The signed vectors of L1130 do not refute this assertion. They show
why a total Hilbert-space kernel bound cannot count its extremal
rays. Classifying this cone remains equivalent to L526; no positive
spectral or compactness theorem with verified hypotheses closes it.

## Rational controls and the first calibration

On rationals with odd denominator, parity means the parity of the
reduced numerator. There are actual positive rational shortcut cycles

\[
\frac15(19,31,49,76,38),\qquad
\frac15(23,37,58,29,46).
\]

Their words are `11100` and `11010`, with respectively one and two
maximal odd/even blocks. Both have `2^5-3^3=5` as cycle denominator.
Their minima are `19/5` and `23/5`; the smallest gaps between sorted
states are `7/5` and `6/5`. They refute the relaxation that positivity,
closure and real spacing at least one imply triviality. They do not
refute an assertion retaining exact membership in the integer lattice.

For actual integer blocks, start the `i`th odd run at
`x_i=b_i 2^{k_i}-1`, with `b_i` positive odd and `k_i>=1`.
After its maximal `k_i` odd steps the value is `b_i 3^{k_i}-1`.
Following `ell_i>=1` even steps gives the next block, so

\[
2^{k_{i+1}+\ell_i}b_{i+1}-3^{k_i}b_i=2^{\ell_i}-1. \tag{2}
\]

The oddness of each `b_i` makes the indicated odd run maximal; the
next starting value is odd, making the even run maximal. For one
block this reduces to

\[
b(2^{k+\ell}-3^k)=2^\ell-1. \tag{3}
\]

For two blocks, use the two equations (2) with indices modulo two.
Writing `K=sum k_i` and `E=sum ell_i`, multiplication of the block
ratios yields

\[
0<(K+E)\log2-K\log3
=\sum_i\log\frac{b_i-3^{-k_i}}{b_i-2^{-k_i}}
<\sum_i\frac1{b_i2^{k_i}-1}. \tag{4}
\]

The upper bound follows from `log(1+t)<t` and
`0<2^{-k_i}-3^{-k_i}<2^{-k_i}`. These identities are derived here.
They supply no new estimate uniform in the number of blocks.
The rational controls have respectively `b=3/5,k=3,ell=2`, and
`b_1=7/5,b_2=17/5,(k_1,ell_1,k_2,ell_2)=(2,1,1,1)`.
Their rational `b_i` pinpoint the lost integrality condition.

The known one- and two-block exclusions are not being refuted.
Substituting the established Diophantine proof for a failed index
calibration would not show that the new supplier works. The finite
support dictionary has not supplied a new proof of either exact
block system's exclusion.

## Controls and integrality

For the affine shortcut map with odd branch `(p n+c)/2`, the identity
becomes

\[
2P(z^2)=P(z)+P(-z)+z^c\bigl(P(z^p)-P(-z^p)\bigr).
\]

The
[[theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/evidence/_index|exact diagnostic]]
checks the positive `3x-1` cycles through `5` and `17`, the positive
`5x+1` cycles through `13` and `17`, and the negative `3x+1` cycles
through `-1,-5,-17`. Negative states use Laurent exponents, outside
the positive-polynomial target. The positive affine controls use
their own `p,c`, rather than the `3x+1` operator. No exclusion of
these controls follows from the argument.

Integrality enters through the positive integer exponents and through
the literal integer inverse children in L1130. Its obstruction holds
on individual known positive integer orbits, not only on rational
or 2-adic cycles, a density, or a family of formal words.

## Failure log and possible replacements

The intended uniform cycle bound fails because its ambient fixed
space is infinite-dimensional even in one known basin. Passing to
`ell^1` removes the unwanted flows but leaves a nonclosed range;
positivity removes them but leaves the target-equivalent cone
classification. This decides against repeating the unchanged
Hardy-index supplier. It does not obstruct all polynomial or operator
methods, and it supplies no conclusion about distinct Diophantine
or divisibility approaches.

The attempted
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/finite_support_cycle_rigidity/boundary_quotients|boundary repairs]]
now have precise obstructions. Fixed generalized-flow quotients retain
an infinite kernel and nonclosed range. Every monotone diagonal reweighting
with bounded transfer is non-Fredholm. A one-dimensional observation
quotient exists, but its cycle-span faithfulness remains exactly L526.
The spectral computation itself supplies no tool for that arithmetic property.

A different operator or non-diagonal topology must explicitly preserve
complex linear independence of genuine cycle sums. First test it on the
distinct affine-control cycles and on the exact balanced integer packets;
it must retain the former and remove the latter obstruction. Individual
cycle survival, even integer-lattice injectivity, does not suffice for a
complex-dimension argument. No concrete construction meeting these
requirements is supplied.

An arithmetic degree-lowering operation on (1), preserving nonnegative
integer coefficients, is another unconstructed mechanism. Its first test
is action on both exact block systems (2)-(3), with a reason it cannot
act on the rational witnesses after denominator clearing. The related
root-factor representation writes a finite cycle as the simple positive
integer roots of monic even-state and odd-state factors E and O. If N is
the number of states and k the number of odd states, exact closure gives

\[
2^N E(X)O(X)=E(2X)\,3^k O((2X-1)/3).
\]

Conversely the identity, with the stated simple disjoint integer roots
of prescribed parities, makes their union a union of actual cycles. It is
an exact dictionary, not a new exclusion. A content, resultant, or root-order
constraint must use the integer-root hypothesis; rational-root controls
also obey the scalar identity. No such constraint is established here.
The remaining distance is still polynomial rigidity, equivalent to L526.
