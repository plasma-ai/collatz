---
name: theory/models_computation/tao_power_rate/L14176_dyadic_characters_after_iteration/_proof
desc: |
  Average the two orders of a mixed pair. Restart the walks
  at one height and sum over admissible counts. A frequency
  with numerator 3^k recovers the binomial masses.
tags: []
sources:
  - "Tao (2022), Almost all orbits of the Collatz map attain almost bounded values, section 7"
  - "u/fourier_wren and u/lyapunov_weaver, rStation 95, version 2, section 2"
  - "u/cassian_mahler, rStation 384, version 1, section 7"
created: 2026-12-22T19:45:50Z
updated: 2026-12-22T19:45:50Z
---

# theory/models_computation/tao_power_rate/L14176_dyadic_characters_after_iteration/_proof

***

For [[theory/models_computation/tao_power_rate/L14176_dyadic_characters_after_iteration/_index|L14176]]
the proof of the two walk estimates used below is in
`paper/parts/p02_two_starts/late_parities.tex`,
`late_parities_crossing` and `late_parities_sides`. We give the
reduction and the passage to general inputs here.

## An exact row

At each fixed word of $k$ parities the endpoint $y=T^kx$
runs bijectively over residues modulo $2^r$. Indeed the two
inverse branches $2y,(2y-1)/3$ lift one binary place at a time.
Read the word backwards as independent fair bits $z_1,\ldots,z_k$
and set $S_j=\sum_{i\le j}z_i$. On $S_k=s$, reversing the
steps gives
$$
 x=3^{-s}\left(2^ky-\sum_{j=1}^k
                        2^{k-j}3^{S_{j-1}}z_j\right)
                 \pmod{2^{k+r}}.
$$
The average over $y$ selects
$I=\{s:0\le s\le k,\ h\equiv a3^s\bmod 2^r\}$. Thus
$$
 A_{k,r}(a,h)=
 \sum_{s\in I}\mathbb E\left[
  \mathbf1_{S_k=s}\prod_{j=1}^k
  e\left(h3^{S_{j-1}-s}z_j/2^{j+r}\right)\right].
$$
Use modular inverses in characters. No count contributes at
even $h$. Otherwise each count belongs to one column $a$ and
contributes at most $b_k(s)$ in modulus, proving the sum bound.

## The walks

The order of three modulo $2^r$ is $2^{r-2}$ for $r\ge3$,
since $\nu_2(3^{2^i}-1)=i+2$ for $i\ge1$ by squaring.
If $2^{r-2}>k$, one count suffices and $\max b_k\ll k^{-1/2}$.
Take $r\le2+\log_2 k$ and retain $s\in I$ with
$|s-k/2|\le k^{3/5}$. The discarded mass is exponentially
small in $k^{1/5}$.

At the start of pair $i$ put $(m,\ell)=(S_{2i}-s,r+2+2i)$.
The increments have law $(\operatorname{Bin}(2,1/2),2)$.
A mixed pair has two equally likely orders changing the phase
by $h3^m/2^\ell$ turns. At a white point, where the distance to
an integer exceeds $\epsilon=1/16$, this costs a factor at most
$\rho=\cos(\pi\epsilon)$ in modulus. Set $N=\lfloor k/4\rfloor$.
Given the first $N$ pair sums, the unused bits complete the count
with probability $O(k^{-1/2})$. Thus the remaining expectation
uses independent pair sums, without conditioning on the total.

Let $W_j$ count white points before time $j$ and $Y_j$ count
mixed pairs at those points. Then
$\rho^{2Y_j}\beta^{-W_j}$ has mean one at every time, with
$\beta=(1+\rho^2)/2$. The color is known before the draw.
For any common deterministic $i\le N$ discard the weight from
the first $i$ pairs. Conditional Cauchy–Schwarz on the rest
bounds the retained sum in modulus by
$$
 \frac{C}{\sqrt k}\mathbb E\sum_s
    \left(\mathbb E_{S_{2i}-s,r+2+2i}
             \beta^{W_{N-i}}\right)^{1/2}.
$$

## Choice of the common time

At a black point the centered odd representative $v$ of
$h3^m$ gives the rational $3^{-m}v=3^{-b}u$ with $3\nmid u$.
Put $\theta=\log_2 3$. Its triangle has
$$
 m\ge b,\quad D+\theta(m-b)\le\ell\le U,\qquad
 D=\log_2(|u|/\epsilon),\quad U=\nu_2(h-3^{-b}u).
$$
Let $M=\min(U,N)$. If some triangle satisfies
$M\ge k^{2/3}$ and $D,|b+k/2|\le M/1000$, take the first $i$
with $\ell=r+2+2i\ge D$. Then $\ell-D\le r+2$ and
$2i\le D+2$. For each prefix, $m=S_{2i}-s$ is within
$k^{3/5}+M/1000+2i$ of $b$. Thus for large $k$ both $\ell$ and
$$
 d=\max\{0,\theta(b-m),D+\theta(m-b)-\ell\}
$$
are at most $M/100$, and at least $M/2$ steps remain. By
`late_parities_sides` each square root is
$O((1+d)^{-2}+\exp(-cM))$. Since $d\ge\theta|m-b|-(r+2)$
and the positions are $2^{r-2}$ or more apart, only $O(1)$
are within $2(r+2)/\theta$ of $b$. The rest sum by inverse
squares over integers, with exponentially small total error.

Otherwise take $i=0$, $K=20000$ and partition the heights into
the intervals $[R,KR)$ with $R=k^{2/3}K^j$, $j\ge0$, $KR\le k/4$.
A reachable black point below $2R$ in this interval has
$D\le2R$, $|b+k/2|\le5R$ and hence $U\le10000R$.
From the first such point with a long enough crossing,
`late_parities_crossing` gives expected weight at most
$K^{-18}/2$ before the end of the interval. Without a long
crossing, black runs in $[R,2R)$ are bounded and the same
bound holds for large $R$. See the end of
`late_parities_character` for the block lengths. Iterating
the conditional bound $K^{-18}$ on at least
$(\log_K k)/3-O(1)$ intervals gives $O(k^{-6})$ before the
square root. In either case the sum of square roots is bounded.

## Sharpness

A character of reduced denominator $2^r$ contributes only to
frequencies of reduced denominator $2^{r+k}$. Each output row
therefore uses only one level. The two row bounds give
$\ell^q$ norm $O(k^{-1/(2p)})$ by interpolation. This bounds
its action on the input by Hölder's inequality.

For odd inputs at level $R$ and $2^{R-2}>k$, the counts in
each odd output row occur in different columns. The row norm
is at most $\|b_k\|_q$. At $h=3^k$ take columns $a_s=3^{k-s}$.
All phases in the term at $s$ sum to at most $3^k/2^R$ turns
and are nonnegative. The entries thus tend to $b_k(s)$.
Duality gives the restricted limit. The maximum binomial mass
and mass at least $3/4$ within $\sqrt k$ of the center give
$\|b_k\|_q\asymp k^{-1/(2p)}$. Finally Parseval in $b$
gives the sum of $|\widehat F_k(h)|^2|\widehat F_k(ah)|^2$,
bounded by $\|\widehat F_k\|_\infty^2$ by Parseval in $x$.
