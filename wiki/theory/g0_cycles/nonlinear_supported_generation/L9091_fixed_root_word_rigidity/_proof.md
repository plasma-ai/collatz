---
name: theory/g0_cycles/nonlinear_supported_generation/L9091_fixed_root_word_rigidity/_proof
desc: "Proof and exact scope of L9091."
tags: []
sources: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:20:00Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9091_fixed_root_word_rigidity/_proof

***

Set $D=2^A-m^K$ and $E(v)=mC(v)+D$. Comparison of constants in
the conjugacy gives $E(v')=\lambda E(v)$. Direct expansion yields

$$
E(v)=2^{a_0}\left[m^{K-1}+2^{a_1}\left(m^{K-2}
+2^{a_2}\left(\cdots+2^{a_{K-1}}\right)\right)\right].
$$

For $K=1$ the bracket is 1. In every case it is odd, and
$E(v)\equiv2^A\pmod m$ is coprime to $m$. Therefore $s=0$, and
the odd brackets for $v$ and $v'$ agree.

For $K\ge2$, subtract $m^{K-1}$ from this bracket. Its exact
2-adic valuation is $a_1$, because the remaining inner bracket is
odd. Divide by $2^{a_1}$ and repeat to decode $a_2,\ldots,a_{K-1}$.
The common total $A$ then recovers $a_0$. Thus the words and their
$E$ values agree, so $\lambda=1$. The one-letter case follows from
the common total directly.

The restriction is on a global affine identity and its specified slope
group. It gives no ban on rational slopes with other primes, on
source-dependent factor identities, or on selecting only part of a
generated family. It is not a sign-separation theorem.
