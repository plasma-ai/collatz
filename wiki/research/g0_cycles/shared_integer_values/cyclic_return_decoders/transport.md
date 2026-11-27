---
name: research/g0_cycles/shared_integer_values/cyclic_return_decoders/transport
desc: "Exact transport, the two-sheet denominator split, and failures of independent average or difference exclusion."
created: 2026-10-28T11:35:00Z
updated: 2026-10-28T11:35:00Z
---

# research/g0_cycles/shared_integer_values/cyclic_return_decoders/transport

The [[theory/g0_cycles/L8676_shifted_pair_transport/_index|shifted-pair
row]] applies directly to the actual unit shared values. For a genuinely
gauged average row $3L_i+F_i=2^{b_i}L_{i+1}$, however, its translate
$Z_i=2^{\eta_i}L_i-L_{i+r}$ satisfies

$$3Z_i+2^{\eta_i}F_i-F_{i+r}=2^{b_{i+r}}Z_{i+1}.$$

Replacing this forcing by $F_i(2^{\eta_i}-1)$ requires
$F_i=F_{i+r}$. The actual grouped data

$$F=(5/4,13/4,13/8,7/4,7/8),$$
$$L=(2135/52,3235/52,4937/104,3745/52,5663/104),\quad b=(1,2,1,2,2)$$

come from the unit word
$(1,1,1,1,1,2,1,2,1,2,5,1,1,1,3)$, with denominator 13.
At $i=0,r=1,\eta=1$, the correct forcing is $-3/4$ and the
factored expression is $+5/4$. This rules out the factored-sign
argument at precisely its missing equal-forcing premise.

The word $1^4 2^6$, of reduced denominator 499, has actual grouped data

$$F=(5/4,3/2,1,3/2,5/4),\quad
L=(125/4,95/2,36,109/2,165/4),\quad b=(1,2,1,2,2).$$

Every average is dyadic-integral although the original source is not.
Thus the average cannot uniformly be declared the obstructing
component. Conversely the integral twisted counterfamily of
[[theory/g0_cycles/L8677_large_integral_twisted_cycles/_index|L8677]] shows
why excluding the difference alone also fails. These statements leave
simultaneous ordinary source integrality open.

For $1^4 2^6$ the balanced shift $s=5,c'=8$ has
$\tau=(2,1,0,-1,-2,-2,-1,0,1,2)$. The necessary excursions
of L8676 therefore exclude an ordinary unit cycle with this word.
Clearing the rational cycle by 499 gives an actual integer $3x+499$
cycle with the same matching. Its crossings at magnitude two satisfy
the physical threshold with offset 499. This distinguishes the
literal unit from clearing its denominator at the exact crossing step.

For the exact two-sheet split put $K=2k,E=2e$,
$\tau_i=e-(S_{i+k}-S_i)$, $z_i=2^{\tau_i}x_i-x_{i+k}$ and
$u_i=2^{\tau_i}x_i+x_{i+k}$. Their half-lap boundary values are
$z_k=-2^{-\tau_0}z_0$, $u_k=2^{-\tau_0}u_0$. Iterating the actual
paired rows gives

$$-(2^e+3^k)z_0=
2^{\tau_0}\sum_{i<k}3^{k-1-i}2^{S_i}(1-2^{-\tau_i}),$$

$$ (2^e-3^k)u_0=
2^{\tau_0}\sum_{i<k}3^{k-1-i}2^{S_i}(1+2^{-\tau_i}).$$

Indeed the second-sheet prefix is
$S_{i+k}-S_k=S_i+\tau_0-\tau_i$. Applying it to the difference
and sum recurrences proves the formulas. Both components together
recover $x_i$ over $\mathbb Z[1/2]$. The ungauged $u_i$ is not
itself a periodic $k$-sequence. For larger group size no integral
Chinese-remainder decomposition at primes dividing that size is
asserted.

The constant-separation corner also retains arithmetic constraints.
With $K=2k,E=2e$, separation $t$, and a nontrivial globally
least-period source, a reflection requires $b\ge t+1$ and has an
original exponent $b+t\ge2t+1$. Put $B_t=2^t-1$. The signed
half-lap equation has the form
$(2^e+3^k)z_0=B_tG$ for an integer $G$. If
$\gcd(B_t,2^e+3^k)=1$, then $B_t\mid z_0$ and hence every
successor difference, contrary to the required critical value in
$(-B_t/3,0)$. Consequently

$$\gcd(2^t-1,2^e+3^k)>1.$$

The failure of L8670's already proved descent similarly requires
$\gcd(2^t+1,2^e-3^k)>1$. The author-recorded complete exclusions
of L8672 through $t=20$ then imply $e_{\max}\ge43$ and
$x_{\max}\ge(2^{43}x_{\min}-1)/3$. These are necessary
conditions in the constant-separation corner only.

For an unreflected path starting at critical $-a$, followed
by the permitted reflection to $-b$, let $n$ be its total number
of affine rows, $S$ its exponent sum, and
$C=\sum_{j<n}3^{n-1-j}2^{S_j}$. Its last unreflected expression
is $b=(B_tC-3^na)/2^S$. Thus the proposed decrease $b<a$ is
exactly $a>B_tC/(2^S+3^n)$. This identifies the remaining
residue-versus-fixed-point comparison in L8674; it does not prove
the comparison or claim equivalence with the whole target.

There is also a precise two-term obstruction in the coprime case.
Let $M=\min x_i$, $\gcd(K,E)=1$, and
$\ell_i=\log_2(1+1/(3x_i))$. The sign threshold is
$\Delta_s(i)=s\log_2 3+\sum_{j=i}^{i+s-1}\ell_j$.
Separating this window and its complement gives

$$\left|\Delta_s(i)-sE/K\right|
\le \frac{s(K-s)}K\log_2(1+1/(3M)).$$

Every integer is at distance at least $1/K$ from $sE/K$.
Consequently $s(K-s)\log_2(1+1/(3M))<1$ precludes every integer
threshold from straddling the signs. This limits this two-term
construction; it is not an obstruction to all higher-arity relations.
The multi-lap identity of L8676 supplies no new operation past it.
