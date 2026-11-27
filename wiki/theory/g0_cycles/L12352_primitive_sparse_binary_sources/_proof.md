---
name: theory/g0_cycles/L12352_primitive_sparse_binary_sources/_proof
desc: "Primitive binary sources can have composition count arbitrarily small relative to their complete numerator gcd."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L12352_primitive_sparse_binary_sources/_proof

***

## Complete source and numerator

For a positive word $v=(e_0,\ldots,e_{k-1})$, put
$S_i=\sum_{j<i}e_j$ and $N(v)=\sum_i3^{k-1-i}2^{S_i}$.
For the chosen pair put $X=2^a$, $Y=3^k$, $n_0=N(V)$,
$\delta=N(W)-N(V)>0$, and $F_r=X^r-Y^r$.
The two disjoint masks have periods $2p$ and $2q$. Summing their geometric
series in the literal block concatenation gives

$$
\frac{N(w)}{F_d}=\frac{n_0}{X-Y}
 +\delta\left(\frac{Y^{2p-1}}{F_{2p}}+
                    \frac{XY^{2q-2}}{F_{2q}}\right).                 \tag{1}
$$

Indeed its numerator is
$\sum_{j=0}^{d-1}(n_0+\delta b_j)X^jY^{d-1-j}$.
Since $\gcd(X,Y)=1$ and $\gcd(p,q)=1$,
$\gcd(F_{2p},F_{2q})=F_2$. Thus the reduced denominator $c$ of (1) divides
$L=F_{2p}F_{2q}/F_2$, which divides $D=F_d$.
Its full gcd is exactly $G=D/c$.

This is one complete native $3x+c$ source, not a collection of residue
solutions. Its starting state is the numerator of (1) in lowest terms.
At every rotation the numerator has the same gcd with $D$: the row identity
$2^{e_i}N_{i+1}=3N_i+D$ and coprimality of $6$ with $D$ prove this in both
directions. Consequently $X_i=N_i/G$ are positive odd integers satisfying
$2^{e_i}X_{i+1}=3X_i+c$, including the closing row.

## Primitivity

There are $q$ marked even positions and $p$ marked odd positions. An odd
period would exchange these unequal counts. An even period $2h$ must
preserve both residue classes, hence $p\mid h$ and $q\mid h$; its smallest
positive value is $d$.

Here $k$ is prime, either $3$ or $17$. Count occurrences of the letter one
in each position modulo $k$ across the word. This vector is nonconstant:
for $k=3$ one position is always two while another contains ones; for $k=17$
there are positions always one and positions always two. A nonzero cyclic
shift of a vector of prime length fixes it only if it is constant. Every
word period is therefore a multiple of $k$. The distinct block words then
recover the mask, so the word has least period $kd$.

## Sparse limit

Take $p=n,q=n+1$. We have $c\le L<X^{2p+2q}/F_2$ and, for sufficiently
large $n$, $D>X^d/2$. Therefore

$$
G>\frac{F_2}{2}X^{d-2p-2q}.
$$

The binomial theorem with probabilities $k/a$ and $(a-k)/a$ yields

$$
\binom{A-1}{K-1}\le\binom AK
\le\left(\frac{a^a}{k^k(a-k)^{a-k}}\right)^d.
$$

Since $k<a<2k$, strict maximality of binary entropy at $1/2$ gives
$\beta=a^a/(2^ak^k(a-k)^{a-k})<1$. Hence

$$
\frac{\binom{A-1}{K-1}}G
 <\frac2{F_2}\beta^dX^{2p+2q}\longrightarrow0.
$$

The exponent in $d=2n(n+1)$ is quadratic and negative, whereas $p+q$ is
linear. The same denominator bound gives $\log c=O(n)=O(\sqrt K)$.

## Exact fixtures and scope

The shared evidence reconstructs both $n=80$ words, their literal numerators,
all native phase rows, complete gcds and least periods. Their bit counts imply
count/$G<2^{-289}$ and $2^{-8527}$ respectively. These are primitive binary
sources; repetition is not responsible for the sparse regime.

No ordinary cycle is constructed. The result refutes an exclusion of sparse
primitive *native* sources and gives no probability bound on residue-zero
occupancy conditional on a whole source. Actual $c=1$ remains a separate
condition. The signed and multiplier-five controls are not excluded by this
construction.
