---
name: research/spine_potential/ge_bin_source_forms/short_forms
title: "Short nonroot forms and the joint sign/content gap"
desc: "A linear-height nonroot supply sharpens the hypothetical survivor to an aligned family; affordable escape from its positive-source line remains open."
tags: []
sources: []
created: 2026-10-28T22:50:00Z
updated: 2026-10-28T22:50:00Z
---

# Short nonroot forms and the joint sign/content gap

***

The exclusion GE_bin remains open. The new ingredient in the
[[research/spine_potential/ge_bin_source_forms/_index|source-form sketch]]
is an unconditional short polynomial whose evaluation at $243/128$
is nonzero. On a hypothetical fixed positive source, its state value
must nevertheless vanish. The unresolved selection problem is to
escape that source line at an affordable coefficient price.

Put $p=243,q=128,R=115$, $\rho=p/q$ and $\sigma=q/p$.
All forms refer to the same literal digit prefix and the same
ordinary source $y_0>0$, $y_0\equiv106\pmod{115}$. For
$P=\sum_{i=0}^d c_iX^i$, write

$$
r_j(P)=\sum_i c_i\epsilon_{j+i},\quad
Y_0(P)=\sum_i c_i y_i,\quad
E(P)=\max\left(\sum c_i^+,\sum c_i^-\right).
$$

The kernel $K_{d,s}$ means $r_0=\cdots=r_{s-1}=0$.
The complete price with a fixed source bound $B=y_0+1$ is
$B|P(\rho)|+\sigma^sE(P)$. If that price is below $q^s$,
ordinary divisibility forces $Y_0=0$. This is a contradiction
only when a separate argument proves $Y_0\ne0$.

## The supplied link

[[theory/spine_potential/L10507_ge_short_nonroot_forms/_index|L10507]]
supplies, for every binary prefix of length $3s$, a nonzero
$P\in K_{2s,s}$ with $H(P)\le2s+1$ and $P(\rho)\ne0$.
The proof uses a coefficient-box collision, followed by exact
division by $128X-243$ only while a proved residual bound licenses it.
Each division lowers height by a factor greater than 115 and adds
one fitted residual. It also improves the full coefficient envelope.

For one fixed hypothetical infinite source, every form in this small
box eventually has $Y_0=0$, because

$$
\frac{B(2s+1)}{q^s}\sum_{i=0}^{2s}\rho^i
 +\frac{(2s+1)^2}{p^s}\longrightarrow0,
\qquad \frac{p^2}{q^3}=\frac{59049}{2097152}<1.
$$

The [[theory/spine_potential/L10506_ge_source_pencil/_index|finite pencil]]
$q^{2s}Y_0=Ny_0+RS$ then places all these images on one line,
and the nonroot form guarantees a nonzero image. Their rational
span is exactly one-dimensional for every sufficiently large $s$.
This is stronger than a rank-at-most-one conclusion or an assertion
that all small forms might lie in the base locus $N=S=0$.
It remains a conditional necessity, not a contradiction.

The associated unreduced formal pairs satisfy
$H(B_{\rm pol})\le2s+1$, $H(A)\le2s(2s+1)$,
$B_{\rm pol}F-A=0\pmod{z^{3s}}$, and
$A(\sigma)/B_{\rm pol}(\sigma)=-py_0/R$ with nonzero denominator.
Their degrees grow with $s$. Neither bounded rational-core height
after cancellation nor recurrence of one fixed formal core follows.

## Nonvanishing alternatives and the exact gap

The pencil provides several sufficient certificates:

- Orient $N>0$ and require $S\ge0$. Then $Y_0>0$ for every positive
  source in the plus recurrence.
- In the specified positive coset, the weaker inequality
  $N>0$ and $106N+RS>0$ also gives $Y_0>0$.
- Require $P(1)\not\equiv0\pmod\ell$ for $\ell=5$ or 23.
  Since $y_i\equiv106\pmod{115}$, this makes $Y_0\ne0$ modulo $\ell$.
- Supply two affordable forms with independent pencil images.
  They cannot both lie on the same source line. This is sufficient;
  it is not equivalent to producing one certified form.

**[GAP 1]** Select one such certificate at arbitrarily large useful
windows, with its entire coefficient and source price paid.
At $d=2s$, the weaker height bound $H(P)\le32^s$ already suffices:

$$
\frac{B|P(\rho)|+\sigma^sE(P)}{q^s}
\le B\frac{\rho}{\rho-1}
       \left(\frac{59049}{65536}\right)^s
       +(2s+1)\left(\frac{32}{243}\right)^s\longrightarrow0.
$$

The hypothetical-source supplier is equivalent to GE_bin by this
consumer and vacuity in the reverse direction. No strictly weaker
keystone standing is claimed.

## What qualitative existence does and does not buy

At an unbounded leading normal index $r$, set $s=r-1,d=2s$.
The pencil image has full rational rank two. If $P,Q$ have independent
images, $S(Q)P-S(P)Q$ has $S=0$ and nonzero $N$. Thus a sign-cone
point exists at useful degree. Its primitive coefficient height is
uncontrolled. This weaker sign condition removes a qualitative
degree obstruction that the full weighted-tail cone did not settle.

For wrong-sign inputs with $N_i>0,S_i<0$, order them so
$S_1/S_2<N_1/N_2$. Any rational $u/v$ in the half-open interval
$[S_1/S_2,N_1/N_2)$ gives $vP_1-uP_2$ in the sign cone.
The integer multipliers and their actual coefficient content must
be charged. Interval width alone does not give a universal inverse
square-root denominator estimate: on $[1/K^2,1/K)$ the least positive
denominator is $K+1$, while the width is $(K-1)/K^2$.
Nor do the image coordinates bound an arbitrary presented primitive
lift; the base-locus examples are in the
[[research/spine_potential/ge_bin_source_forms/pencil_repairs|coherence and lift account]].

[[theory/spine_potential/L10508_ge_difference_coset_escape/_index|First differences modulo 5 or 23]]
supply unbounded degree-$s$ cofactor forms with nonzero $P(1)$ residue.
The augmented all-ones determinant is, up to sign, a normal Hankel
determinant of the first differences. This supplies the residue
hypothesis qualitatively. Its general cofactor height bound still
does not pay for an arbitrary fixed source.

[[theory/spine_potential/L10509_ge_short_modular_lift/_index|The primitive modular-lift counterexample]]
shows why combining full modular rank with the short-vector count
does not automatically repair this cost. At $s=16,d=32$, a period
with one final digit changed has full augmented rank modulo 5,
but every height-33 kernel form has $P(1)=0$ exactly. The example
does not have a normal leading difference block and does not refute
the $32^s$ supplier. It is repaired by the height-one sign form
$X^{16}-1$ on the same word.

## First tests and the joint repair

The [[research/spine_potential/ge_bin_source_forms/evidence/_index|exact evidence]]
replays all 4,680 binary words at $s=1,2,3,4$, with one positive
coset-106 realizer per word. Every selected short nonroot form is
nonzero on its unchanged finite source, and every complete source
envelope is unpaid. The changing finite realizers prove no asymptotic
statement about a single ordinary source.

Six larger fixed sources retain sign forms of heights $4,5,1,7,10,1$
and short nonroot forms of heights $1,1,1,2,2,1$. All their complete
source prices remain unpaid. The generic boundary construction
$S=0$ fails even the coefficient condition $E<p^s$ in five of the
six cases. Clearing the image coordinates is not a cheap lift theorem.

Two complementary finite tests motivate a joint sign/content supplier.
On $100011$, the height-one form
$X^4-X^3-X^2-X-1$ fits two residuals but has
$N=-95377903,S=712171$. Its virtual source lies in $(0,1)$, while
its coefficient sum is $-3$. The original sign cone fails for that
form; either the coset residue or the wider positive-coset sign test
certifies its nonzero state value. On the period-plus-one-error
window of L10509, small coset escape fails but the positive period
form succeeds. Both tests retain the whole unchanged source.

The next attack is a quantitative dichotomy: if primitive modular
escape is expensive, force an affordable positive direction, or
find a counterexample satisfying both failures. The two tests
support this as a live repair; they do not prove the dichotomy.
The linear-height aligned-family specification also gives a precise
input for a possible rigidity argument. No such rigidity theorem
is assumed.

## Controls and integrality

The controls $y=0,-1$ have small nonroot zero forms $1,X-1$ and are
consistent with the new theorem. Their first differences have no
unbounded normal indices. For the sign-reversed recurrence the pencil
is $Ny_0-RS$, and the positive constant-one control invalidates a
literal transplant of the plus sign test. A native positive coset-9
finite source still passes the modular certificate with its full
unpaid height. For $5x+1$, use $p=3125,R=2997$ and a divisor such
as 3 of that native modulus, with coset 880. The coefficient envelope
loses $p^2<q^3$, just as it does for $p=3,q=2$. These inequalities,
and the plus sign in the pencil, are used explicitly.

The three descriptions of the root and affine zero fixtures remain
as in [[research/spine_potential/ge_bin_source_forms/zero_lines|the zero-line account]].
Root stripping repairs the root fixture only at an unpaid price;
it does not change the affine nonroot zero form. The positive
ordinary source is fixed before any form is chosen and across all
lengths in every asymptotic conclusion. No argument substitutes a
2-adic seed, a real seed, Haar measure or a family of finite realizers.
