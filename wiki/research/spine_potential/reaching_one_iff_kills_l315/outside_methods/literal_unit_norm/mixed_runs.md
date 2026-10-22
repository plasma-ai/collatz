---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/mixed_runs
desc: |
  Two natural odd-run blocks admit an exact polynomial forcing formula.
  When the sampled convolution is complete, it compresses to a scalar
  relation with a fully priced ternary denominator. An isolated intervening
  zero saturates after content; longer even blocks retain a local norm cost.
tags: []
sources: []
created: 2026-10-21T10:28:37Z
updated: 2026-10-21T10:28:37Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/mixed_runs

***

This author-recorded argument by Plasma AI constructs the actual core
pairing for two distinct runs on one positive natural orbit. It tests
the mixed-run supplier in the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/_index|natural H1 norm sketch]].
The identities do not assume H1. Their use under H1 still requires a
forced selection and a strict bound on the same determinant.

## Two blocks and the literal bridge

Let an odd run start at \(y+1=2^D u\), and let a later odd run
start at \(z+1=2^E v\), with positive odd cores \(u,v\). The
even exit of the first run is \(e=3^D u-1\). Write

\[
z=T^L(e),\qquad L\geq1,
\]

and assume the \(L\) intervening bits begin and end with zero.
They may contain other odd runs. Let \(O,Z\) be their one and
zero counts, \(O+Z=L\), and let \(H(X)\) be their literal zero
polynomial, restarting the zero count at \(e\). Thus \(H(0)=1\),

\[
F_e(X)=H(X)+3^Z X^{L+E}F_f(X),\qquad f=3^E v-1.
\tag{1}
\]

Choose \(p,q\geq1\), \(p\leq D\), and put

\[
A=D-p+1,\qquad B=E-q+1>D,\qquad h=B-A\geq p.
\tag{2}
\]

The panel consists of the first \(p\) states of the \(D\)-run
in reverse order, followed by the first \(q\) states of the
\(E\)-run in reverse order. Its increasing depths are
\(A,\ldots,D,B,\ldots,E\). All these are actual states on
one orbit; pd is a separate hypothesis when needed.

Let

\[
P(X)=\sum_{i<p}b_iX^i=[H(X)^{-1}]_{<p},\qquad
P(X)H(X)=\sum_m f_mX^m.
\tag{3}
\]

This inverse has integer coefficients, \(f_0=1\), and
\(f_1=\cdots=f_{p-1}=0\). Equation (1) justifies replacing
\(F_e\) by \(H\) at every coefficient used here: the greatest
offset sampled from the first run is \(E-A<L+E\).

Define the integer polynomial of degree below \(q\)

\[
N(X)=\eta_0+\sum_{1\leq l<q}\eta_lX^l,
\]
\[
\eta_0=-\sum_{m=p}^{h} f_m2^{m-p}3^{h-m},\qquad
\eta_l=-2^{h-p}f_{h+l}\quad(l\geq1).
\tag{4}
\]

Let \(\beta_l=[X^l]\bigl(N(X)/F_f(X)\bigr)\), \(0\leq l<q\). The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/signed_blocks|integer inverse coefficients]]
of the entire panel are exactly

\[
(B_0,\ldots,B_{p+q-1})
  =(b_0,\ldots,b_{p-1},\beta_0,\ldots,\beta_{q-1}).
\tag{5}
\]

For a derivation, the first new column of the residual matrix gives

\[
C_p=3^h\left(1-\sum_{m\leq h}f_m(2/3)^m\right)
    =2^p\eta_0.
\]

In each following column, the old rows contribute
\(-2^{h+l}f_{h+l}\) to the recursion for \(C_{p+l}\).
Dividing by \(2^{p+l}\) gives \(\eta_l\). The new rows
have the Toeplitz kernel of \(F_f\), so solving their columns
is precisely division by that unit-constant series. This proves
(4)--(5), including the powers of two in the integer weight.

Writing \(\rho=2/3\), the same determinant therefore satisfies

\[
\boxed{\quad
2^{p+q}J_{p+q}
 =1+3^D uP(\rho)
   +2^p3^{A+q-1}v\sum_{l<q}\beta_l\rho^l.
\quad}
\tag{6}
\]

This is the original panel determinant, not the determinant of a
changed carrier. Equations (4)--(6) replace a matrix inverse by one
finite polynomial product and one reciprocal. They do not bound
the signed expression.

## Complete bridge convolution and its exact denominator

Suppose, in addition, that

\[
\deg(PH)\leq h.
\tag{7}
\]

The simple condition \(B\geq D+L-1\) is sufficient for (7),
but is not necessary when \(P\) has small degree or the product
cancels. All \(\eta_l\), \(l\geq1\), then vanish. Let

\[
H(\rho)=\frac{\kappa}{3^O},\qquad
P(\rho)=\frac{\sigma}{3^{p-1}},\qquad
a=\frac{3^{O+p-1}-\kappa\sigma}{2^p}.
\tag{8}
\]

Here \(\kappa,\sigma\) are odd integers and \(a\in\mathbb Z\).
The first denominator follows because every zero in the bridge
has at most \(O\) preceding ones. Oddness follows from the
constant term, since all positive-degree evaluations have an even
numerator. Finally \(1-PH\in X^p\mathbb Z[X]\); clearing its
odd denominator proves divisibility by \(2^p\) in (8). These
are specified clearings, not assertions that the fractions are reduced.

Let \(J'_q\) denote the one-run rank-\(q\) panel at \(z\).
Then

\[
\boxed{\quad
3^{O+p-1}J_{p+q}
 =aJ'_q+2^{L+E-p-q}v\sigma.
\quad}
\tag{9}
\]

The exponent of two is nonnegative by (2). To prove (9), the
finite natural transport identity is

\[
3^D u+H(\rho)=2^{L+E}3^{-O}v.
\tag{10}
\]

Under (7), equation (4) gives
\(\eta_0=3^h(1-H(\rho)P(\rho))/2^p\).
Insert this and the one-run reciprocal formula in (6), and then
use (10). This yields

\[
J_{p+q}
=\frac{1-HP}{2^p}J'_q
 +2^{L+E-p-q}3^{-O}vP,
\]

where the evaluations are at \(\rho\). Clearing as in (8)
gives (9). No infinite real evaluation is used.

In particular the right side of (9) has **exact** ternary valuation
\(O+p-1\): the original panel is a ternary unit. Removing that
entire factor recovers \(J_{p+q}\), not a smaller auxiliary.
The required comparison is still

\[
\left|aJ'_q+2^{L+E-p-q}v\sigma\right|
 <3^{O+p-1}\ell_{p+q},\qquad
\ell_{p+q}=\min(2^{-p-q}\bmod3^A,\,3^A-(2^{-p-q}\bmod3^A)).
\tag{11}
\]

The endpoint term in (9) must remain in this comparison. A small
\(a\), or a short \(P\), alone does not imply (11). There is no
proved H1 selection satisfying (7), let alone (11).

## The exact correction when the convolution is incomplete

There is also a fully integral identity without (7). Extend (4) to
all \(l\geq1\), obtaining a finite polynomial \(N_*(X)\).
Let \(Q_q=[F_f^{-1}]_{<q}\) and

\[
\mathcal T_q(X)=[N_*(X)Q_q(X)]_{\geq q},\qquad
\mathcal E=
 \frac{3^{O+D+q-1}v}{2^q}\mathcal T_q(\rho).
\tag{C1}
\]

Then the exact same-value formula is

\[
\boxed{\quad
3^{O+p-1}J_{p+q}
 =aJ'_q+2^{L+E-p-q}v\sigma-\mathcal E,\qquad
\mathcal E\in2^{h-p}3^Bv\,\mathbb Z.
\quad}
\tag{C2}
\]

Indeed \(N_*(\rho)=3^h(1-H(\rho)P(\rho))/2^p\).
Multiplying the complete evaluations therefore gives the right
side of (9), while truncating that product below degree \(q\)
subtracts exactly the tail (C1). This proves the equality in (C2).

The divisibility statement follows term by term from the literal
units, without a denominator estimate. Write
\(Q_q=\sum_{j<q}b'_jX^j\), and let \(O(k)\) count the
ones before a zero position \(k<L\) in the bridge. Expanding
the tail gives the integer formula

\[
\mathcal E=-v
\sum_{\substack{0\leq i<p,\ 0\leq j<q,\ k<L\text{ a zero}\\
                  i+k>h,\ i+j+k\geq h+q}}
b_i b'_j\,
2^{i+j+k-p-q}
3^{E+p-1-i-j+O-O(k)}.
\tag{C3}
\]

The binary exponent is at least \(h-p\), and the ternary
exponent is at least \(E-j\geq E-q+1=B\). In deriving
(C3), the zero coefficient is exactly \(3^{k-O(k)}\);
it is not replaced by a unit of the same valuation. All terms,
signs and cancellations remain available. If \(\mathcal E\)
is nonzero, its absolute value is at least the displayed divisor;
this is not an absolute lower bound on the sum in (C2), where
it may cancel the other terms.

Condition (7) makes this tail zero. A more flexible sufficient
condition is the strict degree margin
\(\deg N_*+\deg Q_q<q\), when both polynomials are nonzero.
The exact condition for the scalar formula is
\(\mathcal T_q(\rho)=0\); polynomial vanishing is sufficient
but not necessary. Neither margin nor evaluated cancellation is
asserted under H1.

The correction cannot simply be omitted. Take
\(D=20,E=28,p=q=4\), the bridge \(01^{10}0\), and
the positive finite-profile completion of
\(1^{20}01^{10}01^{28}\). All eight selected positions are
pd on its whole natural orbit. Here

\[
A=17,\quad B=25,\quad h=8,\quad
H=1+3X^{11},\quad P=1,
\]
\[
N_*=-48X^3,\qquad Q_q=1-3X,\qquad
\mathcal T_q=144X^4.
\]

Thus
\(\mathcal E=16\,3^{31}v\ne0\). Equation (8) gives
\(a=-3456,\sigma=27\), and (C2) becomes

\[
3^{13}J_8
 =-3456J'_4+2^{32}\,27v-16\,3^{31}v.
\tag{C4}
\]

The completed scalar expression, omitting the last term, is
positive, whereas the actual determinant is negative. To check
the latter without an observed sign heuristic, the padded exit
has \(J'_4=(1-3^{28}v)/16\), so (C4) simplifies to

\[
3^{13}J_8
 =-216+\left(27\,2^{32}-216\,3^{28}\right)v<0.
\]

The positive sign without the correction follows from
\(J'_4<0\). The selected pd assertion follows from the finite
scores: the first selected block's minimum score is 45; the
intermediate length-ten run has score at most \(-12\), and the
last run has maximum score 20. Every selected point in that last
run is pd because the padded future lies below its exit. These
exact expressions and the natural seed are retained in the
evidence. This control is not asserted H1.

**Post-mortem.** Extending the scalar compression to arbitrary
bridges fails at the truncation boundary, even with literal units,
one orbit and whole-future pd rows. The error is a paid signed
integer with the explicit divisor in (C2), not a negligible real
tail. The repair is (C2)--(C3): retain that boundary term and
study its cancellation with the two scalar terms. A larger local
minimum census would not establish the missing H1 correlation.

## Consecutive runs separated by \(g\) zeros

Take the bridge to be \(0^g\), and assume

\[
g\geq1,\qquad B\geq D+g.
\tag{12}
\]

Then \(H=1+3X+\cdots+(3X)^{g-1}\). Write

\[
V_p(X)=\left[\frac{1-X}{1-X^g}\right]_{<p},\qquad
T_p=V_p(2)\in2\mathbb Z+1,\qquad
t_p=\frac{1-(2^g-1)T_p}{2^p}\in\mathbb Z.
\tag{13}
\]

For \(g=1\), the rational function in (13) is (1), so
\(T_p=1,t_p=0\). For \(g\geq2\), writing \(p=mg+s\)
with \(0\leq s<g\) gives

\[
t_p=\begin{cases}
1,&s=0,\\
-(2^{g-1}-1),&s=1,\\
2^{g-s},&2\leq s<g.
\end{cases}
\tag{14}
\]

These formulas follow by summing the complete pairs
\(X^{jg}-X^{jg+1}\) in \(V_p\), with the possible final
unpaired positive term. In (9), cancel the common specified
factor \(3^{p-1}\). The result is the integer relation

\[
\boxed{\quad
J_{p+q}=t_pJ'_q+2^{g+E-p-q}vT_p.
\quad}
\tag{15}
\]

The new inverse block is
\(3^{B-A}t_p[F_f^{-1}]_{<q}\). Thus (15) uses the actual
produced vector, with both natural cores and every weight restored.

### One separating zero spends the surviving core in row content

For \(g=1\), every new inverse coefficient is zero, yet

\[
J_{p+q}=2^{E+1-p-q}v>0.
\tag{16}
\]

The exponent is nonnegative because the depths in the two blocks
are distinct integers from \(A\) through \(E\). The first row
of the original integer panel has entries

\[
2^{E-(d_j-A)}3^{d_j-A}v.
\tag{17}
\]

The earliest and latest depths are \(A,E\), so the gcd of
this row is exactly \(2^A v\). After dividing just this row
by its complete content, the determinant is
\(2^{E+1-p-q-A}\), an integer power of two. Removing its
binary content leaves exactly (1); no odd factor remains.
Further primitive row or column reductions cannot yield a strict
integer norm gain. They only divide the remaining power of two.
If the original \(J_{p+q}\) is used instead, its lower bound
remains the original \(\ell_{p+q}\).

This is an exact saturation result for (12) with \(g=1\), even
when the selected rows are pd. It does not exclude other bridges.

### More separating zeros before the next return

Assume \(g\geq2\). At the second exit \(f\), let the initial
even block and ensuing odd run have lengths \(g',L'\geq1\).
If \(q\leq g'+L'\), the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/pd_blocks|pre-return reciprocal calculation]]
gives \(S'_q=[F_f^{-1}]_{<q}(\rho)\in2\mathbb Z+1\).
Equations (13)--(14) give \(t_p\ne0\) and

\[
\frac{2^{g-p}|T_p|}{|t_p|}
 \leq\frac{2^g}{2^g-1}\left(1+\frac{2^{-p}}{|t_p|}\right)
 \leq2.
\]

Taking the absolute value only after the exact combination (15)
therefore gives

\[
|J_{p+q}|
\geq\frac{|t_p|}{2^q}
       \left((3^E-2^{E+1})v-1\right).
\tag{18}
\]

Here \(E\geq D+g+q-1\geq3\). For \(E\geq3\),
\(3^E-2^{E+1}\geq3^{E-1}\). Consequently

\[
|J_{p+q}|\geq\frac{3^{E-1}-1}{2^q}
             >\frac{3^A-1}{2}\geq\ell_{p+q}.
\tag{19}
\]

For the strict middle inequality, (12) implies
\(E-1-A\geq p+g+q-3\geq q\), and
\((3^q3^A-1)/2^q>(3^A-1)/2\) for \(q\geq1\).
Thus combining these two runs does not remove the pre-return
cost of the later reciprocal. The estimate is on the original
same integer; no unaccounted content is used to make it small.

## Natural controls and the changed decision

There are pd examples at unbounded depths and ranks in the isolated
zero case. For \(k\geq1\), prescribe the finite word

\[
1^{25k}0\,1^{30k},\qquad p=q=k.
\tag{20}
\]

Use the author-tier-0
[[theory/g1_tower/L829_finite_pd_profile_completion/_index|positive finite-profile completion]]:
append \(3O\) zeros, where \(O=55k\), and choose the positive
natural residue with that complete parity prefix. Its proof
bounds the entire unknown future below the score of the appended
zero. Within (20), the last selected first-run score is
\(75k-5(k-1)=70k+5\), above the second-run maximum
\(90k-2(25k+1)=40k-2\). All selected second-run positions
are pd as well. The construction therefore meets every local
pd and common-orbit condition in (12), and (16)--(17) apply.
No member is asserted H1 or terminating.

## What H1 supplies for the general construction

The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/pd_blocks|consecutive-pd selection lemma]]
does force general pairs of the form (2). Fix any one of its
qualifying runs, with \(p=\lceil D/25\rceil\). Under natural H1,
the later qualifying runs have \(E\to\infty\), with
\(q=\lceil E/25\rceil\to\infty\), and their selected minimum
depths \(E-q+1\) tend to infinity. Choose those with \(E-q+1>D\).
Their actual bridges begin and end with zero. Thus (6) and the
corrected formula (C2) apply to a cofinal family on the same
hypothetical natural H1 orbit, with the first block fixed.
H1 has not supplied (7), consecutive runs, a short bridge, or a
small boundary term.

There is an additional core cost in this fixed-first-block use.
Let \(J_p\ne0\) be the original first-block determinant and put

\[
M_q=\sum_{l<q}\beta_l2^l3^{q-1-l}\in3\mathbb Z.
\]

Each \(\beta_l\) is a noninitial integer inverse coefficient,
so it is divisible by three. Equation (6) is exactly

\[
2^qJ_{p+q}=J_p+3^A vM_q.
\tag{21}
\]

For \(q>v_2(J_p)\), necessarily \(M_q\ne0\): otherwise
\(J_p/2^q\) would have to be an integer. Hence

\[
|J_{p+q}|
\geq\frac{3^{A+1}v-|J_p|}{2^q}.
\tag{22}
\]

Consequently any strict norm supplier for these fixed-first-block
panels would have to force, on its selected later run,

\[
v<\frac{2^q\ell_{p+q}+|J_p|}{3^{A+1}}.
\tag{23}
\]

This is a necessary condition for that proposed strict estimate,
not an extra hypothesis granted by H1. In particular, since
\(\ell_{p+q}\leq(3^A-1)/2\), this requires a core smaller
than \(2^{q-1}/3+|J_p|/3^{A+1}\).
The explicit original modulus remains in (23). No bound for the
whole method class follows: moving the first block changes \(J_p\),
and panels with several later cores do not have the single factor
\(v\) in (21).

This selects a concrete next test. A proposed fixed-first-block
estimate must first account for (23), and a proposed scalar
compression must account for (C2). Adaptive pairs may instead
balance the two actual cores before estimating the boundary
term. Neither the small-core condition nor such an adaptive
balance is established.

**Post-mortem.** Exact core transport supplies (6) and, when its
convolution closes, (9). It does not erase the endpoint term.
For one separating zero, all transferred coefficients vanish but
the full content calculation saturates at one. For longer zero
blocks, a later pre-return reciprocal still forces (19). These
are failures of the stated local suppliers, not a no-go theorem
for all mixed panels or full H1.

The first changed test is to sample the second zero of the first
row, so its transfer is genuinely nonzero. The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/first_overlap|three-run calculation]]
prices that test on actual cores. A general two-run use beyond
(7) retains the entire forcing polynomial (4); forcing it small
requires a whole-H1 argument concerning the bridge and the later
reciprocal together. No such estimate is supplied by the finite
completion controls or by the scalar identity alone.

All identities and scoped costs are author-recorded. The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/evidence/_index|exact evidence]]
reconstructs the original natural matrices separately, including
nonconsecutive bridges, complete ternary division and the full
row content in (17). The proofs carry the unbounded statements.
