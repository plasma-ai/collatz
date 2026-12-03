# The `statement:` field

Conditional on one statement whose proof is not verified in the
corpus: Theorem 5.1 of J. Vandehey, Differencing methods for
Korobov-type exponential sums (arXiv:1606.07911, version 1), for
base 2 and moduli that are powers of 3. Put b = 327500, N = 240000,
L = 2 * 3^(b+1), A = L + 1, d = 2N = 480000 and
K = N A = 240000 (2 * 3^327501 + 1). An inverse step of valuation
e >= 1 takes x to I_e(x) = (2^e x - 1)/3. For 1 <= a <= L the block
map is F_a(z) = (9z + 2^a + 3)/2^A, the inverse of the two inverse
steps I_a after I_(A-a); modulo a power of 3 it sends units to
units. Let 1 <= q <= 3570000 be an integer and H = q + d. (a) For
every unit residue z mod 3^H and every unit residue r mod 3^H, more
than L^N 3^(-H) of the L^N words (a_1, ..., a_N) with
1 <= a_j <= L have F_(a_N)(...F_(a_1)(z)...) = r (mod 3^H).
(b) For every positive integer x prime to 3 and every unit residue
y mod 3^q, there are valuations e_1, ..., e_d, each between 1 and L
and of sum K, such that x_0 = x and x_i = I_(e_i)(x_(i-1)) define
positive odd integers x_1, ..., x_d prime to 3 with
x_d = y (mod 3^q). So the orbit of x_d under C(n) = n/2 for even n
and 3n + 1 for odd n reaches x in exactly K + d steps, and the
Syracuse map S(n) = (3n + 1)/2^(v_2(3n+1)) on odd n takes x_d to
the odd part of x in exactly d steps. Moreover K < 3^327513.
[map: C and Syracuse S]

# The Statement section

$C(n)=n/2$ for even $n$ and $3n+1$ for odd $n$; on odd $n$,
$S(n)=(3n+1)/2^{v_2(3n+1)}$. An **inverse step** of valuation $e\ge1$
takes $x$ to $I_e(x)=(2^ex-1)/3$. Put

$$
b=327500,\quad N=240000,\quad L=2\cdot3^{b+1},\quad A=L+1,\quad
d=2N=480000,\quad K=NA .
$$

**Claim.** Assume the bound of
[[../library/vandehey_2016_differencing_methods_korobov_type_exponential_sums/theorem_5_1|Vandehey's Theorem 5.1, the one imported statement]]
(claims checked; proof not verified) for base 2 and moduli $3^h$. For
$1\le a\le L$ let $F_a(z)=(9z+2^a+3)/2^A$, the inverse of the block
$I_a\circ I_{A-a}$; modulo a power of 3 it sends units to units. Let
$1\le q\le3570000$ be an integer and $H=q+d$.

- **(a), the count.** For every unit residue $z$ mod $3^H$ and every
  unit residue $r$ mod $3^H$, more than $L^N3^{-H}$ of the $L^N$ words
  $(a_1,\dots,a_N)$ with $1\le a_j\le L$ have
  $F_{a_N}\circ\dots\circ F_{a_1}(z)\equiv r\pmod{3^H}$.
- **(b), the bridge.** For every positive integer $x$ prime to 3 and
  every unit residue $y$ mod $3^q$, there are valuations
  $e_1,\dots,e_d\in[1,L]$ with $e_1+\dots+e_d=K$ such that $x_0=x$,
  $x_i=I_{e_i}(x_{i-1})$ are integers, $x_1,\dots,x_d$ are positive,
  odd and prime to 3, and $x_d\equiv y\pmod{3^q}$. The orbit of $x_d$
  under $C$ reaches $x$ in exactly $K+d$ steps, and $S^d(x_d)$ is the
  odd part of $x$.

Moreover $K<3^{327513}$.
