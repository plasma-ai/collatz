---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/torsion_carrier
title: "A whole-conductor algebra with the torsion coordinate retained"
desc: |
  An exact finite free algebra for every exponent cell, including
  gcd(K,A)>1. Its two-term element has norm -Delta, and the ideal
  generated with the word element has index gcd(Delta,rho).
  The algebra has rank K; no arithmetic bound follows yet.
tags: []
sources: []
created: 2026-10-20T17:50:00Z
updated: 2026-11-25T12:15:20Z
---

# A whole-conductor algebra with the torsion coordinate retained

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/torsion_carrier/evidence/_index|evidence/]]: Exact determinant, quotient, complete-basis and ideal-membership
controls for the all-cell carrier, including a noncoprime word
whose shorter norm loses a factor 59.

***

**Target and standing.** This author-recorded construction by Plasma AI
supplies an exact object for the algebraic branch of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|whole-conductor
sketch]]. It extends the coprime-cell
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/_index|order
carrier]] to every cell by retaining a finite-order coordinate.
It is a representation and an ideal-index identity, not a cycle exclusion
or a new bound on that index. L526 remains open.

## The algebra and its norm

Let \(K,A\) be positive integers, put
\[
 \Delta=2^A-3^K,\quad d=\gcd(K,A),\quad k=K/d,\quad a=A/d,
\]
and choose integers \(s,r\) with \(sk+ra=1\). Define the finite free
\(\mathbb Z\)-algebra
\[
 \mathcal O=
 \mathbb Z[z,t]/(z^d-1,\ t^k-2z^{-r}),\qquad
 \eta=t^az^{-s},\qquad h=3-\eta.                    \tag{1}
\]
Negative powers of \(z\) mean their residues modulo \(d\), so (1)
is an integral presentation. A basis is
\(\{t^iz^j:0\le i<k,\ 0\le j<d\}\). Its rank is \(kd=K\).
It need not be a domain or an order in a number field.
Here the norm of an element means the determinant of multiplication
on this free abelian group.

Multiplication by \(\eta\) permutes the basis positions with powers
of 2 as weights. Indeed, if \(q\ge0\) and
\(aq=k f_q+i_q\), \(0\le i_q<k\), then
\[
 \eta^q=2^{f_q}t^{i_q}z^{j_q},\qquad
 j_q\equiv-sq-rf_q\pmod d.                          \tag{2}
\]
The positions \((i_q,j_q)\), \(0\le q<K\), are all distinct.
If \(i_q=i_{q'}\), coprimality of \(a,k\) gives \(q'=q+k\ell\);
then \(f_{q'}=f_q+a\ell\) and
\[
 j_{q'}-j_q\equiv-(sk+ra)\ell\equiv-\ell\pmod d.
\]
Equality of the second position forces \(d\mid\ell\), hence
\(K\mid q'-q\). This proves the assertion.

Also
\[
 \eta^k=2^az^{-1},\qquad \eta^K=2^A.
\]
Thus the multiplication matrix of \(\eta\) is one weighted cycle
of length \(K\), with product of its weights \(2^A\).
Its characteristic polynomial is \(X^K-2^A\), either by expanding
the determinant of this cyclic matrix or by using the basis orbit.
Consequently
\[
                       N_{\mathcal O}(h)=3^K-2^A=-\Delta.         \tag{3}
\]
No coprimality condition on \(K,A\) is omitted here.

## Exact quotient and the original gcd

Let \(D=|\Delta|\). Both 2 and 3 are units modulo \(D\).
In \(\mathbb Z/D\mathbb Z\), put
\[
 g_0=2^s3^r,\qquad q_0=2^a3^{-k}.
\]
When \(D=1\), this denotes the unique elements of the trivial ring.
The defining relations are satisfied, because
\[
 q_0^d=1,\qquad g_0^kq_0^r=2,\qquad
 g_0^aq_0^{-s}=3.                                  \tag{4}
\]
The last two identities follow directly from \(sk+ra=1\).
Evaluation \(t\mapsto g_0,\ z\mapsto q_0\) therefore induces a
surjection
\[
                       \mathcal O/(h)\longrightarrow\mathbb Z/D\mathbb Z.
\]
By (3), multiplication by \(h\) has nonzero determinant of absolute
value \(D\), so its cokernel has exactly \(D\) elements.
The surjection is an isomorphism:
\[
                       \mathcal O/(h)\simeq\mathbb Z/D\mathbb Z. \tag{5}
\]

For a positive word \(w=(e_0,\ldots,e_{K-1})\) of total \(A\), let
\[
 E_j=\sum_{\ell<j}e_\ell,\qquad
 \rho(w)=\sum_{j<K}3^{K-1-j}2^{E_j},\qquad
 \beta_w=\sum_{j<K}2^{E_j}\eta^{K-1-j}.              \tag{6}
\]
Equations (2) and (6) give exactly one positive power-of-two
coefficient in each basis position. There is no collision of terms,
including when \(d>1\). Under (5), \(\beta_w\) maps to \(\rho(w)\).
Hence
\[
 h\mid\beta_w\ \Longleftrightarrow\ \Delta\mid\rho(w),\qquad
 \mathcal O/(h,\beta_w)\simeq
       \mathbb Z/\gcd(\Delta,\rho(w))\mathbb Z.       \tag{7}
\]
In particular the ideal \((h,\beta_w)\) has index the **original**
whole-word gcd, not a cofactor or the norm of a shorter cell.

There is also exact denominator recovery. The unique rational
coefficient vector \(\gamma=h^{-1}\beta_w\) has least common
denominator \(D/\gcd(\Delta,\rho)\). Indeed, the least positive
integer \(m\) with \(m\gamma\in\mathcal O\) is the additive order
of \(\beta_w\) in (5), which is the additive order of \(\rho\)
modulo \(D\).

The coefficient condition retains the word as well. With the positions
in (2) known, the coefficient at \(q=K-1-j\) is
\(2^{E_j+f_q}\); subtracting \(f_q\) from its exponent recovers \(E_j\),
then all the \(e_j\). An arbitrary array of positive powers of 2 is
not automatically a word: the recovered prefixes must start at zero,
increase strictly, and end below \(A\).

## Why the extra coordinate is necessary

Using \(\alpha^K=2\) and \(3-\alpha^A\) without the new coordinate
has norm
\[
 N_{\mathbb Z[\alpha]}(3-\alpha^A)
                   =(3^k-2^a)^d.                  \tag{8}
\]
To see this, raising the \(K\) conjugates of \(\alpha\) to the
\(A\)-th power gives each root of \(X^k-2^a\) with multiplicity \(d\).
For \(d=1\), (8) agrees with (3). For \(d>1\), it generally does not.
This is a limitation of extending the old coprime formula without
its hypothesis, not a defect in the formula at coprime cells.

For example, the primitive word
\[
 w=(1,1,1,2,1,4),\quad (K,A)=(6,10),\quad
 \Delta=295,\quad \rho=745,\quad \gcd(\Delta,\rho)=5
\]
has \(d=2,k=3,a=5\). The unextended norm is
\((27-32)^2=25\); it omits the conductor factor 59.
Taking \(s=2,r=-1\) in (1) instead gives
\[
 z^2=1,\quad t^3=2z,\quad \eta=t^5,\quad N(h)=-295.
\]
In the ordered basis
\((1,z,t,tz,t^2,t^2z)\), its word element is
\[
                         \beta_w=(64,128,256,64,128,64).
\]
It is not divisible by \(h\), in agreement with \(295\nmid745\);
the quotient by \((h,\beta_w)\) has size 5, and the rational witness
has least common denominator 59. This is a rational control,
not an integral survivor.

## What remains to be extracted

The construction covers every positive exponent word and recovers
original integrality exactly. It does **not** give a rank bound:
the algebra still has rank \(K\), and coefficient heights remain
unbounded. Its linear presentation has cyclic cokernel (5), so
linear elimination alone returns the original conductor condition.
This is consistent with the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/cofactor_chain_boundary|cofactor-chain
boundary]]; no second relation is obtained by changing the presentation.
The previously recorded failure of bare norm-size comparison is also
not repaired by (3).

One concrete algebraic target is a short nonparallel unit relation in
the quotient by \(J=(h,\beta_w)\). Equivalently, after clearing any
powers of 2 and 3 used as denominators, exhibit
\[
             2^u3^v-\sigma\in J,\qquad \sigma\in\{1,-1\},
 \qquad 0<|Av+Ku|\le C A^{2-\delta},                \tag{9}
\]
with effective \(C,\delta>0\) on every original integral survivor.
The quotient (7) makes this precisely a relation modulo the original
gcd. Negative exponents are legitimate only in the quotient or in
the localization at 6, where those denominators are units.
The representation makes the ideal and the coefficient constraints
available for an attack; it does not prove (9), a strict decrease,
or an easier substitute for (9).

**Post-mortem.** Target (9) fails as a step toward excluding integral
words. On an integral survivor \(J=(h,\beta_w)\) is the ideal
\((h)\), the same for every such word of the cell, so a relation in
the quotient by \(J\) is a property of \(h\) and not of the word. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/relation_margin|relation-margin
page]] proves, on qualified L328, that every signed relation modulo
\(\Delta\) with \(0<N\le AK\) has \(N>AK-(22+28\log_2K)K\). Since
\(K>A/2\) on a survivor, (9) is unmet once \(A\) passes a threshold
that depends only on \(C\) and \(\delta\). The identities (1)--(8)
stand; the failure does not affect them. What this page still offers
an attack is the word element \(\beta_w\) and the coefficients of
\(h^{-1}\beta_w\); a relation in the quotient by \(J\) is not. This
is a proved obstruction to (9) as a link, at author-recorded
standing; the
[route's post-mortem](../post_mortem.md) gives the full account.

Any use of a number-field unit theorem must handle the fact that
\(\mathcal O\) may have zero divisors, its degree grows, and components
can have common prime divisors in their integral reductions.
Passing to one component or discarding the finite-order coordinate
is not a whole-conductor argument. The ideal-index identity alone
is also sign-neutral and supplies no exclusion of the \(3x-1\)
controls.

The [exact evidence](evidence/_index.md) tests determinant, quotient
evaluation, coefficient recovery and divisibility, including the
noncoprime control. It supports this construction at author standing;
the unrestricted arithmetic estimate and effective finite remainder
in the combined sketch remain open.
