---
name: theory/g0_cycles/L9082_rank_cell_conductor_filter/_proof
desc: "An invariant gcd with the native forcing gives a finite conductor filter for eventual cycles of bounded excess."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L9082_rank_cell_conductor_filter/_proof

***

Let $T_c$ denote the odd map. Dividing by a power of two does not
change gcd with odd $c$, and
\[
\gcd(3y+c,c)=\gcd(3y,c)=\gcd(y,c)
\]
since $\gcd(c,3)=1$. Thus the gcd is unchanged even along a transient.

Suppose the orbit enters a cycle with primitive counts $(k,a)$,
$D_t=2^a-3^k>0$, and a cyclic state $z$. Closing its rows gives
\[
z/c=N_t/D_t.
\]
The reduced denominator on the left is $c/\gcd(z,c)=c/\gcd(y,c)$,
so it divides $D_t$. Prime by prime this implies
\[
\frac{c}{\gcd(c,D_t)}\mid y.
\]
Every $\gcd(c,D_t)$ divides $c$, hence their lcm $L$ does too, and
$c/L$ divides each $c/\gcd(c,D_t)$. This proves $H\mid y$ for
every target cell in the stated set.

To see finiteness, put $E=a-k$. Positivity of $D_t$ implies
$2^E>(3/2)^k$. If $k\ge2E$, the right side is at least
$(9/4)^E>2^E$, a contradiction. Thus $1\le k<2E\le2E_0$.
The complete finite loop needs only exact powers, gcd and lcm; it does
not need a factorization of $c$.

If $y=c+\Delta/q$ is integral and $H\mid y$, then
$\Delta=q(y-c)$ is divisible by $H$. Its contrapositive proves the
arbitrary-integral-division conclusion. Zero contrast gives $y=c$ and
is deliberately not excluded by this argument.

## Exact native input and residue coverage

Take the word in
`wiki/research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/evidence/assets/binary_pair_word.json`.
Recompute its numerator, all rotations, $G=1$, $c=D$, and $E_0=179$.
Enumerate every $1\le E\le179$ and $1\le k<2E$, keep positive
$2^{k+E}-3^k$ and exclude $(306,485)$. The exact result is $27450$
cells, with $L=929$.

Put $d_i=X_i-c$. The complete sparse residue check records every pair
sum $d_i+d_j$ modulo $H$, allowing $i=j$. It checks singletons,
pair sums and differences, and tests each pair sum against both $d_h$
and $-d_h$. Each signed support of size at most three is one of these
patterns or its negative. For any zero residue, the actual integer
contrast is computed to distinguish a genuine nonzero multiple of $H$
from a trivial cancellation. There are no nonzero multiples in this input.
This supplies the finite clause of the theorem.

The consequence includes arbitrary transients and arbitrary positive
integer divisions of these contrasts, but excludes the original target
cell. The one-lap sparse failure does not exclude a transient ending in
a different cycle of that same cell. At actual $c=1$, the filter has
$H=1$ and is vacuous; it supplies no ordinary-source exclusion.
