---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reciprocal_tail_filter/finite_remainders
desc: |
  A finite reciprocal polynomial expresses the same pointed-panel
  numerator using the real zero tail and its full product boundary.
  Consecutive pd geometry makes a second bridge zero visible throughout
  the certified recurrence range; the single-zero branch stays separate.
tags: []
sources: []
created: 2026-10-21T14:43:17Z
updated: 2026-10-21T14:43:17Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reciprocal_tail_filter/finite_remainders

***

This is an author-recorded operation for the
[whole-H1 estimate attempt](_index.md). Its inputs are the original
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/pointed_panels|pointed integer and finite convolution]].
It does not replace that integer by a differently normalized row.

## A finite polynomial and one convergent series

On one natural orbit write

\[
y+1=2^A u,\quad z+1=2^E v,\quad E>A\geq1,\quad
e=3^A u-1,\quad z=T^L(e),\quad f=3^E v-1.
\]

The bridge starts and ends in zero. Its literal zero coefficients are
`H_k=3^(k-O(k))` at its zero positions and zero elsewhere, including
outside the bridge; `H_0=1`. Put

\[
\rho=2/3,\quad R=E-A,\quad B=3^E v,\quad C=1+3^A u,
\quad G(X)=\sum_{k\geq1}H_kX^k.
\]

Let `F=F_f` be the literal zero series at the later even exit. Since
`F(0)=1`, its formal inverse has integer coefficients `b_j`. Set

\[
P_q(X)=\sum_{0\leq j<q}b_jX^j,\qquad
V_q=[P_qG]_{\leq R}(\rho),\qquad
W_q=[P_qG]_{>R}(\rho).
\tag{1}
\]

Here `G` and `P_q` are finite polynomials, so `W_q` is a finite,
exactly computable boundary. The accepted same-value formula is

\[
2^{q+1}j_q=C-BV_q,\qquad 1\leq q\leq R.
\tag{2}
\]

Here `q` counts the later-run rows; the original determinant `j_q`
has total rank `q+1`.

Suppose the positive real value `F(rho)` is finite. Define

\[
\epsilon_s=\sum_{k\geq s}[X^k]F\,\rho^k,\qquad
E_q=P_q(\rho)F(\rho)-1.
\]

Formal contact `P_qF-1 in X^q Z[[X]]` and finite summation give

\[
E_q=\sum_{j<q}b_j\rho^j\epsilon_{q-j},\qquad
V_q=\frac{G(\rho)}{F(\rho)}(1+E_q)-W_q.
\tag{3}
\]

For the first identity, subtract from `P_q(rho)F(rho)` its
coefficients of degrees below `q`. That finite polynomial evaluates
to one. Each remaining summand is exactly the corresponding tail
in (3). For the second identity use `P_q(rho)G(rho)=V_q+W_q`.
There is no exchange of an infinite reciprocal sum with evaluation.
In particular the exact numerator in (2) is

\[
Z_q=C-\frac{BG(\rho)}{F(\rho)}
       -\frac{BG(\rho)E_q}{F(\rho)}+BW_q.
\tag{4}
\]

Dropping `W_q` is generally wrong. The finite evidence retains a
concrete nonzero-boundary example and checks (1)--(4) over the
declared polynomial domain. Those polynomial tests do not assert
natural realization or integrality of an arbitrary choice of `B,C`.

On a hypothetical positive natural H1 tail, the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/real_tail_conditioning/_index|whole-future floor estimate]]
has the form

\[
\frac{\epsilon_s}{B+F(\rho)}
 \leq C_0(1+m_f(s))\eta^{-\delta_0m_f(s)},\qquad
\eta=\sqrt{32/27}>1,\quad\delta_0>0.
\tag{5}
\]

Here `m_f(s)` is the minimum depth of all actual pd times at or
after `s` on the future of `f`. It is not a minimum over an observed
finite window. The source constants and standing are exactly those
of the linked argument, not new numerical estimates.

Even the elementary bound

\[
|E_q|\leq\sum_{j<q}|b_j|\rho^j\epsilon_{q-j}
\tag{6}
\]

pays every reciprocal coefficient and tails as early as `epsilon_1`.
Equation (5) normalizes by `B+F`, not by `F` or by the panel's
integer threshold. Consequently it supplies no strict bound on (4).
The [geometric-block test](geometric_filter.md) proves that `|E_q|`
can be forced to grow by its local literal prefix, independently of
how the convergent positive remainder is completed.

For a whole-H1 selected pair, only `q<=q0=ceil(E/25)` is certified
pd. A sufficient, still open implication is that every natural H1
orbit supplies one of those pairs and ranks with

\[
|Z_q|<2^{q+1}\ell_{q+1},\qquad
\ell_r=\min(2^{-r}\bmod3^A,\ 3^A-(2^{-r}\bmod3^A)).
\tag{7}
\]

The original nonzero integer and its residue contradict (7). This
states precisely what an estimate would do; it is not a proof of
the estimate or a simpler replacement for the exclusion theorem.

## Which bridge weights are actually visible

Take the last pd point of one odd run and the next pd point, at the
start of the later run. Their depths and bridge length satisfy

\[
3E=5A+2L-\delta,\qquad\delta\in\{0,1,2,3,4\}.
\tag{8}
\]

Suppose the bridge has a second zero, at position `k`, so
`1<=k<=L-1`. If `k>1`, the point after its first zero starts an odd
run of depth `k-1` and is not pd. Its score is strictly below the
score of the next pd point: otherwise a maximum in the finite
interval before that point, which dominates the entire later
future, would itself be pd. Hence

\[
3(k-1)<3E-2(L-1)=5A-\delta+2,
\qquad 3k\leq5A-\delta+4.
\tag{9}
\]

For `k=1` the last inequality follows from `A>=1`, `delta<=4`.
Combining three copies of (9) with sixteen copies of `k<=L-1`
and then using (8) gives

\[
25k\leq15A+16L-3\delta-4,
\qquad25(R-k)-E\geq4-5\delta\geq-16.
\]

As `R-k` is an integer,

\[
R-k\geq\lceil E/25\rceil-1=q_0-1.
\tag{10}
\]

Thus the positive bridge sum in the rank recurrence contains this
second zero at every certified recurrence rank `1<=q<q0`.
On this branch a zero increment is exactly a zero reciprocal
coefficient, rather than an invisible second zero.

If there is only one zero, the bridge's two endpoint conditions
force `L=1`. Then `G=0`, literal transport gives
`3^A u+1=2^(E+1)v`, and (2) becomes

\[
j_q=2^{E-q}v.
\tag{11}
\]

The whole outgoing future drops out of this value. The H1 selection
does not presently exclude the possibility that its qualifying
pairs eventually all lie in this branch. This concerns only the
selected pairs, not every intervening odd run. The active-branch
visibility lemma does not resolve that selection gap.
