---
name: theory/g1_tower/L10763_balanced_unit_toll_denominator/_proof
desc: |
  Author proof of L10763, with integrality and control scope explicit.
tags: []
sources: []
created: 2026-10-28T21:43:06Z
updated: 2026-10-28T21:43:06Z
---

# theory/g1_tower/L10763_balanced_unit_toll_denominator/_proof

***

Write $w=w_0^g$ with $w_0$ the mechanical word at $(N_0,t_0)$.
Repetition preserves its point by L10762, so it suffices to show

$$\gcd(S_{w_0},2^{N_0}-Q^{t_0})=1.$$

For $t_0=1$, $S_{w_0}=1$. Otherwise write $N_0=kt_0+r$, where
$0<r<t_0$ and $\gcd(r,t_0)=1$. The lower and upper binary mechanical
words for slope $r/t_0$ agree in their interior. Their first letters are
$0,1$ and their last letters are $1,0$, respectively. The upper word is
a rotation of the lower: intercepts $j/t_0$ run through the rotations
because multiplication by $r$ permutes the residues modulo $t_0$.

Rotate both words to start at their last letter and add $k$ to every
letter. The two rotations of $w_0$ differ only by $(k+1,k)$ versus
$(k,k+1)$ in their first two positions. Their numerators differ by
$2^k Q^{t_0-2}$. A common divisor of $S_{w_0}$ and $\Delta_{w_0}$ divides
both rotated numerators by L10762. It divides this difference and is
coprime to $2Q$, hence equals one.

For the positive-three sign, integral closure now requires
$2^{N_0}-3^{dt_0}=1$. If $N_0\ge3$, modulo eight would require a power
of three to be seven. For $N_0=1,2$ the only case is $N_0=2$, $dt_0=1$.

For negative-three, $3^{dt_0}-2^{N_0}=1$. The case $N_0=1$ gives
$dt_0=1$ and $N_0=2$ gives none. For $N_0\ge3$, modulo eight makes
$dt_0$ even. The two factors in

$$(3^{dt_0/2}-1)(3^{dt_0/2}+1)=2^{N_0}$$

are powers of two differing by two, hence are two and four. Thus
$dt_0=2$, $N_0=3$, giving precisely the stated two possibilities for
$(d,t_0)$. The banks follow from exact closure.

For positive-five, $2^{N_0}-5^{dt_0}=1$ is impossible modulo eight when
$N_0\ge3$, and directly impossible for $N_0=1,2$.

No result about general primitive words follows from this classification.
A single adjacent transfer can restore integrality in the five control:
$(2,2,3)$ changes to $(1,3,3)$, with source $17$.


## Verification record

Author-recorded complete argument for the statement above. The shared exact evidence checks the specified identities, fixtures, and finite domains. It is not an independent review or a proof by finite enumeration. The dependency roles on the claim card identify all imported mathematical premises.
