---
name: theory/g0_cycles/L8648_common_tail_forcing/_proof
desc: "Exact shared-tail witnesses, the omitted forcing term, and a uniform fixed-prefix exclusion."
created: 2026-10-29T17:20:00Z
updated: 2026-10-29T17:20:00Z
---

# theory/g0_cycles/L8648_common_tail_forcing/_proof

## Statement and notation

This is an author proof of
[[theory/g0_cycles/L8648_common_tail_forcing/_index|L8648]]. For a positive
exponent word $w=(e_0,\ldots,e_{n-1})$, write $K(w)=n$, $A(w)=\sum e_i$,
and define $\rho(\varnothing)=0$ by

$$
\rho(we)=3\rho(w)+2^{A(w)}.
$$

Thus its affine map is $(3^{K(w)}x+\rho(w))/2^{A(w)}$, and

$$
\rho(pq)=3^{K(q)}\rho(p)+2^{A(p)}\rho(q).
$$

If $D=2^{A(w)}-3^{K(w)}>0$, its rational fixed point is
$x_0=\rho(w)/D$. Every cyclic cut gives a positive odd rational with
odd denominator and the displayed native exponent. This follows also by
the recurrence $2^{e_i}y_{i+1}=3y_i+D$, where $y_i=Dx_i$ is an odd
integer. Closure and the exact divisions are checked directly below.

At a cut of a cycle with $K=2k,A=2a$, let $X=x_i,Y=x_{i+k}$ and
$d=a-A(w_i\cdots w_{i+k-1})$. The actual carry is $L=Y-2^dX$.
The debt changes by the left exponent minus the right exponent. At
$d=1$, put $M=-L=2X-Y$ and $u=2^a,v=3^k$. If $\gamma$ is the actual
next half-word, then

$$
M=\frac{2X(u-v)}u-\frac{2\rho(\gamma)}u
  < B_*:=\frac{2X(u-v)}u.
$$

For odd-denominator rational $M$, let $R_m\in\{1,\ldots,2^m\}$ be its
residue modulo $2^m$. If $M$ is positive and integral, $M\ge R_m$.
Consequently $R_m\ge B_*$ would exclude such an ordinary source. The
examples refute a rational strengthening of that proposed comparison.

## Fixed prefixes and complete witnesses

Set

$$
\alpha_0=2222222211221,\qquad \beta_0=1221122222222,
\qquad u_0=2^{23},\quad v_0=3^{13}.
$$

Both prefixes have counts $(13,23)$. For any positive-exponent tail
$\tau$, put $h=K(\tau),t=A(\tau),\mu=2^t/3^h$, and
$W=\alpha_0\tau\beta_0\tau$. Its half-counts are $k=13+h,a=23+t$.
Positive full conductor is equivalent to $u_0\mu>v_0$.

For the two witnesses, $\tau$ is the paired exponent word of
$0^z2^{3r}$, where label $s$ means $(1^s,2,2)$. Hence
$h=2z+12r,t=4z+18r$. The whole word $W$ is parsed into the paired
grammar directly: the final one in $\alpha_0$ and the initial two
twos of $\tau$ form a block. One must not assume both insertions occur
at an existing block boundary.

At cuts $0$ through $13$ the debt is

$$
(0,1,1,1,2,3,3,3,3,2,1,1,1,0).
$$

The exact positive rational cycles have these values:

| $(r,z)$ | $(K,A)$ | crossing | $M$ at cut 12 | $R_{13}$ | $B_*$ |
|---|---|---|---|---|---|
| $(13,16)$ | $(402,642)$ | cut 5, $d=3$, $1<L<2$ | $2<M<3$ | $5461$ | $13110<B_*<13111$ |
| $(35,43)$ | $(1038,1650)$ | cut 5, $d=3$, $1<L<2$ | $2<M<3$ | $5461$ | $74071041241<B_*<74071041242$ |

The complete excursion uses 13 rows and 23 left divisions. In both
examples $R_{23}=5592405$, so division precision also fails in the
second. Native closure, primitive exponent period, paired parsing,
$S\equiv0\pmod6$, the crossing and all comparisons are finite integer
calculations from the displayed inputs. The evidence reconstructs them
without cached fractions. Their nonintegral seed carries preclude an
ordinary interpretation. Whole-lap precision passes these examples;
no impossibility theorem for every fixed precision is asserted.

## Removing the actual common forcing

At cut zero, equal half-counts and equal tails give

$$
L_0=Y_0-X_0=\frac{D_0}{u_0\mu+v_0},\qquad
D_0=\rho(\alpha_0)-\rho(\beta_0)=22920926.
$$

Write $\alpha_-,\beta_-$ for their first 12 letters. Subtracting the
two affine equations through those letters yields

$$
M=C-\frac{H}{u_0\mu+v_0},\qquad
C=\frac{\rho(\alpha_-)-\rho(\beta_-)}{2^{A(\beta_-)}}
 =\frac{3470629}{1048576},\qquad
H=\frac{3^{12}D_0}{2^{A(\beta_-)}}
 =\frac{6090559917183}{1048576}.
$$

The actual next half-word at cut 12 is $\gamma=(1)\tau\beta_-$.
Its numerator is

$$
\rho(\gamma)=3^{h+12}+2\,3^{12}\rho(\tau)
                  +2^{1+t}\rho(\beta_-).
$$

Retaining just the common-tail contribution therefore gives the strict
bound

$$
M<B_{\rm paid}:=B_*-\frac{4\,3^{12}\rho(\tau)}u,
\qquad
B_{\rm paid}-M=\frac{2\,3^{12}}{u_0\mu}
                  +\frac{4\rho(\beta_-)}{u_0}.
$$

The remainder is positive. For $1\le\mu<16/9$, $M$ is increasing in
$\mu$, whereas the positive reciprocal term is at most its value at
one. Thus

$$
B_{\rm paid}
< C-\frac{H}{(16/9)u_0+v_0}
  +\frac{2\,3^{12}}{u_0}+\frac{4\rho(\beta_-)}{u_0}
=\frac{385802291892751}{89019090206720}<5.
$$

The cancellation is uniform in the actual common tail, including its
length and internal order. It is not a bound inferred from a finite
tail dictionary.

## Ordinary exclusion and limits

For any positive full conductor, $u_0\mu>v_0$, so already

$$
0<C-\frac{H}{2v_0}<M<C<5.
$$

At cut 12 the outgoing native exponents are $(1,2)$. An ordinary source
would have $X\equiv3\pmod4$ and $Y\equiv1\pmod8$, hence
$M=2X-Y\equiv5\pmod8$. Positivity and integrality would give $M\ge5$,
a contradiction. This excludes the fixed-prefix family for every tail
with positive conductor, not only the interval used for $B_{\rm paid}$.
It does not supply arbitrary prefixes. The fixed-prefix exclusion is
also consistent with finite paired-fragment order tests; the additional
use here is the exact diagnosis of the lost forcing in $B_*$.

The strict forcing bound uses positive unit $3x+1$ forcing and a positive
source. Negative $3x+1$ points do not satisfy that positive-source domain;
changing to $3x-1$ changes the forcing sign, and changing to $5x+1$
changes both the powers and the native residue conditions. The native
control cycles remain intact. Rational counterexamples do not refute
[[theory/g0_cycles/L8647_ordinary_source_crossing_bound/_index|L8647]],
ordinary ancestry pricing, or an ordinary-only residue supplier.

**Verification record.** Author algebra and exact rational replay only.
There is no independent review. The finite examples establish the stated
refutations, and the displayed identities prove the uniform fixed-prefix
bound. No inference about arbitrary ordinary paired cycles is retained.
