---
name: research/g2_original_source_carry/original_arithmetic/switches
title: Full primitive arithmetic at changes of block
desc: An exact positive cofactor recurrence after constant runs, with the full original retained;
  zero-run horizons and valuation-only ranks are false.
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T13:31:21Z
---

# Full primitive arithmetic at changes of block

***

Let $F_i(z)=(Pz+c_i)/Q$, $Q=2^b$, $P>Q$ odd, as in
[[theory/g2_divergence/L11549_unbounded_finite_zero_lifts/_index|L11549]].
Put $d=P-Q$, $B=c_1-c_0$, and assume $v=v_2(B)<b$, as in
all three alphabets. Define the positive integer linear forms
$A_i(z)=dz+c_i$. They satisfy

$$
A_i(F_i(z))=(P/Q)A_i(z).
$$

Since $d$ is odd, $F_i(z)$ is integral exactly when $Q\mid A_i(z)$.
Thus the exact number of available consecutive type-$i$ blocks is
$\ell=\lfloor v_2(A_i(z))/b\rfloor$. At that run's endpoint the
remaining valuation is $v_2(A_i(z))\bmod b$.

If this remainder is not $v$, adding the other label's difference
$\pm B$ has valuation equal to the smaller of two distinct values,
strictly below $b$. Neither block can continue. Hence a genuine switch
requires

$$
A_i(z)=2^{b\ell+v}u,\qquad u>0\text{ odd}.
$$

At the switch the other form is
$2^v(P^\ell u\pm B/2^v)$. If the next run has length $\ell'$
and the remainder needed for a further switch, its odd cofactor
$u'$ satisfies

$$
Q^{\ell'}u'=P^\ell u\pm B/2^v. \tag{S}
$$

The signs alternate. If the new form's valuation has a different
remainder, it allows its exact next constant run and then exits;
equation (S) must not be continued by inventing a different lift.
This derivation preserves the complete endpoint and the original
that determines it. A truncation of the endpoint cannot supply the
universal update.

## Literal ternary cancellation in GE

In label order $1101110,1110110$,
$(P,Q,c_0,c_1)=(243,128,172,136)$, so $B/2^v=-9$.
At a switch with $\ell\ge1$, the numerator $243^\ell u\pm9$
has ternary valuation exactly two. Division by powers of two preserves
that valuation. After the first switch all primitive cofactors are
therefore $9w$, and (S) becomes

$$
128^{\ell'}w'=243^\ell w\pm1,\qquad 3\nmid w'.
$$

This is a native arithmetic fact missing from a residue-only state.
It is not a bound on $w$ or on the regenerated division exponents.
For the other two alphabets $B/2^v=1$, so their constants must not
be silently replaced by the GE constant.

## The same-original first test

Start from

$$
z_0=1990154519345679494715849384,\qquad
\text{code}=1001101011000100.
$$

Its exact endpoint is $56653619365893201649853102199959$.
The evidence checks every form, maximal run length, cofactor and
primitive switch identity. The next canonical original-lift digits
are 5 and 81, so neither continues that original.
For each $1\le h\le8$, replacing this endpoint by $z+128^h$
leaves the next lift digit unchanged but changes its next endpoint by
$243\cdot128^{h-1}$. A fixed endpoint truncation loses precision.

The rank candidate
$\max_i\lfloor v_2(A_i(z))/7\rfloor$ increases from one at cut nine
to three at cut ten on this one ordinary trajectory. At the last
type-zero run its valuation is fourteen, whose remainder zero differs
from the required two; this correctly predicts exit after two blocks.
The current valuation alone is therefore not a decreasing rank.

This prescribed input has shifted ternary order three, so its native
original is two modulo three and has the cheaper literal odd ancestor
$8z_0/27-1$. Its passing finite forward floor does not make it a
complete minimum. The
[[research/g2_original_source_carry/reset_retention/switches|full switch and original-source comparison]]
retains this distinction, the exact binary-logarithm law and the missing
source/input gain ratio in the summable input correction estimate.

L11549 additionally supplies arbitrarily long finite runs after the
original is already canonical, in every alphabet. Its first primitive
cofactor $A/2^v$ stays fixed while its initial run exponent grows.
A bound discarding that exponent or the source height is not supplied
by a bounded first cofactor.

## Exact remaining proof input

A source-conditioned rank or credit law must control regeneration in
(S) while retaining $u$, both run exponents, phase and the unchanged
original. In the paid-bank route it must also retain the entire
reciprocal-cofactor deposit and every later gain, both original clocks,
and same-member complete $D$. Neither finite zero-run families nor
a negative overlap cycle refutes such an original-dependent theorem
under the complete minimum.

No such law is proved. Showing every fixed positive original exits
would itself be the unrestricted binary exclusion, not a weaker K.
Using the complete-minimum premise could yield a narrower supplier,
but arbitrary-H2 acquisition and same-source depth would still need
their separate arguments. The next useful test is an actual candidate
inequality on the full state against the witnesses above, rather than
a larger fixed-residue census.
