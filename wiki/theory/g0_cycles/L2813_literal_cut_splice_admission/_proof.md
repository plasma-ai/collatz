---
name: theory/g0_cycles/L2813_literal_cut_splice_admission/_proof
desc: "Literal endpoint and seam identities with full integer cancellation and primitive-period guards."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2813_literal_cut_splice_admission/_proof

***

For a positive-exponent word v define C_v=sum_i m^(k-1-i)2^S_i and
D_v=2^a-m^k. Composition along an actual source arc u from x to y gives
2^a*y=m^l*x+d*C_u. Its repeated word therefore has fixed point

\[
 z=\frac{dC_u}{D_u}=x+\frac{2^a(y-x)}{D_u}.
\]

Since x,y are integers and D_u is odd, z is integer if and only if
D_u divides y-x. This keeps every prime power. At internal offset t<l,
the resulting phase is

\[
 z_t=X_{i+t}+m^t2^{a-S_t}\frac{y-x}{D_u}.
\]

When admitted, the correction is an even integer because a-S_t>=1.
Thus the phases are odd and every literal row has exactly exponent e_t.
Alternatively, all rotated carry expressions are integral together because
D_u is prime to 2m. All rotated carries are positive, giving sign(d/D_u).

For an ordered list of arcs, concatenate their literal affine expressions.
Writing L_t and B_t for cumulative length and total, carry composition gives

\[
 dC_{u_1\cdots u_q}
 =\sum_t m^{L-L_t}2^{B_{t-1}}
       (2^{a_t}X_{j_t}-m^{l_t}X_{i_t}).
\]

Regrouping consecutive endpoints, with the last joined to the first, yields

\[
 dC_{u_1\cdots u_q}=(2^B-m^L)X_{i_1}
 +\sum_t m^{L-L_t}2^{B_t}(X_{j_t}-X_{i_{t+1}}).
\]

This proves z=X_i1+R/D_target and the exact integer test D_target|R.
For any positive-exponent word, the rational fixed phases have odd numerator
and denominator after reduction. If one phase is integer, cyclic rotation
preserves admission: the identity 2^e C_rot=m C+D implies D|d*C_rot
whenever D|d*C. This gives all integer
phases and exact valuations. Sign follows from the positive carries.

For two arcs u:i->j and v:h->ell the same formula becomes

\[
 z=X_i+\frac{2^{a_u}}{D_{uv}}
 \left(2^{a_v}(X_\ell-X_i)+m^{l_v}(X_j-X_h)\right).
\]

The two-arc expression need not close either arc separately. The general
identity permits reordered or overlapping arcs; a claimed period decrease
still needs the emitted length L to be smaller than the original primitive
source period. The evidence's disjoint arcs and strict submultisets are
particular finite tests, not necessary hypotheses of the identity.

For the inverse, retain the full source word rotated to i_1, with determinant
D_s and carry C_s, and the emitted target word with determinant D_t and carry
C_t. Then d=z D_t/C_t and

\[
 X_{i_1}=z\frac{D_t C_s}{D_s C_t}.
\]

This recovers every source row after the source decoration is restored.
It does not claim finite fibres without that decoration, or that arbitrary
target data admit an integer source.

Actual target primitive period is at most its presented length L. Positivity,
integer admission and nonconstancy therefore give period descent when L<K.
For ordinary unit forcing, a constant positive target is exactly 1, whose
word is a repetition of (2); this exception must be rejected. Modulo D_t,
the seam defect R is still d*C_t. The identity does not itself force that
residue to vanish from whole-source closure.
