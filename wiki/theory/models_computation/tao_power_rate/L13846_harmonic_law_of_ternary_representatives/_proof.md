---
name: theory/models_computation/tao_power_rate/L13846_harmonic_law_of_ternary_representatives/_proof
desc: |
  Unfold the representative into a harmonic sum
  on odd inputs. At the first visit to a fixed
  small set compare the remaining number of odd
  returns with the initial binary height.
tags: []
sources: []
created: 2026-12-13T16:15:43Z
updated: 2026-12-13T16:15:43Z
---

# theory/models_computation/tao_power_rate/L13846_harmonic_law_of_ternary_representatives/_proof

[[theory/models_computation/tao_power_rate/L13846_harmonic_law_of_ternary_representatives/_index|..]]

***

Use the notation of the statement and put
$\theta=\log_2 3$, $h=2-\theta=2\beta$.
Write $J_i(x)$ for the number of odd departures in
the first $i$ shortcut steps and $G_k(x)$ for the
total number of shortcut steps in $k$ odd returns
from an odd $x$. Put
$$
       q_x=\frac{3x}{3x+1},\qquad
       D_k(x)=\prod_{j=0}^{k-1}q_{S^jx}.
$$

## 1. An exact change of weights

A gap sample gives a positive odd integer
$$
           x=2^{H_k}(r-Y)/3^k,\qquad S^kx=r,\quad G_k(x)=H_k .
$$
Indeed at each inversion the remaining address $v$
is congruent to the remaining offset modulo the remaining
power of three. Thus $(2^g v-1)/3$ is integral, odd
and positive, and has the required next congruence.
These are complete gaps since $v$ is odd. Conversely
each odd $x$ with $S^kx<2\cdot3^k$ gives the unique
sample of its gaps in reverse order, since its endpoint
is the required representative. The affine identity gives
$D=D_k(x)$ and $2^{-H_k}M=1/x$. This proves the stated
ranges and yields
$$
 \mathbb E[M F(D,U)]
    =\sum_{\substack{x>0\ {\rm odd}\\S^kx<2\cdot3^k}}
              \frac1x F(D_k(x),-k^{-1}\ln D_k(x)).             \tag{4}
$$

For $2^b\le x<2^{b+1}$ one has
$$
 \{J_b(x)<k\}\subseteq\{S^k x<2\cdot3^k\}
                       \subseteq\{J_b(x)\le k\}.              \tag{5}
$$
The first condition implies $G_k(x)>b$, so the
multiplicative term $3^k2^{-G_k(x)}x$ is less than $3^k$.
The offset is at most $(3/2)^k-1$. Conversely the bound
on $S^kx$ implies $x<2^{G_k(x)+1}$, so $b\le G_k(x)$.
On odd inputs uniform in this shell for $b\ge1$,
$J_b$ has law $1+\operatorname{Bin}(b-1,1/2)$ by parity
lifting. The harmonic weight of a subset is bounded by
its fraction of the odd inputs. Hence replacing the
restriction in (4) by $b<2k$ costs
$O_F(\sqrt k)$ by the binomial tail bound. Indeed the
error per shell is $O_F(\exp(-c_1(b-2k)^2/b))$ for an
absolute $c_1>0$, summable with that bound by splitting
at $4k$. The single input at $b=0$ costs $O_F(1)$.

## 2. First small odd sites

In each shell use the probability on the odd inputs
proportional to $1/x$. Its normalizing sum equals
$(\ln2)/2+O(2^{-b})$ for $b\ge1$ by integral comparison.
First consider an arbitrary fixed $V\ge1$. Use the
first visit to the odd sites through $V$ and allow a miss.
Record also the eventual cycle or escape. This joint law
has a limit. Indeed [[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817]] gives the limiting
law for uniform positive inputs of the first site in the
enlarged set, adjoining the sites minimizing their own
tilted orbit. From that site the subsequent path determines
both records. The records are unchanged by doubling, so
subtracting the contribution of even inputs and applying
partial summation gives the same limit in odd harmonic
shells. The probability of a miss tends to zero in the
successive limits $b\to\infty$ and $V\to\infty$, since
the state at the tilted minimum is odd and has a tight
law by [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]. The cycle and escape masses
are $d_C$ and $e$ by the same result and sum to one.

On a hit let $u$ be its shortcut date and $z=T^u x$.
For fixed $V$, except on probability tending to zero,
$$
                    u=b/\beta+o(b),\qquad
                    J_u(x)=b/h+o(b) .                          \tag{6}
$$
For the first estimate use the local time statement of
L13817 for the finite target set. Its error summed over
dates tends to zero, and the comparison is a mixture of
normal profiles of width $O(\sqrt b)$ with fixed shifts.
Truncate the mixing law to finitely many sites, since the
profile sums are bounded uniformly in the shifts. The
odd harmonic shell is dominated by a bounded multiple
of the weights on $2^b<x\le3\cdot2^b$. For the second,
departures before the first hit are distinct, since a
repeat would have given an earlier hit or prevented one.
Thus the sum of $\ln(1+1/(3v))$ over the odd departures
$v$ before $u$ is $O(\ln(u+1))$ by ordering distinct
positive integers. Now
$$
        \log_2 z=\log_2 x-u+\theta J_u(x)+O(\ln(u+1)),
$$
which gives (6).

On every path of distinct states the reciprocal sum over
departing states above $V$ is $o_{V\to\infty}(1)$ uniformly.
To see this, in the shell $[2^a,2^{a+1})$ there are
$O(2^{(1-\eta)a})$ sites with $J_a>.55a$ for some
$\eta>0$ by parity lifting and the binomial tail.
All others have image after $a$ steps bounded by
$3\cdot3^{.55a}$ by the affine expansion. Omit at most
the last $a$ departures of a finite segment, so the
remaining images on the segment are distinct. Divide
by $2^a$ and sum the geometric tails, using $.55\theta<1$.

On escape the infinite product $Q(x)=\lim_j D_j(x)$
therefore has an absolute positive lower bound $c$.
Its law restricted to escape on these shells converges
weakly to a measure $\xi$ of mass $e$. Indeed, cutting
the factors to sites at most $V$ gives a uniform
approximation on escapes, and that product is determined
by the first visit record, with value one on a miss.
There is no atom at one. A visit to a site through $V$
forces $Q(x)\le3V/(3V+1)$, and the limiting probability
of no visit can be made arbitrarily small. One can use
the open interval above this bound in weak convergence.

## 3. The remaining length

Take $b=\lfloor sk\rfloor$ with $0<s<2$ and $s\ne h$.
If $s>h$, (6) places the first $k$ departures before
the hit with probability tending to one as $k$ and
then $V$ grow. The reciprocal tail bound shows that
$(D_k,-k^{-1}\ln D_k)$ tends in probability to $(1,0)$.

If $s<h$, the remaining number of odd returns after
the hit is $k(1-s/h)+o(k)$ in probability on hits,
for fixed $V$. On escape $D_k(x)-Q(x)$ tends to zero
there, since the product tails after this many returns
from the finitely many escaping sites $z\le V$ tend
uniformly to one. The logarithmic rate tends to zero.
For sites $z$ entering a cycle $C$, the remaining
product tends to zero, and the average negative log
factor tends to $\chi_C$ by periodicity after entry.
The sum before the hit is $O(\ln(u+1))$. Hence the
limiting pair there is $(0,(1-s/h)\chi_C)$. The
finite list makes these comparisons uniform. Let $V$
grow to remove the misses. This proves the shell
limits for every bounded continuous test in (1).

After (5) and division by $k\ln2$, the sum is the
integral of the shell expectations with $b=\lfloor sk\rfloor$
against $ds/2$ on $(0,2)$ up to $o(1)$. Bounded
convergence now gives (1).

Every odd cycle different from the fixed point one
has all its sites at least five, since odd images
are prime to three. On a sample with $r\ne1$ there
was no odd departure at one, and three can occur only
as the initial site. Hence $U\le\ln(16/15)+O(1/k)$
on those samples. The threshold $u$ in (2) is a
continuity point of the limiting second coordinate,
and only the cycle of one contributes above it.
This proves (2). Use the tests $U$ and $D(1-D)$ for
(3), since $M D(1-D)=3^kY/r^2$. Only the cycle of
one has rate $\lambda$. The second integral is positive
exactly when $e>0$. Finally any exception, after at
most one odd return following initial halvings, supplies
an odd target prime to three reached by a positive
fraction of starts by [[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]. Every such
start has the same eventual fate. This proves both
equivalences.
