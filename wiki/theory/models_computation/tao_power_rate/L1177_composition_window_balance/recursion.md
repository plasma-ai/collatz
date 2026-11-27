---
name: theory/models_computation/tao_power_rate/L1177_composition_window_balance/recursion
title: "The exact composition recurrence and the missing estimate"
desc: "Pascal decomposition gives a positive information loss and a common-frequency phase recursion, but no uniform lower bound on the actual loss."
tags: []
sources: []
created: '2026-10-24T22:56:41Z'
updated: '2026-10-24T22:56:41Z'
---

# The exact composition recurrence and the missing estimate

***

The [[theory/models_computation/tao_power_rate/L1177_composition_window_balance/_index|uniform window statement]]
is open. The identities and conditional implication below are
author-recorded.

## Exact counts and entropy

Let $c_{n,h}(r)$ count the positive compositions of $h$ into $n$ parts
giving residue $r$ modulo $3^n$. Splitting the first part into
$a_1>1$ and $a_1=1$ gives

$$c_{n,h}(r)=c_{n,h-1}(2r\bmod3^n)
 +\boldsymbol1_{2r\equiv1\ (3)}
   c_{n-1,h-1}((2r-1)/3\bmod3^{n-1}). \tag{1}$$

The quotient is well defined in its indicated residue group.
The initial count is $c_{0,0}(0)=1$ and impossible indices vanish.
Summing (1) gives $\sum_rc_{n,h}(r)=\binom{h-1}{n-1}$.

For $h>n\geq2$, the two conditional branch probabilities are
$\alpha=(h-n)/(h-1)$ and $\beta=(n-1)/(h-1)$.
Let $B$ record the branch. Each branch map is injective and transports
the input top digit by a permutation after its lower digits are fixed.
The conditional entropy chain rule proves exactly

$$d_{n,h}=\alpha d_{n,h-1}+\beta d_{n-1,h-1}
 -I(B;D\mid L,A_n=h). \tag{2}$$

Dropping the information term yields only a convexity bound with
boundary values $d_{1,h}=d_{n,n}=\log3$; it gives no decay.

Unrestricted height monotonicity is false. For $n=2$,
$2^hX_2=2^{a_2}+3$ modulo nine. At $h=7$, the six powers of two
traverse all units, and $d_{2,7}=0$. At $h=8$, one unit is repeated;
the two lower contexts have top-digit counts $(2,1,1)$ and $(1,1,1)$.
Thus

$$d_{2,8}=\frac47\left(\frac12\log\frac32+
                         \frac12\log\frac34\right)
         =\frac27\log\frac98>0. \tag{3}$$

This does not refute a bound restricted to a linear height window.

## The actual phase recurrence

For an integer $u$, define

$$\psi_{n,h}(u)=\mathbb E[e(-u2^hX_n/3^n)\mid A_n=h],\qquad
 e(t)=e^{2\pi it}.$$

Multiplication by $2^h$ clears the denominator of every word.
If $a_1>1$, decreasing it leaves this numerator unchanged. If
$a_1=1$, the numerator is
$2^{h-1}+3(2^{h-1}X'_{n-1})$.
Consequently

$$\psi_{n,h}(u)=\alpha\psi_{n,h-1}(u)
 +\beta e(-u2^{h-1}/3^n)\psi_{n-1,h-1}(u). \tag{4}$$

The boundary data are
$\psi_{1,h}(u)=e(-u/3)$ and
$\psi_{n,n}(u)=e(u(2/3)^n)$.
The second formula uses
$\sum_{j=1}^n3^{j-1}2^{n-j}=3^n-2^n$.
This keeps one common frequency and the actual boundary values.
Independent phases are not available.

## Conditional transfer and exact missing input

Assume the proposed bound for fixed $s_*<s_0<2<R$ and $C,\kappa>0$.
For the original geometric law, $d_{n,h}\leq\log3$ and the Chernoff
bounds for either side of the mean yield

$$D_n^A\leq Ce^{-\kappa n}
 +(\log3)\{\Pr(A_n<s_0n)+\Pr(A_n>Rn)\}
 \leq C'\big(e^{-\kappa n}+e^{-I(s_0)n}+e^{-I(R)n}\big).$$

The exponent $I(s)=s\log2-s\log s+(s-1)\log(s-1)$ follows by
optimizing the moment generating function
$\mathbb E e^{ta}=e^t/(2-e^t)$; its optimizer is
$t=\log(2(s-1)/s)$. It is positive away from $s=2$.
The held entropy-to-mixing and mixing-to-density implications then
give the power-density target.

A lower edge strictly below $s_*$ is impossible by
[[theory/models_computation/tao_power_rate/L1176_entropy_rate_ceiling/_index|the tilted entropy lower bound]].
Above that threshold, neither total composition counts nor their entropy
bound the information loss in (2) below by a fixed fraction.
[[theory/models_computation/tao_power_rate/L1175_positive_posterior_packets/_index|Generic positive fine-field estimates fail]].
The missing estimate must concern the actual fields in (2), or the
actual solutions of (4), with their boundary data retained.
This is unknown, not contradicted by the finite diagnostics.
