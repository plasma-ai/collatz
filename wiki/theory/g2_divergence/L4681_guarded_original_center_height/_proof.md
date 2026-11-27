---
name: theory/g2_divergence/L4681_guarded_original_center_height/_proof
title: Optimal original-center height with every finite sign guard proof
desc: The late minimum height is explicit and its normalized logarithm has bounded total variation.
tags: []
sources: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:40:00Z
---

# Optimal original-center height with every finite sign guard proof

***

For the actual prefix maps write
$x_s=(3^{k_s}n+A_s)/2^s$ and $\beta_s=A_s/3^{k_s}$.
An odd step adds $2^s/3^{k_s+1}$ to $\beta_s$, while an even step
adds zero. Thus $\beta_s$ is nondecreasing. A primitive negative
original $-U/V$ has every image through cut $L$ negative precisely
when $U>\beta_LV$. Contact gives $nV+U=hM$ for an integer $h\ge1$.
The algebraic identity

$$
(n+\beta)(U+V)-(1+\beta)(nV+U)
=(n-1)(U-\beta V)
$$

therefore gives $H\ge ChM$, strictly when $n>1$.

If $M>n+\beta$, the largest positive odd $V<M/(n+\beta)$ exists.
Set $U=M-nV$. Then $U>\beta V$, and $\gcd(U,V)=1$ since a common
divisor would divide both the power of two $M$ and the odd integer $V$.
This gives an admissible center, including all binary and real sign
guards. Since $V\ge M/(n+\beta)-2$,

$$
CM<H=M-(n-1)V\le CM+2(n-1) \quad(n>1).
$$

For $n=1$ its height is $M$. Among $h=1$ centers, maximal $V$
minimizes height. If also $CM\ge2(n-1)$, its height is at most
$2CM$, whereas $h\ge2$ gives height strictly above $2CM$ when
$n>1$, and at least $2M$ when $n=1$. This proves global optimality.

Every term contributing to $\beta_L$ is at most $2^s/3$, so
$0\le\beta_L\le(2^L-1)/3<M/3$. Also $C\ge1/n$. The sufficient
threshold $M\ge2n^2$ now implies both stated hypotheses.

## Accumulated normalized height

Put $C_i=(1+\beta_{L_i})/(n+\beta_{L_i})$. These numbers increase
in $[1/n,1]$. Write

$$
\log_2H^*_{L_i}-L_i=\log_2C_i+\delta_i,\qquad
0\le\delta_i\le\frac{2n(n-1)}{\ln2}\,2^{-L_i}.
$$

The error bound uses $\log(1+x)\le x$. The variation of the
monotone main term is at most $\log_2n$, and the variation of the
errors is at most twice their sum. Since the $L_i$ are strictly
increasing integers, $\sum_i2^{-L_i}\le2^{1-L_0}$. This gives the
claimed total-variation bound without any divergence assumption.

These minimizing centers have exact contact $L_i$. If $L_j>L_i$,

$$
\zeta_j-\zeta_i
=\frac{2^{L_i}(V_j-2^{L_j-L_i}V_i)}{V_iV_j}.
$$

The numerator in parentheses is odd, so this nonzero difference has
exact valuation $L_i$. The contact lower bound for adjacent centers
can therefore be sharp even with every sign guard imposed.

## Limit of the implication

The center is auxiliary and negative, not a paid positive source. At a
run starting at $t$ with matched length $K$, the precision is $L=t+K$.
The leading height already contains $2^{t+K}$. Its signed increments
thus supply no negative charge for $K$ and no bound for a separately
chosen locally short center. This theorem alone does not supply a
full-depth interval inequality or an output-return gap bound. Its
height mechanism also applies to suitable positive affine control
maps; it cannot select the ternary divergent source.
