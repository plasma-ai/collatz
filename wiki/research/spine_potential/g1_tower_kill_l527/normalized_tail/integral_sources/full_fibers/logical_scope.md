---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/logical_scope
desc: |
  Conditional escape equivalence and integer repeated-factor forcing
  identify logical scope without prohibiting source arithmetic.
tags: []
sources: []
created: 2026-10-27T20:02:51Z
updated: 2026-10-28T00:36:57Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/logical_scope

## Escape equivalence for the explicit phase source

Use L3304's h=4 original-prefix source. Put z=2/3, t=z^m, D=4m,
k=2m(m-1)-3, e=4m-8, R=k-1 and T=e+k+8m+5. With
f_m=F_pre(z), gamma_m=2^e z^k and cleared local evaluations a,b,
the integral form on the filtered coordinate lattice Lambda_m is

$$
 W(Y)=3[b(Y+f_m)+\gamma_m a].
$$

Let P=Cfull/3^R be the complete normalized coefficient price and
N_m(p,q)=3^(D+1)(t^3|p|+|q|). L3304 gives
(601/729)N_m<=P<=172N_m, and each image coefficient is bounded by P.
Every image satisfies the original-bank congruence modulo 2^T.

For an integer w>=1, call POS-ESC(m,w) the existence of a source form
with P<2^(T-w) and W(Y) nonzero for every integer 1<=Y<2^w.
If it holds, the compatible seed nu is none of those integers:
at such a bank the nonzero integer value would be divisible by 2^T
and have absolute value less than P(Y+1)<=P 2^w<2^T.

Conversely suppose nu is not a positive integer. The rank-two norm
lattice has successive minima lambda_1<=lambda_2 with

$$
 \lambda_1\lambda_2\leq\Delta_m
 =2\,3^{R+2D+2}t^3,
$$

by the two-dimensional convex-body product bound. Here

$$
 \begin{split}
 \log_2\Delta_m&=2\log_2(3)m^2+(3\log_2(3)+3)m+1-2\log_2(3),\\
 2T-\log_2\Delta_m&=(4-2\log_2(3))m^2
 +(17-3\log_2(3))m-13+2\log_2(3)\longrightarrow+\infty.
 \end{split}
$$

Fix w. If lambda_2<2^(T-2w-2)/172, take independent forms at these
two minima. Among their combinations W_1+jW_2 for
j=0,...,2^w-1, one avoids all 2^w-1 tested integers: each integer
forbids at most one j, because independent affine forms have no common
root. Its norm is at most 2^w lambda_2, so its price meets POS-ESC.

Otherwise lambda_1<=172 Delta_m 2^(2w+2-T). The resulting first
form has price at most l_m=172^2 Delta_m 2^(2w+2-T), with
T-log2 l_m tending to infinity. If that form has a root Y0 in the
finite tested set, its nonzero slope u satisfies

$$
 v_2(\nu-Y_0)\geq T-v_2(u)\geq T-\log_2 l_m.
$$

This is impossible for all sufficiently large m, since nu differs from
each of finitely many Y0. Thus POS-ESC holds eventually for every fixed
w. Diagonalizing in w proves that cofinal POS-ESC with w tending to
infinity is equivalent to positive-integer exclusion for this source.

Only the upper price comparison is needed for the converse. An abstract
version requires an injective rank-two image, a norm controlling the
full price and image coefficients, a common congruence, and
Delta/2^(2T) tending to zero. Calling a window H1 supplies none of
these quantitative hypotheses automatically.

## What equivalence does not imply

An equivalent certificate can still prove its conclusion by additional
arithmetic information. The congruence family u nu+v=0 modulo 2^T
with nu=1/3 has the fixed form 3Y-1. It avoids all positive integer
roots and has growing precision-height saving. Its arithmetic proof
is not forbidden by an escape equivalence.

Therefore the preceding equivalence neither prohibits original-word
source arguments nor proves that L3002 or L1467 is equivalent to L527.
It also does not certify a strictly weaker keystone. A failed generic
volume argument identifies a missing arithmetic input, not the
impossibility of that input.

The separate [arithmetic scope analysis](arithmetic_scope.md) proves a
sufficient first-minimum escape criterion and a conditional spacing
lemma. Its exact metric and clock-minor controls explain why neither
criterion has an automatic converse or an all-source hypothesis.

## Rational banks and the quantifiers of a supplier

Suppose a complete source supplier produces two independent integral
forms uY+v whose common dyadic precision exceeds their fully charged
price by an unbounded amount. The same consumer excludes a fixed
rational bank a/q with q odd: use the integer au+qv, whose absolute
value is bounded by max(|a|,q) times the complete price. Its dyadic
divisor is unchanged, and two independent forms cannot both vanish.
For a rational shortcut orbit transported to the integer 3x+q map,
the depth becomes v2(a_t+q), not v2(a_t+1).

It follows that a supplier for all formal H1 words would also exclude
their odd-denominator rational banks. It does not follow that every
proof for ordinary positive integers must establish such an all-word
supplier. Necessary consequences of one actual integer orbit can
restrict the source class. In particular,
[[theory/g1_tower/L3297_cofinal_numerator_character/_index|L3297's numerator-character mechanism]]
has a numerator which is a unit modulo three and a slope divisible
by three. That form cannot vanish at an integer, although it may
vanish at a rational with denominator divisible by three. The price
input remains open, and
[[theory/g1_tower/L3301_slow_gap_formal_control/_index|L3301 prevents automatic transfer of its fixed-prime hypothesis]]
from formal H1. This is an available integer-specific input with
explicit missing premises, rather than a general exclusion theorem.

A sufficient QF supplier asserted only for hypothetical positive
divergent H1 orbits is logically equivalent to L527: the consumer
gives one direction and absence of those orbits gives the converse
by vacuity. This observation does not prohibit proving the supplier
from arithmetic properties of such an orbit. The version on all
formal H1 sources has larger quantifiers and is sufficient, but a
strict separation between the statements has not been proved here.
Neither observation establishes a strictly weaker keystone or the
relation of L1467 to L527. No external periodicity conjecture is a
premise of these deductions.

## The literal coefficient rule cannot be discarded

[[theory/g1_tower/L3310_sparse_prescribed_integer_bank/_index|L3310 constructs an exact source control]]
with the Thue support, positive coefficients of valuation exactly j,
radius of convergence 1, formal nonrationality, and one fixed ordinary
integer bank. Any prescribed finite prefix of the literal coefficients
2^j can be kept. Consequently those properties alone cannot supply the
missing arithmetic exclusion, even when the whole source and its graph
are retained.

The control is not a literal reset source. Its coefficients are
2^j b_j with positive odd b_j, whereas the actual rule
c[p_j]=(2^g_j-1)2^G_j and G_(j+1)-G_j=g_j would force b_j=1
when G_j=j. An argument using that exact relation lies outside the
control. Neither this countermodel nor an escape equivalence closes
the actual-source metric route.

Even adding the exact literal boundary identity Phi_2(1)=-1 does not
resolve that distinction.
[[theory/g1_tower/L3311_boundary_prescribed_bank/_index|L3311 preserves both this identity and a fixed positive integer bank]],
as well as every finite-prefix property above. Its finite cumulative
sums have the literal dyadic valuations, but differ from the literal
ordinary powers of two by positive odd carries. Thus a boundary-value
argument still needs the exact local reset identity, not just its
dyadic telescoping consequence.

## Normal-degree spacing and its local alternative

Formal nonrationality supplies the cofinal endpoint degrees of L3309,
but does not bound their successive ratios.
[[theory/g1_tower/L3312_plateau_normal_degree_gaps/_index|L3312 gives a literal formal H1 source with unbounded ratios]].
Its long constant-depth blocks also supply explicit positive first
forms with contact much larger than their fully charged degree.
Those forms exclude a positive integer bank for that entire word.

Thus this spacing counterexample does not create an obstruction to
every certificate. It demonstrates why a route using endpoint spacing
must handle exceptional contacts separately. A useful all-source
replacement would need a proved price and nonvanishing statement for
the actual exceptional approximants; the constant-depth calculation
does not establish one for arbitrary irregular H1 words.

## Repeated factors at an ordinary integer

Let Q be an integral polynomial of degree at most n, n>=1, and let
M be a positive integer. If

$$
 n\|Q\|_1\max(1,M)^n<2^{\min(V,V')},\qquad
 v_2(Q(M))\geq V,\quad v_2(Q'(M))\geq V',
$$

then Q(M) and Q'(M) are ordinary integers smaller in absolute value
than their respective forced divisors. Both vanish. Hence
(X-M)^2 divides Q. This is the exact integer repeated-factor
obstruction; it retains the seed-seven root. An extension to algebraic
numbers would require explicit resultant heights and embedding
hypotheses, which are not supplied here.

This conditional statement is not a counterexample to the actual
squarefree supplier at a noninteger calibration seed. Cofinal rank
and repeated-factor escape at L3002's forced height remain open.
Finite separate integer realizers never establish that an infinite
compatible dyadic seed is an ordinary integer.
