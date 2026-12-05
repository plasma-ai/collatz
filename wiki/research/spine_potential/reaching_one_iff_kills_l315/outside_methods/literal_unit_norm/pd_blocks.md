---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/pd_blocks
desc: |
  Natural H1 forces arbitrarily long consecutive pd blocks. Their
  reversed depth panels have a Toeplitz reciprocal formula. A
  compulsory cost before the first return zero, and a natural pd
  family with full content removed, reject the local norm supplier.
tags: []
sources: []
created: 2026-10-21T09:15:18Z
updated: 2026-12-05T03:44:34Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/pd_blocks

***

This author-recorded construction by Plasma AI tests a particular
signed norm for the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/_index|positive-natural H1 exclusion]].
It first obtains a structured selection forced by natural H1, and
then computes its exact signed value. The local small-value
supplier fails. The full H1-conditioned norm remains open.

## Natural H1 forces long consecutive pd blocks

For a positive natural orbit put

\[
s_t=3d_t-2t,\qquad M(t)=\max_{k\geq t}s_k,\qquad
\alpha=\log_2(32/27)>0.
\]

The author-tier-0
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_proof|future-score bound]]
gives \(s_k\leq3\log_2(n+1)-\alpha k\), so every \(M(t)\) is
attained and

\[
M(t)\leq3\log_2(n+1)-\alpha t.
\tag{1}
\]

The sequence \(M(t)\) is nonincreasing. A strict drop from \(t\)
to \(t+1\) can occur only when \(t\) is pd. That drop is at most
five: the odd branch gives \(s_{t+1}=s_t-5\); on the even branch
\(s_{t+1}\geq s_t-2\). In both cases \(M(t+1)\geq s_{t+1}\).
It follows that

\[
5\,\#\{0\leq t<N:t\text{ pd}\}
\ \geq\ M(0)-M(N)
\ \geq\ \alpha N-3\log_2(n+1).
\tag{2}
\]

This is a deterministic count on every positive natural orbit,
not an almost-everywhere assertion. It supplies no exclusion by
itself.

Within a maximal odd run of length \(D\), the pd positions form
an initial segment of length \(p\), possibly zero. The score
decreases by five at each step, and all later times outside the
run contribute the same fixed future maximum to that comparison.
This agrees with
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577's run and clearance description, at tier 0]];
the present argument needs only the elementary score calculation.

Under H1, no sufficiently late even position is pd. Moreover the
minimum pd depth \(D-p+1\) on the nonempty late blocks tends to
infinity. There are infinitely many such blocks: (2) gives
infinitely many pd times, and every odd run is finite.

Since \(3^{15}<2^{24}\), one has \(\alpha>1/5\), hence
\(\alpha/5>1/25\). Infinitely many maximal odd runs therefore
satisfy

\[
p>D/25.
\tag{3}
\]

Otherwise, past finitely many exceptions, each odd run contributes
at most \(D/25\) pd times. Count at the ends of those runs, and
sum their disjoint lengths. Since late even times contribute none,
at these unbounded endpoints \(N\) the pd count would be at most
\(N/25+C\) for a fixed constant \(C\), contrary to (2).
Those qualifying run lengths tend to infinity
under H1. In each, take

\[
r=\lceil D/25\rceil
\tag{4}
\]

initial pd positions. Thus H1 forces panels of unbounded rank and
depth made from consecutive times in one odd run. This is a
selection lemma, not a bound on their determinants.

## The same panel is a reciprocal truncation

Let an odd run start at \(y+1=2^D u\), with \(u\) positive and
odd. Choose \(1\leq r\leq D\), and take its first \(r\) states in
reverse chronological order. Then

\[
y_i=T^{r-1-i}(y),\quad
d_i=A+i,\quad A=D-r+1,\quad
u_i=3^{r-1-i}u.
\tag{5}
\]

The reversal makes the depths increase. The finite
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/depth_panels|panel identity]]
requires this depth order and natural rows; it does not require
chronological order. All rows here belong to one actual orbit.
This is not a reversal of an infinite selected-time theorem.

Their common even exit is

\[
e=T^D(y)=3^D u-1.
\]

Let \(F_e(X)=\sum_{k\geq0}a_kX^k\) be the literal zero series
starting there. In particular \(a_0=1\). Define integers \(b_j\)
by the formal reciprocal

\[
\frac1{F_e(X)}=\sum_{j\geq0}b_jX^j,\qquad
b_0=1,\quad b_j=-\sum_{i<j}b_i a_{j-i}.
\tag{6}
\]

No real evaluation of this reciprocal is assumed to converge.
The restarted coefficient of row \(i\) at position \(d_i+k\)
is exactly \(a_k\), since no zero precedes its first zero. In the
integer inverse formula of
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/signed_blocks|the block calculation]],
consecutive depths therefore give

\[
K_{ij}=a_{j-i},\qquad B_i=b_i,\qquad C_i=2^i b_i.
\tag{7}
\]

The entire signed core pairing, not an absolute majorant, is

\[
W_r=u H_{r-1},\qquad
H_{r-1}=\sum_{i<r}b_i2^i3^{r-1-i}\in\mathbb Z,
\]
\[
\boxed{\quad
2^rJ_r=1+3^A uH_{r-1}
       =1+3^D u\,S_r,\qquad
S_r=\sum_{i<r}b_i(2/3)^i.
\quad}
\tag{8}
\]

Here \(J_r\) is exactly the original integer determinant, after
the same row/column factors used in the panel identity. The
factor \(3^D\) in the last expression has not been declared
common content of \(J_r\), which is a ternary unit.
Its binary valuation remains the valuation of the numerator
in (8), minus \(r\).

This construction uses the finite literal coefficients directly.
Their limiting binary value, also valid here, is
\(F_{e,\mathbb Q_2}(2/3)=-(e+1)=-3^D u\).
The cofinal ternary tail value \(-1/2\) follows from the same
literal units. Neither limiting equality is being substituted
for the finite coefficients in (6).

## Before the first return zero the cost cannot be small

Let the even exit begin with exactly \(g\geq1\) zeros, followed
by an odd run of length \(L\geq1\). Its first zero after leaving
that initial even block is at position \(g+L\). For

\[
r\leq g+L,
\tag{9}
\]

all coefficients \(a_k\) with \(k<r\) are either \(3^k\)
(for \(k<g\)) or zero. Write \(a_k=3^k z_k\) in that range,
where \(z_k\) is zero or one. Recurrence (6) then proves
\(b_i=3^i v_i\) for integers \(v_i\), \(i<r\).
Consequently

\[
S_r=\sum_{i<r}v_i2^i\in2\mathbb Z+1.
\tag{10}
\]

It is a nonzero ordinary integer. With \(R=3^A\), equations
(8)--(10) imply

\[
|J_r|\geq\frac{3^D u-1}{2^r}
          \geq\frac{3^{r-1}R-1}{2^r}.
\tag{11}
\]

Since the balanced-residue threshold obeys
\(\ell_r\leq(R-1)/2\), this gives \(|J_r|\geq\ell_r\)
already for \(r=1\), and the stronger strict comparison

\[
\frac{|J_r|}{\ell_r}>(3/2)^{r-1}\qquad(r\geq2).
\tag{12}
\]

Thus signed cancellation inside this block cannot supply the desired
strict reverse bound before its rank reaches the first return zero.
This is a compulsory cost for the displayed class, including
conditionally on a common natural H1 orbit. It uses no absolute
replacement of the reciprocal coefficients. It does not cover
ranks \(r>g+L\), mixtures of distinct odd runs, or all depth panels.

## Actual natural pd blocks realize the failed local supplier

For each integer \(r\geq2\), set \(D=25r\), and let \(u\) be the
least positive representative of

\[
u\equiv (1+2^r)3^{-D}\pmod{2^{r+1}}.
\tag{13}
\]

It is odd and \(1\leq u<2^{r+1}\). Put \(y=2^D u-1\).
This is an actual positive natural seed. Its odd run has length
exactly \(D\), and its even exit satisfies

\[
e=3^D u-1,\qquad v_2(e)=r.
\tag{14}
\]

Its first \(r+1\) times are pd against the entire future. Here is
a proof with no termination or guessed horizon assumption.
For \(0\leq h\leq r\), future points in the same odd run have
strictly smaller score, and the ensuing \(r\) even points have
depth zero. At the next odd state \(z=e/2^r\), one has
\(z+1<2\cdot3^D\). For every \(k\geq0\), the future-score
bound starting at \(z\) gives

\[
\frac{
 2^{3d(T^k(z))-2(D+r-h+k)}
}{2^{3(D-h)}}
<
8(27/32)^D\,2^{-2r+5h}(27/32)^k
\leq 8\bigl(8(27/32)^{25}\bigr)^r.
\tag{15}
\]

The exact integer comparison \(32^{24}>27^{25}\) gives
\(8(27/32)^{25}<1/4\). Since \(r\geq2\), the final bound
is less than \(1/2\), hence below one. This proves the full pd
condition for all those times.

In particular the initial run has \(p>D/25\), and the selection
(4) takes exactly \(r\) of these pd states. Since \(a_k=3^k\)
for \(0\leq k<r\), the reciprocal coefficients are

\[
(b_0,\ldots,b_{r-1})=(1,-3,0,\ldots,0).
\]

There is exact cancellation in every later coefficient, but not
in the required core pairing. Formula (8) gives

\[
\boxed{\qquad J_r=-\frac{3^D u-1}{2^r}=-z.\qquad}
\tag{16}
\]

It is odd by (14), and prime to three. Thus all binary and ternary
content of this determinant has already been removed. Equation
(12) applies; the normalized magnitude exceeds its threshold by
an unbounded factor. There is no hidden clearing denominator or
unpaid determinant factor in this comparison.

The original integer matrix also has primitive rows and columns.
Put \(a=3^{D-1}u\) and \(b=(e+2)/2=(3a+1)/2\). Each row except
the first, and each column except the last, contains both \(a\)
and \(b\), whose gcd is one. The first row and last column contain
\(b\) and \(c=3(e+4)/4\). Here \(2c-3b=3\) and
\(3\nmid b\), so their gcd is also one. This prices all row and
column content for the displayed controls, not only the two prime
valuations.

The natural family refutes the proposed bound from a large
consecutive pd block, literal coherent tails and natural
integrality alone. It does not assert H1 for any member, or
termination for the family, and does not refute an estimate which
uses the entire H1 tail in an additional way.

## Post-mortem and the remaining decision

The selection step is available: natural H1 forces unbounded
consecutive pd blocks, and their panels have an exact Toeplitz
description. The attempted local norm gain fails after the signed
core pairing is restored. On the controls, a bounded reciprocal
coefficient vector produces the large odd core of the even exit,
not a small determinant. Individual coefficient cancellation
therefore does not answer the same-value norm question.

A necessary condition for this particular one-run construction to
cross the threshold is to use a rank beyond \(g+L\), the first
return zero. That return is where the finite units cease being
the pure geometric coefficients \(3^k\). A whole-H1 argument
forcing such a usable rank, with a bound on (8), is not known.
Alternatively, a panel may combine several distinct runs and use
the common orbit to bound its produced signed core pairing.
The full-space operator contraction on the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/signed_blocks|signed-block page]]
cannot replace that arithmetic correlation.

These are exact retry boundaries, not an exhaustion theorem.
No positive natural H1 case has been excluded by this construction.
