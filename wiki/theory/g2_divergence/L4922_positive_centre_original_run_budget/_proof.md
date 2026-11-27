---
name: theory/g2_divergence/L4922_positive_centre_original_run_budget/_proof
title: "Proof of L4922"
desc: "A binary original acquisition and a guarded positive-centre transport give a negative-power relative-deposit estimate through an arbitrary finite run of 110 blocks."
tags: []
sources: []
created: 2026-10-28T18:20:16Z
updated: 2026-10-28T18:20:16Z
---

# Proof of L4922

***

## Original payment

The literal word $I^3$ gives

$$
X+4=\frac{729}{512}(n+5).
$$

Thus the displayed $m+1=(657/512)(n+5)-4$ is integral using only the
original binary cylinder. Since $X$ is divisible by $2^6$,
$(73X-32)/81=m+1$ has exact binary valuation five. The input starts
110, so $d(n)=2$. Positivity follows from $X\ge64$, and writing $z=n+1$,

$$
m+1=\frac{657}{512}z+\frac{145}{128}<2z \quad(z\ge2).
$$

Consequently

$$
\frac{J_9(m)}{J_9(n)}
 =\left(\frac{m+1}{n+1}\right)^9 2^{-8(5-2)}<2^{-15}.
$$

This is an original source at source clock zero and input clock nine.
No source is paid again after crossing a later transition.

## Exact positive-centre transport

Put $Z(z)=73z/729$, $\gamma_0=73/1152$, and
$C_\gamma(z)=2+\gamma(z+4)$. Direct affine composition yields

$$
ZF_{1^7}=F_{1111100}A,\qquad
C_{\gamma_0}F_0=F_{01100011}Z,
$$

$$
C_{2\gamma/3}F_I=F_{10}C_\gamma.
$$

Extra odd letters commute with $Z$. These identities preserve one actual
source, with changing source clock and slope $\gamma_r=\gamma_0(2/3)^r$.
The input's remaining $I^{R-r+3}$ implies that $X_r+4$ is divisible by
$2^{3(R-r+3)}$. This covers the binary denominator $2^{\max(7-r,0)}$
of $\gamma_r$. The ternary guard below covers $3^{r+2}$.
Both endpoints of every formal output word are therefore integral,
which forces its literal parities. No finite rational realizer is used.

Immediately before the input zero, the coordinate is divisible by $3^d$.
Thus

$$
X_0+4=\frac{3^d h+9}{2},\qquad v_3(X_0+4)=2 \quad(d\ge7),
$$

where $h$ is an ordinary integer. Each $I$ multiplies $X+4$ by $9/8$,
so $v_3(X_r+4)=2r+2$. The positive integer
$H_r=(X_r+4)/9^{r+1}$ is not divisible by three. Substitution into the
transport identity gives

$$
Y_r-2=\gamma_r(X_r+4)=\frac{73}{128}6^r H_r.
$$

The exact fourth-power ratio is

$$
\frac{(Y_r-2)^4}{(X_r+4)^3}
 =\left(\frac{73}{128}\right)^4\frac{(16/9)^r H_r}{729}.
$$

Since $H_r\ge1$ and $10^4 73^4>128^4 729$, the asserted bound follows.
The source block 10 has map $Y\mapsto(3/4)Y+1/2$, so its deposit
in the convention $G(Y+A)$ is $A=2/3$. Hence

$$
\frac{A}{Y_r}\le\frac{20}{3}(X_r+4)^{-3/4}.
$$

Because $X_r+4=(9/8)^r(X_0+4)$, these upper bounds form a summable
geometric sequence along the run. This statement about arbitrarily long
finite guarded runs does not assert an infinite positive realization of $I$.

## The next return and controls

An input return $1^e0$ with $e\ge3$ sends

$$
X+4\longmapsto
\frac{3^e(X+4)+9\,2^e-4\,3^e}{2^{e+1}}.
$$

The additive numerator has exact ternary valuation two; the other term
has higher valuation. Thus the old growing ternary guard resets to two.
The actual two affine coordinates must be retained through this step;
the present estimate supplies no continuing bound there.

The lower bound uses the ordinary positive integer $H_r\ge1$. Negative
rational shadows cannot replace it. The numerical tile equations fail
for the native signed and quinary branches, as the control checks show.
This local envelope does not rule out their cycles and does not prove L528.
