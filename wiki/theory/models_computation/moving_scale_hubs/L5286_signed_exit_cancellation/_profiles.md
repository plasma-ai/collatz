---
name: theory/models_computation/moving_scale_hubs/L5286_signed_exit_cancellation/_profiles
title: "Exact halving profiles and delayed cancellation credit"
desc: "Whole-vector halving and odd-image formulas expose the residual; one-run partners and smaller positive-cone closure have precise limitations."
created: 2026-10-27T14:00:00Z
updated: 2026-10-27T14:00:00Z
---

# Exact halving profiles and delayed cancellation credit

***

These supporting statements have the author standing of L5286. They concern
the one-step vector, with \(a=\lfloor x/2\rfloor\) and
\(b=\lfloor(3x+1)/2\rfloor\) for both ternary signs. An original
source in \((a,x]\) has integer weight 2; every other source in
\([1,b]\) has weight \(-1\). Divide integer weights by 3 for the
coefficient normalization of L5286.

## Exact credit when the ceiling rises

For \(K'\ge K>b\), follow each old exit through the new finite box.
For a new exit \(z\), let \(P_z\) be the sum of positive old exit
coefficients and \(N_z\) the magnitude of the negative ones. Let
\(P_{\rm cyc}\) be the positive old mass absorbed in cycles below
\(K'\). Then

\[
C(x,K)-C(x,K')=P_{\rm cyc}+\sum_{z\ge K'}\min(P_z,N_z).       \tag{1}
\]

Every old charge is assigned once. At a new exit the drop is
\(P_z-(P_z-N_z)_+=\min(P_z,N_z)\), and an internal cycle removes
its entire old positive mass. This proves (1) for any deterministic map and
finite signed vector. It gives no positive lower bound on its right side.

For the plus map, \(C(31,K)=2/3\) at each of
\(K=256,512,1024,2048,4096\), and is zero at 8192. Thus uniform
strict contraction at each fourfold ceiling change is false. At
\(x=86\), raising \(K=512\) to 1024 instead gives
\(C:1/3\to0\), cycle credit zero, and merger credit \(1/3\).
Relevant positive-source paths later reach 4616. Cancellation can therefore
pay a residual before its positive sources' maxima are resolved.

## Collapse every halving chain

For a positive odd \(u\le b\), let
\(N_b(u)=\#\{j\ge0:2^ju\le b\}=1+\lfloor\log_2(b/u)\rfloor\).
There is exactly one member of its chain in \((a,x]\) when \(u\le x\),
and none otherwise. All original members reach \(u\) below \(b\).
Their combined integer coefficient is therefore

\[
w_x(u)=3\mathbf1_{u\le x}-N_b(u),\qquad u\text{ odd},
\quad 1\le u\le b,                                         \tag{2}
\]

and zero elsewhere. Positive coefficients occur precisely on
\(b/4<u\le b/2\), with weight 1, and \(b/2<u\le x\), with
weight 2. With \(Q(t)=\lfloor(t+1)/2\rfloor\), their total mass is

\[
C_{\rm even}(x)=\frac{2Q(x)-Q(b/2)-Q(b/4)}3
=\frac{7x}{48}+O(1).                                       \tag{3}
\]

Increasing \(x\) by 16 increases (3) by \(7/3\). Its largest
offset from \(7x/48\), checked on the sixteen residue classes, is
\(19/48\), attained at \(x\equiv11\pmod{16}\). Subsequent
mergers and internal cycles cannot increase positive mass, so for every
\(K>b\),

\[
C(x,K)\le C_{\rm even}(x)\le\frac{7x+19}{48}.              \tag{4}
\]

This is a whole-vector operation. At \(x=288\) it reduces the raw mass
96 to 42; the positive source 146 is paid by the distinct negative sources
73 and 292, since all three halve to 73. No source is used twice. For an
odd multiplier \(q\), the same counting gives
\(w_x(u)=q\mathbf1_{u\le x}-N_b(u)\), with
\(b=\lfloor(qx+1)/2\rfloor\). The halving operation also holds
for the quinary control; its ternary constants are not a separating proof.

## Push the whole profile through one odd image

Let \(S_c(u)=(3u+c)/2^{\nu_2(3u+c)}\) on positive odd integers.
Push every whole coefficient in (2) to this exact endpoint. The resulting
integer profile is

\[
A_{x,c}(v)=\sum_{d\ge1}w_x\left(\frac{2^dv-c}{3}\right),    \tag{5}
\]

where only positive odd integral arguments are included. This finite sum
retains merged coefficients, including their signs. No target divisible by
3 receives a term. The parity of \(d\) is fixed by \(v\bmod3\)
and \(c\). Every transported shortcut path stays at most
\((3b+1)/2\), so for \(K>(3b+1)/2\),

\[
C(x,K)\le\frac13\sum_{v\ {
m odd}}(A_{x,c}(v))_+.
\]

For either sign the positive mass of this fixed first transform is

\[
\frac13\sum_v(A_{x,c}(v))_+=\frac{x}{8}+O((\log x)^2).      \tag{6}
\]

To prove this with the affine error retained, define the real threshold
profile

\[
w(t)=3\mathbf1_{t\le1}-\#\{j\ge0:2^jt\le3/2\},\qquad
A(t)=\sum_{j\ge0}w(4^jt),\quad t>0.
\]

For \(0<t\le3/2\), put \(m=\lfloor\log_2(3/(2t))\rfloor\).
Summing the arithmetic progression gives

\[
A(t)=
\begin{cases}
(k+1)(2-k)-3\mathbf1_{4^kt>1},&m=2k,\\
(k+1)(1-k),&m=2k+1.
\end{cases}
\]

It is zero for \(t>3/2\). Its positive part is 2 on
\((3/16,1/4]\), 1 on \((3/8,3/4]\), and 2 on \((3/4,1]\),
and vanishes elsewhere. Its integral is exactly 1. One odd residue class
modulo 6 samples this profile at \(t=2v/(3x)\), and the other at
\(t=4v/(3x)\); changing sign exchanges the classes. The ideal integer
positive sum is \(x/4+x/8+O(1)=3x/8+O(1)\).

The exact thresholds in (5) are
\(2^dv\le3x+c\) and \(2^{d+j}v\le3b+c2^j\).
Replacing their right sides by \(3x\) and \(9x/2\) changes only
\(O(1)\) integer \(v\)'s per threshold pair: the second threshold's
change in \(v\) is at most
\(3/2^{d+j+1}+1/2^d\). There are \(O((\log x)^2)\) relevant
pairs, since every original source is a positive integer at most \(b\).
Thus the exact and ideal profiles differ in \(\ell^1\) by at most
\(O((\log x)^2)\). Positive part is \(\ell^1\)-Lipschitz.
Dividing by 3 proves (6). This error is for a fixed first transform; it is
not uniform over an unbounded number of odd transitions.

The naive smaller-scale positive-cone closure is false. At \(x=288\)
for the plus map, \(A_{288,+1}(431)=2\). Every untransported
\(w_y(431)\) with \(y\le288\) is nonpositive. Therefore this
profile cannot be a nonnegative combination of those smaller profiles plus
a pointwise nonpositive error. Further actual transport, signed combinations
or a growing support lie outside this counterexample.

## An infinite inverse-run cancellation family

For \(n\equiv273\pmod{1458}\), put
\(b_n=(3n+1)/2\) and \(p=(1024n-345)/729\). Then
\(n<p<b_n\), \(p\) is odd, and

\[
p+1=128(8n+3)/729.
\]

The final factor is odd, so exactly seven odd shortcut steps from \(p\)
reach \(16b_n\), followed by four halvings to \(b_n\). The source
\(n\) reaches \(b_n\) in one step. At scale \(x=n\) the distinct
sources \(n,b_n,p\) have coefficients \((2,-1,-1)/3\); they cancel
below \(K=16b_n+1\), irrespective of their common later future.

This includes \(n=2^k-1\) for \(k=20+486t\), \(t\ge0\):
\(2^{24}\equiv10\pmod{729}\) and
\(2^{486}\equiv1\pmod{729}\) give the required class. The family
pays this top source, not the whole vector.

It also refutes the assertion that, for every even \(k\), the first-exit
fibre at \(H=3^k-1\) among all sources \(n\le b(2^k-1)\) consists
only of \(2^k-1\) and its first image. At \(k=20\) the additional
negative source is 1472895; its displayed path joins 1572863 with peak
25165808, below \(H=3486784400\). A complete finite scan finds 26
sources in that fibre, 10 positive and 16 negative, net coefficient \(4/3\).
The lower even examples have two sources; no infinite positivity theorem
is inferred from that finite pattern.

## The specified one-run design has sparse coverage

Restrict to odd \(n\) divisible by 3, one negative partner
\(b=(3n+1)/2\), and a second negative \(n<p<b\) that reaches
\(b\) by \(r\ge1\) consecutive odd steps followed by \(s\ge1\)
consecutive even steps. Necessarily

\[
p+1=\frac{2^r(2^sb+1)}{3^r}.                               \tag{7}
\]

For \(r=1\), this gives \(p>b\). For \(r\ge2\),
\(b\equiv5\pmod9\) gives \(s\equiv4\pmod6\).
The relaxed upper condition \(p\le b\) gives
\(2^s<(6/5)(3/2)^r\). Thus \(r\le6\) is impossible.
For \(r\ge7\) let \(\alpha=(3/2)2^{r+s}/3^r\). If
\(\alpha\le1\), then
\(p-n=(\alpha-1)n+\alpha/3+(2/3)^r-1<0\).
Consequently a valid partner requires

\[
(r-1)\log_2(3/2)<s<r\log_2(3/2)+\log_2(6/5).
\]

This interval has length \(\log_2(9/5)<1\), so has at most one integer
candidate per \(r\). Integrality in (7) fixes one residue class

\[
2^{s-1}n+(2^{s-1}+1)/3\equiv0\pmod{3^{r-1}},
\]

and oddness fixes one class modulo \(2\cdot3^{r-1}\).
For \(n\le N\), \(2^r\mid p+1\le3(N+1)/2\), bounding the
number of \(r\)'s by \(O(\log N)\). Summing their densities from
\(r=7\) gives at most

\[
\sum_{r\ge7}\frac{N}{2\cdot3^{r-1}}+O(\log N)
=\frac{N}{972}+O(\log N).
\]

Among odd multiples of 3 this is upper relative density at most \(1/162\).
It rules out coverage by this specified two-partner one-run design. It does
not rule out low negative partners, several runs, pooled positives or
weighted delayed transport. After one odd image every odd target is coprime
to 3, so it is not a prohibition on all transported residue classes.

## Remaining input and finite evidence

The whole future still requires control of positive variation after actual
variable-length transport and shared exits, including new upper positive
bands and low negative coefficients. None of (1), (4), or (6) proves that
the complete weighted residual tends to zero. Both ternary signs and the
quinary control admit generic merging operations; no independence or density
premise is supplied. The
[[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]]
retains exact finite checks, including all halving formulas through 1024,
eight odd transforms on seven source scales for each of the three maps,
one-run censuses and explicitly unresolved bounded-depth partner searches.
