---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/endpoint_limits
title: "Endpoint arithmetic and the fixed-source gap"
desc: "Two-adic ordinary-source equivalence, exact linear-form and Fourier limits, corrected GE arcs and a complexity floor."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Endpoint arithmetic and the fixed-source gap

***

The endpoint formulations retain the same ordinary source and its sign.
They expose the missing input but do not prove that all real, nonlinear,
Fourier or certificate methods are exhausted.

## The two-place condition and the real endpoint

[[theory/g2_divergence/L11093_two_adic_ordinary_binary_source/_index|L11093]]
characterizes an ordinary infinite binary source by
$\Phi_2(e)=\sum e_j(b/a)^j=-ay_0/M$ in $\mathbb Z_2$, with
$y_0$ a positive ordinary integer. Necessity uses the integral future
guards; sufficiency uses
$\mathbb Z[1/2]\cap\mathbb Z_2=\mathbb Z$. An arbitrary formal binary
word is not an ordinary source.

For the canonical $M=a-b$ family, arbitrary nonconstant tails satisfy

$$
a\epsilon_n=-e_n+(1-x)\sum_{j\ge1}x^{j-1}e_{n+j},\qquad
x=b/a,\qquad |\epsilon_n|<1/a.
$$

The corresponding nearest-integer sequence is integral only when the
ordinary-source condition holds. This formal real-tail freedom supplies
no integrality theorem and no universal prohibition on coupled real
arguments.

[[theory/g2_divergence/L11094_integer_annihilator_length/_index|L11094]]
proves the exact integer annihilator length $a+b$, by its nonzero endpoint
coefficients. The real normalized multiplier infimum is $a$, but its
coefficients do not preserve integer linear forms. The uniform triangle
estimate stops short of the literal threshold $1/a$; a more structured
error relation is not excluded.

Define $E(r)=\inf_{\eta\ne0}\limsup_n\|\eta r^n\|$. The canonical arc
equivalence of
[[theory/g2_divergence/L11089_ordinary_arc_equivalence/_index|L11089]]
gives

$$E(a/b)<1/a\ \Longrightarrow\
\text{a positive canonical path exists}\ \Longrightarrow\ E(a/b)\le1/a.$$

For the first implication choose an $\eta$ with smaller limsup, change
its sign if necessary and shift past a finite prefix. Equality is not
decided by this sandwich. For $9/8$ the canonical family is exactly $M=1$.
For GE_bin the additional coset is $y_0=106\pmod {115}$, and for the
third language the scaling $z=139y$ requires $z_0=0\pmod {139}$.
The existence implication does not supply these cosets. A strict lower
bound $E>1/a$ would suffice to exclude every canonical path, hence the
restricted ones. Scaling by 139 scales both charges and prices; the
scaled comparison is with 139, not with 1.

## The complete one-step GE envelope

For GE_bin the two admitted state residues modulo $14720=128\cdot115$
are 2176 and 10111. In the canonical real representation the tail lies
in $(0,x)$ at digit 0 and $(1-x,1)$ at digit 1. Thus the centers of
$y+f$ are 2176 and 10112. Their differences around the circle are
7936 and 6784.

A nonzero rational scaling constant modulo one on each state residue
cylinder has the form $k/14720$. For $k>115$, one component alone has
width $k/(243\cdot115)>1/243$. For $1\le k<115$, the center difference
is $62k/115$ modulo one, with circular distance at least
$1/115>2/243$. At $k=115$ the centers coincide, and the opposite tails
have combined width $2/243$. Negative $k$ reflects the same picture.
Thus none of these one-step envelopes fits a closed arc of width $1/243$;
the minimum among the potentially relevant positive scalings is $2/243$.
The exact rational circular-cover check includes noncoincident placements.

This is a statement about the complete one-step cylinders, not about a
smaller set selected by an additional infinite-source restriction. The
comparison theorem of Artūras Dubickas, *Powers of a rational number
modulo 1 cannot lie in a small interval*, Acta Arithmetica 137 (2009),
Theorem 1, requires a closed interval of length $1/a$ and coprime
integers $1<b<a<b^2$. Its
[[../library/dubickas_2009_powers_small_interval/_index|recorded statement supplies that threshold]],
not a narrowing premise. The literal width has not met it.

## Repetition supplies a floor, not the missing ceiling

[[theory/g2_divergence/L11095_ordinary_repetition_complexity/_index|L11095]]
proves exact factor/residue equivalence and
$p(m)\ge(\log b/\log(a/b))m-O(1)$ for an ordinary positive infinite word.
The slopes for $9/8$, $243/128$ and $2187/2048$ are about
17.654848, 7.569102 and 116.110299. A direct substitution argument gives
the sufficient Thue-Morse ceiling $p(m)<6m$, excluding that specified
word in all three sparse scopes.

The unknown ordinary word has no proved ceiling here. Computability or
determinism does not imply low subword complexity. The 2-adic Cantor
dimension $1/t<1$ does not exclude a specified positive integer. No
ceiling or pointwise avoidance theorem is inferred from either fact.

## Absolute Fourier loss and the phase-retaining repair

[[theory/g2_divergence/L11096_absolute_fourier_admission_floor/_index|L11096]]
proves the exact normalized absolute Fourier floor 1 and the nontrivial
frequency floor $1-(2/b)^N$. The origin has exactly one binary
representation, so orthogonality proves these inequalities without
numerical integration. For $9/8$, the exploratory all-frequency L1
means through $N=7$ are
1.256835, 1.595541, 2.029373, 2.582967, 3.288292, 4.186493, 5.330160.
These floating values are normalization tests, not asymptotic bounds.

Keeping every phase gives the exact indicator recursion

$$
A_{N+1}(y)=
\sum_{\substack{e\in\{0,1\}\\b\mid ay+Me}}A_N((ay+Me)/b),\qquad A_0=1.
$$

It has at most one summand and no contraction factor. The unresolved
pointwise statement is $A_N(y)=0$ for some $N$ for each fixed positive
ordinary source in the specified scope. A uniform finite depth over
all positive sources is false because $y=b^N$ survives $N$ zero steps;
these changing sources do not refute the fixed-source statement.
The negative canonical fixed point, positive signed cycle and complete
affine three/five controls are retained in the exact recursion tests.

Absolute values discard needed phase information, but restoring it alone
returns the scoped admission problem. No phase-cancellation estimate for
one fixed positive source is supplied. The failure is this estimate,
not a theorem against every Fourier method.

## Literal prices, controls and the recognized problem

With $\ell=h+K+1$ and $Q=(\|B\|_1+|B(1)|)/2$, the three prices remain:

| scope | full original-source price | standing |
|---|---|---|
| GE_bin, $(243,128,115)$, $y_0=106\pmod {115}$ | $\Xi243|q|/128^\ell+Q/243^K$ | open |
| $\{110,101\}$, $(9,8,1)$ | $\Xi9|q|/8^\ell+Q/9^K$ | open |
| $\{11110111000,11110110100\}$, $(2187,2048,1)$ | $\Xi2187|q|/2048^\ell+Q/(139\cdot2187^K)$ | open |

The original GE source has exactly its 18 integral transitions, T1 its
250-digit complete guard, and both additional literal fixtures their
eight normalized transitions. The nested trace has one fixed 254-digit
source. No formal continuation or changing CRT seed pays any of them.
The complete T1 unpaid direction, signed positive cycles, and native-five
source 14743768 with $q=847,u=1$ and anchored price 1 remain controls.

The precise published implication is termination of the restricted
ceiling map (1.1) in Artūras Dubickas and Michael J. Mossinghoff,
*Lower bounds for Z-numbers*, Mathematics of Computation 78 (2009),
1837–1851, DOI 10.1090/S0025-5718-09-02211-X, at respectively

$$
(p,q,S)=(243,128,\{0,127\}),\quad
(9,8,\{0,7\}),\quad
(2187,2048,\{0,221\})
$$

implies the corresponding literal exclusion. The first instance is
stronger than GE_bin because it has no extra coset restriction.
The actual problem definition, not Proposition 3.1 or a general
termination theorem, is used. The [literal scope account](../source_classes/scope.md)
retains the published source and exact direction. No separate recognized
open-problem implication for the selected quotient-price bound is known
here, and no individual-target classical $3/2$ implication is asserted.

The three literal languages do not form a proved exhaustive H2 cover.
Unrestricted-H2 extraction and the direct native affine Div-H2 estimate
remain separate open links. The source-dependent cumulative upper bound
in [the quotient construction](quotient_prices.md) is also unknown.
