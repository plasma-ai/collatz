---
name: theory/g2_divergence/L14537_errors_of_means_of_visiting_orbits/_proof
desc: |
  Smooth the prescribed errors by geometric weights. Two
  partitions specify how much to multiply and divide at each
  pair of steps. Realize each finite prefix by an orbit that
  halves to one.
tags: []
sources: []
created: 2026-12-24T05:57:51Z
updated: 2026-12-24T05:57:51Z
---

# theory/g2_divergence/L14537_errors_of_means_of_visiting_orbits/_proof

***

For [[theory/g2_divergence/L14537_errors_of_means_of_visiting_orbits/_index|L14537]]
we use the two partitions of
[[theory/g2_divergence/L14534_tracking_by_fixed_populations/_proof|L14534, proof §§2–4]]
with a different choice of lengths. That result excludes
$\sum_t|E_t|<\infty$ because every atom would have to agree
with the escaping target at equal dates. This proves necessity.

## Slope units

Suppose $\sum_s h_s=\infty$. Put $e_t=z_t\bmod2$,
$K_t=3^{\sum_{r<t} e_r}2^{-t}$ and $c(t)=z_t/K_t$. Then

$$
 c(t+1)-c(t)=e_t/(3K_t),\qquad
 c(t)=z\prod_{r<t:e_r=1}(1+1/(3z_r)).
$$

By [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]],
$\sum_t1/z_t<\infty$. Hence $z\le c(t)\ll_z1$ and
$\sum_t1/K_t<\infty$. There are infinitely many selected
dates, since no positive state halves forever and an odd run
of length $a$ from $y$ requires $2^a\mid y+1$.

Skip finitely many dates $t_s$ and reindex them together
with $h_s$. This changes the required error by a summable
sequence. Put $c_0=c(t_1)$ and, for $s\ge1$,

$$
 c_s=c(t_{s+1}),\qquad \delta_s=c_s-c_{s-1},
 \qquad u_s=c_{s-1}h_s .
$$

The sequence $u$ is bounded, tends to zero, has finite variation
and has divergent sum. We need a sum of terms in units of $K_t$
whose value at $t_s$ is $c_{s-1}+u_s$ up to summable errors.

## Choice of the two masses

Set $B_0=0$ and

$$
 B_s=\sum_{r\ge1}2^{-|s-r|}(u_r/2+4\delta_r),\qquad
 A_s=B_s+3\delta_s/2 \qquad(s\ge1).
$$

The sequence $\delta$ is summable. Extend $u$ by zero to
indices below one. Telescoping gives

$$
 \sum_{s\in\mathbb Z}|u_{s+j}-u_s|
 \le |j|\sum_{s\in\mathbb Z}|u_{s+1}-u_s|.
$$

Multiply by $2^{-|j|}$ and sum over $j$. The weights sum to
three with finite first absolute moment. Thus $B_s-3u_s/2$
and $2A_s/3-u_s$ are absolutely summable. In particular
$\sum B_s=\infty$. For $s\ge1$,

$$
 B_s/2\le B_{s+1}\le2B_s,\qquad B_s\ge2\delta_{s+1}.
$$

Taking $t_1$ late makes all $u_s$ and $\delta_s$ small enough
that $A_s/3+B_s<c_0$ for all $s$.

Partition the positive half-line twice using consecutive
intervals of lengths

$$
 R_0=c_0-A_1/3,\quad R_i=A_i-A_{i+1}/3\ (i\ge1),\quad
 b_j=B_j-B_{j-1}/3\ (j\ge1).
$$

For $s\ge1$ we have $b_s\ge B_s/3$ and
$R_s\ge B_s/3-\delta_{s+1}/2\ge B_s/12$. The two series
of positive lengths diverge. Column $s$ ends before row $s$
begins since

$$
 \sum_{i=0}^{s-1}R_i-\sum_{j=1}^s b_j=c_{s-1}-A_s/3-B_s>0 .
$$

## Choosing the orbits

For an intersection of length $m_{ij}>0$ of row $i$ with
column $j$, necessarily $i<j$. Start a term at $3^{-i}m_{ij}$
and follow the target slopes without the additive increments.
In units of $K_t$, triple the term on the step into $t_s$
for $s\le i$ and divide it by three on the step out of $t_s$
for $s\ge j$. These are legal slope choices since the two
target slopes are $1/2,3/2$. At other steps the normalized
term stays fixed. Their sum $U_t$ starts at
$\sum_i R_i3^{-i}=c_0$. The masses about to triple and to
divide are, by telescoping,

$$
 \sum_{i\ge s}R_i3^{s-1-i}=A_s/3,\qquad
 \sum_{j\le s}b_j3^{j-s}=B_s .
$$

Thus $U_{t_s}=c_{s-1}+2A_s/3$ and the net change is
$2(A_s-B_s)/3=\delta_s$. At $t_s<t<t_{s+1}$ the sum equals
$c_s$. There the remaining odd steps before $t_{s+1}$ form
an initial run, possibly empty, giving

$$
 0\le c_s-c(t)\le\frac1{3K_t}\sum_{a\ge0}(2/3)^a=\frac1{K_t}.
$$

It follows that $\sum_t|U_t-c(t)(1+g_t)|<\infty$.

The replacement in L14534, proof §4, applies term by term.
Each term eventually decreases by a factor of three at each
selected date. The gaps are $O((\log_2 3)^s)$ by the odd-run
bound there, so each term is summable in time. For term $k$
of initial mass $w_k$ cut its word at a date with subsequent
sum at most $2^{-k}$. Realize the prefix by an arbitrarily
large start $x_k$ followed by halvings to one. With probability
$w_k/x_k$ its contribution differs from the term in units
of $K_t$ up to the cut by at most $2^{-k}$ in absolute sum,
and at the cut is at most twice the term, by taking $x_k$
large. Halving is the least slope, so the actual contribution after
the cut through arrival costs at most $2\cdot2^{-k}$. The whole
model tail, including dates after arrival, costs at most $2^{-k}$
more. We may
take all these weights at most $2^{-k-1}$, $k\ge1$. Assign
the remaining weight to one. The contributions after arrival
are at most $2/K_t$ together. The mean at time zero is bounded
by $1+\sum_k w_k=1+c_0$. These estimates give

$$
 \sum_t|\mathbb E[T^tX]/K_t-U_t|<\infty .
$$

Dividing the comparison with $c(t)(1+g_t)$ by $c(t)\ge z$
gives the result.
