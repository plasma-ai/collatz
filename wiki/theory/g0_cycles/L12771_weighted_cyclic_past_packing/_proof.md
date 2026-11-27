---
name: theory/g0_cycles/L12771_weighted_cyclic_past_packing/_proof
desc: "Exponent mass gives a nonbinary cyclic-past width bound without a bounded alphabet."
tags: []
sources: []
created: 2026-10-29T17:29:38Z
updated: 2026-10-29T17:29:38Z
---

# theory/g0_cycles/L12771_weighted_cyclic_past_packing/_proof

***

Every odd positive start through31 reaches one, as the exact
finite trajectories in the evidence verify. A nontrivial ordinary
cycle therefore has minimum at least33. Multiplying its unit-three
rows gives

$$2^A=\prod_i(3+1/X_i)\le(100/33)^K<2^{8K/5},$$

where the strict comparison is the exact integer inequality
$100^5<2^8\cdot33^5$.

Now work with the general cycle in the statement. Put $L=8r$.
The $K$ cyclic pasts of length $L$ have total mass $LA\le64rK/5$.
The number with mass greater than $13r$ is less than $64K/65$,
so at least $K/65$ have mass at most $13r$. The number of positive
words of length $8r$ with total at most $13r$ is exactly
$P_r=\binom{13r}{8r}$, by summing the composition counts.

Two phases with the same past satisfy $3^L\mid X_j-X_i$:
subtract the composed rows and cancel the common power of two.
Both phases are odd, so their difference is a multiple of $2\cdot3^L$.
Distinct cuts of a primitive actual cycle have distinct phases.
Each fixed past class consequently contains at most
$1+\lfloor W/(2\cdot3^L)\rfloor$ phases. Multiplying by the
number of possible pasts proves the first inequality. Different past
classes need not have different residues; no injection is assumed.

The binomial theorem at probabilities $8/13,5/13$ gives

$$P_r(8/13)^{8r}(5/13)^{5r}\le1,$$

hence $P_r\le B^{8r}$. The exact positive difference

$$3^8 8^8 5^5-13^{13}=41110250207747$$

shows $1<B<3$, so $\gamma>1$. If $K\ge130B^8$, choose the
largest integer $r\ge1$ with $B^{8r}\le K/130$. The first bound
gives $W\ge2\cdot3^{8r}$. Maximality gives
$3^{8r}>(K/130)^\gamma/3^8$, proving the stated lower bound.

The general count and spacing argument is the proof. The finite
evidence checks its relevant integer inequalities on413 specified
primitive-reduced source/target inputs. A lower bound on width is
not a contradiction: a matching ordinary-source upper bound or a
joint local multiplicity estimate remains missing.
