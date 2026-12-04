---
name: theory/g0_cycles/L8609_conditional_low_affine_bound/_proof
desc: "Adaptive primitive expansion gives an absolute surviving amplitude floor and an explicit conditional LOW exclusion."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L8609_conditional_low_affine_bound/_proof

***

## Hypotheses and standing

Use [[research/g0_cycles/dyadic_hole_lifting/actual_transport/conventions|the BOD states and actual forms]].
Let K tend to infinity, and let two nonzero original ordinary pairs or
canonical presentations have all labels in a fixed \(O(\log K)\)
initial interval. Reduced pairs, inactive anchors and all-equal fallbacks
are retained. Let \(h>0\) be a lower bound on the source heights,
with \(h\ge\log_2 K-O(1)\); suppose their local height span is
\(W\le C_W h\). Let their actual contents be \(s_j,t_j\), and suppose
\[
 V=\max_j(s_j+\alpha t_j)\le bh,\qquad b>0.
\]
Fix \(\delta>0\) with \(b+2\delta<1\), independently of K.
The two hypotheses still required after the algebra below are:

* **SU-infinity-N.** For a fixed dimension bound N and every
  \(\epsilon>0\), some \(c_\epsilon>0\) satisfies
  \[
   |\sum z_i|\ge c_\epsilon\max|z_i|Q^{-\epsilon}
  \]
  for every nonempty tuple of at most N signed 2,3-units with no
  nonempty vanishing subsum. Here Q is the largest absolute coordinate
  of their primitive integer vector, after common denominator clearing.
* **Affine residual bound (ARB).** For some complete zero-subsum deletion
  in the adaptive expansion below, the full, unchanged affine constant
  obeys
  \[
    |C|\le A_0 B_*2^{dh},\qquad A_0>0,\quad d<1,
    \tag{ARB}
  \]
  where \(A_0,d\) are fixed and \(B_*\) is the surviving amplitude
  divided by the retained small-divisor product.

The conclusion is that the actual normalized gap is either zero or has
absolute value at least two, for all sufficiently large K. The argument
proves only this implication. ARB is open in the required generality.
The external S-unit statement is an explicit hypothesis; no source
proof is accepted by this filing. Standing is author-recorded, tier 0.

## Primitive coefficients before denominator clearing

Choose the first active label a as reference and write
\[
 x_i=\mu_i(x_a+\eta_i),\quad \mu_i\ge1/8,\quad 0\le\eta_i\le64.
\]
The bounds follow from DENS, including every prefix, and do not discard
the intercept. The actual normalized difference is
\[
 Z=\Lambda x_a+C,\quad
 \Lambda=\sum_i u_1c_{1i}\mu_i-\sum_i u_2c_{2i}\mu_i.
 \tag{1}
\]
All coefficients in (1) and C lie in \(\mathbb Z[1/6]\).

A genuine primitive triangle has raw divisor \(g_j=2^{d_j}-1\),
where \(d_j\) is the gcd of the dyadic height differences. A raw
coefficient is \(2^u-2^v\), with \(d_j\mid u-v\).
If \(g_j\ge2^{\delta h}\), expand the actual quotient:
\[
 \frac{2^u-2^v}{2^{d_j}-1}
 =\pm2^{\min(u,v)}
      \sum_{\ell=0}^{|u-v|/d_j-1}2^{\ell d_j}.
 \tag{2}
\]
Since \(d_j>\delta h\) and \(|u-v|\le W\), there are at most
\(C_W/\delta\) terms per coefficient. If \(g_j<2^{\delta h}\),
keep its two-term numerator and denominator. Pairs, reductions and
fallbacks have effective divisor one and their actual unit coefficients.

Let \(G_s\) be the product of the retained small divisors only. Expanding
the other form's small divisor into \(2^{d_j}-1\) costs at most two
terms per contribution. Equations (1)-(2) give
\[
 G_s<2^{2\delta h},\qquad
 G_s\Lambda=\sum_{i=1}^n z_i,\qquad
 n\le N:=24+12\lceil C_W/\delta\rceil. \tag{3}
\]
Each \(z_i\) is a signed 2,3-unit. All extra binary exponents are
nonnegative. In particular,
\[
 |z_i|\ge 2^{-V}/8.
 \tag{4}
\]
No actual primitive coefficient or original-family member has changed.

If \(\Lambda\ne0\), delete zero subsums until the remainder is
nonempty and nondegenerate. For any such remainder,
\[
 B_*:=\max_{\rm remaining}|z_i|/G_s
 \ge\frac18\,2^{-(b+2\delta)h}. \tag{5}
\]
This lower bound is independent of how much of the largest original
amplitude was deleted.

The binary and ternary exponent ranges in (3) are \(O(h)\).
Indeed, the local prefix length and sums are \(O(\log K)=O(h)\),
the actual contents are bounded by V, and the dyadic coefficient
exponents by W. Thus a fixed \(A>0\) gives
\(\log_2 Q\le Ah\) for each remainder. Removing coordinates cannot
increase primitive projective height. Both A and N are fixed before K
tends to infinity.

## Conditional exclusion

If \(\Lambda=0\), then \(Z=C\in\mathbb Z[1/6]\). But actual normalized
values have odd numerator over D, so \(Z\in(2/D)\mathbb Z\).
As D is prime to six,
\(\mathbb Z[1/6]\cap(2/D)\mathbb Z=2\mathbb Z\).
Hence Z cannot be a distinct close gap.

Otherwise use the remainder in ARB and assume SU-infinity-N. Choose
\[
 \epsilon A<\tfrac12\min(1-b-2\delta,1-d).
\]
Since \(x_a\ge2^h\),
\[
 \begin{aligned}
 |Z|&\ge B_*\bigl(c_\epsilon2^{(1-\epsilon A)h}
                    -A_0 2^{dh}\bigr)\\
 &\ge \frac{c_\epsilon}{16}
              2^{(1-\epsilon A-b-2\delta)h}\longrightarrow\infty.
 \end{aligned}
\]
This proves the stated conditional conclusion. The unknown constant and
onset are not made effective by the proof.

## Two sufficient affine-constant conditions

The expansion may be tagged by source label. Each tagged intercept is
its leading coefficient times an \(\eta_i\in[0,64]\). If the total
full affine constant of the deleted groups is zero, the remaining
tags represent all of C. Then \(|C|\le64N B_*\), so ARB holds with
d=0. Cancellation at a common label is a useful example, but the
deleted constants need not vanish in general.

If the root \(-C/\Lambda\), in the reference coordinates, is the
fixed point of a nonempty literal nonclosing BOD word, its absolute
value is less than 2560. To see this, write its map as \(P(x+\eta)\).
DENS gives \(0\le\eta\le64\), and the exact separation argument in
[[theory/g0_cycles/L8607_mixed_barycenter_exclusion/_proof|the mixed proof]]
gives \(|\log_2 P|>1/26\). Therefore
\[
 |\kappa|=\left|\frac{P\eta}{P-1}\right|<64\cdot40=2560.
\]
Since \(|\Lambda|\le N B_*\), ARB follows with \(A_0=2560N,d=0\).
This condition does not assume a unit projection scalar.

## Source interface, tests and unresolved scope

The S-unit hypothesis is the archimedean fixed-dimension statement form
discussed in
[[research/g0_cycles/dyadic_hole_lifting/actual_transport/low_residuals|the LOW source interface]].
Its source proof and the necessary external input are not reconstructed
here. The small-carrier statement used elsewhere is likewise not proved
by (1)-(5): the present theorem explicitly assumes \(V\le bh\).

The [[research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence/_index|exact retained tests]]
include 28 adaptive expansions, six with actual primitive divisors
15,255,4095,65535,16777215,4294967295 in both forms.
They reconstruct the coefficients, units, geometric identity and absolute
floor. The separate affine-constant first tests include three nonperiodic
roots and four PS severe-loss regressions. Finite tests do not prove ARB.
Long terminal intervals can have \(\log Q=O(K)\), so this proof does
not extend to that class. Nor does it supply an integer full-return
certificate or a proof of L526.
