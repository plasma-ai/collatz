# The `statement:` field

Conditional on one statement whose proof is not verified in the
corpus: Theorem 5.1 of J. Vandehey, Differencing methods for
Korobov-type exponential sums (arXiv:1606.07911, version 1), which
enters through L13549. C(n) = n/2 for even n and 3n + 1 for odd n;
on odd n, S(n) = (3n + 1)/2^(v_2(3n+1)); logarithms are natural;
the lower density of a set A of positive integers is the liminf of
#{n < X : n in A}/X as X tends to infinity. Put q = 3561250,
N = 240000, Lambda = 2 * 3^327501, K = N (Lambda + 1),
L = log(4/3) and Delta = Lambda^N 3^(-q) 2^(-K) / (450 L). Then
Delta > 2^(-3^327513) > 2^(-2^(2^19)), and the set of positive
integers whose orbit under C reaches 1 has lower density at least
Delta. For every fixed c > 3/L the set of n that reach 1 within
c log n steps of C has lower density at least Delta, and at c = 3/L
at least Delta/2. For odd n, counted among all positive integers,
the set of n with S^k(n) = 1 for some k <= c_S log n has lower
density at least Delta/2 for every fixed c_S > 1/L, and at least
Delta/4 at c_S = 1/L. The statement is about the limit; no X from
which a bound holds is given. [map: C and Syracuse S]

# The Statement section

$C(n)=n/2$ for even $n$ and $3n+1$ for odd $n$; on odd $n$,
$S(n)=(3n+1)/2^{v_2(3n+1)}$; logarithms are natural. For a set $A$ of
positive integers,
$\underline d(A)=\liminf_{X\to\infty}X^{-1}\#\{n<X:n\in A\}$. Put

$$
q=3561250,\quad N=240000,\quad \Lambda=2\cdot3^{327501},\quad
K=N(\Lambda+1),\quad L=\log\tfrac43,\quad
\Delta=\frac{\Lambda^N3^{-q}2^{-K}}{450L}.
$$

**Claim.** Assume the bound of
[[../library/vandehey_2016_differencing_methods_korobov_type_exponential_sums/theorem_5_1|Vandehey's Theorem 5.1]]
(claims checked; proof not verified), which enters through
[[theory/g2_divergence/L13549_common_total_modular_bridge/_index|L13549, the modular bridge, whose clause (a) supplies the routing words and their count]].
Then $\Delta>2^{-3^{327513}}>2^{-2^{2^{19}}}$, and:

- the set $\mathcal B$ of positive integers whose orbit under $C$
  reaches 1 has $\underline d(\mathcal B)\ge\Delta$;
- for every fixed $c>3/L$, those that reach 1 within $c\log n$ steps
  of $C$ have lower density at least $\Delta$, and at $c=3/L$ at
  least $\Delta/2$;
- for odd starts, counted among all positive integers, those with
  $S^k(n)=1$ for some $k\le c_S\log n$ have lower density at least
  $\Delta/2$ for every fixed $c_S>1/L$, and at least $\Delta/4$ at
  $c_S=1/L$.
