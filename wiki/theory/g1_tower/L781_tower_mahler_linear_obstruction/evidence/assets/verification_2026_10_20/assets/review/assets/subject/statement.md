[cut]

statement: |
  Define the cascade tower runs as follows. For each i>=1 put
  L_i=2^(i+4), kappa_i=25(i+1), u_0=3L_i; while u_(h-1)>kappa_i,
  set D_h=floor((u_(h-1)-3)/5) and u_h=u_(h-1)-2D_h-2,
  stopping at r_i. Concatenate (D_(r_i),...,D_1,L_i), in that order,
  over i=1,2,..., to obtain d_0,d_1,... . Put S_-1=0,
  S_j=sum_(h=0)^j d_h and H_*(x)=sum_(j>=0) 2^j x^(S_j).
  For every pair of integers b>=2, m>=0 and P_0,...,P_m,Q in Q[x], the
  formal identity sum_(a=0)^m P_a(x)H_*(x^(b^a))=Q(x) implies
  P_0=...=P_m=Q=0. In particular the order-4, degree-64 dyadic box
  contains no nonzero relation.

  More generally, this implication holds for H(x)=sum_(j>=0)2^j x^(S_j)
  whenever S_j are strictly increasing positive integers,
  S_(j+1)-S_j tends to infinity, and there exist indices k_i tending
  to infinity such that S_(k_i+R)/S_(k_i) tends to 1 for every fixed
  integer R>=0.

  Consequently there is no finite vector G of formal Laurent series
  over Q, integer b>=2, rational-function matrix A and vector P,
  rational-function row R and scalar r satisfying
  G(x)=P(x)+A(x)G(x^b) and H_*(x)=r(x)+R(x)G(x).
  This excludes every finite common-base affine exponent grammar,
  preserving its signed coefficients and recovering the grouped total
  rational-linearly, for q consecutive tower blocks, for every fixed
  q>=1 and every residue-class start. The block telescope and the
  meaning of this class are given in the Conventions paragraph.
  This is a formal-series obstruction, not a statement that the
  2-adic number H_*(2/3) or the tower seed is irrational or nonintegral.

[cut]

## Conventions and scope

Let `a_i` be the first run index in block `i`, and `b_i=a_(i+1)-1`.
The signed block polynomial is

\[
 F_i(x)=\sum_{j=a_i}^{b_i}2^j
          \bigl(x^{S_{j-1}}-x^{S_j}\bigr).
\]

For fixed `q>=1` and `1<=a<=q`, grouping consecutive blocks means
`B_m=sum_(i=a+mq)^(a+(m+1)q-1) F_i`, `m>=0`. Its total is
`1+H_*-sum_(i<a)F_i`. A finite affine exponent grammar here means a
finite vector equation with fixed rational-function coefficients at one
integer base, as stated, whose rational-linear output is this total.
Fixed maps `E -> bE+t` with fixed signed weights are included through
monomial matrix entries; finite negative shifts are allowed as Laurent
coefficients. No invertibility of `A` is assumed. A finite set of powers
of one base is included by the explicit state enlargement in the proof.
An exponent-set correspondence without the coefficient identity is not a
repackaging in this class.

The word has one leading zero and one zero between successive one-runs.
Its carry-derived seed identity is
`-nu(w*)/2-1=H_*(2/3)`. The proof re-derives this identity, including its
finite terminal term. It uses the literal construction from
[[research/spine_potential/g1_tower_kill_l527/leads/reanchor_realizer_pinch/_index|THEOREM T's tower definition]],
and does not assume that page's H1, DIV*, or realizer assertions.
L601 and L696--L699 are context, not premises.

[cut]

Value-only identities, nonlinear systems, systems at noncommensurable
multiple bases, and infinite or level-dependent systems remain outside
the conclusion. Nonintegrality of the actual tower seed remains open.

[cut]

