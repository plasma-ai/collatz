---
name: theory/g2_divergence/L9392_cofinal_free_extensions_without_completion/_proof
desc: "An exact periodic return parameter has a pure periodic binary tail containing a zero block aligned with return boundaries."
tags: []
sources: []
created: 2026-10-28T10:12:00Z
updated: 2026-10-28T10:24:48Z
---

# theory/g2_divergence/L9392_cofinal_free_extensions_without_completion/_proof

***

**Standing.** Author-recorded proof, tier 0.

Take
[[theory/g2_divergence/L9390_expanding_pole_grammar/_index|the exact maps and paid code $W$ of L9390]].
Composition gives

$$
R_W(s)=\frac{3^{236}s+C_W}{2^{369}},\qquad
s_*=-\frac{C_W}{3^{236}-2^{369}}.
$$

Here $C_W>0$ and $3^{236}>2^{369}$, so $s_*<0$.
Its reduced denominator $q$ is odd. The exact reduced value is

~~~text
-45893963819133002662457897119383911987414704767304064093821597028735770417884493399936727117346247661039433501018
/38664780987725402418372744409917463327198132658750321152363948155630363617332193793579210670134581010600486615409.
~~~

The [executable certificate](../../../research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index.md)
derives this value by rational composition and replays two full
literal periods on $(27s_*-1,7s_*-1)$. Odd denominators define
the rational branch parity without ambiguity.

Let $s_0$ be L9390's 349-bit positive seed. Exact modular
arithmetic gives $s_*=s_0\bmod2^{369}$ and
$s_0<2^{350}$. Thus its binary digits 350 through 368 are zero.
In addition,

$$
r=\frac{s_*-s_0}{2^{350}}
$$

is strictly between $-1$ and zero and has the same odd denominator
$q$. Write $r=-a/q$ with $0<a<q$.

There is a positive integer $P$ with $2^{369P}=1\bmod q$;
for example take the multiplicative order. Put $B=369P$. The
integer

$$
b=\frac{a(2^B-1)}q,\qquad 0<b<2^B-1,
$$

gives the 2-adic expansion
$r=b(1+2^B+2^{2B}+\cdots)=-b/(2^B-1)$.
The binary tail of $s_*$ starting at position 350 is therefore
periodic with period $B$. Its first nineteen digits are zero,
so the same zero block begins at every
$350+k369P$.

Each of these positions is the boundary just before the last
return block of a period of $W$, and that last block has length
nineteen. The compatible initial residues consequently do not
increase at those cofinally many block extensions. They are
positive from the first block onward because its residue is
$605702$.

If the least residues eventually stabilized, their 2-adic limit
would be the resulting nonnegative ordinary integer. Their limit
is $s_*<0$, a different rational number; the embedding of the
rationals with odd denominator into the 2-adics is injective.
Thus they do not stabilize.

No enormous multiplicative order needs to be computed. Its
existence and the exact zero block prove the infinite assertion.
A positive ordinary completion requires every sufficiently late
extension digit to vanish, not only a cofinal subset. The actual
paid nineteenth zero extension remains valid; this counterexample
shows why that finite event cannot be extrapolated to completion.
