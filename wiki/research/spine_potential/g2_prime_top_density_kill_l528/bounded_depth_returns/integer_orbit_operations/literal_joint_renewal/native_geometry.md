---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/native_geometry
desc: "Exact literal return secants, original odd-core costs, distinct-input normalizer bounds, and conductor-content restrictions."
tags: []
sources: []
created: 2026-10-29T07:47:36Z
updated: 2026-10-29T07:47:36Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/native_geometry

These elementary arguments have author standing and use
[[theory/g2_divergence/L11328_literal_joint_potential/_index|L11328's complete literal row and normalization]].
They constrain the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/paid_windows|paid renewal construction]]; none supplies its cofinal step.

## Exterior return secants

For original endpoints $i<j$, put $h=j-i$, $o=s_j-s_i>0$ and write
the actual return as $2^hX_j=3^oX_i+C$, with $C>0$.
Let $D_i=2^{k_i}p_i$, $D_j=2^{k_j}p_j$ be the stopped clearing
weights before multiplying by the original endpoint powers of 2. Put
$A=2^hD_j-3^oD_i$, and assume the resulting row is nonconstant.
The local rows at the two endpoints are exactly

$$\operatorname{primitive}(A,-D_iC),\qquad
\operatorname{primitive}(A,-D_jC),$$

with positive leading orientation. Substitution of $W_i=2^iD_i$,
$W_j=2^jD_j$ into the original row proves these formulas before any
content is discarded. Tied equal-numerator mergers are a special case.

Let $S_t=2^tX_t/3^{s_t}=n+C_t/3^{s_t}$ and let
$\vartheta=(A_0n+B_0)/A_0$ for the primitive original. Then

$$\vartheta=
\frac{W_j3^{s_i}S_i-W_i3^{s_j}S_j}
     {W_j3^{s_i}-W_i3^{s_j}}.$$

Since $S_j>S_i$ and both weights are positive, either
$\vartheta<S_i$ or $\vartheta>S_j$. This is an exterior secant, but
no bound on its denominator or binary evaluated precision follows.

## The full odd original core

Put $J_0=\operatorname{oddpart}(|A_0n+B_0|)$, including its powers of 3.
Then exactly

$$QJ_0=\frac{|\vartheta|}{1+|\vartheta-n|}.$$

For a local row $(a,b)$ with price at most $B<X_t$, set
$\varepsilon=B/X_t$. Since
$\vartheta=S_t(1+b/(aX_t))\geq(1-\varepsilon)n>0$,

$$\frac{1-\varepsilon}{1+\varepsilon}\leq QJ_0\leq n,\qquad
\frac{PJ_0}{n}\leq\frac P Q
\leq PJ_0\frac{1+\varepsilon}{1-\varepsilon}.$$

If $\vartheta\geq n$, the first ratio is at least 1. Otherwise substitute
$\vartheta\geq(1-\varepsilon)n$ into its increasing expression
$\vartheta/(1+n-\vartheta)$ and use $n\geq1$. This proves the lower
bound; the upper bound is the ordinary-source triangle inequality.
For two rows with $B\leq X_t/2$, the pair cost is therefore between
$P_1P_2J_1J_2/n^2$ and $9P_1P_2J_1J_2$. The full odd cores are
still charged; a prime-to-6 core alone does not replace this cost.

## Distinct integer inputs

For the $px+1$ shortcut map, with odd $p\geq3$, a prefix with distinct inputs
and no value below an odd original $n\geq3$ satisfies

$$\frac{S_t}{n}=\prod_{\substack{r<t\\X_r\ {\rm odd}}}
\left(1+\frac1{pX_r}\right),\qquad
\left(\frac{S_t}{n}\right)^{2p}
\leq\frac{n+2s_t-1}{n-1}.$$

Order its distinct odd inputs increasingly: the $k$th is at least
$n+2k$. Since
$2p\log(1+1/(px))\leq2/x\leq\log((x+1)/(x-1))$, their comparison
product telescopes. Distinctness is automatic on a hypothetical divergent
ordinary orbit, but on the native-five control the bound is used only
before repetition. It is not a three-specific residue supplier.

## A finite cycle atlas cannot supply the fresh role

[[theory/g2_divergence/L11331_coupled_polynomial_consumer/_index|L11331's necessary binary-maximum bound]] gives, when $B\leq X/2$,

$$2^{\max\beta_i}\geq\frac{X}{12M}\geq\frac{X}{12n^2R}.$$

Any six-letter substring of a concatenation of $110,101$ fails to be
$101010$: block starts three positions apart are both 1. The ordinary
parity prefix agrees with the cycle point 1 for exactly $v_2(X-1)$
letters. Thus $v_2(X-1)\leq5$ whenever the next six letters remain in
this language. If $(1,-1)$ carries the binary maximum, then
$R\geq X/(384n^2)$.

If neither block repeats three times consecutively, no nine-letter
substring has period three. Such a substring contains the last letters of
three consecutive blocks, at positions three apart. Periodicity makes those
letters equal; the last letter uniquely identifies either allowed block.
Thus those three consecutive blocks would be equal, a contradiction.
Thus the rows $(1,5),(1,7),(1,10)$ associated to the negative cycle
$-5,-7,-10$ have binary precision at most 8 wherever the next nine
letters remain in this language. If one carries the maximum, then
$R\geq X/(3072n^2)$. The finite word assertions are exhaustively checked
on all required three- and four-block windows.

These restrictions concern the fresh binary role. They do not exclude
those rows in the older ternary role or arbitrary rational fresh rows.
No infinite positive realization of the language is assumed.

## Conductor changes lose common odd content

At conductor $q>1$ suppose the odd stopped numerators are $gr,gs$,
with $\gcd(r,s)=1$ and $3\nmid g$. At the next conductor they are
the odd parts of $gr+3^{q-1}$ and $gs+3^{q-1}$. Write their common
odd content as $g'$.

Both expressions are units modulo 3. Any common divisor of $g,g'$
divides $3^{q-1}$ and is therefore 1. Eliminating $gr$ and $gs$
shows $g'\mid(r-s)3^{q-1}$; since $3\nmid g'$,

$$\gcd(g,g')=1,\qquad g'\mid r-s.$$

For $r\ne s$, this bounds $g'\leq|r-s|$. The equal-ratio case is
exceptional and can retain a same-ray merger. The proof requires the
actual complete binary strips, but these do not change an odd gcd.
The five-map analogue holds with its native prime. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/paid_windows|conductor-7 to conductor-6 example exhibits the corresponding full cost loss and a non-adjacent repair]].
