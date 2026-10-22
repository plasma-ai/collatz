---
name: theory/g2_divergence/L919_affine_prefix_rank_rigidity/_proof
desc: |
  Reduce weak affine-prefix descent to 207 homogeneous inequalities;
  an exact nonnegative rational identity forces every rule drop to zero.
tags: []
sources: []
created: 2026-10-21T06:59:27Z
updated: 2026-10-21T06:59:27Z
---

# theory/g2_divergence/L919_affine_prefix_rank_rigidity/_proof

This proves [[theory/g2_divergence/L919_affine_prefix_rank_rigidity/_index|L919]] at author
standing. The statement is a scoped result in the SAT route,
not the bounded-depth divergence exclusion.

The interpretation retains the whole representation.
[[theory/g2_divergence/L917_positive_residue_rewrite_simulation/_index|L917
supplies the exact labeled rules and valid language]]. Specialize to
depth two, so `M=8`. For each of the 40 digit symbols
choose real coefficients `A_(q,a),C_(q,a)`. At an exact positive
incoming prefix `p=q modulo 8`, assign cost

\[
 c_{q,a}(p)=A_{q,a}p+C_{q,a},\qquad
 F(w)=\sum_i c_{q_i,a_i}(p_{i-1}).                     \tag{A}
\]

Require every digit cost to be nonnegative on every such positive
prefix. Rational coefficients could be cleared by one common
denominator, making `F` a natural-valued rank. Allowing arbitrary
real coefficients here only enlarges the feasibility problem.
Assume `F` is weakly nonincreasing on **every** valid local rewrite.

**Exact result.** Under these assumptions every rewrite leaves
`F` unchanged. In particular (A) supplies no strictly decreasing
rule, even for relative termination. No finite lexicographic tuple
of costs of this same form proves termination either.

Here is the complete reduction to the retained rational certificate.
Let `p_q=q` when `q>0` and `p_0=8`. Nonnegativity of a digit cost
is exactly the pair of linear inequalities

\[
 A_{q,a}\ge0,\qquad p_q A_{q,a}+C_{q,a}\ge0.           \tag{N}
\]

For an exchange or dynamic rule, write its cost drop as `up+v`.
The prefix before the changed block is unchanged, and the suffix
costs cancel because the outgoing numerical prefix is unchanged
for an exchange; dynamic rules have no suffix. Weak decrease at
every `p=p_q+8j`, `j>=0`, is exactly

\[
 u\ge0,\qquad p_q u+v\ge0.                            \tag{W}
\]

Every positive integer `p` has a binary representation from the exact
left boundary one. Thus each prefix in these inequalities occurs in
a valid word: the conditions impose no extra reachability assumption.
For a left conversion the sole condition is its drop at the exact
prefix one; its untouched suffix has the same incoming integer.
These give 207 homogeneous linear inequalities in
80 real variables: 80 from (N), 96 from the 48 exchanges, three
left-boundary inequalities, and 28 from the 14 dynamic rules.
There is no coefficient bound or solver dimension cutoff in this
reduction.

Let `J` be the 127 rule rows, excluding (N), and let `r_i` denote
the linear form on the left of each of the 207 inequalities. Define
`D=sum_(j in J) r_j`. The retained file
`evidence/assets/affine_prefix_dual.json` beside this claim specifies 69 nonzero
nonnegative rational multipliers `lambda_i` and satisfies the exact
identity of linear forms

\[
 D+\sum_i\lambda_i r_i=0.                             \tag{C}
\]

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/evidence/_index|checker]]
constructs every row from the numerical rule specification, checks
that `J` is exactly the complete rule-row set, verifies the signs
of the multipliers, and adds all 80 coefficients using rational
arithmetic. It uses no solver. A changed multiplier is rejected by
its negative control. Thus (C) is a finite, independently replayable
certificate of the conflicting inequalities, not an unsupported
solver verdict.

If all 207 inequalities hold, (C) forces `D=0`, so every rule row
is zero. In (W) this forces both `u=0` and `v=0`. The left drops
are zero as well. Every valid rewrite therefore preserves (A).
For a lexicographic tuple, its first coordinate must be weakly
nonincreasing on every rewrite, hence is invariant by this argument.
Apply the same reasoning to each subsequent coordinate. No finite
tuple can strictly decrease.

This conclusion depends on nonnegativity of **each local cost**,
affineness in the incoming exact prefix, additive composition, and
these 40 residue-labeled symbols. It does not cover a signed local
cost whose whole-word sum has a separate positivity proof, costs
nonlinear in the prefix, a refinement of the label modulus, or
noncommutative matrix products. Nor does it cover a domain restricted
by an unproved infinite-future condition.
