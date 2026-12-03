# The `statement:` field

Conditional on statements whose proofs are not verified in the
corpus: Theorem 5.1 of J. Vandehey, Differencing methods for
Korobov-type exponential sums (arXiv:1606.07911, version 1), which
enters through L13549; and Lemma 5.2 and Lemma 15.7 of K. Lau,
Explicit positive lower density for the Collatz Conjecture (Hexagon
preprint 2610.00249, version 2), on the first-crossing families of
its Section 5.1. C(n) = n/2 for even n and 3n + 1 for odd n; on odd
n, S(n) = (3n + 1)/2^(v_2(3n+1)); logarithms are natural. Put
K = 240000 (2 * 3^327501 + 1) and D_all = 2^(71 + (21/10) K). Then
D_all < 2^(2^(2^19)), and for every real X > 0 and every positive
integer t prime to 3, at least floor(X / (t^(21/10) D_all)) odd
positive integers n < X have C^j(n) = t for some
j <= 10.46 log(n/t) and reach the odd part of t under S within
3.4881 log(n/t) steps. In particular, for t = 1, at least
floor(X / D_all) odd n < X reach 1 within floor(10.46 log n) steps
of C and floor(3.4881 log n) steps of S. The same holds with
2^(2^(2^19)) in place of D_all. [map: C and Syracuse S]

# The Statement section

$C(n)=n/2$ for even $n$ and $3n+1$ for odd $n$; on odd $n$,
$S(n)=(3n+1)/2^{v_2(3n+1)}$; logarithms are natural. Put

$$
K=240000\,(2\cdot3^{327501}+1),\qquad D_{\rm all}=2^{71+(21/10)K}.
$$

**Claim.** Assume the bound of
[[../library/vandehey_2016_differencing_methods_korobov_type_exponential_sums/theorem_5_1|Vandehey's Theorem 5.1]]
(claims checked; proof not verified), which enters through
[[theory/g2_divergence/L13549_common_total_modular_bridge/_index|L13549, the modular bridge, whose clause (a) supplies more than two routing words and so a seed that is not periodic]],
and Lemma 5.2 and Lemma 15.7 of
[[../library/lau_2026_explicit_positive_lower_density/_index|Lau's preprint, on its first-crossing families]]
(statements read on the print; proofs not verified). Then
$D_{\rm all}<2^{2^{2^{19}}}$, and for every real $X>0$ and every
positive integer $t$ with $3\nmid t$, at least

$$
\Bigl\lfloor\frac X{t^{21/10}D_{\rm all}}\Bigr\rfloor
$$

odd positive integers $n<X$ reach $t$ within
$\lfloor10.46\log(n/t)\rfloor$ steps of $C$ and reach the odd part of
$t$ within $\lfloor3.4881\log(n/t)\rfloor$ steps of $S$. For $t=1$: at
least $\lfloor X/D_{\rm all}\rfloor$ odd $n<X$ reach 1 within
$\lfloor10.46\log n\rfloor$ steps of $C$ and
$\lfloor3.4881\log n\rfloor$ steps of $S$.
