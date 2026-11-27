---
name: theory/g0_cycles/L2952_two_sided_context_certificates/_proof
desc: Exact two-sided cofactors, finite prefix certificates and affine real bounds.
tags: []
sources: []
created: 2026-10-27T13:24:38Z
updated: 2026-10-27T13:24:38Z
---

# theory/g0_cycles/L2952_two_sided_context_certificates/_proof


## General construction

Write the recurrence as \(3x_i+c=2^{a_i}x_{i+1}\), with odd ordinary
labels when integrality is invoked. For past length \(h\) and future length
\(\ell\), the literal block translations \(B_i,C_i\) satisfy

\[
2^{F_i}x_i=3^h x_{i-h}+cB_i,\qquad
2^{E_i}x_{i+\ell}=3^\ell x_i+cC_i.
\]

Translations are computed with unit forcing, by \(C\leftarrow3C+2^E\)
and \(E\leftarrow E+a\). These equations retain the order and both directions
of one orbit, including any cyclic seams.

First suppose four selected rows have common \(F_i=F\) and \(E_i=E\).
For their ordered matrix \([1,B,C]\), put
\(b_i=(-1)^i\det([1,B,C]_{\text{row }i\text{ omitted}})\), using zero-based
row numbers. If its rank is three, set \(g=\gcd_i b_i>0\) and \(a_i=b_i/g\).
Then

\[
\sum a_i=\sum a_iB_i=\sum a_iC_i=0.
\]

For \(L=\sum a_ix_i\), summing the two row equations gives

\[
2^F L=3^h\sum a_ix_{i-h},\qquad
3^\ell L=2^E\sum a_ix_{i+\ell}.
\]

The future endpoints are odd, and \(\sum a_i=0\), so their weighted sum
is even. Therefore \(v_2(L)\ge E+1\) and \(v_3(L)\ge h\), with
\(v_p(0)=+\infty\). Put \(C_+=\sum_{a_i>0}a_i\). If \(R\) is the
span of the labels in the nonzero support of \(a\), subtracting the least
label and using \(\sum a_i=0\) shows

\[
|L|\le C_+R,\qquad N(L)\le\frac{C_+R}{2^{E+1}3^h}.
\]

The rank condition does not imply \(L\ne0\); nonvanishing needs its own
argument. All cofactors and their full gcd are retained.

Let \(J=\det[1,x_{i-h},x_i,x_{i+\ell}]\) on the selected rows, and suppose
\(c\ne0\). Expanding \(\det[1,B,C,x]\) in its last column gives \(-gL\).
Substitute the row equations for \(B,C\), eliminate multiples of the
\(x\)-column, and permute columns. The result is

\[
L=-\frac{3^h2^E}{c^2g}J.
\]

Thus this construction is a normalization of an actual selected monomial
minor, whose total homogeneous degree is three. For a rational unit cycle
with reduced common denominator \(q\), clearing the labels multiplies
\(J\) by \(q^3\). The two translation columns acquire forcing \(q\),
so their actual cofactor gcd becomes \(q^2g\); the primitive vector stays
\(a\) and \(L_{\rm clear}=qL\). The linear scaling of \(L\) does not
permit discarding the raw minor's degree-three clearing charge.

## Literal finite contexts

Let \(w\) be the literal word in
`wiki/theory/g0_cycles/L2171_bounded_combination_hybrid_obstruction/evidence/assets/fixture.json`,
indexed from zero. The evidence reconstructs its rational labels directly;
it does not assume the obstruction theorem of
[[theory/g0_cycles/L2171_bounded_combination_hybrid_obstruction/_index|L2171]].
There are \(K=306\) phases, total exponent \(A=485\), reduced common
\(q=2^{485}-3^{306}\), and minimum at phase 252. The fixed point is
recomputed from \(S=0,A=0\), followed at each exponent by
\(S\leftarrow3S+2^A\), \(A\leftarrow A+a\), and \(x_0=S/(2^A-3^K)\).
All cyclic rows, positivity and distinct labels are checked.

For the conditional statements below, indices are relative to a designated
label \(m\), corresponding to phase 252. A finite window \([u,v]\) means
labels at every integer position \(u,\ldots,v\), with exponents
\(w_{(252+j)\bmod306}\) for \(u\le j<v\). All these labels must belong
to one ordinary trajectory. Cyclic closure of that trajectory is not assumed
by the conditional exclusions. The word notation fixes every exponent even
when a window crosses the original phase zero.

## Equal weights: a selected mixed-lag minor

Take rows \((25,259,265,271)\), \(h=3\), \(\ell=8\). Their data are

\[
F=4,\ E=9,\ B=(19,23,29,19),\ C=(6625,7345,6625,6305),
\quad g=160,\quad a=(-57,20,-8,45).
\]

Hence \(C_+=65\) and \(L=-(432/5)J\). The rational control has
\(N(J)=1.8841825430\ldots\) and \(N(L)=0.3768365086\ldots\).

Extra valuations follow from finite identities, without factoring the
numerator of the full return. For a past expansion of length \(t\), write

\[
x_i=P_{i,t}+\frac{3^t}{2^{F_{i,t}}}x_{i-t}.
\]

Here \(P_{i,t}\) is the exact dyadic prefix; for the four rows with
\(t=17\), its coefficient-weighted sum is

\[
\sum a_iP_{i,17}=\frac{5580017303067}{2^{30}},
\]

whose 3-adic valuation is at least 17. Every tail also has valuation
at least 17, proving \(v_3(L)\ge17\).

For a future expansion of length \(t\), write

\[
x_i=Q_{i,t}+\frac{2^{E_{i,t}}}{3^t}x_{i+t}.
\]

Use lengths \((9,9,8,9)\). The weighted prefix is \(-4096/19683\),
and each coefficient-weighted tail has 2-adic valuation at least 12.
This proves \(v_2(L)\ge12\). The exact prefix sums, tail valuations and
native directional identities are checked in the evidence.

The required window is \([-10,88]\), of length 98. The selected relative
rows are \((79,7,13,19)\); the long row at 79 is part of the cost.
Their forward affine formulas give \(L(m)=\alpha m+\beta\), where

\[
\alpha=-\frac{2808119272316465277694532824400506044627}{2^{104}},
\qquad
\beta=-\frac{3128087168442506768605184226239139459987}{2^{104}}.
\]

Both coefficients are negative, so \(L(m)\ne0\) for every \(m>0\).
On \(1\le m\le3000\), the maximum of \(|L(m)|\) occurs at an endpoint.
Its resulting norm upper bound is exactly

\[
\frac{\max_{m\in\{1,3000\}}|\alpha m+\beta|}{2^{12}3^{17}}
=\frac{3853445772344690598926476295120145072401}
{4905598995193968586193556443905879179264}<1.
\]

One can instead use the support span. A maximum of affine pair differences
is convex, so its maximum on the same interval is also at an endpoint.
The resulting bound is

\[
\frac{9611107543808738912929957429616486854892755}
{10728545002489209298005307942822157765050368}<1.
\]

An ordinary realization would make \(L\) a nonzero integer, contradicting
\(N(L)\ge1\). This excludes the stated finite context and height family.
No claim that every closed source contains this window has been proved.

## Unequal weights and retained real cancellation

The condition on equal weights can be dropped by replacing \(B_i\) with
\(P_i=B_i/2^{F_i}\). Clear its dyadic column by a common power of two and
use the primitive cofactor vector of \([1,P,C]\). Then

\[
\sum a_i=\sum a_iP_i=\sum a_iC_i=0,
\quad
v_3(L)\ge h+\min_{a_i\ne0}v_3(a_i).
\]

Put \(b_0=\min_{a_i\ne0}(E_i+v_2(a_i))\). Writing the future odd
labels as \(1+2z_i\) in the summed future equation yields

\[
v_2(L)\ge\min\left(b_0+1,\ v_2\left(\sum a_i2^{E_i}\right)\right).
\]

This is an integer-coefficient linear form in actual labels, or a context
determinant. It is not claimed to be a single equal-weight monomial minor.
Every coefficient and the column clearing are charged; on a fixed word,
clearing the source by \(q\) again sends \(L\) to \(qL\).

For \(h=\ell=9\), rows \((252,253,255,259)\) give

\[
a=(-483985422,598815343,-109667682,-5162239),\qquad
L(m)=\frac{2129739m-989020149}{256}.
\]

The needed window is \([-9,16]\), with literal exponent word

\[
(2,2,2,4,3,2,1,5,2,1,1,1,1,1,2,1,1,1,1,2,1,1,1,1,1).
\]

The relative rows are \((0,1,3,7)\). The past-nine weighted prefix is
zero, giving \(v_3(L)\ge9\). For future lengths \((8,9,8,9)\), write
each endpoint as \(1+2z_i\) before summing. The prefix, including the
constant tail contributions, is \(-30833340416/729\); it has valuation
at least 11. Every remaining coefficient-weighted tail has valuation
at least 11. Thus \(v_2(L)\ge11\), consistent with the general structural
bound above. Odd endpoint parity is essential to this extra bit.

The only zero is \(m=329673383/709913\), which is not an integer.
For an integer \(1\le m\le5000\), endpoint evaluation gives

\[
0<N(L)\le\frac{3219891617}{3439853568}<1,
\]

contradicting the ordinary integer floor. The upper endpoint of the strict
real interval is \(3769526951/709913\approx5309.8435\); no conclusion
beyond the certified interval is asserted. At the rational control the
actual norm is \(0.0055849620\ldots\); the bound using only the displayed
structural digits is \(0.2010586324\ldots\).

This use of \(|\alpha m+\beta|\), with its real cancellation, is stronger
than separately bounding the summands or using their support span. It still
leaves the source-wide height and selection input open.

## Standing and controls

All identities and certificates are author-recorded. Their elementary
mathematical reduction is written above, and the finite inputs are rerunnable.
The existing proof of L2171 already contains other combinations rejecting
its rational cycle; nonintegrality of that example is not new here. The
contribution is the specified selected-minor construction and a simultaneous
finite-context divisibility, nonvanishing and height certificate.

The evidence preserves positive \(3x-1\) cycles through 5 and 17, negative
\(3x+1\) cycles through -5 and -17, \(5x+1\) cycles through 13 and 17,
and offset clearings. Multiplier-five past rows carry \(5^h\), supplying
no \(3^h\) divisibility. Ten longer ordinary offset cycles provide 151
nonzero cofactor values, all of norm at least one. The small native cycles
alone do not supply nonzero cofactors in the declared equal-weight windows.
No density, inverse-limit source or collection of independently chosen rows
replaces one ordinary trajectory in these arguments.
