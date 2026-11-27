---
name: research/basin_section_rigidity/section_span
desc: Coefficientwise mixed equations and exact section normalization, followed by the conditional construction of two genuine Mahler equations.
tags: []
sources: []
created: 2026-10-26T06:45:18Z
updated: 2026-10-26T06:45:18Z
---

# research/basin_section_rigidity/section_span

***

## Coefficient equation

Let $b(0)=0$ and $b(2n)=b(n)$, $b(2n+1)=b(3n+2)$. For a primitive
cube root $\omega$ and $B(z)=\sum_{n\geq0}b(n)z^n$,

$$3z[B(z^3)-B(z^6)]
=B(z^2)+\omega B(\omega z^2)+\omega^2B(\omega^2z^2).$$

The right side selects indices $2\pmod3$, so its coefficient at
$z^{6k+4}$ is $3b(3k+2)$ and all others vanish. The left side has
coefficients $3[b(2k)-b(k)]$ at $z^{6k+1}$ and $3b(2k+1)$ at
$z^{6k+4}$. Thus the equation is precisely the two coefficient identities;
the value at zero is separately fixed. Boolean coefficients make the
series analytic for $|z|<1$, but the equivalence is already formal.

This is the interface of
[[../library/berg_meinardus_1994_functional_equations/_index|Berg--Meinardus
Lemma 6]]. Their Theorem 5 connects invariant generating functions to the
convergence problem. A bad orbit supplies the Boolean indicator used here;
if every orbit reaches 1, invariance forces constancy on positive indices.

For $3x-1$, replace the right side by
$z^2\sum_{\nu=0}^2\omega^{2\nu}B(\omega^\nu z^2)$.
For $5x+1$ and a primitive fifth root $\zeta$, the corresponding identity is

$$5z[B(z^5)-B(z^{10})]
=\sum_{\nu=0}^4\zeta^{2\nu}B(\zeta^\nu z^2).$$

These preserve each control's own coefficient relations.

## Exact normalization

A joint section word has the form $b(An+s)$, where $A=2^i3^j$ and
$0\leq s<A$. While $A$ is even, apply

$$
(A,s)\mapsto(A/2,s/2)\quad(s\text{ even}),\qquad
(A,s)\mapsto(3A/2,(3s+1)/2)\quad(s\text{ odd}).
$$

Each step preserves the exact coefficient function and removes a factor
of 2 from $A$. The offset remains between zero and the new slope minus
one. The terminal slope is a power of 3, so the joint span is exactly
the span of the ternary kernel. This does not prove finite dimension or
independence of differently labeled sections.

For comparison, [[theory/g0_cycles/L974_binary_unit_ternary_kernel/_index|L974]]
constructs the binary kernel from unit ternary sections. The present
normalization only identifies exact representatives; it supplies no
missing regularity hypothesis.

## Finite exact span gives two separate Mahler equations

Assume the rational section span $V$ has finite dimension and choose
sequence generators with series $F_1,\ldots,F_d$. For each $k=2,3$,
section closure and reconstruction by residue class give

$$F(z)=A_k(z)F(z^k)$$

with a polynomial matrix $A_k(z)$. No invertibility is assumed.
Let $W$ be the $\mathbb Q(z)$-span of the $F_i(z)$, of dimension $e$,
and $W_k$ the span of the $F_i(z^k)$. The equation gives $W\subseteq W_k$.

Substitution preserves rational linear independence. To see this, take
independent series $G_1,\ldots,G_e$ and a polynomial relation among
$G_j(z^k)$. Decompose every coefficient polynomial into
$\sum_{r=0}^{k-1}z^rP_r(z^k)$. Comparing powers in each residue class
gives a relation among the original $G_j$, so every $P_r$ vanishes.
Clearing denominators proves the same assertion for rational coefficients.
Substituting a rational basis expansion of the $F_i$ therefore shows
$\dim W_k=e$. Hence $W=W_k$.

Iterating this equality places all $B(z^{k^t})$ in the fixed space $W$.
Any $e+1$ such series are rationally dependent; clearing denominators gives

$$\sum_{t=0}^{e}P_{k,t}(z)B(z^{k^t})=0,$$

with polynomials not all zero. If $V=0$, then $B=0$ already. Otherwise
this constructs one genuine equation for each base for the same series.

The exact imported interface of
[[../library/adamczewski_bell_2017_mahler_functions/theorem_1_3|Adamczewski--Bell
Definition 1.1 and Theorem 1.3]] is a formal series over a characteristic-zero
field, with polynomial Mahler equations in two multiplicatively independent
integer bases at least 2. Bases 2 and 3 meet the independence condition.
Our equations have zero inhomogeneous term and satisfy that definition.
The theorem yields $B\in\mathbb Q(z)$. Its published deep proof is an
external premise, not reconstructed or independently verified here.

The rational finite-alphabet corollary of
[[theory/models_computation/L5052_periodic_affine_invariant_conductor/_index|L5052]]
then forces $b$ to be constant on positive indices, hence zero from $b(1)=0$.

Finite dimension also implies a finite Boolean kernel directly. Coordinate
evaluations span the dual of a finite-dimensional sequence space, since
they separate sequences. Choose $d$ evaluations giving an injective map
$V\to\mathbb Q^d$. A Boolean member has only $2^d$ possible evaluation
vectors, so at most $2^d$ Boolean sequences lie in $V$.

All these implications are conditional consumers. The
[[research/basin_section_rigidity/_index|whole argument]] still lacks exact
finite section dimension; the displayed mixed equation alone is not two
independent Mahler equations.
