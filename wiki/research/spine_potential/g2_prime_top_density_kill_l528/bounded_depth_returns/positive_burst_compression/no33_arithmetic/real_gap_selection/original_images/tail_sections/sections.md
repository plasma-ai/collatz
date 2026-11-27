---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/tail_sections/sections
title: "Integral sections, failed shortcuts and exact remaining costs"
desc: "Symbolic descent, specialization, long jets and cofactor prices separate algebraic existence from a useful affordable section."
tags: []
sources: []
created: 2026-10-29T22:16:24Z
updated: 2026-10-29T22:16:24Z
---

# Integral sections, failed shortcuts and exact remaining costs

***

Use the [whole sketch](_index.md), [[theory/models_computation/burst_compression/L12728_explicit_terminal_profile_character/_index|the explicit principal character]]
and [[theory/models_computation/burst_compression/L12729_symbolic_zero_image_descent/_index|the exact symbolic descent]]. All arguments here are
author-recorded. The open input is a useful integral section with its entire
cost paid; none of the algebraic reductions below is asserted to supply it.

## Complete residual sections

Write the full zero-one coefficient system before eliminating any equation.
At an integral unit pivot solve x_v=sum_w a_vw x_w. This is a bijection
between the integral solution lattices before and after elimination. HNF of
the remaining matrix, with its unimodular transform, gives a complete
integral residual basis. All original coordinates are then recovered by
substitution, so both boundaries and every coefficient equation remain.

An uncancelled price follows from the same relations. Assign p_w=1 to the
residual free variables and propagate
p_v=sum_w |a_vw|p_w in reverse elimination order. If their coefficients
are bounded by F, then

    H(R)<=F max_k sum_(coordinates (k,e)) p_(k,e).

This prices the whole lift; cancellations may make its actual height
smaller. Reducing the residual basis before lifting is legitimate when
the basis change is unimodular. It gives upper bounds only. The retained
implementation checks the transformation and every reconstructed row.

For a character chi, let c list its values on a complete residual basis.
HNF of this column gives one vector with value g=gcd(c), and the other
rows form the entire character kernel. Adding integer combinations of
those kernel rows preserves the character exactly. A reduced section of
gZ still needs its complete lifted H measured. Even g=1 supplies no
height estimate. At the expensive order-ten first cutoff the character
has valuation one while its retained lift has 430-bit H.

## Symbolic descent does not solve specialization

Let a=8n+2. Identically zero symbolic G factors as
R=(3S-2Y^a)W. Under the cutoff hypothesis, L12729 proves
Lambda_0(W)=...=Lambda_n(W)=0 and a height-nonincreasing descent by
7n+2 shifted-degree units. Coordinatewise vanishing at q=8/9 likewise
allows integral division by 9Y-8 without increasing H.

[[theory/models_computation/burst_compression/L12730_zero_slack_mixed_original_kernel/_index|The zero-slack mixed family]] survives both normalizations:
R=Z+(9Y-8)V, with Z in the symbolic zero image, has R(q)=Z(q) nonzero
and G_R nonzero, while both evaluated originals remain zero. This
counterexample holds at every n>=35 on one fixed zero word. A rule
requiring positive linear slack for such cheap zero-original controls is
false; that is an overrestriction of the control, not a barrier to useful
rows elsewhere in the same lattice.

There is nevertheless an exact, unpriced specialization decomposition.
Let K_0(q) be the rational vectors supported on 0,...,2n-1 killing
Lambda_0,...,Lambda_n at q. The injective map w -> (3S-2q^a)w lands
in the zero-original subspace of ker T(q). [[theory/models_computation/burst_compression/L9978_general_original_rectangle_consumer/_index|L9978 gives original-pair rank two]]
and point-kernel dimension n+1, so the latter subspace has dimension
n-1. The domain has at least 2n-(n+1)=n-1 dimensions. Injection and
inclusion prove equality and surjectivity.

[[theory/models_computation/burst_compression/L12111_primitive_circuit_specialization/_index|L12111 supplies specialization-spanning polynomial lifts]]
applies to this polynomial matrix, including its extra row and support
restriction. Thus any integral polynomial kernel row R with zero complete
original pair has, after an integer denominator clearing, a decomposition

    cR=(3S-2Y^a)W+(9Y-8)V, c a nonzero integer,
    Lambda_0(W)=...=Lambda_n(W)=0, TV=0, W_(2n)=0.

Indeed choose a polynomial lift of w, multiply by c to clear its rational
coefficients, and divide the remaining coordinatewise zero-at-q row by
the primitive polynomial 9Y-8. The kernel equation of V follows by
division in an integral domain. This proves algebraic existence only.
No bounds for c, the profile windows, H(W), or H(V) are supplied. A
priced version is a missing repair of the mixed obstruction. Even that
would address only the zero pair, whereas the consumer must avoid the
entire actual pin line A-(1+b_0)B=0.

## Prescribing a long formal jet can impose unnecessary cost

Normalize at the bottom minima and take pivot columns 2,4,...,2n.
The formal free-column-zero solution U_0=1, other free coordinates zero,
has

    ord U_(2j)=delta_j,
    delta_j=sum_(i=1)^j(epsilon_(8n-i+1)+epsilon_(8n-i)),
    lc U_(2j)=(-1)^j.

For Cramer's numerator, the strictly Monge even-column matrix has a
unique minimum matching. Rows i<=j use column 2(i-1), contributing
exponent epsilon_(8n-i+1)+epsilon_(8n-i); later rows use column 2i,
contributing zero. The cofactor sign is (-1)^j. The denominator's
constant coefficient is one. The augmented tail determinant has the
same unique minimum property, giving a unit tail at
Phi(1-n)+delta_n. Since delta_n<=2n, prescribing all normalized
coefficients through 2n is sufficient, but often unnecessary.

The proposed all-word cutoff t=3n for this prescribed jet is false.
The [complete scalar-ideal tests](finite_sections.md) include exact zero
ideals at order four. Increasing t repairs those particular cases.
Reducing the prescribed length to delta_n gives additional cheaper
repairs; changing the free coordinate to 2n-1 reduces the sufficient
length to at most one. Finally L12728 needs only one character value,
not the other jet coordinates. The full-rank edge cutoff in L12106
still rules out uniform subquadratic acquisition of every point direction,
but it does not rule out a cheap useful character.

## Cofactor existence and the limits of common factors

L12728 constructs a unit-character cofactor with raw H<=n! but a
cubic cutoff. The primitive order-sixteen version remains unpaid even
after removing all common integer content. A different circuit on the
identical prefix is paid. This is the exact failure of that construction's
price, not a lower bound on the flexible useful minimum.

For the free-column-zero formal jet, one can also multiply its cofactor
row by the truncation P_K of 1/det A modulo Y^(K+1). This is an exact
integral section with scalar one. L12107's weighted inverse estimate
at radius 1/16 bounds each inverse row norm by three. Diagonal conjugation
preserves the determinant, so Hadamard bounds |1/det A| by 3^n there.
Coefficient estimates give

    ||P_K||_1 < 3^n 16^(K+1),
    H(cofactor row times P_K) <= n! 3^n 16^(K+1).

This controls height while leaving the cubic cofactor degree. The
retained exact sections include TM orders 4,6,8 with cutoffs 33,89,193,
and the fixed random order-eight prefix at cutoff 185. Complete-lattice
sections on those same words have substantially smaller costs.

Multiplication by any common polynomial nonzero at q scales both
originals by one rational number. Fully primitive integer normalization
removes it, so it cannot improve the projective primitive original pair.
If the common polynomial vanishes at q, it instead kills the point row.
Polynomial denominator clearing alone is therefore not a repair of an
unpaid projective circuit.

## Other invalid inferences

A fixed-profile congruence sublattice defined by a threshold
W_0+21n+10 contains all sufficiently large Y-shifts of any certified
row. Multiplication by Y^j adds 3j to both the actual first-tail valuation
and the row's input minimum, preserving the cancellation excess and H.
Membership in that sublattice is thus not deep row-relative cancellation,
zero originality or an inherent height penalty. The actual certificate
must use the row's own order.

Likewise the first minimum of L12731 can lie in the character kernel;
a small image index or rational rank does not bound a useful section;
and a large HNF representative is not a lower bound for its coset.
The elementary maximum-minor logarithmic bound for a full residual
basis is of cubic order (up to a logarithm), too large for the quadratic
credit. No structural quadratic bound for a useful residual section is
proved here. The bottom and top charts supply small local data, but their
joint integral polynomial closure remains the missing step.
