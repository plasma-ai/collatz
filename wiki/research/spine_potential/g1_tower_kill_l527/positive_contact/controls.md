---
name: research/spine_potential/g1_tower_kill_l527/positive_contact/controls
desc: Actual ternary, signed and quinary cycles and a positive nonword source delimit the finite contact consumer.
created: 2026-10-27T01:05:27Z
updated: 2026-10-27T01:05:27Z
---

# research/spine_potential/g1_tower_kill_l527/positive_contact/controls

The [[research/spine_potential/g1_tower_kill_l527/positive_contact/_index|positive-contact route]]
uses a finite nonnegative source. It does not require real convergence of
the infinite source series. All tests below are replayed by the
[[research/spine_potential/g1_tower_kill_l527/positive_contact/evidence/_index|evidence entry point]].

For the positive $3x+1$ cycle through $1$, truncate $q/(1-2q)$ at degree
$N-1$, set $P=1-2q$ and $B=q$, and use $q_0=2/3$. The affine image
has root $Y=2$, the coordinate $x+1$ at $x=1$. Its residual coefficients
are large enough to pay the positive-root inequality.

For the positive $5x+1$ cycle through $1$, truncate
$7q^2/(1-8q^2)$, set $P=1-8q^2$ and $B=7q^2$, and use $q_0=2/5$.
The root is $Y=4$, the coordinate $3x+1$ at $x=1$. The same scalar
consumer holds with $3$ replaced by $5$, and the actual cyclic residual
again pays it. Scalar contact margins alone therefore cannot distinguish
the ternary map from the quinary map. Both cyclic words have positive
even-letter density and fail the sparse hypothesis $J=o(n)$.

Positivity is essential for the signed map. Its actual cycle is
$5\mapsto7\mapsto10\mapsto5$. Truncate $-q^2/(1-2q^2)$ and set
$P=1-2q^2$, $B=-q^2$, $q_0=2/3$. The root is the positive coordinate
$Y=4$. At $N=64$ the residual norm is $2^{31}$ and

$$
\frac{2^N\|H\|_1}{3^{N-2}}=\frac{2^{95}}{3^{62}}<1.
$$

The root survives because $f(q_0)<0$. Applying the nonnegative-source
lower bound here would be false. Independently, the seed-seven control
$\Delta(M)=9(M-7)/4096$ must remain zero at its actual root; a nonzero
polynomial is not a nonzero value.

The positive sparse nonword control has coefficients
$f_t=2g_t-3g_{t-1}$, with $g_0=1$. At $s_j=j(j+1)/2$ put

$$
g_{s_j}=2^j\left(\left\lfloor\frac{3g_{s_j-1}}{2^{j+1}}\right\rfloor+1\right),
$$

and fill $g_{s_j+k}=(3/2)g_{s_j+k-1}$ for $1\leq k\leq j$.
All these finite interpolation steps are integral. The truncated $f_N$
is nonnegative and satisfies $f_N(2/3)+2\equiv0\pmod{2^N}$. Its first
nonzero coefficients are $1,7$, whereas a word with one even after
each odd run requires $1,2$. Even allowing several even letters at
one odd count, the required coefficient-prefix power of two fails:
$1+1+7=9$. Thus it is not an actual word source.
The infinite version and its precise rank scope are in
[[theory/g1_tower/L3488_zero_gap_nonlinear_rank/_index|L3488]]; the finite
checks here rederive their own coefficient and congruence properties.

For genuine word fixtures, the checker reconstructs a positive integer
realizing the entire finite parity word and verifies every step directly.
It then uses that same integer for all rows of that kernel. These
realizers change with the cutoff. They provide finite controls, never an
infinite integer H1 orbit or the cofinal supplier sought in L527.
