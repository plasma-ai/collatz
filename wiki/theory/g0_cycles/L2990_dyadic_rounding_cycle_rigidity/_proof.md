---
name: theory/g0_cycles/L2990_dyadic_rounding_cycle_rigidity/_proof
desc: "Dyadic floor and ceiling transforms with an exponent coboundary produce no strict nontrivial ordinary unit target."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2990_dyadic_rounding_cycle_rigidity/_proof

***

## The class and its exact affine identity

The hypothesis explicitly imposes

\[
b_i=a_i+T_{i+1}-T_i\ge1,\qquad \alpha_i=2^{T_i},\qquad
x_i=\alpha_i y_i+\beta_i.
\]

This scale-coboundary relation is not inferred merely from numerical
row preservation at one source. Under this relation, substituting the
two unit recurrences gives the necessary and sufficient identity

\[
2^{a_i}\beta_{i+1}=3\beta_i+1-\alpha_i.\tag{1}
\]

The totals agree: \(\sum b_i=\sum a_i=A\). Positivity gives
\(D=2^A-3^K>0\) by multiplying the original rows. A closed recurrence
\(2^{a_i}v_{i+1}=3v_i+f_i\) consequently has a positive Green formula:
each \(v_i\) is a positive weighted sum of all cyclic forcings divided
by \(D\). In particular, nonpositive forcing with at least one negative
term makes every \(v_i<0\); comparison of forcings gives comparison of
the closed solutions.

## Ordinary floor

If \(T_i<0\), \(x_i/\alpha_i\) is an even integer, so its floor
cannot be the required odd \(y_i\). Thus all \(T_i\ge0\), and floor
rounding gives \(0\le\beta_i<\alpha_i\). If any \(T_i>0\), the
forcing \(1-\alpha_i\) in (1) is nonpositive everywhere and negative
somewhere. The Green formula would give every \(\beta_i<0\), a
contradiction. Hence every \(T_i=0\).

## Ordinary ceiling

Negative scales are again incompatible with an odd target. Put
\(r_i=-\beta_i\), so \(0\le r_i<\alpha_i\). If some scale exceeds
one, the Green formula gives every \(r_i>0\), excluding a phase with
\(T_i=0\). A nonidentity profile therefore has \(\alpha_i\ge2\)
everywhere. With \(z_i=r_i/\alpha_i\), (1) becomes

\[
2^{b_i}z_{i+1}=3z_i+1-1/\alpha_i.
\]

Its forcing is at least \(1/2\). Comparing with the target's unit
forcing by the positive Green formula yields

\[
y_i/2\le z_i<1.
\]

Every positive odd integer \(y_i<2\) is one, so the target is constant.

## Least odd ceiling, with signed scales

For this convention, direct rounding of the ordinary odd integer \(x_i\)
gives the following exact cases:

- \(T_i\ge1\): \(-2\alpha_i<\beta_i<0\).
- \(T_i=0\): \(\beta_i=0\).
- \(T_i\le-1\): \(y_i=2^{-T_i}x_i+1\) and \(\beta_i=-\alpha_i\).

At scale \(T=-1\), (1) gives \(\beta_{i+1}=-2^{-a_i}\).
A positive scale has an integer negative residual, and scale zero has
residual zero; neither can equal this. A negative next scale must
therefore be \(T_{i+1}=-a_i\). At scale \(-2\), the right side of
(1) is zero, forcing \(T_{i+1}=0\). Scale zero is then absorbing.
For \(T\le-3\), the right side is \(1-4\alpha_i>0\), impossible
for any least odd ceiling residual.

A closed nonidentity profile containing \(-1\) would consequently
have to remain at \(-1\) with every \(a_i=1\). This gives \(A=K\),
contrary to \(D>0\). No other negative scale can lie on a closed
nonidentity profile. Thus every scale of such a profile is positive.
Now the same Green comparison, with \(z_i=-\beta_i/\alpha_i\), gives

\[
y_i/2\le z_i<2,\qquad y_i<4.
\]

The only possible positive odd labels are one and three. A unit odd
row starting at three must have next odd label five, since
\(3\cdot3+1=10\). Therefore three cannot occur, and the target is
again identically one.

## Triviality of the original source

In either nonidentity ceiling case, a constant unit target forces
\(b_i=2\), and hence \(A=2K\). Since the original labels are positive
integers, \(x_i\ge1\), and multiplication of its rows gives

\[
4^K=\prod_i(3+1/x_i)\le4^K.
\]

Equality forces every \(x_i=1\). Thus the only closed possibilities
in the stated rounding class are the identity or a trivial source and
target. In particular there is no strictly smaller nontrivial ordinary
unit target in this class.

## Controls and limitations

The use of ordinary odd labels enters both the rounding residual cases
and the final small-label argument. It cannot be replaced by a rational
or merely 2-adic interpretation. The multiplier and forcing also matter.
The native \(5x+1\) cycle \((13,33,83)\), with exponents \((1,1,5)\),
has least odd ceiling scales \((-1,1,1)\), target \((27,17,43)\),
and exponents \((3,1,3)\). It retains native unit forcing and increases
the minimum from thirteen to seventeen. The multiplier-three
negative-scale argument does not transfer to this control.

The finite context replay also records the rational unit \(5/7\)
word \((1,3)\), whose scale profiles at three and six preserve a
rational target when residuals are prescribed by binary contexts.
Those residuals are not real rounding of a rational label, and those
profiles are not counterexamples to the ordinary theorem. Neither
arbitrary word changes nor phase-dependent transforms without the
scale-coboundary hypothesis are ruled out here.
