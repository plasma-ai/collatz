---
name: theory/g0_cycles/L7926_cyclic_binary_rounding_criterion/_proof
desc: "Literal floor-or-ceiling correction of a nonintegral cyclic root is exactly a two-state cyclic edge-product problem."
tags: []
sources: []
created: 2026-10-28T07:38:31Z
updated: 2026-10-28T07:38:31Z
---

# theory/g0_cycles/L7926_cyclic_binary_rounding_criterion/_proof

***

All denominators divide the odd number $D$, which is coprime to $3$.
In the cyclic recurrence, multiplication by either $2^{\alpha_i}$ or $3$
preserves reduced denominators, and the forcing term is integral. Thus every
nonintegral coordinate has the same reduced denominator $m>1$.
Taking fractional residues gives
$2^{\alpha_i}j_{i+1}\equiv3j_i\pmod m$, so each $z_i$ is an integer.

For $B_i=n_i+\epsilon_i$, subtraction from the root equation yields

$$
2^{\alpha_i}B_{i+1}-3B_i
=d2^{q_i}-z_i+2^{\alpha_i}\epsilon_{i+1}-3\epsilon_i.
$$

Consequently the stated matrix entry is exactly the ordinary literal edge
predicate, including positivity, bounds and the physical exponent. Boolean
matrix multiplication lists compatible choices of successive binary states.
A diagonal entry is precisely a closed choice with the same initial and
terminal state. Dynamic programming with each of the two possible initial
states reconstructs a witness in $O(t)$ arithmetic operations; no constant
bit-complexity assertion is intended.

There is a useful corollary about forcing size. Suppose a literal integer
$B$ is in the nearest cube of a nonintegral root $R$. Every coordinate of
$\delta=B-R$ has absolute value strictly below $1$, and

$$
d(\operatorname{low}(B_i)-2^{q_i})
=2^{\alpha_i}\delta_{i+1}-3\delta_i.
$$

If $d\ge\max_i(2^{\alpha_i}+3)$, every right side has magnitude below
$d$. Its left side is a multiple of $d$, hence zero. The homogeneous
cyclic system has determinant $D\ne0$, so $\delta=0$, contradicting
nonintegrality. This excludes nearest-cube literal correction in that
large-forcing regime, not at all unit inputs.

For example, at unit forcing $\alpha=(2,2,2)$, $q=(1,0,0)$,
$R=(46,53,49)/37$, the cube contains the literal rows $(1,1,1)$ and
$(2,2,2)$. This verifies an actual forcing change and full closure but has
$a=2t$ and normalizes to the trivial cycle, outside the source supplier.
