---
name: theory/g1_tower/L10560_proportional_gap_scalar_shape_supplier/_proof
desc: "A cofinal scalar shape excess at most 37/10 would exclude the fixed tape."
tags: []
sources: []
created: 2026-10-29T02:00:00Z
updated: 2026-10-29T02:00:00Z
---

# theory/g1_tower/L10560_proportional_gap_scalar_shape_supplier/_proof

[[theory/g1_tower/L10560_proportional_gap_scalar_shape_supplier/_index|Claim and standing]]

***

## Precise supplier

Use the actual safe scalar lattice $H_h$ at $a=3,\eta=1$ defined in L10557,
with the quotient of the original weighted real-input norm. The open assertion is

$$\liminf_{h\to\infty}\frac{\log_2\lambda_2(H_h)-\tfrac12\log_2\operatorname{covol}(H_h)}{h^2}\le\frac{37}{10}.$$

Equivalently there is an unbounded integer sequence with the excess at most
$(37/10)h^2+o(h^2)$. This asks for an upper bound on the actual lattice's
shape; its volume alone cannot establish it.

## Conditional consequence

L10558 bounds the upper mean by $-(359/180)(\log_2 3)h^2+o(h^2)$.
Together with the asserted excess this places $\lambda_2$ strictly inside
the useful radius of L10557. Indeed

$$b+\frac{359}{180}\log_2 3-\frac{37}{10}>\frac{2617}{123000}>0,$$

using $3^{41}<2^{65}$. The same original fixed integer $M$ would make both
independent affine forms zero for sufficiently large selected $h$, which
is impossible. The consumer also excludes fixed rational banks. This
implication gives no converse or strict-keystone ruling.

## Exact remaining arithmetic

Write $H_h=\mathbb Z(g,b_0)+\mathbb Z(0,s)$ and
$\theta_h=(b_0-\rho_\infty g)/s$. The dual formula in L10557 reduces a
useful lower bound for all nonzero dual vectors to exclusion of integers
$u$ and $j\ne0$ with

$$|j|\le2^{(\epsilon+(5/36)\alpha+\delta)h^2+o(h^2)},\qquad
|u-j\theta_h|\le2^{(\kappa\alpha-\nu+\delta)h^2+o(h^2)},$$

for some fixed $\delta>0$ on an unbounded sequence, retaining the constants
in the metric comparison. This is a sufficient dual route to the useful
radius, not an asserted equivalence with the displayed shape bound.
The paid cyclic residues in L10558 constrain the actual $b_0$; whether
they exclude this rectangle is unknown.

The abstract lattice $\mathbb Z(g,Mg)+\mathbb Z(0,2^K D_N)$ with the
same real metric satisfies the volume interval and still admits the short
root dual $(M,-1)/2^K$. It refutes an inference from metric and volume
alone. It need not satisfy the actual cyclic residues and is not a tape
realizer. The finite profile and cyclic-phase tests leave the actual-source
route live. A source-sensitive integral construction, or an arithmetic
bound for this phase, is the next missing input.
