---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/first_overlap
desc: |
  Sampling the second zero of the first panel row activates a signed
  transfer across three actual odd runs. Exact core substitution reduces
  it to a later reciprocal and a power difference. Before that reciprocal's
  return, the same determinant remains above its integer threshold.
tags: []
sources: []
created: 2026-10-21T10:28:37Z
updated: 2026-10-21T10:28:37Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/first_overlap

***

This author-recorded argument by Plasma AI tests the first nonzero
coupling left open by the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/mixed_runs|isolated-zero two-run calculation]].
The coupling is signed and uses actual cores from three consecutive
odd runs. It does not give the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/_index|whole-H1 norm bound]].

## Three actual runs and the first active transfer

Suppose one positive natural orbit has a prefix

\[
1^D0\,1^E0\,1^F0,
\]

with respective odd-run starting states

\[
y+1=2^D u,\qquad z+1=2^E v,\qquad w_0+1=2^F w.
\]

All cores are positive odd integers. The two common-orbit relations are

\[
3^D u+1=2^{E+1}v,\qquad
3^E v+1=2^{F+1}w.
\tag{1}
\]

Choose the first \(p,q,s\geq1\) states of the respective
runs, each block in reverse order. Set

\[
A=D-p+1\geq1,\qquad E-q+1>D,\qquad
B=F-s+1\geq A+E+1,\qquad r=p+q+s.
\tag{2}
\]

The depths are strictly increasing. The first row starts at depth
\(A\). Its first two zeros are at offsets \(A\) and \(A+E+1\),
with literal coefficients \(1,3\). Its third zero is beyond the
largest column depth \(F\).

Through all the first two blocks, that first row has only its first
zero in view. In the unit-triangular recursion this gives

\[
C_0=1,\qquad C_i=0\quad(1\leq i<p+q).
\tag{3}
\]

At the first column of the third block, the second zero contributes
exactly

\[
C_{p+q}=-2^{E+1}3^{B-A-E}.
\tag{4}
\]

Let \(f=3^F w-1\) be the third run's even exit, and define

\[
\frac1{F_f(X)}=\sum_{l\geq0}b_lX^l,\qquad
S_s=\sum_{l<s}b_l(2/3)^l.
\]

There is no further first-row zero within these columns. Solving
inside the third block therefore gives

\[
C_{p+q+l}=C_{p+q}2^l b_l\quad(0\leq l<s).
\tag{5}
\]

This is an actual nonzero transfer, not the zero operator of the
two-run case. Equations (3)--(5) follow directly from the residual
matrix differences; they also specialize the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/mixed_runs|finite polynomial forcing formula]].

## Substitute both cores before estimating

The core of the first row is \(3^{p-1}u\), and those in the
third block are \(3^{s-1-l}w\). Thus the original determinant is

\[
2^rJ_r
 =1+3^D u-2^{E+1}3^{F-E}wS_s.
\]

Using both identities in (1) yields the equivalent same-value forms

\[
\boxed{\quad
J_r=2^{E+1-r}\left(v-3^{F-E}wS_s\right)
 =\frac{2^{E+1-r}}{3^E}
       \left((2^{F+1}-3^F S_s)w-1\right).
\quad}
\tag{6}
\]

Powers of two with a negative exponent in this identity are rational
factors; they are not extra divisibility gains. The bracket

\[
N=(2^{F+1}-3^F S_s)w-1
\]

is an integer because \(s\leq F\). Its exact ternary valuation
is \(E\). Indeed (2) implies
\(F-s+1\geq A+E+1>E\), so \(3^F S_s\) is divisible
by \(3^{E+1}\). Equation (1) gives
\(2^{F+1}w-1=3^E v\), and \(3\nmid v\) follows from
the first equation in (1). Consequently

\[
v_3(N)=E,\qquad
v_2(J_r)=v_2(N)+E+1-r.
\tag{7}
\]

The first denominator of (6) consumes all the displayed ternary
content. Its numerator, the content, and the original residue threshold
cannot be compared as if they referred to different free savings.

## A local reciprocal cannot make this value small

Suppose the even exit \(f\) has an initial zero block of length
\(g\geq1\), followed by an odd run of length \(L\geq1\),
and \(s\leq g+L\). The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/pd_blocks|pre-return calculation]]
gives \(S_s\in2\mathbb Z+1\). Since \(F\geq4\),

\[
\begin{aligned}
|J_r|
&\geq\frac{2^{E+1-r}}{3^E}
       \left((3^F-2^{F+1})w-1\right)\\
&\geq2^{E+1-r}\left(3^{F-E-1}-3^{-E}\right).
\end{aligned}
\tag{8}
\]

The first two blocks use distinct integer depths between \(A\)
and \(E\), so \(p+q\leq E-A+1\). Also (2) gives
\(F-E\geq A+s\). Hence

\[
|J_r|\geq2^{A-s}\left(3^{A+s-1}-3^{-E}\right)>3^A-1.
\tag{9}
\]

For the last strict inequality,
\(2^{A-s}3^{s-1}=2^{A-1}(3/2)^{s-1}\geq1\), whereas
\(2^{A-s}3^{-E}<1\) since \(E>A\). This is stronger than

\[
|J_r|>\ell_r,\qquad
\ell_r=\min(2^{-r}\bmod3^A,\,3^A-(2^{-r}\bmod3^A)).
\tag{10}
\]

Thus even the first active signed transfer, with both common-orbit
core relations substituted, does not supply the required local
norm. A later reciprocal must use additional return coefficients
and an additional H1 implication to escape this argument.

## Unbounded natural pd controls

For each \(k\geq1\), take

\[
D=50k,\quad E=80k,\quad F=129k+1,\qquad
p=2k,\quad q=s=k.
\tag{11}
\]

Prescribe \(1^D0\,1^E0\,1^F\), then apply the author-tier-0
[[theory/g1_tower/L829_finite_pd_profile_completion/_index|positive finite-profile completion]]
by appending three times its one-count zeros. The resulting seed
is positive and natural, with all displayed parity guards exact.
Here \(A=48k+1\) and \(B=A+E+1\), so the first coupling is
sampled exactly at its boundary.

The maximum score in the second run is \(140k-2\), and that
in the third is \(127k-1\). The last selected first-run score
is \(140k+5\). The last selected second-run score is
\(135k+3\). These comparisons, the decrease by five within
each odd run, and the completion's whole-future bound certify
every selected position as pd. The third exit begins with more
than \(s\) zeros, so \(S_s=1\) for \(k=1\), and \(S_s=-1\)
for \(k\geq2\). The universal cost (9) therefore occurs on
one actual orbit at unbounded depths and ranks.

No member is asserted H1 or terminating. The examples defeat
only the local supplier under the hypotheses they meet. They
do not settle any cofinal-tail implication.

## Post-mortem and the unsupplied estimate

The first mixed-run test failed because its transfer was zero and
the remaining core was full row content. Sampling the next zero
repairs that degeneracy: (4) is nonzero, and (6) keeps both actual
core relations. The attempted saving still fails before the third
reciprocal's return, because its odd integer value leaves the
power difference in (8). Ternary division is exact, not an
unspent extra factor.

The next issue is cancellation among several return coefficients,
with the bridge and the final reciprocal conditioned on the same
whole H1 tail. Longer local profiles alone do not supply it: the
completion construction realizes any fixed admissible profile
without establishing H1. The general forcing polynomial on the
mixed-run page retains the relevant finite units; its signed
estimate is still open. No universal prohibition of signed block
cancellation, no H1-forced block of form (2), and no positive
natural H1 exclusion is claimed.

The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/evidence/_index|exact finite checks]]
compare (3)--(7) with the original matrix, check the natural phases,
and certify the selected pd positions using the completion's
infinite-tail inequality. The written proof establishes the
unbounded statements; these are author checks only.
