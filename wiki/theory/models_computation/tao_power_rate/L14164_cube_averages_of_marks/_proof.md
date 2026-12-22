---
name: theory/models_computation/tao_power_rate/L14164_cube_averages_of_marks/_proof
desc: |
  Use the last tie of two independent counts to control the
  variance added by a leading digit. Transfer this bound to
  Fourier bands. A nonzero cube term needs four frequencies
  comparable to its largest one.
tags: []
sources: []
created: 2026-12-22T05:54:56Z
updated: 2026-12-22T05:54:56Z
---

# theory/models_computation/tao_power_rate/L14164_cube_averages_of_marks/_proof

***

For [[theory/models_computation/tao_power_rate/L14164_cube_averages_of_marks/_index|the cube average in L14164]]
we use the leading-digit argument of
`paper/parts/p02_two_starts/erased_digits.tex` and the two
Fourier estimates of `paper/parts/p02_two_starts/uniformity.tex`.
We give the argument on both the finite grid and the circle,
so it also applies to real dilations of the mark.

## 1. The variance added by one digit

Let $f$ be any fixed mark. Extend it by zero on nonpositive
integers before putting $g=f-d(f)$. The means of $f$ and
$f^2$ exist by `landing_law` (d) in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`,
which gives a natural mean for every bounded real function
invariant under $T$ off a finite set. Both functions qualify
with the same exceptional set. Write $V=d(f^2)-d(f)^2$.
Replacing $2^n$ by zero in the uniform sample through $2^n$
costs $O_f(2^{-n})$ in either moment.

Write $V_n(j)$ for the variance of the $2^j$ equally weighted
means of $f$ on successive blocks of $2^{n-j}$ integers in
$[0,2^n)$. Put $\theta=\log_2 3$ and $\gamma=1-\theta/2$.
Here is the particular comparison we use from
`lem_erased_last_tie` (1) in `erased_digits.tex`.
For $j/n\to u\in(0,1)$ take $m$ even with
$n-\gamma m\sim n^{0.98}$ and $t$ a nearest even integer to
$(n-j-n^{0.65})/\gamma$. Let $D(v)$ be the difference of
the counts of ones through $v$ in two independent sequences
of independent fair bits. Then
$$
 V_n(n)-V_n(j)
   =V\Pr\{D(v)\ne0\ \text{for all integers }t\le v\le m\}+o(1).
$$
The left side is half the mean squared difference of the
values of $f$ at two points sampled independently in one
uniform block. The comparison uses `tracks_two_sample_coupling` (1) in
`paper/parts/p02_two_starts/several_tracks.tex` with
$n^{0.99}\le j\le(1-\eta)n$, valid eventually for any fixed
$0<\eta<1-u$. In `lem_erased_last_tie` the final increments
are averaged after truncating the tie test. This direct
comparison for leading digits is independent of the argument
for general sets of erased digits.

Since $D$ cannot skip zero, the probability on the right is
$\mathbb E[\operatorname{sgn}D(t)\operatorname{sgn}D(m)]$,
taking $\operatorname{sgn}0=0$. Reflection after the first
tie cancels the contribution from paths with a tie. Now
$t/m\to1-u$. Applying the central limit theorem to the two
independent portions, $(D(t),D(m))/\sqrt{m/2}$ converges to
$$
 \bigl(\sqrt{1-u}\,Z,\ \sqrt{1-u}\,Z+\sqrt u\,Z'\bigr)
$$
for independent standard normals $Z,Z'$. Each coordinate
misses zero almost surely. The two linear forms have normals
at angle $\arccos\sqrt{1-u}$, so rotational symmetry gives
probability $\arccos\sqrt{1-u}/\pi$ of opposite signs.
Subtracting the loss from $V_n(n)\to V$ gives
$$
 V_n(j)\longrightarrow V\,\frac2\pi\arcsin\sqrt u .
$$
The variances increase weakly by refinement, from zero to
$V_n(n)$. Comparison with fixed interior proportions therefore
gives the limits at $u=0,1$ too. Taking subsequences on which
$j/n$ converges proves uniform convergence to this profile
at $j/n$. This is `thm_arcsine_leading_digits` at integral
heights, including $V=0$.

Divide $f$ by a fixed positive constant if needed so that
$|g|\le1$. Put $M=2^n$. On the circle $\mathbb R/\mathbb Z$
or its grid $M^{-1}\mathbb Z/\mathbb Z$, with probability
Haar measure and representatives in $[0,1)$, set
$$
 A(v)=g(\lfloor Mv\rfloor),\qquad
 D_0=P_0 A,\qquad D_i=P_i A-P_{i-1}A\quad(1\le i\le n),
$$
where $P_i$ averages on dyadic cells of length $2^{-i}$.
The $D_i$ are orthogonal. For $E_i=\|D_i\|_2^2$ we have
$$
 E_0=o(1),\qquad E_i=V_n(i)-V_n(i-1)\quad(i>0),
 \qquad \sum_i E_i=\|A\|_2^2\le1 .
$$
Indeed centering subtracts the same constant in every cell,
including at the zero input. Uniform convergence to a continuous
profile gives $\max_i E_i=o(1)$, hence $B_n=\sum_iE_i^2=o(1)$.

## 2. Cutting to an interval

Let $Q_j$ project onto $2^j\le |k|<2^{j+1}$, adding zero to
band $j=0$. On the grid use $-M/2\le k<M/2$, with last band
$n-1$. For any interval $J\subset[0,1)$ we show
$$
 \|Q_j(1_J D_i)\|_2\ll 2^{-|i-j|/2}\sqrt{E_i}.
$$
This is the estimate in `cube_cells`. For $i=j$ use contraction.
If $i<j$, translation by $t=2^{-j-2}$ detects every frequency
in the band since $|e^{2\pi i kt}-1|$ is bounded below. On
the grid take $t=1/M$ in its last band. The squared norm of
the change in $D_i$ is at most $4t2^i E_i$, by summing the
squared jumps over boundaries, including zero. The change
in the cutoff affects measure at most $2t$ and
$\|D_i\|_\infty\le 2^{i/2}\sqrt{E_i}$. Apply Parseval.

If $i>j$, at most two parent cells of length $l=2^{1-i}$
are cut. Their contribution has first norm at most
$(2l E_i)^{1/2}$. Bounding each of $O(2^j)$ Fourier
coefficients by this gives the required estimate there.
On whole parents $D_i$ has mean zero. Against a test $\psi$
in the band with $\|\psi\|_2=1$, subtract $P_{i-1}\psi$.
By Jensen's inequality and Parseval,
$$
 \|\psi-P_{i-1}\psi\|_2^2
 \le l^{-1}\int_{|t|\le l}\|\psi(\cdot+t)-\psi\|_2^2\,dt
 \ll 2^{2j}l^2 ,
$$
with mass $1/M$ per grid displacement in the discrete case.
Cauchy–Schwarz and duality give the bound on whole parents.
Summing over $i$ and taking the $\ell^4$ triangle inequality
over the offsets $i-j$ yields
$$
 \sum_j\|Q_j(1_J A)\|_2^4\ll B_n
$$
since $\sum_{r\in\mathbb Z}2^{-|r|/2}<\infty$.

## 3. Four comparable frequencies

For a bounded measurable real function $u$ write
$$
 C_s(u)=\|u\|_{U^s(G)}^{2^s}
    =\int_{G^{s+1}}\prod_{\omega\in\{0,1\}^s}
                  u(x+\omega\cdot h)\,dx\,dh .
$$
We also use this notation on $\mathbb Z$ with counting measure
and on $\mathbb R$ with Lebesgue measure for bounded functions
of compact support. Integrating the last step gives a square,
so $C_s(u)\ge0$. On either compact group above we claim, for
$|u|\le1$ and $s\ge2$, that
$$
 C_s(u)\ll_s\sum_j\|Q_j u\|_2^4 .
$$

As in `cube_four_frequencies` let $S_j$ have multiplier
$$
 2(1-|k|/2^{j+1})_+-(1-|k|/2^j)_+ ,
$$
except that $S_{n-1}$ is the identity on the grid. These
multipliers equal one through $|k|=2^j$ and vanish at
$|k|\ge2^{j+1}$. Each triangular multiplier of width $m$
is convolution with the nonnegative kernel
$m^{-1}|\sum_{r=0}^{m-1}e^{2\pi i r x}|^2$ of mass one.
On the grid $m\le M/2$ so its frequencies are distinct
modulo $M$. Hence $\|S_j u\|_\infty\le3$.

Take $q=s+3$. For $j\ge q$ telescope the difference between
the cubes of $S_j u$ and $S_{j-1}u$ one vertex at a time.
At the changed vertex use $(S_j-S_{j-1})u$. Split each other
factor into $S_{j-q}u$ and its remainder. Call the change
and the chosen remainders upper factors.

If there are at most three upper factors, reflect coordinates
to put the changed vertex at zero. This adds the corresponding
increments to the base and negates those increments, preserving
measure. Choose at most two coordinate indices in a set $R$
meeting the support of each other upper vertex exactly once.
For two supports use a common index if possible and otherwise
one in each. For one use any of its indices, and for none
take $R$ empty. Integration requires the frequencies to satisfy
$$
 \sum_\omega k_\omega=0,\qquad
 \sum_\omega\omega_i k_\omega=0\quad(1\le i\le s)
$$
in the dual group. Subtracting the equations for $i\in R$
from the first eliminates the other upper frequencies. The
coefficients left have absolute value at most one. But
$|k_0|>2^{j-1}$ and the lower frequencies together have total
absolute value at most $2^s2^{j-q+1}=2^{j-2}$. This is
impossible even modulo $M$ since $k_0$ represents its class
with least absolute value.

In each surviving term keep four upper factors and bound
the rest by constants. Apply Cauchy–Schwarz to two pairs.
Each pair of distinct vertices has product Haar law, by
varying the base and an increment on which they differ.
This bounds the integral by a constant times the product
of four second norms. The upper factors have bounded
multipliers on bands $j-q$ through $j$ and vanish elsewhere.
Thus
$$
 |C_s(S_j u)-C_s(S_{j-1}u)|
        \ll_s \sum_{r=j-q}^j\|Q_r u\|_2^4 .
$$
For the initial cube through level $q-1$, or the last
grid level if earlier, use any four vertices with all the
bands so far. Each band occurs a bounded number of times.
On the circle $S_j u\to u$ in second norm by Parseval,
and the uniform supremum bound gives convergence of the
cube integrals by telescoping. This proves the claim.

## 4. Lifting the cubes

Sections 2 and 3 give $C_s(1_J A)\ll_s B_n$ uniformly in
$J$. If $(s+1)|J|<1$, fix the representatives of the base
and its $s$ neighbors in $J$. Their differences from the
base give unique signed increments. Every lifted vertex
lies within $s|J|$ of the base, so it cannot lie in a
different integer translate of $J$.

Replace $N$ by its floor and choose the least power $M=2^n$
greater than $8(s+1)N$. On the grid take $J=[1/M,N/M]$.
Multiplying the cube integral by $M^{s+1}$ now gives exactly
the sum of products over the admissible integer tuples.
There are at most $N^{s+1}$ choices of the base and neighbors,
and $1\le x\le N/2$, $0\le h_i\le N/(2s)$ give
$\gg_s N^{s+1}$ admissible tuples for $N\ge2$. Their full
average is therefore $O_s(B_n)=o(1)$ for the scaled $g$.
Undoing the constant scaling and taking $d(f)=0$ proves
the statement.

For later use, the circle gives the real interval estimate
of `cube_uniformity`. For fixed $K\ge1$ and real $Y\to\infty$,
$$
 \sup_{D\subseteq[0,K]\ \mathrm{interval}}
 \|1_D(v)g(\lfloor Yv\rfloor)\|_{U^s(\mathbb R)}^{2^s}
       \longrightarrow0 .
$$
Indeed take the least power $M=2^n>4(s+1)(K+1)Y$ and
$J=(Y/M)D$. The same lift applies. Scaling the base and
all increments by $M/Y$ gives the displayed integral with
factor $(M/Y)^{s+1}=O_{s,K}(1)$ times the circle integral.
The bound is uniform in $D$ and still tends to zero on
undoing the scaling of the mark.
