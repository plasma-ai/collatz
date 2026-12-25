---
name: theory/g2_divergence/L14534_tracking_by_fixed_populations/_proof
desc: |
  Parity disagreements have the same sign in the update of
  the mean. On an escape a fixed countable family can move
  its contribution between members at each change from
  even to odd. Each member needs only a finite prescribed
  word before halving to one.
tags: []
sources: []
created: 2026-12-24T04:45:56Z
updated: 2026-12-24T05:33:35Z
---

# theory/g2_divergence/L14534_tracking_by_fixed_populations/_proof

***

We prove the
[[theory/g2_divergence/L14534_tracking_by_fixed_populations/_index|tracking assertions of L14534]].
Only the construction uses
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|the reciprocal bound of L14150]].

## 1. A fixed member either merges or becomes negligible

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Put
$X_{i,t}=T^t x_i$, $z_t=T^t z$, $M_t=\sum_i p_i X_{i,t}$
and $E_t=M_t/z_t-1$. Here the positive weights sum to one
and $M_0<\infty$. Every mean is finite since
$T(x)+1\le3(x+1)/2$. Let $e_t=z_t\bmod2$ and $a_t=3^{e_t}$.

Updating $X$ on the odd branch instead of the even branch
adds $X+1/2$. At each date all disagreements with the target
have the same sign. Hence
$$
 \begin{aligned}
 \sum_{i:X_{i,t}\not\equiv e_t\bmod 2}
       p_i\frac{X_{i,t}+1/2}{z_{t+1}}
 &=\left|E_{t+1}-\frac{a_tz_t}{2z_{t+1}}E_t\right|\\
 &\le |E_{t+1}|+|E_t| .
 \end{aligned}                                                   \tag{1}
$$
Suppose $E_t\to0$. For a fixed $i$ and $0<q<1$, a disagreement
when $r_{i,t}=X_{i,t}/z_t\ge q$ would cost at least $p_i q/2$
in (1), since $z_{t+1}\le2z_t$. This is impossible at late
dates. On agreement the new ratio
$(a_t X_{i,t}+e_t)/(a_t z_t+e_t)$ lies between the old one
and one. Thus $r_{i,t}\ge q$ at any sufficiently late date forces
agreement then and forever after.

If two states have the same next $h$ departure parities,
their difference is divisible by $2^h$, since its multiplier
over those steps is an odd number divided by $2^h$. Agreement
forever forces equality. Consequently every fixed member
has $X_{i,t}=z_t$ at some date $t$ and hence at every later
date, or has $r_{i,t}\to0$.

For finite support the limit of $M_t/z_t$ is therefore the
mass of the merged members. It equals one, so all merge.
Conversely, after the latest of finitely many mergers the
mean equals the target.

For arbitrary support suppose $\sum_t |E_t|<\infty$. Write
$u_{i,t}=(r_{i,t}-1)_+$. Updating on the target branch cannot
increase this excess. Switching to the actual branch can
increase it by at most the disagreement term in (1) before
weighting. Thus
$$
 \sum_i p_i\sup_t r_{i,t}
 \le 1+\sum_i p_i u_{i,0}
       +\sum_{t,i}p_i(u_{i,t+1}-u_{i,t})_+
 \le 1+M_0/z_0+2\sum_t|E_t|<\infty .
$$
Dominated convergence now gives the same conclusion about
the merged mass.

## 2. Normalization on an escape

Suppose $z_t\to\infty$. Write $J_t=\sum_{u<t}e_u$,
$K_t=3^{J_t}/2^t$ and $c(t)=z_t/K_t$. Then
$$
 c(t+1)-c(t)=\frac{e_t}{3K_t},\qquad
 c(t)=z\prod_{u<t:e_u=1}\left(1+\frac1{3z_u}\right).
$$
By L14150, $\sum_t1/z_t<\infty$. Hence $c(t)$ is bounded
above and below by positive constants and
$\sum_t1/K_t=\sum_t c(t)/z_t<\infty$.

Call $t$ a valley when $e_{t-1}=0$ and $e_t=1$. There are
infinitely many valleys. A positive state cannot halve
forever, and $h$ consecutive odd steps at $y$ would require
$2^h\mid y+1$ since an odd step multiplies $y+1$ by $3/2$.

Take successive valleys $t_1,t_2,\ldots$ starting sufficiently
late. We construct a single mean $M_t$ for which
$$
 \sum_{t\ge0}\left|\frac{M_t}{K_t}-c(t)
           -\sum_{s:t_s=t}\frac{\epsilon}{s}\right|<\infty       \tag{2}
$$
for some $\epsilon>0$. Dividing by $c(t)$ gives the required
summability at every power $p>1$. Indeed an absolutely
summable sequence has summable $p$th powers and so does
$(1/s)_{s\ge1}$ for each such $p$.

## 3. Constructing a sum using slopes alone

For now let each term evolve by a prescribed word of slopes
$1/2$ and $3/2$, omitting the affine increments. Measure the
terms in units of $K_t$. A slope matching the target leaves
the normalized term fixed. Changing an even step to odd
triples it, and changing an odd step to even divides it by
three.

Set $c_0=c(t_1)$, $c_s=c(t_{s+1})$ and
$\delta_s=c_s-c_{s-1}$ for $s\ge1$. Put $B_0=0$ and
$$
 B_s=\frac{3\epsilon}{2s}+4\sum_{r\ge1}2^{-|s-r|}\delta_r,
 \qquad A_s=B_s+\frac32\delta_s\quad(s\ge1).
$$
The nonnegative $\delta_s$ have finite sum, as small as
desired by taking $t_1$ late. Choose $\epsilon>0$ small and
$t_1$ late so that $A_s/3+B_s<c_0$ for every $s$, possible
since $c_0\ge z$. Both $A_s$ and $B_s$ differ from
$3\epsilon/(2s)$ by summable sequences. Also
$B_s/2\le B_{s+1}\le2B_s$ for $s\ge1$ by comparison term
by term.

Partition $[0,\infty)$ twice, using consecutive half-open
row intervals of lengths $R_i$ and column intervals of
lengths $b_j$ given by
$$
 R_0=c_0-A_1/3,\qquad R_i=A_i-A_{i+1}/3\quad(i\ge1),
 \qquad b_j=B_j-B_{j-1}/3\quad(j\ge1).
$$
Indeed $R_0>0$, $b_j\ge B_j/3$ and
$R_i\ge B_i/3-\delta_{i+1}/2\ge B_i/12$ since
$B_i\ge2\delta_{i+1}$. Both sums of lengths diverge.
Write $m_{ij}$ for the length of the intersection of row
$i$ and column $j$. Telescoping gives
$$
 \sum_{i=0}^{s-1}R_i-\sum_{j=1}^s b_j
 =c_{s-1}-A_s/3-B_s>0 .
$$
Column $s$ ends before row $s$ begins. Thus $m_{ij}>0$
requires $i<j$.

For each such intersection take a term with initial value
$m_{ij}3^{-i}$. Follow the target's slopes except for the
following two changes. Triple the normalized value on the
departure at $t_s-1$ whenever $s\le i$. Divide it by three
on the departure at $t_s$ whenever $s\ge j$. These pairs of
departures are disjoint across valleys.

Let $U_t$ be the sum of the normalized terms. Initially
$U_0=\sum_{i\ge0}R_i3^{-i}=R_0+A_1/3=c_0$.
At pair $s$, the sums about to triple and about to be
divided are respectively
$$
 \sum_{i\ge s} R_i 3^{s-1-i}=A_s/3,\qquad
 \sum_{j=1}^s b_j 3^{j-s}=B_s .
$$
The first sum counts terms that have tripled $s-1$ times
and never decreased. The second counts terms that completed
their increases before pair $j$ and have decreased $s-j$
times. Both identities telescope. Thus the net change in
$U$ over pair $s$ is $2(A_s-B_s)/3=\delta_s$. In particular
$$
 U_{t_s}-c(t_s)=2A_s/3,\qquad U_t=c_s\quad(t_s<t<t_{s+1}).
$$
The valley differences equal $\epsilon/s$ up to summable
errors. Between valleys, $0\le c_s-c(t)\le1/K_t$ since the
remaining odd steps contribute at most
$\sum_{h\ge0}(2/3)^h/(3K_t)$ and the even steps add nothing.
The finitely many dates before $t_1$ have finite errors.
This proves (2) with $U_t$ in place of $M_t/K_t$.

## 4. Replacing each term by a start that reaches one

Each individual normalized term has finite sum over dates.
Indeed, put $\theta=\log_2 3$ and
$\ell_s=\log_2(z_{t_s}+1)$. The odd run lasts at most
$\ell_s$ steps by divisibility. At its end the logarithm
of the state plus one is at most $\theta\ell_s$.
The following even run lasts at most $\theta\ell_s$ steps
and $\ell_{s+1}\le\theta\ell_s$. Thus the length of the
$s$th interval is $O(\theta^s)$ with the target and first
valley fixed. For each fixed term, after pair $j$ its
value decreases by a factor of three per interval, and
$\theta<3$.

We will need arbitrarily large positive starts realizing a
given finite parity word and then halving directly to one.
The parity correspondence is due to Terras (Theorem 1.2 and
Corollary 1.3) and Everett (Theorem 1).
For a word of length $n$ with $h$ ones, composition gives
$(3^h x+C)/2^n$ with $C\ge0$. The condition
$3^h x+C\equiv0\bmod 2^n$ suffices to realize the word.
Indeed starts congruent modulo $2^n$ share their first
$n$ parities by induction, and distinct residues give
distinct words by the divisibility argument in section 1.
Since $3^h$ is odd the congruence selects a unique residue,
which must be the one realizing this word.

If $h>0$, the last odd step contributes a power of two to
$C$ and every earlier contribution is divisible by three.
Two generates the units modulo $3^h$, since
$v_3(2^{2\cdot3^r}-1)=r+1$ for $r\ge0$ by successive cubing
and two has order two modulo three. The order therefore
triples at each lift and equals $2\cdot3^{h-1}$ modulo $3^h$.
Thus there are arbitrarily large $l$ with
$2^{n+l}\equiv C\bmod 3^h$. Take
$x=(2^{n+l}-C)/3^h$. This also works for $h=0$, when $C=0$.
It gives $T^n x=2^l$.

Enumerate the positive terms by $k\ge1$, writing $U_{k,t}$
for their normalized values and $w_k=U_{k,0}$. Cut the
word of term $k$ at a date $n$ so late that
$\sum_{t>n}U_{k,t}\le2^{-k}$. Choose a realizing start
$x_k>2^n$ larger than all earlier starts, with probability
$p_k=w_k/x_k$.
For $0\le t\le n$ the actual normalized contribution is
$$
 \frac{p_k T^t x_k}{K_t}=U_{k,t}
       +\frac{w_k C_t}{x_k 2^t K_t},
$$
where $C_t$ is the offset of the prefix. Since the list
is finite we may choose $x_k$ so large that $p_k\le2^{-k-1}$,
the sum of these errors is at most $2^{-k}$ and the actual
contribution at $n$ is at most $2U_{k,n}$.

Until arrival at one, halving uses the smallest slope, so
the actual contribution after $n$ is at most $2U_{k,t}$
through arrival. After arrival all realized starts together
contribute at most $2/K_t$ in normalized units, counting
only those already arrived. This bound includes the remaining
probability $p_0=1-\sum_{k\ge1}p_k\ge1/2$, assigned to
$x_0=1$. Thus
$$
 \sum_t |M_t/K_t-U_t|
 \le \sum_{k\ge1}(2^{-k}+3\cdot2^{-k})+\sum_t2/K_t<\infty .
$$
All probabilities are fixed. The initial mean is at most
$1+\sum_k w_k=1+c_0$. This proves (2) with actual visitors.
None can merge with the escaping target, so section 1
excludes absolute summability for any such population.
