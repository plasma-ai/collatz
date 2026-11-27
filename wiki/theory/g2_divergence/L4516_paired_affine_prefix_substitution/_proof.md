---
name: theory/g2_divergence/L4516_paired_affine_prefix_substitution/_proof
title: "Full-cylinder paired affine maps substitute a prefix \u2014 proof"
desc: "Every positive rational affine identity on a full paired binary cylinder has a fixed prefix substitution; an ordinary contracting source still needs its odd congruence."
tags: []
sources: []
created: 2026-10-26T22:40:00Z
updated: 2026-10-26T22:40:00Z
---

# Full-cylinder paired affine maps substitute a prefix — proof

***

This proves [[theory/g2_divergence/L4516_paired_affine_prefix_substitution/_index|L4516]] at author standing.


All series in the statement are initially interpreted in $\mathbb Q_2$.
If integers $c_j$ have $|c_j|<128$ and $\sum c_jz^j=0$, then
$c_0\in128\mathbb Z_2$, so $c_0=0$. Divide by $z$ and repeat.
This proves uniqueness of every such small-coefficient expansion.
In particular $V$ is injective. It is continuous on the compact binary
tape space, hence its inverse on its image is continuous. The identity
therefore determines a unique continuous $H$. Each output bit depends
on finitely many input bits; no common memory bound is assumed.

Take the mixed difference obtained by flipping two distinct input bits
in all four ways. The right-hand side has zero mixed difference. The
left-hand coefficients lie in $[-2,2]$, so uniqueness makes each of
them zero. Each output bit is consequently an affine function on its
finite Boolean cube. Such a binary-valued function is a constant, one
input bit, or its complement: two nonzero affine coefficients give
range width at least two.

Let $b^{(i)}_j\in\{-1,0,1\}$ be the change in output bit $j$ when
only input tail bit $i$ is flipped from the all-zero tail. Then

$$
\sum_j b^{(i)}_jz^j=\lambda z^{k+i}.
$$

Subtract $z$ times the equation for $i$ from that for $i+1$.
Uniqueness again applies, giving $b^{(i+1)}_0=0$ and
$b^{(i+1)}_j=b^{(i)}_{j-1}$ for $j\ge1$. If $b^{(0)}$ had nonzero
entries at $j_1<j_2$, output bit $j_2$ would depend on both input bit
zero and input bit $j_2-j_1$, contrary to the preceding classification.
It has a nonzero entry because $\lambda\ne0$. Thus it has exactly one,
at some $j_0$, with sign $s\in\{-1,1\}$. The identity becomes
$\lambda z^k=sz^{j_0}$; positivity of $\lambda$ forces $s=1$.
All earlier output bits are constant and all later bits copy the input
tail. This proves the prefix substitution.

For clarity, the fixed-filter consequence refers to integer corrections
in the recurrence $128v_{j+1}=243v_j-9+e_j$. If
$h_j=Dw_j-\sum_iF_iv_{j+i}$ is integral on a full input cylinder,
then the difference of this relation in $\mathbb Q_2$ at index zero
equals $z^J$ times its difference at index $J$. The latter is uniformly
2-adically bounded, so the difference tends to zero. Fixing a prefix
of length at least $\deg F$ turns every shifted $V$ into
$(243/128)^iV$ plus a fixed rational prefix term. Hence the theorem
applies with $\lambda=F(243/128)/D$. Real boundedness of $h$ is not
needed for this step.

If $0<\lambda<1$, the theorem gives $\lambda=z^h$ for an integer
$h\ge1$. The denominator of $F(243/128)$ divides a power of $128$;
the reduced odd denominator of $z^h$ is $243^h$. Therefore
$243^h\mid D$. The bound is sharp: $D=243$, $F=128$, and
$h\in\{8,9\}$ allow the transitions

$$
\eta=9-h,\qquad h'=9-e,\qquad w_0=(128v_0+h_0)/243.
$$

They prepend one binary digit and contract by $128/243$. Ordinary
integrality requires $v_0\equiv167\pmod{243}$ for $h_0=8$ or
$v_0\equiv36\pmod{243}$ for $h_0=9$. Then the output's next paired
endpoint is the input. Thus a symbolic contraction is possible, but
its ordinary guard is exactly a predecessor condition. It cannot act
on every integer in a power-of-two source progression: its slope
times that progression's modulus is nonintegral.

The small-coefficient argument also works with a changed additive
constant or an odd quinary numerator. Its conclusion is shared-tail
coding, not exclusion of positive signed cycles or quinary divergence.
At the raw shortcut base $2/3$, mixed coefficients of magnitude two
can carry, so the proof is unavailable. This is neither a theorem on
all shortcut parity tapes nor one on restricted counterexample tapes.
