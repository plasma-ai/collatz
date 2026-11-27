---
name: theory/g0_cycles/L2011_sum_grid_block_obstruction/_proof
desc: "Repeated forward blocks force a power-of-two gap on the integer sum grid, and exact word counts contradict it."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2011_sum_grid_block_obstruction/_proof

***

Every sum phase is an odd rational with denominator prime to six.
Forward and backward recurrence show that their reduced odd denominator
$\delta_D$ is constant: modulo a prime dividing $D$, the multiplier
three and powers of two are units. A phase determines the entire
positive exponent word by successive exact two-adic valuations of
$3z+1$. Therefore its $d$ phases are distinct.

Subtract the two recurrences along a common forward block:

$$
2^S(z_{i+L}-z_{j+L})=3^L(z_i-z_j).
$$

After multiplication by the common odd denominator, the right factor
$3^L$ is odd. Hence $2^S$ divides the nonzero integer
$\delta_D(z_i-z_j)$. Positivity of the phases gives

$$
2^S\le|\delta_D(z_i-z_j)|<\delta_Dz_{\max}.                  \tag{1}
$$

Write $\kappa=a/t$ and periodically extend
$\psi_i=E_i-\kappa i$. Any rotated prefix of length $j$ has total
at most $\kappa j+P$. If $0<a-t\log_2 3<1$, then
$(2^\kappa/3)^j<2$ for $0\le j<t$. Thus every numerator is less
than $2^{P+1}t3^{t-1}$ and

$$
z_{\max}<\frac{2^{P+1}t}{3\epsilon},\qquad
S=\kappa L+\psi_{i+L}-\psi_i\ge\kappa L-P.                  \tag{2}
$$

Equations (1)--(2) prove the general assertion, including the
non-strict hypothesis on the logarithmic lower bound.

## Exact large-parameter certificate

Use the integers in the statement. Rational arithmetic gives

$$
\begin{gathered}
a=t+37r+37,\quad r\text{ odd},\quad \gcd(t,r)=1,\quad
\gcd(t,a)=17893411524264,\\
2^{345}<t<2^{346},\quad q>2^{300},\quad
\frac32<\frac at<\frac85,\\
g_D=\gcd(2^{37}+1,D)=45812984491<2^{36},\\
g_M=\gcd(2^{37}-1,2^a+3^t)=616318177>3,\\
2^{-300}<a-t\log_2 3<1.
\end{gathered}                                             \tag{3}
$$

The gcds use modular powers, not the expanded $D,M$.
For the logarithm certificate put $u=(n-1)/(n+1)$ and bound

$$
2\sum_{j=0}^{399}\frac{u^{2j+1}}{2j+1}
<\log n<
2\sum_{j=0}^{399}\frac{u^{2j+1}}{2j+1}
+\frac{2u^{801}}{801(1-u^2)}
$$

for $n=2,3$. The lower and upper endpoints are exact rationals;
using their quotients in (3) proves the stated bounds without an
imported irrationality measure. Concavity of $1-2^{-x}$ on $[0,1]$
gives $\epsilon>2^{-301}$.

If the sum divisibility held, $\delta_D\le g_D$. Combining (2)--(3)
therefore yields

$$
\delta_Dz_{\max}<2^{P+684}/3.                              \tag{4}
$$

## Extras supported on reversal positions

In case (i), $\alpha_i>1$ precisely when $b_i=1$.
If $\alpha$ repeated $k$ times, both $t$ and $r$ would be divisible
by $k$. Thus $\gcd(t,r)=1$ makes its primitive period $d=t$.

Take $L=1431$. If $P\le731$, then

$$
S>\frac32L-P\ge P+684.
$$

Equations (1) and (4) force every $L$-block to be different.
A block containing $j$ reversals has
$L+37j\le S\le\kappa L+P<(8/5)L+P$, hence

$$
j\le\left\lfloor\frac{3L+5P}{5\cdot37}\right\rfloor\le42.
$$

Choose its reversal sites, and distribute at most 37 extras among
those $j$ sites. There are at most

$$
\sum_{j=0}^{42}\binom{1431}{j}\binom{37+j}{j}<2^{345}<t
$$

different blocks. This contradicts their required distinctness.

## Extras at arbitrary positions

In case (ii), take $L=555$. With $P\le74$, the same lower bound on
$S$ again exceeds the threshold (4), and each block has at most
eleven reversal sites. Its extras may occupy any of its $555$ sites.
Thus the number of possible blocks is at most

$$
\binom{592}{555}\sum_{j=0}^{11}\binom{555}{j}<2^{300}.         \tag{5}
$$

Here $\alpha$ need not be primitive. If it is $k$ repetitions, then
$k\mid\gcd(t,a)$, so its primitive period is at least
$t/\gcd(t,a)=q>2^{300}$. Equation (5) still contradicts (1).

For the mechanical skeleton, the prefix discrepancy of $37b_i$
has width at most 37. The prefix discrepancy of nonnegative extras
with total 37 has width at most 37, since its difference across
any cyclic interval lies in $[-37,37]$. Their sum has width at most
74, proving the final assertion.

This is a complete sum-conductor exclusion for the stated fixed
parameters and profiles. A general residual source need not satisfy
a proved profile bound. The ordinary input is the nonzero integer
grid in (1) and the small denominator supplied by forcing-one
integrality; rational positivity alone supplies neither bound.
