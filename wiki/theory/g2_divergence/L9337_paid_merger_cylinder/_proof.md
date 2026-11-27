---
name: theory/g2_divergence/L9337_paid_merger_cylinder/_proof
title: "Paid merger cylinder — proof"
desc: "Exact word maps and their complete parity cylinders give a merger; a common future transfers divergence and H2 to the same originally paid source."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Paid merger cylinder — proof

***

Use the conventions of [[theory/g2_divergence/L9337_paid_merger_cylinder/_index|L9337]].
For a bit word, compose the prescribed branches in chronological order.
The words $U=10000101$ and $V=10011100$ give

$$
F_U(x)=\frac{27x+233}{256},\qquad
F_V(y)=\frac{81y+179}{256}.
$$

An affine parity word $(az+c)/2^\ell$, with $a$ odd, is legal exactly
on the residue $z\equiv-ca^{-1}\pmod{2^\ell}$. This follows either
by extending the unique legal residue one bit at a time, or by reversing
the branches: integrality of the final expression forces each preceding
division by two to be legal. Here the residues are $181$ and $61$
modulo $256$.

If $x=181+768k>0$, then $k\ge0$ and
$y=(x+2)/3=61+256k>0$. Both words are therefore literal ordinary
histories. Their affine maps satisfy

$$
F_V((x+2)/3)=\frac{27x+233}{256}=F_U(x)=20+81k.
$$

This proves the first assertion for every positive member of the cylinder.

Now fix the original $n,m$ and the actual cuts $t,s$ from the statement.
The preceding identity gives $T^{t+8}(n)=T^{s+8}(m)$. Determinism gives
the same equality after any further number of steps. Thus divergence of
the $n$ orbit transfers to the same fixed $m$.

Write $D(z)=\sup_{h\ge0}(3v_2(T^h(z)+1)-2h)$.
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506]]
identifies H2 with bounded $D$ along cofinal cuts. Equal tail states have
equal complete future envelopes, so the cofinal input certificates beyond
$t+8$ transfer to output cuts beyond $s+8$. This proves H2 for $m$.
Finally [[theory/g2_divergence/L9336_sparse_source_bank/_index|L9336]]
pays every proper binary prefix in the original $(u,d)$ order.

Hence such an event is impossible for a lexicographic minimum among
divergent H2 sources. The proof does not establish that a hypothetical
minimum must produce the event. It fixes both ordinary sources throughout;
neither varying finite lifts nor a formal branch sequence meets the premise.

For the signed ternary map, reflection gives a positive cylinder
$x\equiv587\pmod{768}$, $y=(x-2)/3$, with common value
$(27x-233)/256$. Thus merger alone is not a sign-sensitive exclusion.
For the positive quinary map the same words have numerators
$125x+313$ and $625y+437$. Equality would require
$y=(125x-124)/625$, which is never an integer for integer $x$.
This is the particular ternary constant cancellation used here; it says
nothing about other quinary word pairs or the missing occurrence theorem.
