---
name: theory/g2_divergence/L14058_sharp_scores_before_descent
desc: |
  The ceiling word uniquely maximizes a discounted sum of reciprocal
  multipliers before descent. With distinct inputs and a large start
  the same bound holds without discount.
tags: []
sources: []
id: L14058
statement: |
  Use the positive shortcut T. For n>1 let x_i=T^i n, J_i count
  odd departures before i, c_i=ceil(i log_3 2), Z_K(z) sum
  (2z)^i/3^J_i over 0<=i<=K, and C_K(z) use c_i in place of J_i.
  Assume x_i>=n through K. At z=7/8, Z_K(z)<=C_K(z) and
  C-Z_K(z)>z^(2 ceil(log_2 n)+5)/9 for C=lim C_K(7/8).
  For all sufficiently large n, Z_K(z)<=C_K(z) uniformly for
  0<z<=1-18/n. For such n and either K<=n/500 or distinct
  x_0,...,x_(K-1), the comparison holds at z=1 with saving
  at least .004 K if K>=n^.068. In each comparison with C_K
  equality holds exactly for J_i=c_i through K, realized at each
  fixed K by arbitrarily large starts.
  For K>=n^.068 and large n the mean of n/x_i is at most
  2/(3 ln 3)-.00512 even with repeats. The supremum C satisfies
  floor(10^18 C)=5280185747725301688. With L13505(b) the mean
  bound improves to c=2/(3 ln 3)-.0185 for K>=n^.192, and
  the comparison holds for 0<z<=1-5/n for all K. For a cycle
  with sufficiently large minimum n, shortcut period P and J
  odd departures, n(ln 2-(J/P)ln 3)<c/4. Full convergence is
  equivalent to every n>1 reaching Z_K(7/8)>=C at some finite K,
  also with threshold 5.281 or strict crossing of C_K(7/8).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L328, L6003, L13505]
created: 2026-12-17T14:15:11Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14058_sharp_scores_before_descent

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14058_sharp_scores_before_descent/_proof|_proof]]: Force an early deviation by comparing repeated parity blocks.
Count blocks with few deviations to obtain a linear saving.

***

## The maximum before descent

Use $T(2v)=v$, $T(2v+1)=3v+2$ on the positive integers. For $n>1$
put $x_i=T^i n$, $J_i=\#\{0\le s<i:x_s\text{ odd}\}$,
$\alpha=\log_3 2$ and $c_i=\lceil i\alpha\rceil$. Write
$$
 a_i=2^i3^{-J_i},\qquad b_i=2^i3^{-c_i},\qquad
 Z_K(z)=\sum_{i=0}^K z^ia_i,\qquad C_K(z)=\sum_{i=0}^K z^ib_i .
$$
The ceiling word has departure bits $c_{i+1}-c_i$ for $0\le i<K$.
Assume $x_i\ge n$ for $0\le i\le K$.

At $z=7/8$, with $C=\lim_{K\to\infty}C_K(7/8)$,
$$
 Z_K(z)\le C_K(z),\qquad
 C-Z_K(z)>\frac{z^{2\lceil\log_2 n\rceil+5}}9 .              \tag{1}
$$
The supremum over all starts and finite horizons before descent
is $C$, with $\lfloor10^{18}C\rfloor=5280185747725301688$.

For all sufficiently large $n$ the following bounds hold uniformly.
If $K\le n/500$ or the inputs $x_0,\dots,x_{K-1}$ are distinct, then
$$
 C_K(1)-Z_K(1)\ge
 \begin{cases}
  0 & K<n^{.068},\\
  .004K & K\ge n^{.068}.
 \end{cases}                                                 \tag{2}
$$
Even with repeated states the mean of $n/x_i$ over $0\le i\le K$
is at most $2/(3\ln3)-.00512$ for $K\ge n^{.068}$.
For arbitrary $K$, allowing repeated states,
$$
 Z_K(z)\le C_K(z)\qquad(0<z\le1-18/n).                    \tag{3}
$$
In each comparison $Z_K(z)\le C_K(z)$ equality holds exactly for
the ceiling word. For every fixed $K$ arbitrarily large starts
realize that word without descent.

## A stronger estimate from the period bound

The preceding comparisons use only L328 and L6003. For sufficiently
large $n$, put $c_*=2/(3\ln3)-.0185$. If $K\ge n^{.192}$ and the
inputs are distinct, the mean of $n/x_i$ is at most $c_*$.
With the period bound of L13505(b) this also holds with repetitions,
and (3) extends to $0<z\le1-5/n$ at every duration with the same
equality condition. In particular, for a cycle of sufficiently large
minimum $n$, shortcut period $P$ and $J$ odd departures,
$$
 n\big(\ln2-(J/P)\ln3\big)<c_*/4 .
$$

## Crossing the bound

Full convergence is equivalent to the following condition on
unrestricted trajectories. For every $n>1$ some finite $K$ gives
$Z_K(7/8)\ge C$. Either $Z_K(7/8)\ge5.281$ or $Z_K(7/8)>C_K(7/8)$
can replace the test. The strict sign matters for the finite sum.
The proof leaves the universal crossing open.

The ceiling counts already describe the lower boundary for words
with no coefficient dip in L47. The bounds here allow a coefficient
dip while the actual states stay at or above the start. On a
hypothetical additional cycle read from its minimum, the reciprocal
multiplier grows geometrically over laps. Thus the unrestricted
undiscounted comparison would fail on sufficiently many such laps.

## Roadmap

The ceiling word gives the threshold. Crossing it for every
positive start greater than one remains open.
