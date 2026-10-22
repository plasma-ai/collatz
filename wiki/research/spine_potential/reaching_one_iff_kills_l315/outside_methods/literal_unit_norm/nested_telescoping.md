---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/nested_telescoping
desc: |
  Arbitrarily many literal run blocks admit one exact signed integer
  telescope. Its ternary precision forces a rank cost at bounded
  endpoints and an eventual residue rotation. Long natural pd controls
  have primitive saturation followed by a large paid pulse.
tags: []
sources: []
created: 2026-10-21T16:15:44Z
updated: 2026-10-21T16:15:44Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/nested_telescoping

***

This author-recorded investigation by Plasma AI attempts the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/_index|whole-H1 signed norm]]
by telescoping successive blocks on one fixed natural orbit. The target
remains that no positive natural shortcut seed satisfies H1. The
construction below extends the fully truncated forcing to any finite
number of blocks. It exposes the exact endpoint, rank and content costs;
it does not bound those endpoints above. No whole-H1 exclusion link is
proved.

## One nested sequence with every coefficient retained

Take odd runs on one actual positive natural orbit, in chronological
order, with depths \(D_b\), starting states plus one \(2^{D_b}u_b\),
and even exits \(e_b=3^{D_b}u_b-1\). Choose their first \(p_b\)
states, reversed within each block. Assume
\[
a_b=D_b-p_b+1\geq1,\qquad a_b>D_{b-1}\quad(b\geq1).
\tag{1}
\]
Write \(n_b=\sum_{h<b}p_h\), \(A=a_0\), and \(\rho=2/3\).
The selected depths, in this order, are strictly increasing. Let
\(J_r\) be the original determinant for the first \(r\) rows and
columns, with \(J_0=1\) as the empty determinant. This is one nested
sequence, not a list of separately normalized panels.

Let \(F_b\) be the literal zero series restarted at \(e_b\), with
constant coefficient one. The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/signed_blocks|integer inverse coefficients]]
\(B_i\) can be constructed block by block as follows. Put
\[
P_0=[F_0^{-1}]_{<p_0}.
\]
Suppose \(P_h\), of degree below \(p_h\), has been constructed for
\(h<b\). For every such \(h\), set
\[
f_{h,m}=[X^m]\{P_hF_h\},\qquad
v_h=a_b-a_h,\qquad w_h=D_{b-1}-a_h.
\]
Define an integer polynomial \(\Theta_b\), of degree below \(p_b\), by
\[
\begin{split}
[X^0]\Theta_b
 &=-\sum_{h<b}\sum_{m=w_h+1}^{v_h}
       f_{h,m}2^{n_h+m-n_b}3^{v_h-m},\\
[X^l]\Theta_b
 &=-\sum_{h<b}2^{n_h+v_h-n_b}f_{h,v_h+l}
       \quad(1\leq l<p_b),\\
P_b&=[\Theta_b/F_b]_{<p_b}.
\end{split}
\tag{2}
\]
Only coefficients through \(D_b-a_h\) of each old product are
sampled. There is no complete-convolution or bridge-length assumption.
Every binary exponent is nonnegative: strict increase of the selected
integer depths gives \(w_h+1\geq n_b-n_h\) and
\(v_h\geq n_b-n_h\). Formal division is integral because
\(F_b(0)=1\). The coefficients of \(P_b\), in order, are exactly
\(B_{n_b},\ldots,B_{n_b+p_b-1}\).

For the derivation, the old block's contribution at residual column
depth \(d\) is
\[
2^{n_h}3^{d-a_h}[P_hF_h]_{\leq d-a_h}(\rho).
\]
Subtract \(3^{a_b-D_{b-1}}\) times the previous column from the
first new column. The surviving coefficient interval is precisely
\((w_h,v_h]\); division by \(2^{n_b}\) gives the first line of
(2). At subsequent consecutive depths, only the next coefficient
enters, giving the second line. Solving the new Toeplitz block divides
by \(F_b\). This is the same finite column argument as the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/coupled_panels|three-block forcing]],
without stopping after the second old block.

The core in the \(l\)-th reversed row of block \(b\) is
\(3^{p_b-1-l}u_b\). Define its signed integer sum
\[
M_b=\sum_{l<p_b}[X^l]P_b\,2^l3^{p_b-1-l}.
\tag{3}
\]
The same-value identity is therefore
\[
\boxed{\quad
2^{n_B}J_{n_B}
 =1+3^A\sum_{b<B}2^{n_b}u_bM_b,
\qquad
2^{p_b}J_{n_b+p_b}=J_{n_b}+3^Au_bM_b.
\quad}
\tag{4}
\]
Every term is already integral. No ternary factor in (2)--(4) is
new evaluated content. In particular \(J_r\) is a ternary unit for
\(r\geq1\), with its original lower residue bound.

Natural H1 forces an infinite choice in (1): use the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/pd_blocks|qualifying runs]]
with more than \(D_b/25\) initial pd points, take
\(p_b=\lceil D_b/25\rceil\), and choose successive qualifying
runs far enough out that their depth intervals are disjoint. All
rows remain on the same hypothetical natural orbit. Their depths and
block ranks tend to infinity. This supplies the nested construction,
not a norm estimate.

## What a bounded-endpoint telescope would have to pay

For an arbitrary increasing natural depth chain, write \(u_i^*\) for
the actual odd core of row \(i\). The individual update is
\[
2J_{r+1}=J_r+3^AB_ru_r^*.
\tag{5}
\]
The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/depth_panels|literal depth-panel argument]]
proves that \(B_r\in\mathbb Z\), that \(v_3(B_r)\to\infty\),
and that infinitely many \(B_r\) are nonzero. It uses ordinary
integer cores and makes no real convergence assertion. Its hypotheses
apply to the infinite nested construction above.

For a nonzero polynomial \(P_b\), define the finite, computable
precision
\[
\mu_b=\min_{[X^l]P_b\ne0}
       \bigl(v_3([X^l]P_b)+p_b-1-l\bigr).
\tag{6}
\]
Then \(3^{\mu_b}\mid M_b\). The precision of any nonzero later
block tends to infinity, since it is at least the minimum ternary
valuation of its inverse coefficients. Cancellation can make \(M_b=0\)
or increase its valuation; it cannot reduce the divisor in (6).

If \(M_b\ne0\), (4) gives the necessary cost
\[
\boxed{\qquad
2^{p_b}|J_{n_b+p_b}|+|J_{n_b}|
 \geq 3^{A+\mu_b}u_b.
\qquad}
\tag{7}
\]
If \(M_b=0\), instead
\[
J_{n_b+p_b}=2^{-p_b}J_{n_b},\qquad
p_b\leq v_2(J_{n_b}).
\tag{8}
\]
Thus exact cancellation spends existing binary content. All sufficiently
late blocks cannot have \(M_b=0\): their total positive rank would
make one fixed nonzero integer divisible by arbitrarily high powers of
two. Consequently infinitely many blocks pay (7).

A proposed bound \(|J_{n_b}|\leq H\) at all sufficiently late
endpoints would therefore require, at every late nonzero block,
\[
3^{A+\mu_b}u_b\leq(2^{p_b}+1)H.
\tag{9}
\]
In particular bounded block lengths cannot support such a bounded
sequence. More generally, if
\(3^{\mu_b}/2^{p_b}\to\infty\) along the blocks with nonzero
\(M_b\), bounded endpoints are impossible.
The canonical H1 ranks are unbounded, however, and H1 has not been
shown to compare their binary allowance with (6), much less to supply
the required bounded endpoints. Equation (9) is a necessary expense,
not an upper bound or a refutation of an H1-specific implication.

The same conclusion for an arbitrary partition of the row indices
does not require run blocks. Its signed increment is
\(\sum_{l<p_b}2^l B_{n_b+l}u_{n_b+l}^*\), divisible by
\(3^{\min_{n_b\leq i<n_b+p_b}v_3(B_i)}\). The particular
factor \(u_b\) and the sharper precision (6) use the common odd run.

**Post-mortem.** Iterating the fully signed operation preserves an
integer increment with growing ternary precision. It has supplied no
upper bound on that increment. Exact zero increments only exhaust the
current integer's binary content; nonzero ones renew the endpoint
cost. A whole-H1 proof would have to force a quantitative contradiction
to (9), or a small finite same-value panel by another estimate. The
telescoping identity alone does neither. Variable block lengths remain
available, with their cost visible rather than assumed negligible.

## Coherent ternary phases on the entire nested chain

The infinite chain gives more than a separate congruence at each rank.
There is a ternary unit \(\alpha\in\mathbb Z_3\), with
\(\alpha\equiv1\pmod{3^A}\), such that, for every fixed
\(K\geq1\),
\[
J_r\equiv\alpha\,2^{-r}\pmod{3^K}
\quad\hbox{for every sufficiently large }r.
\tag{10}
\]
Indeed
\[
2^{r+1}J_{r+1}-2^rJ_r=3^A2^rB_ru_r^*
\]
tends to zero ternarily. Its finite partial sums define compatible
eventually constant residues at every \(3^K\), giving (10).
This is convergence in \(\mathbb Z_3\). It does not equate the
ternary limit with the binary limit, which is zero for \(2^rJ_r\).

The order of two modulo \(3^K\) is exactly
\(2\cdot3^{K-1}\). To check this without an outside input, an odd
exponent is not one modulo three, and
\[
v_3(4^m-1)=1+v_3(m).
\]
For \(3\nmid m\), the geometric sum is \(m\not\equiv0\)
modulo three; cubing \(1+3^s a\), with \(s\geq1\) and
\(3\nmid a\), increases the valuation by exactly one. This proves
the formula and the order. There are exactly
\(2\cdot3^{K-1}\) unit residues, so (10) visits each unit residue
once per period, after a finite initial exception.

Consequently, for each fixed integer \(H\geq1\),
\[
\lim_{R\to\infty}\frac{
 \#\{1\leq r\leq R:|J_r|\leq H\}}R=0.
\tag{11}
\]
Choose \(3^K>2H\). The possible nonzero integers in the interval
\([-H,H]\) are in at most \(2H\) distinct residue classes; each
allowed class has rank density \(1/(2\cdot3^{K-1})\) by (10).
Thus the upper density is at most \(H/3^{K-1}\), and \(K\) is
arbitrary. In particular the original integers are unbounded.
Equation (11) is a statement about ranks of this constructed sequence,
not an almost-all claim about natural seeds or their orbit times.

If the same nonzero integer occurs at ranks \(r<s\) after the
precision-\(K\) stabilization, then
\[
2\cdot3^{K-1}\mid s-r.
\tag{12}
\]
Sparse small-value subsequences are not excluded. Canonical block
endpoints have unbounded rank gaps, and (10) supplies neither a bound
on their integer lifts nor a rate for its stabilization. A favorable
residue phase therefore remains insufficient for the norm contradiction.

**Post-mortem.** Using the whole coefficient tail yields an exact
coherent phase law and makes bounded original values sparse in rank.
It does not produce a small value. Selecting a good residue requires
both an actual rank selection and control of that value's integer
lift. Neither follows from the rotation. This attempt retains an
arithmetic constraint for a later signed estimate, with no new
whole-H1 upper-bound link.

## Primitive contents cannot be dropped from the telescope

Let \(c_r>0\) be any retained content divisor of \(J_r\), and
put \(U_r=J_r/c_r\). Necessarily \(3\nmid c_r\). The exact
block equation and the eventual phase are
\[
\begin{split}
2^{p_b}c_{n_b+p_b}U_{n_b+p_b}
 &=c_{n_b}U_{n_b}+3^Au_bM_b,\\
U_r&\equiv\alpha(2^rc_r)^{-1}\pmod{3^K}
 \quad\hbox{eventually for each fixed }K.
\end{split}
\tag{13}
\]
There is no fixed rotation for \(U_r\) without additional information
about \(c_r\). If \(|U_{n_b}|\leq H\), the nonzero-block cost is
\[
3^{A+\mu_b}u_b
 \leq H\bigl(2^{p_b}c_{n_b+p_b}+c_{n_b}\bigr).
\tag{14}
\]
This is the cost after restoring both contents. A bound on the primitive
values alone gives no upper bound on the right side. In particular,
bounded primitive values do not imply the raw bound tested in (9).

Here is a literal natural family that checks this issue on one nested
sequence, with all ranks prescribed by the long-pd-block construction.
For \(b\geq1\), prescribe
\[
1^{100b}0\,1^{150b}0\,1^{225b}0\,1^{350b}
\tag{15}
\]
and apply the author-tier-0
[[theory/g1_tower/L829_finite_pd_profile_completion/_index|finite-profile completion]]
with \(2475b\) appended zeros. Write \(u_0,u_1,u_2,u_3\)
for its four actual run-start odd cores. The ranks are
\((4b,6b,9b,14b)\), their total is \(33b\), and \(A=96b+1\).
The first three run peaks drop by \(50b+2,75b+2,75b+2\).
They have respectively \(10b+1,15b+1,15b+1\) initial pd
points; the last run is wholly pd. The completion bound certifies these
against the entire future. Thus every selected row is pd and every
rank is exactly \(\lceil D_b/25\rceil\).

The full inverse vector is
\[
B_0=1,\qquad
B_{19b}=-2^{131b+1}3^{90b},\qquad
B_{19b+1}=3\cdot2^{131b+1}3^{90b},
\tag{16}
\]
with all other entries before \(33b\) zero. To see this, the first
selected row's second zero is at \(A+150b+1=246b+2\), beyond
every column in the first three blocks. Its third zero is at
\(A+150b+225b+2=471b+3\), beyond every sampled column.
Only its literal second-zero coefficient three enters the fourth
block's constant forcing. The new block's even exit has at least
\(2475b\) consecutive zeros, so its reciprocal through the needed
rank is \(1-3X\). Formula (2) gives precisely (16).

Literal transport gives
\[
3^{100b}u_0+1=2^{150b+1}u_1,\quad
3^{150b}u_1+1=2^{225b+1}u_2,\quad
3^{225b}u_2+1=2^{350b+1}u_3.
\tag{17}
\]
Consequently the same nested determinants satisfy
\[
\begin{split}
J_r&=2^{150b+1-r}u_1\quad(1\leq r\leq19b),\\
J_{33b}&=2^{117b+1}(u_1+3^{200b}u_3).
\end{split}
\tag{18}
\]
The first three block endpoints therefore have full primitive value
one. For each of those matrices, its first row consists of powers of
two and three times \(u_1\), with odd gcd exactly \(u_1\).
After removing that row content the determinant is a power of two;
removing the remaining binary content leaves one. The two intervening
zero-force blocks spend \(15b\) ranks of binary content in total.

At the fourth endpoint every row and column has only binary content.
For every row after the first, its first, pre-zero entry is
\(3^A2^{d_i-A-1}u_i^*\), whereas its diagonal is
\((3^{d_i}u_i^*+1)/2\). An odd common divisor cannot divide
three, and would have to divide both \(u_i^*\) and that diagonal;
it is therefore one. The first row has entries proportional
to \(u_1\) and \(u_2\) with only powers of two and three as
other factors; (17) gives \(\gcd(u_1,u_2)=1\). For each column
through depth \(225b\), there are likewise entries proportional
to \(u_1\) and \(u_2\): use the first row, and the start row
of the third run below depth \(225b\), or of the second run at
depth \(225b\). For each later column, use the first row and
the start row of the third run to obtain \(u_2,u_3\), also
coprime by (17). Each column has its ternary-unit diagonal, so no
factor three is possible. Removing binary row contents does not change
these odd gcd conclusions.

Moreover \(3^{350b}u_3-1\) is a positive multiple of
\(2^{2475b}\), and (17) gives
\[
3^{375b}(u_1+3^{200b}u_3)
 =3^{225b}(3^{350b}u_3-1)
   +2^{225b+1}(2^{350b+1}u_3-1).
\]
Its binary valuation is exactly \(225b+1\). Thus the complete
primitive value and binary content at the fourth endpoint are
\[
\boxed{\qquad
U_{33b}=\frac{u_1+3^{200b}u_3}{2^{225b+1}}
 >\frac{2^{2250b-1}}{3^{150b}}>3^{100b},
\qquad v_2(J_{33b})=342b+2.
\qquad}
\tag{19}
\]
The last strict comparison follows, for example, from
\(3^{250b}<2^{500b}<2^{2250b-1}\).
The original modulus is \(3^{96b+1}\), no larger than
\(3^{100b}\). Every content and the changed residue threshold
has therefore been paid in this comparison.

**Post-mortem.** The local candidate that primitive saturation persists
through the next canonical block after two exact zero-force blocks is
false on (15). The same orbit and same nested prefix are retained;
the first later pulse is large after all contents. The controls also
show exactly why substituting \(U=1\) into the unscaled zero-force
equation is wrong: its two contents differ by the spent binary factor.
The length of the displayed halving interval is unbounded with \(b\).
No member is asserted H1, and no conclusion about a whole-H1 bound is
drawn from these finite completions.

## What the whole-tail attempt still owes

There is now one finite operation for any number of actual run blocks,
and an exact coherent ternary phase on its infinite natural depth
chain. These are author-recorded constructions and necessary costs.
The attempted passage to a real upper bound is unresolved. The
canonical ranks are not bounded, exact zero blocks need not persist,
and the actual content factors need not be bounded. None of the proved
facts compares the signed lift in (10) with its integer lower bound.

The remaining obligation is still a quantitative consequence of the
entire H1 tail for the actual signed expressions (2)--(4), including
their cores and content. It must force a finite value below its own
threshold, or another stated contradiction. A mere bound on residue
phases, separately primitive values, or a finite string of zero
increments is insufficient. This is not a claim that the hard estimate
has been replaced by an easier one. The same-companion alternative
also retains its original open height obligation.

The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/evidence/_index|exact evidence]]
reconstructs a five-run natural profile in two block partitions and
two members of (15), comparing the full forcing with original matrices,
the separate kernel, all content factors and finite ternary phases.
The written arguments establish the universal identities, phase law
and family. No outside source theorem, independent review, or new
verification tier is claimed.
