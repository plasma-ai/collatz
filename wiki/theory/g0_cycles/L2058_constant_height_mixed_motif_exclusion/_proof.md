---
name: theory/g0_cycles/L2058_constant_height_mixed_motif_exclusion/_proof
desc: "Proof of L2058: Mixed repetitions of the three negative integer-cycle motifs cannot form a positive constant-height source at H>=5."
tags: []
sources: []
created: 2026-10-26T13:00:00Z
updated: 2026-10-26T13:00:00Z
---

# theory/g0_cycles/L2058_constant_height_mixed_motif_exclusion/_proof

***

The motifs return the negative $3x+1$ values $-q$ to themselves, or
equivalently the positive $3x-1$ values $q$ to themselves. Their
lengths and totals $(\ell,E)$ are $(1,1),(2,3),(7,11)$.
Set $V_i=q_i c-U_i$. Composition gives

$$V_{i+1}=c\left(q_{i+1}+\frac{3q_i-1}{2^{\rho_i}}\right)
 -\frac{3^{\ell_i r_i+1}}{2^{E_i r_i+\rho_i}}V_i. \tag{1}$$

The offset is positive. The next large exponent on $X$ at the end of
the motif makes $v_2(X+q_i)=1$, because all three $q_i\equiv1\pmod4$.
The companion valuation is at least one. Pulling back through the
repetitions, which fix the reference, and using the additional $H$ bits
on the companion proves

$$v_2(V_i)=E_i r_i+1. \tag{2}$$

Odd sign parity gives a positive-to-positive edge. Its endpoint obeys
$0<V_i<c(q_i+25/B)$ since $3q-1\le50$. For $H\ge5$ these upper
bounds are below $2B,8B,32B$, respectively. Integrality and (2) imply

$$r_i\le H-1\ (q_i=1),\qquad
3r_i\le H+1\ (q_i=5),\qquad
11r_i\le H+3\ (q_i=17). \tag{3}$$

The absolute slope in (1), multiplied by the allowed upper bound and
divided by $c$, is at most, respectively,

$$ (3/4)^H(1+25/B),$$
$$\frac{3}{2B}(9/8)^{\lfloor(H+1)/3\rfloor}(5+25/B),$$
$$\frac{3}{2B}(2187/2048)^{\lfloor(H+3)/11\rfloor}(17+25/B).$$

At $H=5$ these are $13851/32768$, $44955/131072$, and $1707/2048$,
all below one. They decrease with $H$; at a floor jump the last two
gain factors are at most $9/16$ and $2187/4096$. Since the next offset
is at least $c$, positivity and the same upper bound propagate around
the cycle. Thus (3) holds at every anchor.

Each block satisfies

$$A_i-2n_i\ge H-1-(2\ell_i-E_i)r_i.$$

For the three motifs this is nonnegative by (3): for $q=5$ use
$(H+1)/3\le H-1$, and for $q=17$ use
$3(H+3)/11\le H-1$ at $H\ge5$. Hence $a\ge2t$, contradicting
the positive integer-source bound. Negative cycle references are used
only to define centres; the theorem does not exclude those cycles.

Arbitrary rational motifs need not have small cleared numerators. The
[[research/g0_cycles/global_large_reversal_returns/arithmetic_obstructions|shadow-cost obstruction]]
records why a bounded integer dictionary does not cover every normal word.
