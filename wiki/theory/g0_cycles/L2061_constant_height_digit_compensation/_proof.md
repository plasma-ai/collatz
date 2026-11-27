---
name: theory/g0_cycles/L2061_constant_height_digit_compensation/_proof
desc: "Proof of L2061: Small integer numerator digits exclude equal-denominator sum returns without a bound on count or order."
tags: []
sources: []
created: 2026-10-26T13:00:00Z
updated: 2026-10-26T13:00:00Z
---

# theory/g0_cycles/L2061_constant_height_digit_compensation/_proof

***

Define

$$z_i=\frac{(q-N)S_i-hR_0}{\delta}.$$

The compensated recurrence is

$$qz_{i+1}=Nz_i+h(q-N)d_i. \tag{1}$$

Because $0<N/q<1$, the unique cyclic solution is a strict convex
average of the nonconstant values $hd_i$, so $0<z_i<hL$.
Solving (1) over one cycle shows that its reduced denominator divides
$L_k$: the cyclic numerator contains the factor $q-N$ which cancels
that factor of $q^k-N^k$. If $S_i$ is integral, $\delta z_i$ is
integral. Hence the denominator of $z_i$ also divides $\delta$,
and $w_i=gz_i$ is integral.

Modulo $q$, (1) gives $w_i\equiv gh d_i\pmod q$, since $N$ is
invertible modulo $q$. Under $q>ghL$, the integer representatives
$0<w_i<ghL$ and $0\le gh d_i\le ghL$ must coincide. Substitution
back into (1) gives $d_{i+1}=d_i$, contradicting the nonconstant digits.

For a single normal $2$ moving from zero-based position $j$ to $j+1$
among otherwise normal ones, direct subtraction of the two actual word
numerators gives

$$\delta=2^{j+1}3^{n-j-2}.$$

The integer $L_k$ is prime to both 2 and 3, so $g=1$. There are two
digits, $L=1$, and legal reversals imply $q>B+1$. Thus every nonconstant
cyclic ordering of those two prefixes satisfies the criterion. Four
adjacent positions have digit diameter 19 after their common 2,3 factor
is removed; the same conditional criterion applies with that diameter.

Unequal denominators produce
$(q_0-N)R_i-(q_i-N)R_0$, which need not be divisible by $\delta$.
The exact nondivisibility witness in the
[[research/g0_cycles/global_large_reversal_returns/arithmetic_obstructions|unequal-denominator obstruction]]
prevents treating this compensation as a proof for arbitrary blocks.
