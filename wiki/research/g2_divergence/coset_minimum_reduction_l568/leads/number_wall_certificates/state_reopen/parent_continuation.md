---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/parent_continuation
desc: |
  At arbitrary repetition count, exact 2-adic and 3-adic criteria decide
  following parents and possible positive parent predecessors. Any actual
  adjacent parent forces a large signed lift. Cropping and bounded local
  recentering do not supply a small-lift replacement.
tags: []
sources: []
created: 2026-10-21T02:00:28Z
updated: 2026-10-21T02:00:28Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/parent_continuation

**Standing: author-recorded mathematics by Plasma AI, tier 0.**
[[theory/g2_divergence/L885_signed_lift_parent_continuation/_index|L885]]
gives a pointwise substitute for the short-window floor at every
repetition count. Suppose an actual positive orbit starts with
w(u+v)^r and has nonzero signed lift

\[
 y={\delta x-c\over2^{rA}},\qquad X=T^{rA}(x),\qquad d=v_2(y).
\]

For the positive unimodular source words, its exact criterion is

\[
 X\text{ begins with }w(u)\iff d\ge A_u,\qquad
 X\text{ begins with }w(v)\iff d=A_v-1.
\]

Either actual continuation therefore gives
|y|>=2^min(A_u,A_v-1). On near-critical brackets this tends to
infinity. The same endpoint matches the periodic word for exactly d
bits before exiting. L885's proof derives these facts from the exact
Wronskians, actual branch guards and the endpoint identity; it does
not assume an orbit inventory.

The result contradicts one uniform lift bound on any common cofinal
set of such continued events, independently of r. It does not prove
an all-address window minimum or supply those events from Div/H2/NT.
The short-window alternative is
[[theory/g2_divergence/L884_source_sensitive_inverse_window_floor/_index|L884]].

## A growing Farey-word recoding meets the other prime

The standard growing recodings of w^r are w(u)w^r and w^r w(v).
They are mechanical words at coordinates u+r(u+v) and r(u+v)+v,
by repeated Farey concatenation. Appending v needs L885's forward
condition. Prepending u requires an actual positive predecessor of x;
this is a different, 3-adic boundary condition.

For a parent i its only possible predecessor is
n_i=(2^(A_i)x-c_i)/3^(K_i). L885 proves that it is a positive
integer realizing the parent word precisely under the following tests:

\[
 \begin{aligned}
 P_u(x)&\iff 2^{A_u}x>c_u\ \text{ and }
 y\equiv2^{A_v-1-rA}3^{K_u-1}\pmod{3^{K_u}},\\
 P_v(x)&\iff 2^{A_v}x>c_v\ \text{ and }\ 3^{K_v}\mid y.
 \end{aligned}
\]

The first requires v_3(y)=K_u-1 and the second v_3(y)>=K_v.
Together with the forward criteria, any actual preceding or following
parent forces

\[
 |y|\ge\min\{2^{A_u},2^{A_v-1},3^{K_u-1},3^{K_v}\},
\]

which grows on the near-critical brackets, uniformly in r. No new
conductor floor is needed for this pointwise conclusion. The
predecessor tests describe existence; if several predecessors are
possible, they do not choose the past of one fixed orbit.

**Post-mortem of the growing-word repair.** Increasing word length
avoids the bounded-recoding height obstruction below, but the natural
Farey extensions require these actual parent contexts. The retained
first-target y=-1 event has no positive u or v predecessor and
neither parent follows it. Thus even this growing recoding is not a
universal local operation on a mechanical repetition. The supported
replacement is an actual cofinal context theorem, using the fixed
orbit where needed; with that input the displayed bound would close
the bounded-lift contradiction. A different growing word still needs
its own exact occurrence and lift transfer.

## Reblocking is an additional hypothesis

The two continuation criteria are selective. A maximal repetition only says
0<=d<A; it does not say d>=A_u or d=A_v-1. Thus an attempted
replacement of a long repetition by a larger mechanical word cannot
silently append either parent. In particular, if |y|<=C and
min(A_u,A_v-1)>floor(log_2 C), neither parent occurs next.

The failure and its sharp boundary are realized by positive integers
at u=(11,7), v=(8,5), (A,K,c,delta)=(19,12,1568693,-7153).
For each row below, set y=-2^d and
x=(2^(19r+d)-1568693)/7153. Exact division gives a positive
integer, with precisely r complete copies of w; d<19 throughout.

| d | r | Signed lift | Left parent next | Right parent next |
|---:|---:|---:|---|---|
| 0 | 1111 | -1 | no | no |
| 1 | 752 | -2 | no | no |
| 6 | 662 | -64 | no | no |
| 7 | 303 | -128 | no | yes |
| 10 | 931 | -1024 | no | no |
| 11 | 572 | -2048 | yes | no |

The evidence computes each actual endpoint and checks its next bits
directly, independently of the criterion. It also tests the formula on positive
realizations on both sides of the critical slope. These are finite
controls, not counterexamples satisfying Div/H2/global NT.

**Post-mortem.** The proposed local reblocking repair fails because the
endpoint contains the residual 2-adic depth of y, and both candidate
parent words demand specific depths. A large repetition count supplies
neither demand. Reusing the recurrence of exponent pairs as a recurrence
of actual orbit words discards this boundary state.

## Truncation and bounded local recentering

Moving the starting point to the last one or two copies does put the
new address in the short inverse window, but it changes the integer
lift. For 0<=j<r, set x_j=T^(jA)(x). The remaining r-j copies
have signed lift

\[
 {\delta x_j-c\over2^{(r-j)A}}=3^{jK}y.
 \tag{6}
\]

This follows by applying the repeated-word affine map to the defining lift. Thus
cropping to the last two copies multiplies the lift by 3^((r-2)K).
It preserves the sign, but not an event-independent size bound when
r or K grows. A residue chosen anew after cropping is not that lift.

Nor can an arbitrary uniformly short exit repair this universally.
For the first target above, put r_t=1111+1705t, t>=0. Exact
modular arithmetic gives 2^(19*1705)=1 modulo 7153, so

\[
 x_t={2^{19r_t}-1568693\over7153}>0,\qquad
 y_t=-1,\qquad
 X_t=T^{19r_t}(x_t)={3^{12r_t}-1568693\over7153}.
 \tag{7}
\]

Each start has exactly r_t whole copies. Fix any integers H>=0,
M,R>=1. After at most H actual exit steps let X'_t be the new
start. Consider any binary word v of length 1<=A'<=M with carry
c' and conductor delta', and any 1<=r'<=R copies that actually
occur at X'_t. Its signed integer lift y' satisfies, for all
sufficiently large t,

\[
 |y'|\ge {X_t/2^H-6^M\over2^{RM}}\longrightarrow\infty.
 \tag{8}
\]

Indeed T(z)>=z/2 on positive integers, |delta'|>=1, and
0<=c'<2^(A')3^(K')<=6^M. Apply the triangle inequality to
delta' X'_t-c' and divide by 2^(r'A'). This bound is uniform
over the choices of exit, new word and r'. Consequently no repair
using bounded exit length, bounded new word length and bounded new
repetition count can keep the lift bounded for all of (7). The exact
family, not a finite search over proposed repairs, proves this rejection.

**Post-mortem.** Cropping pays a power of three in the lift; a short
exit followed by a bounded recoding cannot absorb the growing endpoint
height. These failures reject these local renewal mechanisms on actual
positive finite events. They do not refute a rule restricted by full
forward survival, Div/H2/NT, or growing new word length. A surviving
replacement must use one of those additional structures and prove its
effect on the same lift, rather than discard the failed boundary state.

**Next discriminating idea.** A source-sensitive recurrence theorem
could force a preceding or following parent on a common cofinal set; the resulting lift floor
would then close the bounded-lift contradiction for that set without
restricting r to one or two. Alternatively it could supply a different
exit word with an exact lift transfer into the proved inverse window.
In that case the required object is the word, its actual occurrence,
the new signed lift and a uniform bound on that lift, and the unreduced
address; merely describing the exit by its coset does not suffice.
This is the remaining source-selection link, not an assumption proved
by the finite controls. The global CARRY sketch retains its
inventory, common-cofinality and conditional-transfer obligations.
