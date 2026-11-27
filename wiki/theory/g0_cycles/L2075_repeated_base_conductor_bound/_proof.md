---
name: theory/g0_cycles/L2075_repeated_base_conductor_bound/_proof
desc: "Proof of L2075: Positive integer slots bound the product of the two conductors for every odd reversal pattern on repetitions of one base."
tags: []
sources: []
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:00:00Z
---

# theory/g0_cycles/L2075_repeated_base_conductor_bound/_proof

***

All reversed letters are at least two, so the slot construction of
L2073 applies with height one. At every copy boundary the unsigned
coordinate is the fixed point

$$\bar x=\frac{C}{Q-P}=\frac sq$$

in lowest terms. Write $v_j=r_j/d$. The positive integer slot numerator
from
[[theory/g0_cycles/L2073_joint_word_denominator/_index|L2073's coprime slot construction]]
is

$$N_j=\frac{ds+qr_j}{2}=qd z_j.$$

During one copy the homogeneous slot becomes either $z_{j+1}$ or
$w_{j+1}$, with value $Pz_j/Q$. Both endpoint slots have denominator
$qd$, and $P$ is odd, so $Q\mid N_j$. Write $N_j=Qk_j$ with
$k_j$ a positive integer.

There is at least one reversed copy. At its end the slots interchange,
and the sum at the next boundary is again $s/q$. Therefore

$$ds=Pk_j+Qk_{j+1}\ge P+Q.$$

Multiplying by $q/s$ proves

$$qd\ge\frac{q(P+Q)}s=\frac{Q^2-P^2}{C}.$$

No step bounded the number of unreversed copies or assumed equal gaps
between reversals.

For $b=(1,L)$, $P=9$, $Q=2^{L+1}$, $C=5$. For $L\ge3$,

$$\frac{4^{L+1}-81}{5}\ge4^{L-1}$$

because $11\cdot4^{L-1}\ge81$. This proves the stated family.
The exact single-copy product is
$(4^{L+1}-81)/\gcd(4^{L+1}-81,5)$.

For unequal blocks the same reasoning instead gives

$$d s_{j+1}=P_jk_j+Q_{j+1}k_{j+1},\qquad
qd\ge\max_j\frac{P_j+Q_{j+1}}{\bar x_{j+1}}.$$

The unsigned coordinate now varies. With block lengths $(4,5,6)$,
each block consisting of ones and a final reversed letter $4$, the three
lower bounds are

$$\frac{818340133}{34768459},\quad
\frac{1833373295}{35004331},\quad
\frac{2081060813}{52994107}.$$

Their maximum is below $64$. The actual $q=2428309$ and
$d=31126123$ pass that threshold, but these lower bounds alone do not
prove it. This is the explicit complement to the fixed-base argument,
not a counterexample to the general product conjecture.
