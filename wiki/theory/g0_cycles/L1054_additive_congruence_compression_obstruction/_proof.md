---
name: theory/g0_cycles/L1054_additive_congruence_compression_obstruction/_proof
desc: "Argument and exact scope for L1054."
tags: []
sources: []
created: 2026-10-24T10:53:50Z
updated: 2026-10-24T10:53:50Z
---

# theory/g0_cycles/L1054_additive_congruence_compression_obstruction/_proof

***

Let $K\ge5$ be an odd prime and
$A=\operatorname{bitlength}(3^K)+1$. Then

$$
\frac{3K}{2}<A<2K,\quad \gcd(A,K)=1,\quad
2\cdot3^K<2^A<4\cdot3^K.
$$

For the upper bound on $A$, $3^K<2^{2K-1}$ follows at $K=5$
from $2(3/4)^5<1$ and then decreases. The other bounds follow from
$3>2^{3/2}$ and the definition of bit length.

Put $a_i=\lfloor(i+1)A/K\rfloor-\lfloor iA/K\rfloor$.
There are exactly $A-K$ positions with $a_i=2$, and $a_0=1$.
Independently assign a bit $b_i$ at each position with $a_i=2$,
and set all other bits to zero, including $b_0=b_K=0$. Define

$$
e_i=a_i+b_{i+1}-b_i.
$$

Each $e_i\ge1$, since a downward change is possible only where $a_i=2$.
The totals are $(K,A)$ and the map from bits to words is injective:
cyclic differences determine the bits up to a constant, fixed by $b_0=0$.
Every word is primitive since $\gcd(A,K)=1$.
This gives $2^{A-K}>2^{K/2}$ words.

Their prefixes satisfy $E_i=\lfloor iA/K\rfloor+b_i\le iA/K+1$.
Put $z=2^{A/K}/3>1$. Summing the numerator bound geometrically gives

$$
0<\frac\rho\Delta\le\frac2{3(z-1)}<K,
$$

because $z>2^{1/K}$ and $z-1>\log2/K>2/(3K)$.
Every cyclic prefix has discrepancy strictly between $-2$ and 2.
Termwise comparison therefore puts every cyclic value between
$1/[12(z-1)]$ and $4/[3(z-1)]$, giving spread less than 16.
Since $z<4^{1/K}$ and $4^{1/K}-1\le3/K$, every value exceeds $K/36$.

For fixed $K,A$, the numerator uniquely determines a word. Indeed

$$
\rho=3^{K-1}+2^{e_0}\rho(e_1,\ldots,e_{K-1}),
$$

and the shorter numerator is odd. Its 2-adic valuation recovers $e_0$;
peel repeatedly, and recover the final letter from $A$.
Since $0<\rho<K\Delta$, each residue modulo $\Delta$ occurs
at most $K$ times among these distinct numerators.

Fix a pair of permissible rationals $(M,N)$. Clear their denominators,
which are units modulo $\Delta$. The linear congruence
$M\rho\equiv N\pmod\Delta$ has either no solutions or
$\gcd(\operatorname{num}(M),\Delta)\le G(K)$ residue classes.
Each class covers at most $K$ words. Summing over pairs gives the exact bound

$$
\#\{w\text{ covered}\}\le K G(K)|\mathcal M_K||\mathcal N_K|.
$$

If all three factors other than $K$ have polynomial bounds, this is
smaller than $2^{A-K}$ for all sufficiently large primes $K$.
A fixed number of S-unit terms, fixed finite coefficient alphabet, and
exponents bounded by a fixed polynomial yield polynomially many possible
residuals. The same applies to similarly bounded multiplier lists.
An arbitrary additive term $\Delta Q$ changes no residue, so the proof
places no bound at all on $Q$.

The bound also applies with a subexponential $G(K)$ when its rate is
smaller than that of the family. It concerns all the rational word
points just constructed. The unknown subset satisfying full integrality
has not been shown large; restricting the compression to that subset
escapes this obstruction.

The evidence enumerates the entire bit family at $K=5,7,11,13,17$,
checking exact counts, positivity, primitivity, numerator injectivity,
the size bound and the residue-fiber bound. The proof supplies the
infinite range and asymptotic comparison.
