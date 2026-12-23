---
name: theory/models_computation/tao_power_rate/L14370_small_prime_kernels_before_one
desc: |
  For each fixed B, the number of odd starts through X with
  K(x D_t) at most B before reaching one is a positive constant
  times sqrt(X) with a power saving. A series counts first dates.
  At B=1 the bounds at a given halving count are sharp up to
  subpowers. Identical corrections can give opposite outcomes
  through the same prefix.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1)
id: L14370
statement: |
  On positive odd x put x_0=x, G_0=0, g_i=v_2(3x_i+1),
  x_(i+1)=(3x_i+1)/2^g_i, G_(i+1)=G_i+g_i,
  C_t=2^G_t x_t-3^t x, D_t=C_t-2^G_t. For nonzero d let
  K(d) multiply primes other than three of odd valuation in |d|.
  Fix an integer B>=1, lambda=1 if B=1 and log_2 3 otherwise.
  Count x<=X once if some t>=0 has x_t>1 and K(x D_t)<=B.
  Assuming the finite-place Subspace Theorem (1.1) of Evertse
  and Ferretti (2013), for every epsilon>0 the count is
  c_B sqrt(X)+O_(B,epsilon)(X^(1/(4-lambda)+epsilon)).
  Restricting the witness to 2^G_t>=Z>=1 gives at most
  O_(B,epsilon)(X^(1/2+epsilon) Z^(lambda/2-1)) starts.
  Every counted x has K(x)<<_(B,epsilon) x^(lambda/(2+lambda)+epsilon).
  Here c_B is the convergent sum of R/(2H sqrt(q 3^a)) over
  G>=0, H=2^G, length G+1 shortcut parity words starting
  and ending odd, a=0,1 and positive squarefree q coprime
  to six for which K(q D_j)<=B first holds at the final
  odd site of the word. R counts u modulo 2H for which
  q 3^a u^2 has that word. The contribution at G=0 is
  (1+1/sqrt(3))/2 times the sum of 1/sqrt(q) over those q<=B.
  At B=1 positive G adds at least 1/(4 sqrt(21)).
  Unconditionally for all large integers G, H=2^G, X=2^10 H^3,
  >>H odd x in (X,2X] have some t>=1 with G_t=G, x_t>1,
  K(x D_t)=1, K(x)>H/G^6 and, for both j=t-1 and j=t+1,
  K(x D_j)>H^2/G^12 and G_j=G+j-t.
  Each of the six entries C_j,D_j at j=t-1,t,t+1
  has K>H/G^6 and product of primes above three of valuation
  one >>H/G^9. For each such x, >>H^2/G starts y in that interval
  agree with x modulo 4H, hence have identical G_j,C_j,D_j through
  t+1, but K(y D_j)>=y throughout and >yH/G^6 at those
  three sites. [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T00:35:38Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14370_small_prime_kernels_before_one

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14370_small_prime_kernels_before_one/_proof|_proof]]: Bound a product of two square roots by applying the finite-place
Subspace Theorem to points and differences. Sum first dates
by parity words. Prescribe a cancellation at one site and
sieve the same parity class for starts with no cancellation.

***

**The number of odd starts through $X$ with a small product
kernel before reaching one has order $\sqrt X$.** The coefficient
includes starts whose first small value occurs after time zero.

## Statement

Use the shortcut $T(2z)=z$, $T(2z+1)=3z+2$. For positive odd $x$
put $x_0=x$, $G_0=0$ and
$$
 g_i=v_2(3x_i+1),\qquad
 x_{i+1}=(3x_i+1)/2^{g_i},\qquad G_{i+1}=G_i+g_i .
$$
Thus $x_t=T^{G_t}x$ is the odd site after $t$ odd departures.
Define the intercept $C_t$, the shifted correction $D_t$ and
the squarefree kernel away from three by
$$
 C_t=2^{G_t}x_t-3^t x,\qquad D_t=C_t-2^{G_t},\qquad
 K(d)=\prod_{\substack{p\ {\rm prime},\ p\ne3\\
                         v_p(|d|)\ {\rm odd}}}p\quad(d\ne0).
$$
Every $D_t$ is odd. Fix an integer $B\ge1$. Let $F_B(X,Z)$ count
positive odd $x\le X$ admitting at least one $t\ge0$ with
$$
       x_t>1,\qquad K(xD_t)\le B,\qquad 2^{G_t}\ge Z.
$$
Count each start once, even if it never reaches one and has
many such dates. Put $\lambda=1$ for $B=1$ and
$\lambda=\log_2 3$ otherwise.

**Count.** Assume the finite-place Subspace Theorem (1.1) of
Evertse and Ferretti (2013). For each $\epsilon>0$, as $X\to\infty$,
$$
 F_B(X,1)=c_B\sqrt X+
     O_{B,\epsilon}\bigl(X^{1/(4-\lambda)+\epsilon}\bigr).       \tag{1}
$$
For $X,Z\ge1$ we have the following tail estimate and a bound
on the initial kernel of every $x$ counted in $F_B(X,1)$.
$$
 \begin{aligned}
 F_B(X,Z)&\ll_{B,\epsilon} X^{1/2+\epsilon} Z^{\lambda/2-1},\\
 K(x)&\ll_{B,\epsilon} x^{\lambda/(2+\lambda)+\epsilon}.
 \end{aligned}                                                  \tag{2}
$$

**First dates.** For each integer $G\ge0$ put $H=2^G$. Take all
length $G+1$ shortcut parity words $w$ starting and ending in one.
Write $b_w$ for the corresponding residue modulo $2H$. The word
determines all $D_j$ through its last odd site $t$, where $G_t=G$.
Take the positive squarefree $q$ coprime to six with
$K(qD_t)\le B$ and $K(qD_j)>B$ for $0\le j<t$. Then
$$
 \begin{aligned}
 R(w,q,a)&=\#\{u\bmod 2H:q3^a u^2\equiv b_w\pmod{2H}\},\\
 c_B&=\sum_{G,w,q}\ \sum_{a=0}^1
            \frac{R(w,q,a)}{2H\sqrt{q3^a}} .
 \end{aligned}                                                  \tag{3}
$$
This series converges. Its $G=0$ part is
$$
 \frac{1+1/\sqrt3}{2}
   \sum_{\substack{q\le B,\ q\ {\rm squarefree}\\(q,6)=1}}
         \frac1{\sqrt q}.
$$
At $B=1$ the later terms add at least $1/(4\sqrt{21})$.

**Sharp examples.** The following construction is elementary.
For every sufficiently large integer $G$, with $H=2^G$ and
$X=2^{10}H^3$, there are $\gg H$ odd $x\in(X,2X]$ with some
$t\ge1$ satisfying $G_t=G$, $G_{t-1}=G-1$, $G_{t+1}=G+1$,
$x_t>1$ and
$$
 K(xD_t)=1,\qquad K(x)>H/G^6,\qquad
 \min\{K(xD_{t-1}),K(xD_{t+1})\}>H^2/G^{12}.                  \tag{4}
$$
Each of the six entries $d=C_j,D_j$ for $j=t-1,t,t+1$ has
$K(d)>H/G^6$ and $\prod_{p>3,\ v_p(|d|)=1}p\gg H/G^9$ over primes.
For each such $x$ there are $\gg H^2/G$ starts $y\in(X,2X]$
congruent to $x$ modulo $4H$. They have the same $G_j,C_j,D_j$
through $t+1$ and satisfy
$$
 K(yD_j)\ge y\quad(0\le j\le t+1),\qquad
 K(yD_j)>yH/G^6\quad(t-1\le j\le t+1).                         \tag{5}
$$

## What it says

At $x_t=1$ the identity $xD_t=-3^t x^2$ gives kernel one.
The value one can also occur earlier. For instance $189$ goes to
$71$ after three halvings and $D_1=-7$. Equation (1) counts the
starts with a value at most $B$ strictly before arrival.

For $B=1$, (4) attains both exponents in (2) up to subpowers
at $Z=H$ with cutoff $2X$. For any fixed $\delta>0$, if $x$ is
sufficiently large and $K(x)>x^{1/3+\delta}$, any occurrence of
kernel one must already be at one.

## What it does not give

The proof gives no uniformity in growing $B$ and no estimate
forcing a small kernel to occur. The starts in
(4) vary with $G$, and the specified date need not be their first
small value. Equations (4) and (5) distinguish the effect of
the initial factor even when all corrections agree on a finite
prefix. They give no comparison of later dates.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13890_odd_return_prime_kernel/_index|L13890]]
and [[theory/models_computation/tao_power_rate/L13894_prime_kernels_before_arrival/_index|L13894]]
give simultaneous lower bounds outside sets of density zero,
with a threshold that can grow with the scale. Here the threshold
is fixed and (3) measures the exceptional starts at that threshold.
[[theory/g2_divergence/L13895_odd_return_square_classes/_index|L13895]]
bounds the rank of square classes on one path.
[[theory/g2_divergence/L13898_adjacent_prime_products/_index|L13898]]
controls repetitions for products of adjacent corrections.
The product here includes the starting integer.

**The search behind "new".** On 2026-12-23 the ledger, theory,
research and library pages were searched for $K(xD_t)$ with and
without a space, odd return prime kernel, prime kernels before
arrival, small prime kernels, kernel of one and correction kernels.
The comparison concerns the corpus only. No literature search or
priority claim is made.

## Standing

Proved, tier 0, with the stated input for (1) and (2). The statement
and argument come from working notes on small values of the odd
return kernel. Two Astra readers independent of the original
writer and of this card checked the working argument separately.
One reconstructed the estimates and examples. The other checked
the exceptional lines, the first date cutoff and the comparison
with other starts. The card's author derived the bounds, series
and both constructions from the definitions and the input below.
These readings confer no verification tier.

**Dependency roles.**
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|The finite-place Subspace Theorem (1.1)]]
gives finitely many exceptional lines for pairs and their
differences in dimension two. Use the places above infinity,
two and three over the rationals for kernel one, and over a
quadratic field for each other fixed kernel. The library checked
the statement against the journal pages. The theorem's proof is
taken as given. The convergence of (3) and the examples (4) and
(5) use no such input.

## How to verify

In the [[theory/models_computation/tao_power_rate/L14370_small_prime_kernels_before_one/_proof|proof]],
check the normalized factors at both places over two. For kernel
one check separately the boxes where the linear form on a
difference can vanish. In (3) include the last parity bit and
remove arrivals at one before summing the rounding errors. In
(4) and (5) compare the moduli that fix the three odd sites.

## Roadmap

The fixed-threshold count and examples are complete under the
stated assumptions. They leave the problem of forcing a small
value at the scale $X/w$ in L13894.
