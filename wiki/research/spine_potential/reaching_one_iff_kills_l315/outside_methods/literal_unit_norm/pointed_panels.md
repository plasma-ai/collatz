---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/pointed_panels
desc: |
  A rank-one first block gives a fixed-horizon convolution and an exact
  rank recurrence for the same mixed determinant. Literal bridge
  weights price every nonzero increment. Contracting natural pd cores
  can still saturate at one or jump across zero with large primitive values.
tags: []
sources: []
created: 2026-10-21T11:44:46Z
updated: 2026-10-21T11:44:46Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/pointed_panels

***

This author-recorded calculation by Plasma AI develops the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/pd_jumps|moving-anchor pd selection]].
The whole target remains that no positive natural seed satisfies H1.
The calculation constructs the same nonzero integer at each rank and
decides relative-core and sign-crossing suppliers. It proves no
whole-H1 norm bound.

## One first row and the full finite convolution

Take two odd states on one positive natural orbit,

\[
y+1=2^A u,\qquad z+1=2^E v,\qquad E>A\geq1,
\]

where the later state starts a maximal odd run and the first state may
be inside an earlier one. The first state's even exit
is \(e=3^A u-1\), and \(z=T^L(e)\), with the bridge beginning and
ending in zero. Write \(O\) for its one-count, and \(H_k\) for its
literal zero coefficient at position \(k\). Thus \(H_0=1\), and
\(H_k=3^{k-O(k)}\) at a zero, where \(O(k)\) counts preceding ones.
Put \(H_k=0\) outside the bridge. The later even exit is
\(f=3^E v-1\), and

\[
\rho=2/3,\qquad \frac1{F_f(X)}=\sum_{j\geq0}b_jX^j,\qquad n=E-A.
\tag{1}
\]

These are formal coefficients and finite evaluations. In particular
\(b_0=1\) and \(b_j\in3\mathbb Z\) for \(j\geq1\), because all
positive-degree coefficients of the literal \(F_f\) are divisible
by three.

For \(1\leq q\leq n\), take the first row \(y\) and the first \(q\)
states of the \(E\)-run in reverse order. Denote its original
rank-\((q+1)\) depth determinant by \(j_q\). Its depth list is
\(A,E-q+1,\ldots,E\). Define

\[
U_m=\sum_{1\leq k\leq m}H_k\rho^k,\qquad
V_q=\sum_{0\leq j<q}b_j\rho^j U_{n-j}.
\]

Then

\[
\boxed{\qquad
2^{q+1}j_q=1+3^A u-3^E vV_q.
\qquad}
\tag{2}
\]

Here \(j_q\) is exactly the original integer panel, with
\[
j_q\ne0,\qquad
2^{q+1}j_q\equiv1\pmod{3^A},\qquad
|j_q|\geq\ell_{q+1},
\]
\[
\ell_r=\min(2^{-r}\bmod3^A,\ 3^A-(2^{-r}\bmod3^A)).
\tag{3}
\]

For a derivation, specialize the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/mixed_runs|full mixed-run forcing]]
to \(p=1\). The first reciprocal is \(P=1\), and
\(h=E-q+1-A=n-q+1\). Its forcing coefficients are

\[
\eta_0=-\sum_{k=1}^{h}H_k2^{k-1}3^{h-k},\qquad
\eta_l=-2^{h-1}H_{h+l}\quad(l\geq1).
\tag{4}
\]

All are nonpositive. If \(\beta=[N_*/F_f]_{<q}\), then regrouping
this finite product gives

\[
\beta(\rho)=-\frac{3^h}{2}
 \sum_{j<q}b_j\rho^j\sum_{1\leq k\leq n-j}H_k\rho^k
 =-\frac{3^h}{2}V_q.
\]

Insert this into the general same-value identity. Since
\(A+q-1+h=E\), the result is (2). This calculation does not
complete an untruncated product before evaluating it. All boundary
terms of the mixed-run formula remain in the cutoff \(k+j\leq n\).
The old row cannot see the later exit: \(n<L+E\).

## An exact recurrence in the later rank

For \(1\leq q<n\), define the nonnegative integer

\[
\Lambda_q=\sum_{1\leq k\leq n-q}
 H_k2^{k-1}3^{E-q-k}.
\tag{5}
\]

The exponent \(E-q-k\) is at least \(A\). A zero after the
bridge's first zero has \(H_k\) divisible by three, so
\(\Lambda_q\in3^{A+1}\mathbb Z_{\geq0}\). It is positive
exactly when a second bridge zero is visible by position \(n-q\).
Taking the difference of (2) at successive ranks gives

\[
\boxed{\qquad
2j_{q+1}=j_q-vb_q\Lambda_q.
\qquad}
\tag{6}
\]

Indeed \(V_{q+1}-V_q=b_q\rho^q U_{n-q}\), which gives (6)
after division by \(2^{q+1}\). No coefficient clearing or evaluated
gcd has been omitted in (5)--(6).

Every nonzero increment \(I_q=vb_q\Lambda_q\) satisfies

\[
I_q\in3^{A+2}v\mathbb Z,\qquad |I_q|\geq3^{A+2}v.
\tag{7}
\]

For a fixed pair, set \(M=3^{A+2}v\). Iterating (6) yields the
additional rank congruence

\[
2^{q-1}j_q\equiv j_1\pmod M.
\tag{8}
\]

The least absolute representative of
\(2^{-(q-1)}j_1\bmod M\) is therefore a further lower bound for
\(|j_q|\). It is nonzero, because \(j_1\) is a ternary unit, and
is at least the original threshold (3). This is a priced constraint,
not an upper estimate or a change to the target.

The recurrence explains why choosing a rank by a change of sign is
insufficient. If \(j_qj_{q+1}<0\), then

\[
|j_q|+2|j_{q+1}|=|I_q|\geq3^{A+2}v.
\tag{9}
\]

Zero increments instead give exact halving. If \(k\) successive
increments vanish, they require \(2^k\mid j_q\). That binary
content must be present in the same integer; it is not an available
real contraction after the content has already been removed.
These observations do not rule out a sufficiently accurate signed
balance at a nonzero increment.

Under H1 the pd-jump page supplies a cofinal family of these pairs,
with \(q=\lceil E/25\rceil\), all selected rows pd, and \(v/u\to0\).
All smaller positive ranks also use pd rows. The algebraic range
\(q\leq E-A\) can be larger; pd status beyond the supplied prefix
requires an additional argument.
The construction removes the first reciprocal and replaces the
general signed correction by the finite positive weights (5).
The open step is a whole-tail correlation of the actual \(b_q\),
\(\Lambda_q\), and cores giving \(|j_q|<\ell_{q+1}\) on a forced
selection. Neither (6) nor a favorable residue in (8) supplies it.

## Contracting cores can leave primitive value one

For every \(A\geq6\), take

\[
E=\left\lfloor\frac{5A+2}{3}\right\rfloor,\qquad
w=1^A0\,1^E.
\tag{10}
\]

Realize \(w\) using the author-tier-0
[[theory/g1_tower/L829_finite_pd_profile_completion/_index|positive finite-profile completion]].
It appends \(H_{\mathrm{pad}}=3(A+E)\) zeros and certifies the
whole unknown future below their first score. The initial point
and the start of the \(E\)-run are consecutive pd points:
their score difference is \((5A+2)\bmod3\leq2\), and all
intervening scores are strictly below the second peak. Every
point of the second odd run is pd for this completion.

Thus (10) meets the actual consecutive-return and core-contraction
hypotheses, with \(v/u\to0\) as \(A\to\infty\). For every
\(1\leq q\leq E-A\), it has \(H=1\), and all the weights (5)
vanish. Exact natural transport gives

\[
3^A u+1=2^{E+1}v,\qquad j_q=2^{E-q}v.
\tag{11}
\]

The first original matrix row has entries
\[
2^{E-(d_j-A)}3^{d_j-A}v
\]
at its column depths \(d_j\). Its complete gcd is \(2^A v\).
Dividing that row by its content leaves determinant
\(2^{E-q-A}\). Removing the remaining binary content leaves
exactly one. Further integral row or column content division
cannot make a nonzero integer smaller than one.

In particular the admissible ranks \(q=\lceil E/25\rceil\) tend
to infinity. This refutes any uniform local supplier, under just
these finite natural-return hypotheses, which bounds the primitive
absolute value by a function \(\varepsilon(v/u)\to0\).
It also refutes the corresponding proposed bound on
\(|j_q|/\ell_{q+1}\). Constants times positive powers of \(v/u\)
are included. The full H1 hypothesis is not among the hypotheses
of this refuted local implication.

**Post-mortem.** The small core ratio is a real fact. It does not
measure the primitive determinant: the surviving core is complete
row content, and its removal leaves one. A relative-core estimate
would need an additional signed coefficient relation. This failure
does not justify treating a natural finite completion as an H1 orbit.

## A sign change can skip the entire small-value range

Change (10) to
\[
E=\left\lfloor\frac{5A+4}{3}\right\rfloor,\qquad
w=1^A0^2\,1^E,\qquad A\geq6.
\tag{12}
\]

The same completion gives consecutive pd points with drop at most
two, and again \(v/u\to0\). Put \(f=3^E v-1\). It is positive
and divisible by \(2^{H_{\mathrm{pad}}}\), where
\(H_{\mathrm{pad}}=3(A+E)>E+1\). Thus the later reciprocal is
\((1,-3,0,\ldots)\) throughout every rank below consideration.
For \(1\leq q\leq E-A-1\), the complete same-value formulas are

\[
j_1=\frac{(2^{E+1}-3^E)v-1}{2}<0,
\tag{13}
\]
\[
j_q=\frac{(3^E+2^{E+1})v-1}{2^q}>0\qquad(q\geq2).
\tag{14}
\]

They follow either from the mixed scalar identity with \(t_1=-1\),
or from (2). At the sign change, (6) has
\(b_1=-3\), \(\Lambda_1=3^{E-1}\), and \(I_1=-3^E v\).
There is no intermediate continuous rank.

All rows and columns of these original matrices are primitive.
To check this without a generic determinant estimate, let
\(d_j\) be any of the later column depths. The first row's first
entry is \(2^{E+1}v-1\), and its other entries are
\[
2^{E-d_j+A+1}3^{d_j-A}v.
\]
The first entry is coprime to \(6v\). Each later row has a first
entry consisting of powers of two and three times \(v\), and its
diagonal entry is \(f/2+1\), also coprime to \(6v\).
This proves the row gcds are one. The first column uses the same
comparison; each later column contains its diagonal entry and
the indicated first-row entry, proving its gcd is one.

The first determinant \(j_1\) is odd. For \(q\geq2\), its exact
binary content and remaining primitive value are

\[
v_2(j_q)=E+1-q,\qquad
\frac{j_q}{2^{E+1-q}}=
K=v+\frac{f}{2^{E+1}}.
\tag{15}
\]

Here \(K\) is odd and prime to three, and is independent of \(q\).
The padding gives
\[
K\geq v+2^{H_{\mathrm{pad}}-E-1}>3^A.
\]
Also \(3^E-2^{E+1}\geq3^{E-1}\) and \(E\geq A+2\), so
\(|j_1|>3^A\). Both sides of the sign change therefore have
primitive magnitude greater than every balanced-residue threshold
modulo \(3^A\). For (15) the transported exponent is \(E+2\),
since \((q+1)+(E+1-q)=E+2\); the original threshold is not
reused after division.

This refutes the proposed local inference that varying the rank
until its sign changes, together with the real core contraction,
forces a small primitive value. It refutes it for the actual
literal matrices, after row, column, binary and ternary content
are accounted for, at unbounded depths and with an unbounded range of
later ranks. The sign crossing itself is between total ranks two and
three. It says nothing against a new estimate using the whole H1 tail.

**Post-mortem.** Restoring the first nonzero signed increment
repairs the zero-transfer degeneracy, but the increment is
\(3^E v\). The values jump across zero, and all subsequent
halvings in the displayed range merely spend existing binary
content. A larger local rank census cannot repair that inference.
The changed operation to investigate is the exact later-return
recurrence (6), with its actual reciprocal signs and positive
bridge weights conditioned on the same whole H1 tail.

The [[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/pd_jumps|multi-gap core calculation]]
also rejects the specified scalar amortization of several such
contractions. No uniform operator norm or scalar core ratio is
substituted for the surviving signed correlation. The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/evidence/_index|exact evidence]]
checks (2), (5)--(8), nonzero boundary corrections, later-return
coefficients, and the natural controls. The universal results
rest on these written derivations, at author standing.
