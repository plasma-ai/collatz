---
name: theory/g0_cycles/L2840_cyclic_residue_phase_identity/_proof
desc: "A linear cyclic-residue weight is exactly the full return lift and preserves the unresolved M divisibility."
tags: []
sources: []
created: 2026-10-27T13:00:00Z
updated: 2026-10-27T13:00:00Z
---

# theory/g0_cycles/L2840_cyclic_residue_phase_identity/_proof

[[theory/g0_cycles/L2840_cyclic_residue_phase_identity/_index|..]]

***

The successor $z=(3r_i+d)/2^{w_i}$ and $r_{i+1}$ have the same
remaining $n-1$ exact letters, hence are congruent modulo
$2^{K-w_i+1}$. Multiplying by $2^{w_i}$ proves integrality of $k_i$.
Unroll

$$
2^{w_i}r_{i+1}=3r_i+d+Lk_i
$$

round the cycle. The coefficients of the inhomogeneous terms are
$c_i$, so

$$
\Delta r_0=d\rho(w)+L\sum_i c_i k_i.
$$

Subtracting $\Delta x^*=d\rho(w)$ gives $W=-\Delta p^*$.
For an actual source, substituting $x_i=r_i+Lp_i$ into its literal
equation yields the asserted lift recurrence. Its lifts are
nonnegative because the residues are least positive and the source
values are positive integers in their exact itinerary classes.

For the even-even cut write $A=3^t$ and
$B=\rho(e),C=2^h\rho(f),F=B+C$. Then
$\rho(w)=AB+2^aC\equiv AF\pmod D$.
The canonical endpoint satisfies

$$
2^{2a}(R-r_0)=d\rho(w)-DMr_0.
$$

Both $A$ and $2^{2a}$ are invertible modulo $D$, hence
$D\mid dF$ is equivalent to $D\mid R-r_0$.
The difference is even and $D$ is odd, giving the equivalent
$2D$ divisibility. Substituting $R-r_0=2D\lambda$ in the last
equation and using $L=2^{2a+1}$ proves

$$
p^*=\lambda/M,\qquad W=-D\lambda,
\qquad x^*=r_0+L\lambda/M.
$$

Because $M$ is odd and coprime to $L$, $x^*$ is integral exactly
when $M\mid\lambda$. It is positive since $d,\rho(w),\Delta>0$,
odd by the return formula, and then has the exact ordinary itinerary.
This proves the stated source criterion; no separate rational loop
is substituted for an ordinary source.

A scalar sign inference is false even with ordinary unit sum. The
word from the refutation
[[theory/g0_cycles/L2837_both_half_noaddition_reversal_exclusion/_index|L2837]],
at $d=1$, has $S=915$, every inverse addition zero, and cyclic carries
of minimum $-2$ and maximum $4$. Its exact values are

$$
W=116889669282780,\quad\lambda=-23020812,\quad
x^*=\frac{119528310691}{263357891},\quad
p^*=-\frac{23020812}{263357891}.
$$

It fails full $M$ integrality and is not an ordinary source. Conversely
the retained forcing-59 and forcing-11 full sources have all cyclic
carries zero while their inverse additions are nonzero. A unit-source
case with zero lifts has not been excluded. Thus the linear weight
alone neither gives a positive source contribution nor constructs a
periodic ordinary half target.
