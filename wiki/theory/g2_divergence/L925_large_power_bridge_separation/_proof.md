---
name: theory/g2_divergence/L925_large_power_bridge_separation/_proof
desc: |
  A strict two-adic valuation ladder makes Evertse's four-term estimate
  applicable. Mechanical carry bounds then price both the odd and even
  steps of a separating actual word and give the macroscopic spacing law.
tags: []
sources: []
created: 2026-10-21T06:55:00Z
updated: 2026-10-21T06:55:00Z
---

# theory/g2_divergence/L925_large_power_bridge_separation/_proof

This is Plasma AI's author-recorded proof of
[[theory/g2_divergence/L925_large_power_bridge_separation/_index|L925's
bridge estimate and spacing implication]]. The logarithms below have
base two unless a place absolute value is displayed.

## Strict valuation separation

Use the notation of part (a). Since 2^B>C>=|y| and s>=2,

\[
 \begin{split}
 v_2(M_4)&=v_2(y),\\
 v_2(M_3)&=B+v_2(y),\\
 v_2(M_2)&=E+v_2(z),\\
 v_2(M_1)&=E+A+v_2(z)
 \end{split}
 \qquad
 v_2(M_4)<v_2(M_3)<v_2(M_2)<v_2(M_1).              \tag{1}
\]

The middle inequality follows from E>=2B and v_2(y)<B;
the other two use A,B>=1. Every nonempty subset therefore has
a unique term of smallest two-adic valuation. Its sum is nonzero.
In particular W is nonzero and v_2(W)=v_2(y). No assertion of
genericity or omission of exceptional subsums is needed.

## The fixed-source small-sum estimate

Use Evertse, *On sums of S-units and linear recurrences*, Compositio
Mathematica 53 (1984), 225--244, Theorem 2, display (14), on
printed page 228. Over the rational field, put n=3 in the source's
notation, take S to consist of the infinite place, 2, 3 and all
prime divisors of the integers 1,...,C, and take its subset of places
T to consist of the infinite place alone.

The four signed nonzero integers M_i are S-units. Their place
absolute values satisfy the product formula, so

\[
 \prod_{i=1}^4\prod_{v\in S}|M_i|_v=1.
\]

The source requires every nonempty subsum, including the whole sum,
to be nonzero; (1) supplies exactly that hypothesis. Its vector norm
over the rational field is H=max_i|M_i|. Consequently (14) gives

\[
 |W|\ge\kappa(C,\epsilon)H^{1-\epsilon},
 \qquad \kappa(C,\epsilon)>0.                       \tag{2}
\]

The finite prime set is fixed before the exponent data are chosen.
There is no variable coefficient, variable number of terms or
point-dependent epsilon in this application. This proves part (a).

## Actual bridges, with their carries retained

For a word w, let c_w be its affine carry and delta_w its conductor.
An actual prefix w^q starting at a positive integer x has the integer
lift y_w=(delta_w*x-c_w)/2^(q*length(w)); geometric summation gives

\[
 \delta_w T^{q|w|}(x)=c_w+3^{q|w|_1}y_w.             \tag{3}
\]

Integrality of the lift follows from the actual parity guards: after
m steps the numerator is divisible by 2^m, and delta_w is odd.
Equivalently, multiply the affine formula for w^q by delta_w
and reduce modulo 2^(q|w|). The remaining odd multiplier is a power
of three.

For the actual concatenation u^r h v^s, let b end u^r. Then

\[
 \delta_u b=c_u+3^{rK}y,\qquad
 2^Lx'=3^Jb+c_h,\qquad
 \delta_vx'=c_v+2^{sB}z.
\]

Eliminating b and x' gives exactly

\[
 \delta_u2^{L+sB}z-\delta_v3^{J+rK}y=W,
 \quad
 W=\delta_v3^Jc_u+\delta_u\delta_vc_h-\delta_u2^Lc_v. \tag{4}
\]

Its expansion is the four M_i of part (a). Thus (2) applies once
2^B>C and s>=2. Formula (4) uses the actual separating word and
both original signed lifts. In particular the middle carry term is
not discarded.

## A height bound that charges the separator's letters

Write

\[
 P=\max(2^A,3^K),\qquad Q=\max(2^B,3^N),\qquad
 R_h=2^{L-J}3^J.
\]

For a cyclic mechanical word of length A and weight K, the number
o_i of ones before position i satisfies o_i>=iK/A-1. This follows
by writing a rotated prefix count as the difference of two ceilings
with arguments separated by iK/A. The carry term at a one in
position i is therefore at most

\[
 2^i3^{K-o_i-1}
 \le 3^K(2^A/3^K)^{i/A}\le P.
\]

There are K<=A terms. Hence c_u<=AP, and likewise c_v<=BQ.
Also |delta_u|<=P and |delta_v|<=Q. For an arbitrary length-L,
weight-J bridge, write p_i for the position of its i-th one,
indexed from i=0. Since p_i<=L-J+i,

\[
 c_h=\sum_{i=0}^{J-1}2^{p_i}3^{J-i-1}
 \le2^{L-J}(3^J-2^J)<R_h.                           \tag{5}
\]

For J=0 the empty sum is zero and the strict final inequality still
holds. Both 3^J and 2^L are at most R_h. Substitution into (4)
gives the uniform upper bound

\[
 0<|W|\le(A+B+1)PQR_h.                             \tag{6}
\]

On the other hand the actual four-term height is exactly

\[
 H=\max\{|z|2^{L+sB}P,\ |y|3^{J+rK}Q\}.            \tag{7}
\]

These bounds hold for all rotations. The bridge has not been sorted
or replaced: (5) is an upper bound for its actual carry.

## Long repetitions force a macroscopic separator

It suffices to prove the sequential form. Consider any sequence of
pairs in part (b) with A,B,r,s tending to infinity and one fixed C.
Put alpha=log_2(3), beta=alpha-1>0, and

\[
 a=rA,\qquad b=sB,\qquad S_*=\max(a,b),\qquad
 R_*=a+b/\beta.
\]

Here S_* tends to infinity, A+B=o(S_*), and the near-critical bands
give alpha K=A+O(1), alpha N=B+O(1). Thus rK alpha=a+o(S_*).
Equations (6)--(7) imply

\[
 \begin{split}
 \log_2|W|&\le L+\beta J+o(S_*),\\
 \log_2H&=\max\{L+b,\ \alpha J+a\}+o(S_*).          \tag{8}
 \end{split}
\]

Suppose, for a fixed eta>0, that L<(1-eta)R_* holds along
an infinite subsequence. Since S_*<=R_*<=(1+1/beta)S_*, this
subsequence has L=O(S_*) and consequently log_2H=O(S_*).
For each fixed epsilon>0, (2) gives

\[
 \log_2H-\log_2|W|
 \le\epsilon\log_2H-\log_2\kappa(C,\epsilon).
\]

Divide by S_*, take a limsup on this subsequence, and then let the
fixed epsilon tend to zero. This order is legitimate: its constant
is divided by S_* before epsilon is changed. It yields
log_2H<=log_2|W|+o(S_*), in the sense that the positive part of
the difference is o(S_*). Combining the two alternatives in (8)
with this inequality gives

\[
 \beta J\ge b-o(S_*),\qquad L-J\ge a-o(S_*).
\]

Adding gives L>=a+b/beta-o(S_*)=R_*-o(S_*), contrary to
L<(1-eta)R_* and R_*>=S_*. Therefore

\[
 \liminf L/R_*\ge1.                                \tag{9}
\]

If a uniform Q(C,eta) in part (b) did not exist, choose a violating
pair with min(A,B,r,s)>=q for every integer q. This would be a
sequence contradicting (9). This proves the stated uniform threshold.
It does not make the threshold effective.

## Source boundary and mathematical limits

The held primary copy is the Numdam digitization of Evertse's 1984
paper. Theorem 2 and its exact subset condition on printed page 228
were checked against the page image. Its height and valuation conventions,
and the complete proof in section 2, printed pages 230--234, were read
in the held transcription; the choice of linear forms on page 232 was
also inspected on the image. That printed display repeats membership
in its set of selected place embeddings in both cases; the coordinate
form belongs to the complementary case in the ensuing product identity.
This typographical issue is not used as a theorem premise. No source
file is changed, and no independent verification of the published proof
is claimed. The original proof of Schlickewei's Subspace Theorem used
there remains unread. The result is used at its published qualitative
strength, with no effective constant inferred from it.

All actual orbit arguments above concern finite, genuinely realized
segments. Div, H2 and NT are not hypotheses of this spacing theorem.
To exclude their fixed-orbit conjunction, a supplier still needs both
events, one common lift ceiling, and an incompatible upper bound for
their separator, or a separate argument for the sparse-event and
absent-inventory complements. A cofinal set alone gives no such upper
bound. The theorem is not a claim that any divergent orbit exists.
