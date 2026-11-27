---
name: theory/g1_tower/coherent_carry/L12612_actual_word_phase/_proof
desc: Finite quadratic lookahead, marginal-contact bounds, and full changing-endpoint accounting on an actual integer orbit.
tags: []
sources: []
created: 2026-10-29T19:37:44Z
updated: 2026-10-29T19:37:44Z
---

# theory/g1_tower/coherent_carry/L12612_actual_word_phase/_proof

***

## Finiteness and the original-height bound

If $x<2^b$ is an integer, then $x+1\le2^b$. An odd step multiplies
$x+1$ by $3/2<2^{2/3}$; an even step decreases it. At an odd letter
with $s$ preceding odd letters its depth is therefore at most
$b+2s/3$. For a prefix with $s$ odd letters,

$$
D_x(n)\le bs+\frac{s(s-1)}3,\qquad
D_x(n)-2n-s^2\le s(b-7/3)-\frac23s^2.
$$

The last quadratic has maximum at most
$\frac38\max(b-7/3,0)^2$. Horizon zero has value zero, and every even
letter reduces the objective by two. All horizons with $s\ge2b$ have
negative objective. It is thus enough to follow the actual orbit through
$2b$ odd letters and retain the earliest maximum. Every intervening
halving run is finite on positive integers, so this evaluation terminates
without assuming eventual arrival at 1.

## Marginal contacts and the clock cutoff

Let a nonzero earliest maximizing horizon be $\ell$, with $q$ odd
letters. It ends just after an odd letter. Let $h$ be the depth at that
last letter and let $a$ count the even letters since the preceding odd
letter, or since the beginning if $q=1$. Comparison with the horizon
immediately after the preceding odd letter, or with zero, gives

$$
h-2(a+1)-\bigl(q^2-(q-1)^2\bigr)\ge0,
\qquad h\ge2q+2a+1.
$$

For positive even $z\ge2$,
$(Tz+1)/(z+1)\le2/3<2^{-1/2}$. Before the last odd letter there are
$q-1$ odd letters and $\ell-q$ even letters, so

$$
h\le b+\frac23(q-1)-\frac12(\ell-q).
$$

Combining the two inequalities yields
$5q+3\ell+12a+10\le6b$. Since $q\ge1$, this implies
$\ell\le2b-5$. The weaker $2b$-odd-letter evaluation above is an
independent stopping rule against which this clock cutoff can be tested.

## Exact step prices

Choose the earliest maximizing continuation of $Tx$ and write its
horizon, odd count and depth sum as $n,s,D$. Appending the actual first
letter produces an admissible continuation from $x$. Consequently

$$
\sigma=d(x)+D-2(n+1)-(s+w(x))^2-W(x)\le0.
$$

Subtract $W(Tx)=D-2n-s^2$ from this definition. For odd $x$, putting
$q=s+1$ gives

$$
W(Tx)-W(x)=2-d(x)+(2q-1)+\sigma.
$$

For even $x$, $d(x)=w(x)=0$, giving $W(Tx)-W(x)=2+\sigma$.
Every nonempty continuation from even $x$ is its first even step followed
by a continuation from $Tx$, with exactly two units of lost objective.
Thus $W(x)=\max(0,W(Tx)-2)$, including the horizon-zero boundary.

## Monotone endpoints and their remaining price

On one orbit set $A(t)=D_x(t)-2t$ and let $P_n\ge n$ be the absolute
earliest maximizing endpoint for $W(x_n)$. Then, with
$Q_n=S_x(P_n)-S_x(n)$,

$$
W(x_n)=A(P_n)-A(n)-Q_n^2.
$$

To compare endpoints, maximize $A(t)-(S_x(t)-S_x(n))^2$ over $t\ge n$.
If $P_n=n$, monotonicity is immediate. Otherwise $P_n$ stays feasible
at $n+1$. At an even step the score does not change. At an odd step its
increment is $2(S_x(t)-S_x(n))-1$, nondecreasing in $t$. An endpoint
earlier than the old earliest maximum had strictly smaller old score,
and cannot overtake it under this nondecreasing increment. Therefore
$P_{n+1}\ge P_n$, including ties.

Subtracting the two endpoint representations gives

$$
W(x_N)-W(x)+A(N)=A(P_N)-A(P_0)+Q_0^2-Q_N^2.
$$

This exact identity retains the cost of refreshing the endpoint. The
initial maximum only bounds its right side by
$S_x(N)^2+2S_x(N)Q_N$, a growing quantity. No uniform payment from the
initial height follows from the identity alone.
