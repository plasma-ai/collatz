---
name: theory/g1_tower/L8489_unit_toll_cycle_inclusion/_proof
desc: Constant-depth unit-toll generalized cycles are accelerated multiplier cycles with an exact mean lower bound.
tags: []
sources: []
created: 2026-10-28T03:52:05Z
updated: 2026-10-28T03:52:05Z
---

# theory/g1_tower/L8489_unit_toll_cycle_inclusion/_proof

***

For positive $m$ prime to $2q$, the integer $q^dm+s$ is positive
and even in all three stated cases. Removing its full binary valuation
leaves a positive odd integer prime to $q$, because $q^dm+s\equiv s\pmod q$.
Thus $T_{q,s,d}$ preserves the domain.

If $2^{K_i}m_{i+1}=q^dm_i+s$ and $m_{i+1}$ is odd, necessarily
$K_i=v_2(q^dm_i+s)$. This proves both directions of the cycle inclusion.
Multiplying the edge equations after division by $m_i$ cancels the banks:
$$
2^N=\prod_{i=0}^{t-1}\left(q^d+\frac{s}{m_i}\right).
$$
Every factor exceeds $q^d$ when $s=1$. When $q=3,s=-1$, every bank
is at least one, so every factor is at least $3^d-1$. Taking logarithms
proves the two bounds.

For native unit tolls, the cycle loss is exactly $.99N/t$.
If it were at most $A$ while $.99d\log_2 3\ge A$, the strict lower
bound would give a contradiction. This proves the stated consequence.
The lower bound on every $K_i$ is essential when invoking a supplier at
floor $h$: unbounded $d$ alone does not provide it.

## Scope and controls

For a refutation of the uniform native supplier, one sufficient input
would be, for every fixed $h$, such cycles at arbitrarily large $d$ with
all $K_i\ge h$. That input is open here. The finite catalogues supply no
such family, and the inclusion supplies no absence theorem for large $d$.
The algebra explicitly covers the negative-three and natural-five
systems, with units modulo $6$ and $10$ respectively.

These multiplier cycles are generalized arithmetic cycles. For $d>1$
they are not asserted to be cycles of the ordinary $3x+1$ map.
No infinite growing-clock path follows from their inclusion.
