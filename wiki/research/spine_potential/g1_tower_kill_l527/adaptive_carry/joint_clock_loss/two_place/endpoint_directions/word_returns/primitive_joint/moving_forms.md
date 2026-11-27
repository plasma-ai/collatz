---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/moving_forms
desc: Explicit constant and moving forms distinguish positive subsums from coefficient-field nondegeneracy and give only lower price consumers.
tags: []
sources: []
created: 2026-10-28T19:44:17Z
updated: 2026-10-28T19:44:17Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/moving_forms

***

The conventions are those of [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/_index|the complete-word sketch]]. The following application takes [[../library/ru_vojta_1997_subspace_moving_targets/_index|Ru--Vojta Theorem 1.1, pp. 53-54]] as an explicit published premise with its small-height and coherent-field hypotheses; it is not a reconstruction of the underlying Subspace Theorem or a claim of cofinal upper supply. The fixed-dimensional arithmetic consumer is the specialization of Evertse Theorem 2 used in [[theory/g1_tower/L3784_rational_center_residual_charge/_index|L3784's residual charge]].

## Positivity does not imply coefficient-field nondegeneracy

Repeat the actual bank-one reset (D,K,C)=(1,2,1). For j>=2 group its
positive full-prefix terms as

    (3^j, 3^(j-1), 4^j-4*3^(j-1)).

Every coordinate and every nonempty subsum is positive. The projective
height tends to infinity. But X_0-3X_1=0 identically. With constant
hyperplanes the coefficient field is Q, so Definition 1.3 fails on every
infinite subset. This is an actual integer cyclic control, not an H1 path.
It disproves the asserted implication from positivity alone.

## Separated block coordinates

For n consecutive blocks, take the n+1 summands as homogeneous coordinates,
not the sum as an extra coordinate. The coordinate hyperplanes and the
sum hyperplane are in general position and have height zero. The successive
ternary valuations of these coordinates have gaps equal to the block's
ternary counts T_k.

If every T_k tends to infinity, no fixed rational linear relation can hold
on an infinite subsequence: the last nonzero coefficient has uniquely
smallest ternary valuation once the gaps exceed the finitely many coefficient
valuations. Thus the tuple is nondegenerate over Q.

More generally, suppose the point height is h_j=Theta(N_j), each T_k is
at least c*N_j for one c>0, and all target coefficient heights are o(N_j).
Every element of the generated coefficient field is a rational function
of finitely many coefficient ratios with fixed degree; the elementary
height rules give height o(N_j). Its 3-adic valuation is therefore o(N_j).
On a coherent subset the same unique-smallest-valuation argument proves
linear independence over that field. This is an actual sufficient
nondegeneracy hypothesis, not a positivity argument.

These macroscopic ternary blocks can be chosen on a hypothetical slow
floor path. From L3814 (P2) and m_j>=1, aS_j>=N_j-o(N_j). Since
max D_i=o(N_j), cut just after the cumulative ternary count first reaches
each multiple of S_j/n. Every block then has
T_k>=S_j/n-2 max D_i>=c_n N_j eventually. With fixed n and M,
the full common gcd is bounded by M and the largest summand is between
X/(n+1) and X, so its primitive point height is Theta(N_j).
This constructs the promised bounded-dimensional point and validates
the separated-valuation nondegeneracy condition in that slow-path case.

The exact three-block tuples, their primitive gcds, valuation gaps and
heights were computed on all controls. These finite computations do not
prove an asymptotic hypothesis for a changing family of integer realizers.
The consecutive-block excess is bounded by the block-final losses, as explained on the excursion page.

## Conditional moving-target application

Let q_0,q_j be rational centers with M+q_0>0, m_j+q_j>0 and
log H(q_0)+log H(q_j)=o(N_j), on the same fixed-M path. Take

    x_j=[3^S_j : 2^N_j : 2^N_j m_j] in P^2,
    F_j=(M+q_0)X_0-q_j X_1-X_2.

The primitive point has height h_j=N_j+log m_j, because
3^S_j M<2^N_j m_j and M>=1. By the envelope, N_j<=h_j<=aN_j+O(1).
The coordinate hyperplanes together with F_j are in general position when
q_j!=0. The primitive coefficient height of F_j is o(N_j). A zero
endpoint center can instead be handled in P^1 using
[3^S_j:2^N_j m_j] and the corresponding two-term form.

On a subsequence with log m_j>=cN_j, the P^2 tuple is nondegenerate
over the small coefficient field. If

    A_j 3^S_j + 2^N_j(B_j+C_j' m_j)=0

were a nontrivial field relation, all A_j,B_j,C_j' would have height
o(N_j). The two summands have binary valuations o(N_j) and at least
N_j-o(N_j), respectively, unless A_j is identically zero. Then
m_j=-B_j/C_j' would have height o(N_j), a contradiction. Coherence
justifies treating a nonzero coefficient as nonzero off a finite set.

On a subsequence with log m_j=o(N_j), reduce instead to

    [3^S_j:2^N_j],   (M+q_0)X_0-(m_j+q_j)X_1.

Both coefficients are small relative to the point height, and
nondegeneracy in P^1 follows directly from that height comparison.
Every infinite subsequence has a further subsequence of one of these
two types. R=0 is excluded eventually by the same binary-valuation
comparison, since both denominators and the centered source have small
height. There is no hidden zero-form exception.

Here is the conclusion, including the prices. Clear both denominators by
L, let A=L(M+q_0), V=L(m_j+q_j), and

    R=2^N_j V-3^S_j A, g=gcd(3^S_j A,R), Q=R/g.

A and L have logarithmic size o(N_j). For the P^2 tuple, the sum of
coordinate-hyperplane proximities over infinity, 2 and 3 is
3h_j-log m_j. If c is the primitive coefficient vector of F_j, the
remaining proximity sum is

    h_j+h(c)-log out(c dot x_j).

Ru--Vojta Theorem 1.1 therefore gives, on an infinite subset,

    log out(c dot x_j) >= (1-epsilon)h_j-log m_j+h(c)
                       >= N_j-epsilon*h_j.

Changing from c dot x_j to the cleared R costs o(N_j). Also
out(g)<=out(A)<=A=2^o(N_j), so division by the full content costs
only o(N_j). The P^1 case gives the same asymptotic lower bound.
Applying this reasoning to any alleged infinite exceptional subsequence
proves

    liminf log out(Q)/N_j >= 1.

This reobtains the lower consumer already supplied more sharply by
L3784. It supplies no upper price and no favorable choice of centers.
The statement is conditional on the cited published theorem; this work
does not reprove the underlying fixed-target Subspace Theorem.


## Direct two-coordinate point and consumer

L3816 gives primitive [P:Q], with P>0, Q nonzero and P+Q>0. Coordinate forms and X0+X1 have coefficient height zero and are in general position. Evertse Theorem 2 over Q, with places infinity, 2, 3 and selected place 2, gives

    out(P) out(Q) >= c_epsilon * 2^kappa * H_primitive^(-epsilon),
    kappa=v2(P+Q), H_primitive=max(P,abs(Q)).

The required nonzero subsums are P, Q and P+Q. Primitivity makes the maximum binary norm one. Let F=(M+1)H(q0)H(qj), A=L(M+q0), V=L(m+qj), and g=gcd(3^S A,2^N V). Since A<=F,

    F>=2^(N-kappa) out(P).

Indeed N-kappa=v2(g)-v2(V)<=v2(A), while out(P)=out(A)/out(g)<=out(A). Multiplying gives the fully priced lower consumer

    log2 W>=N-epsilon*h-C_epsilon,
    h=log2 H_primitive.

No growing dimension enters its constant. For unshifted rays h>=N-1. On any shifted ray meeting W<=2^((1-delta)N), the same binary charge forces kappa>=delta N and hence h>=delta N-1. The point therefore escapes every fixed rational hyperplane in P1. More generally a relation with coefficient-field height o(h) would express P/Q with height o(h), a contradiction.

For the proper convergents used in L3816, r<=2^(N-s) and b<=3^(S-t). Consequently H_primitive<=2^(N-s)*3^(S-t), so h<=N+aS. Positivity and the original envelope give aS<=aN+c. Thus h<=(1+a)N+c on one fixed source. A cofinal fixed fractional upper saving would contradict the lower consumer after choosing epsilon sufficiently small. This verifies the consumer side only.

A restarted normalized bank is not automatically the raw source in L3784's height bound. The raw source 3^w_e*m_e and the initial depth d_e must still be charged. The exact point height h above avoids that substitution.
