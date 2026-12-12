---
name: theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_proof
desc: |
  Sum the square roots of the allowed fractions. A
  comparison starting partway along each segment controls
  the accumulated error.
tags: []
sources: []
created: 2026-12-12T20:03:11Z
updated: 2026-12-12T20:03:11Z
---

# theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_proof

[[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_index|..]]

***

We prove convergence here and the converse in
[[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/oscillation|Full oscillation]].
All logarithms are binary. Put $\theta=\log 3$ and
$\gamma=1-\theta/2$. Write $X_v$ for a uniform positive
integer through $2^v$ and $J_r$ for the number of odd
departures in $r$ steps. Let $A$ be the defect set and
$\delta_a=m_a/2^a$.

## 1. Occupation during a segment

For $2\le r_0\le v/2$ and any $L>0$ we claim
$$
 \sum_{r=r_0}^{\lfloor v/2\rfloor}\Pr(T^r X_v\in A)
   \ll_L r_0^{-L}+\sum_{v/4\le a\le2v}\sqrt{\delta_a}.
                                                               \tag{1}
$$
We give the details since summing a separate bound for
each time would lose a factor in the criterion.

Use the reverse gaps $g_i$ with independent probabilities
$2^{-g}$ for $g\ge1$, their sums $H_i$, and
$$
 Y_j=\sum_{i=1}^j 3^{i-1}2^{-H_i},\qquad
 R_q(t)=3^q\Pr(Y_q\equiv t\bmod3^q).
$$
Fix $r$ and a count $j$, and write $w=v-r+\theta j$.
A parity word fixes one residue modulo $2^r$. Indeed a
lift by $2^i$ preserves the first $i$ bits and changes the
state at time $i$ by an odd number. On reading the word
from the right, let $H_i$ be the positions of the ones
starting at position one. The image is
$3^j2^{-r}X_v+Y_j$, so the conditional law is uniform on
a progression of stride $3^j$ in an interval of length
$2^w$, with residue $Y_j$ modulo $3^j$. Here and below,
invert powers of two in ternary congruences.

The cost in total variation of using fair words and
dropping the translation $Y_j$ of the real interval is
$O(2^{r-v})$ in all, by counting in the progressions and
using $0\le Y_j\le3^j$. Discard counts outside $[r/4,3r/4]$
at exponentially small cost in $r$. Take
$q=\lfloor r^{1/4}\rfloor$ and assume $r$ large, since
bounded $r_0$ can be handled by adding a constant for the
first few steps. The fair word law at count $j$ is given
by the independent gaps with weight
$[H_j\le r]2^{H_j-r}$. Use
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (E2)]]
to replace the trits of $Y_j$ above precision $q$ through
precision $j$ by fresh uniform trits. The estimate keeps
$H_j$ jointly, so the weight at most one is allowed. Take
the exponent there sufficiently large for the error summed
over $j$ to be $O_L(r^{-L-2})$. The uniform mixture of
the finer progressions agrees with uniform counting on the
coarser progression up to $O(2^{r-v})$ in variation.

Remove $H_q>r^{1/3}$ with error $O_L(r^{-L-2})$ by the
exponential moment of a gap. Given the first $q$ gaps
with total $s\le r^{1/3}$, the count in the remaining
$r-s$ positions has the fair binomial law. Consequently
the joint mass at count $j$ and low residue $t$ is at most
$$
        C r^{-1/2}\exp(-c(j-r/2)^2/r)\,3^{-q}R_q(t).
$$
This uses the binomial point bound and
$|q-s/2|=O(\sqrt r)$. A site $y\le2^w$ in that class gets
at most $2\cdot3^q2^{-w}$ of this mass. For $a\ge v/4$,
$$
                    \sum_{y\in A\cap I_a} R_q(y)
                              \ll 2^a\sqrt{\delta_a}.           \tag{2}
$$
In fact $3^q\le2^a$ for large $v$. Counting complete
periods and at most one further period, the number of
sites in $I_a$ above level $t\ge2$ is $O(2^a/t^2)$ by
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779 (a)]].
Integrate the minimum of that bound and $2^a\delta_a$
and include the part below two. The true probability of
all $a<v/4$ is exponentially small in $v$ by
$T^r X_v\ge 2^{-r}X_v$. No $a>2v$ is needed.

For a fixed $a\le w$ group by $k=\lfloor w-a\rfloor$.
Each pair $r,k$ allows at most one $j$ since $\theta>1$.
Thus the coefficient of $\sqrt{\delta_a}$ after summing
is at most a constant times
$$
 \sum_{k\ge0}2^{-k}
 \sum_{r\ge1} r^{-1/2}
       \exp\!\left(-c'\frac{(v-a-k-\gamma r)^2}r\right)
       \ll 1 .
$$
For $u=v-a-k>0$ sum the Gaussian for $r$ within a factor
two of $u/\gamma$. Elsewhere the summand decays exponentially
in $r$, as it does throughout for $u\le0$. This proves (1).

## 2. Variation on short intervals of heights

Assume $\sum_a\sqrt{\delta_a}<\infty$. The probability of
a defect up to step $\lfloor v/2\rfloor$ tends to zero.
Indeed (1) handles all but the first $r_0$ steps. At each
fixed time $r$, the image lies below $2^{v+r}$ and each
site has at most $2^r$ preimages. The fraction of defects
through $2^{v+r}$ tends to zero by $\delta_a\to0$ and
geometric summation. Let $r_0$ increase after taking the
upper limit in $v$.

Let $V(v)$ denote the law of $f(X_v)$. On independent
fair bits with partial sums $S_i$, put $w_i=v-i+\theta S_i$.
For any stopping time $k\le m=\lfloor v/4\rfloor$ we
can couple the original start with the bits and a fresh
uniform start through $2^{w_k}$ conditional on the stopped
prefix, so that except at cost $O_L(v^{-L})$,
$$
             T^{k+d}X_v=T^d X_{w_k}
                  \quad(d\ge D_v=\lceil(2v)^{1/8}\rceil).
                                                               \tag{3}
$$
Use [[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790, Section 1]]
one step at a time, leaving the experiment unchanged after
the stop. At each stage the prefix already taken is kept
and the heights are in $[3v/4,2v]$. The paths in each
successive pair agree after the new bit and at most $D_v$
further steps. Compose the couplings by conditional sampling
given their shared experiment and sum the errors.

For $k=m$ only the original and final paths need avoid
defects before the match. The preceding qualitative bound
therefore gives $V(v)=\mathbb E V(w_m)+o(1)$ in norm.
The same $m$ works at $v+\theta$. The binomial weights
shift by one place, at cost at most twice their peak.
Thus translation by $\theta$ has vanishing cost. Taking
$k=1$ in (3) gives
$$
           V(v)=\tfrac12 V(v-1)+\tfrac12 V(v-1+\theta)+o(1).
$$
Hence translation by one also has vanishing cost. Since
$\theta$ is irrational, fixed integer combinations of these
translations give a finite net of arbitrarily small mesh
in $[-1,1]$. Counting starts gives
$\|V(v+t)-V(v)\|_1\ll |t|+2^{-v}$ there, so
$$
               \sup_{|t|\le1}\|V(v+t)-V(v)\|_1=o(1).           \tag{4}
$$

## 3. Accumulation of errors

Put $u_v=\lfloor v/16\rfloor$ and let $G(v)$ be the law
of $f(T^{u_v}X_v)$. Then $\|G(v)-V(v)\|_1=o(1)$.
For $v>R$ with $R$ large, stop at $m$ or the first $i$
with $w_i\le R$, whichever comes first. Put $w=w_k$.
Since $u_w\ge D_v$, (3) compares $G(v)$ with
$\mathbb E G(w)$ using only defects of the original path
between $u_v$ and $k+u_w$, in either order. Both times
are in $[v/32,v/2]$. By (1) the norm error is
$$
          O\left(v^{-2}+\sum_{v/4\le a\le2v}\sqrt{\delta_a}
             \right).                                         \tag{5}
$$
If $w>R$ then $w\le(1-\gamma/8)v$ outside probability
$O(\exp(-c v))$ by the binomial tail at $m$. End the
iteration on this exceptional event, charging its cost
to (5). Along every remaining chain the successive
unfinished heights drop by a fixed factor. Thus each $a$
occurs only a bounded number of times in (5), and the
inverse squares sum to $O(R^{-2})$. At an ordinary stop
$R-1<w\le R$, since each drop is at most one. By (4)
and $\|G(v)-V(v)\|_1=o(1)$ this proves
$$
      \sup_{v>R}\|V(v)-V(R)\|_1
           \ll\sum_{a\ge R/4}\sqrt{\delta_a}+o(1).
$$
Completeness of $\ell^1$ proves convergence.
