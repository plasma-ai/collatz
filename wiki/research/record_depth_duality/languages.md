---
name: research/record_depth_duality/languages
desc: |
  Exact prescribed-endpoint residues, left-extension pruning, harmonic
  language guards and the weighted suffix-language rate. The missing
  least-residue estimate remains separate from density.
tags: []
sources: []
created: 2026-10-27T13:35:37Z
updated: 2026-10-27T13:35:37Z
---

# research/record_depth_duality/languages

***

Throughout, $a\ge3$ is odd, $c\in\{-1,1\}$ and $L=\log_2 a$.
The native map is $x/2$ on even integers and $(ax+c)/2$ on odd ones.
For a forward binary word $w=(w_0,\ldots,w_{m-1})$ with $k$ ones,

$$
T_w(x)=\frac{a^k x+r_w}{2^m},\qquad
r_w=c\sum_{j:w_j=1}2^j a^{\#\{i>j:w_i=1\}}.
$$

## One endpoint, not a distribution

For a prescribed positive integer $y$, the native path exists exactly when
$2^m y\equiv r_w\pmod{a^k}$. Sufficiency follows by putting
$x=(2^m y-r_w)/a^k$ and peeling the word: reduction modulo 2 forces
the first native parity, after which the shorter affine identity applies.
The nonpositive integers are forward invariant, so a positive final value
forces all predecessors to be positive. This does not by itself put them
below $y$.

Let $\rho_w\in\{1,\ldots,a^k\}$ be the least positive endpoint
representative, with the convention $\rho_w=1$ when $k=0$. If $e_i$
is the suffix length of the $i$th one from the right, starting at $i=0$,
then

$$
\rho_w\equiv c\sum_{i<k}a^i2^{-e_i}\pmod{a^k}.
$$

Prepending zero keeps the class and its modulus unchanged. Prepending one
lifts it to a class modulo $a^{k+1}$, so

$$
\rho_{0w}=\rho_w,\qquad
\rho_{1w}=\rho_w+t a^k\quad(0\le t<a).
$$

Thus pruning least representatives above an endpoint cap is complete.
Additional literal or cycle guards must still be kept. Once $a^k>y$,
every extension retaining the fixed endpoint $y$ must be a zero lift;
this leaves a guarded native inverse path, not freely selectable words.

## Pure and harmonic guards

Write $P(v)=k(v)L-|v|$ for a suffix. The pure language $\mathcal L_0$
requires $P(v)>0$ for every nonempty suffix. In terms of the one-positions
it is exactly

$$
e_0=1,\qquad e_i\le\lfloor iL\rfloor+1,\qquad m<kL.
$$

Indeed the weakest suffix with $i$ ones before the next one has length
$e_i-1$, and the full word tests the final group of leading zeros. This
also shows why testing only suffixes that start at a one is insufficient.

For $c=1$, every native word in $\mathcal L_0$ is literal below its
endpoint, by its positive affine correction. Conversely a literal path
has distinct positive odd values. Its suffix logarithmic correction is at
most

$$
G_a(k)=\sum_{j=0}^{k-1}\log_2\left(1+\frac1{a(2j+1)}\right)
=O(\log(k+1)).
$$

Thus every literal suffix satisfies $P(v)>-G_a(k(v))$. This outer
language is essential. For example, the complete native $3x+1$ path

```text
342,171,257,386,193,290,145,218,109,164,82,41,62,31,47,71,
107,161,242,121,182,91,137,206,103,155,233,350,175,263,395
```

is strictly below 395 until its last value, but its 27-step suffix from
386 has 17 odd steps and $3^{17}<2^{27}$. Literal and pure finite
minima therefore cannot simply be identified.

For $c=-1$, every literal path is in $\mathcal L_0$. For $a=3$ an
inner guard can use

$$
G'_3(k)=\sum_{j=1}^k-\log_2\left(1-\frac1{3(2j+1)}\right),
\qquad P(v)>G'_3(k(v)),
$$

provided the endpoint does not itself lie on a cycle. Its native
predecessor path is then distinct, and excludes the fixed point 1, so
the distinct odd inputs are at least $3,5,\ldots,2k+1$. The correction
bound gives strict growth on each suffix. Without the cycle hypothesis
this inner inclusion is false: $y=1,w=1$ has
$\log_2(3/2)>\log_2(9/8)$, but its native path is $1\to1$.
An endpoint which merely eventually reaches a cycle is not excluded by
the hypothesis. The finite language evidence keeps cycle endpoints in
the native census and checks strict-record membership separately.

## Exact dynamic programming and its limit

For any of these guards depending on suffix length $m$ and odd count $k$,
let $N_m(k)$ count reverse-built words passing every prefix guard. Start
with $N_0(0)=1$ and use

$$
N_{m+1}(k)=\mathbf1_{\mathrm{guard}(m+1,k)}
\bigl(N_m(k)+N_m(k-1)\bigr).
$$

All guard comparisons can be made by integers or rational products, without
floating-point logarithmic decisions. The weighted count is
$Z_m=\sum_k N_m(k)a^{-k}$. For the pure language put
$\gamma=1/L$ and let $H$ denote binary entropy. Then

$$
\log_2 Z_m=-\bigl(1-H(\gamma)\bigr)m+O(\log m).
$$

For the upper bound, allow every word with $k\ge\lceil\gamma m\rceil$.
The exponent $H(p)-pL$ is decreasing on $p\ge\gamma$, since
$\gamma>1/(a+1)$, and its boundary value is $H(\gamma)-1$.
For the lower bound, take $k=\lceil\gamma m\rceil$. Every such
word has positive total drift. Rotating its reversed walk at its minimum
gives strictly positive prefixes; distinct partial sums follow from
irrationality of $L$. Each resulting word has at most $m$ preimages.
Hence at least $\binom mk/m$ of these words are suffix-positive.
The elementary binomial entropy estimates give the same exponent.

The rate is positive for both $a=3$ and $a=5$; it is a generic backward
estimate. It proves neither a particular polynomial prefactor nor a
dimension assertion about a residue image. For a finite suffix language,
the exact elementary bound on represented endpoints is only

$$
\#\{1\le y\le Y:\ y\text{ admits a word in }\mathcal L_m\}
\le Y Z_m+\#\mathcal L_m.
$$

The additive remainder cannot be dropped when $Y Z_m<1$. A least-residue
bound or an appropriate estimate in short intervals is a separate open
arithmetic input. The
[[research/record_depth_duality/evidence/_index|finite evidence]]
compares the residue census with literal inverse trees, and computes these
dynamic programs exactly through depth 200; it does not supply that input.
