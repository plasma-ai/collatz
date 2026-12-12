---
name: theory/models_computation/tao_power_rate/L13789_terminal_bits/_proof
desc: |
  A scalar recurrence leaves a weighted average of parities
  on a circle. Rearrangement gives the thresholds, and two
  inverse branches give strictness for one bit.
tags: []
sources: []
created: 2026-12-12T08:03:13Z
updated: 2026-12-12T08:03:13Z
---

# theory/models_computation/tao_power_rate/L13789_terminal_bits/_proof

[[theory/models_computation/tao_power_rate/L13789_terminal_bits/_index|..]]

***

Put $\theta=\log_2 3$, $\gamma=1-\theta/2$ and $N=\lfloor b/\gamma\rfloor$.
Use $T(2x)=x$ and $T(2x+1)=3x+2$. In turn take
$$
 (f(x),p)=([x\text{ odd}],1/2),\qquad
 (f(x),p)=([x\equiv3\bmod4],1/4).
$$
Brackets denote indicators. The second condition means that
both $x$ and $Tx$ are odd. Put
$$
 E_n(v)=2^{-v}\sum_{1\le x\le2^v}(f(T^n x)-p),\qquad
 LF(v)=\tfrac12(F(v-1)+F(v+\theta-1)).
$$
The two fractions in the statement equal $p+E_N(b)+O(2^{-b})$
by switching endpoints. We first use the last digit estimate
of L13756 to control $E_{n+1}-LE_n$ uniformly in time.
The density and the inverse branches enter only at the end.

## 1. Comparing residue classes

Write $R_n=E_{n+1}-LE_n$. For all $D>0$,
$$
             |R_n(v)|+|E_0(v)|\ll_D(1+|v|)^{-D}.                \tag{1}
$$
Both terms vanish for $v<-1$, and $E_0$ has the bound by
periodicity. Even starts give the first term of $LE_n$.
Odd starts give the sum on $y\equiv2\bmod3$ up to
$2^{v+\theta-1}+1/2$, with weight $2^{-v}$. Dropping the
$1/2$ costs $O(2^{-v})$. The second term of $LE_n$ uses
one third of the sum on the full interval with that weight.
For $n<v/3$, the difference is $O(2^{n-v})$ by the period
$2^{n+2}$ of the test, coprime to 3. Indeed lifting the input
by $2^i$ preserves the first $i$ parities and changes the
image by the odd integer $3^a$, where $a$ counts the
odd departures. In particular it toggles the next parity.

For larger $n$ we compare the laws of the image after
$d=\lfloor V/4\rfloor$ steps, with $V=v+\theta-1$ large.
Start uniformly in one class $r\bmod3$ in $(0,2^V]$. The
first $d$ parities have the fair word law at total variation
cost $O(2^{d-V})$, as each word picks one residue modulo $2^d$.
Read the word backwards. For its $a$ ones let $H_i$ be their
positions numbered from 1 in this order. Put
$$
 Y_a=\sum_{i=1}^a3^{i-1}2^{-H_i}.
$$
The image is $3^a2^{-d}x+Y_a$. Given the word it is uniform
on the integers in the interval $(0,3^a2^{V-d}]+Y_a$ in class
$$
                 Y_a+3^a2^{-d}r\pmod {3^{a+1}}.
$$
Here powers of two use modular inverses. The progression
has step $3^{a+1}$ by lifting the input by $3\cdot2^d$.
Keeping the class, omit the real translation at cost
$O(2^{d-V})$, since $0\le Y_a\le(3/2)^a$.

For fair bits the $H_i$ are cumulative sums of independent
positive gaps with masses $2^{-g}$. Exactly $a$ ones weights
the first $a$ gaps by $[H_a\le d]2^{H_a-d}$, at most one.
Discard $a<d/4$ at exponentially small cost. At each remaining
$a$ use (E2) of
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756]]
with length and retained precision both $a$ and one extra
digit. Making the last digit of $Y_a\bmod3^{a+1}$ uniform,
retaining the lower digits and $H_a$, costs $O_K(a^{-K})$
in summed absolute difference for every $K$. This estimate
still holds after the weighting, without renormalization.
The shift by $3^a2^{-d}r$ now has no effect. Summing in $a$
and applying the remaining $n-d$ steps gives (1), since each
class has one third of the interval up to rounding.

## 2. The binomial recurrence

Let $\varphi$ be the standard normal density and put
$$
 w_{N,j}=\varphi(2\gamma j/(\theta\sqrt N)),\qquad
 Z_N=\sum_{j\ge0}w_{N,j},\qquad p_{N,j}=w_{N,j}/Z_N .
$$
The Riemann sum gives $2Z_N/\sqrt N\to\theta/(2\gamma)$.
Take $\alpha_N=b-N+1\bmod\theta$ and $t_j=j\bmod\theta$,
with representatives in $[0,\theta)$. We claim
$$
 E_N(b)=\frac2{\sqrt N}\sum_{j\ge0}w_{N,j}
       \sum_{r\in\mathbb Z}R_j(\alpha_N+t_j+\theta r)+o(1).     \tag{2}
$$

Indeed expand as $L^NE_0+\sum_{j<N}L^{N-1-j}R_j$.
The first term is $O(N^{-1/2})$ by the binomial peak and
the bound for a spaced sum of (1). For $n=N-1-j$ the term
$L^nR_j$ uses $y=b-n+\theta k$ with probability
$2^{-n}\binom nk$. Write $s_N=b-\gamma N=O(1)$. Then
$$
      k-n/2=(y-s_N-\gamma(j+1))/\theta .
$$
For $j\le C\sqrt N$, $|y|\le M$, all lattice points occur
eventually. Stirling's formula gives the probabilities
$$
 \frac2{\sqrt N}\varphi\left(\frac{2\gamma j}{\theta\sqrt N}\right)
                       +o_{C,M}(N^{-1/2}).
$$
This is $2w_{N,j}/\sqrt N+o_{C,M}(N^{-1/2})$.
For these $j$ the sum outside $|y|\le M$ costs
$O_{C,D}(M^{1-D})$ for $D>1$.

For $j>C\sqrt N$ and $|y|\le\gamma j/2$ one has
$|k-n/2|\gg j$. The binomial probabilities satisfy
$$
 2^{-n}\binom nk\ll(1+n)^{-1/2}
                 \exp(-c(k-n/2)^2/(1+n))
$$
for an absolute $c>0$, by multiplying successive ratios
from the peak. For $n\ge N/3$, summing with (1) costs
$O(N^{-1/2}\exp(-c'j^2/N))$ per $j$. For smaller $n$
it costs exponentially little in $N$. The points outside
$|y|\le\gamma j/2$ cost $O_D(j^{1-D})$ per $j$.
The proposed Gaussian weights also have summable tails
after normalization, including $j\ge N$. Taking $N$,
then $M$, then $C$ to infinity proves (2).

## 3. The phase in the remaining time

From any sequence of $b$ tending to infinity pass to a
subsequence with $E_N(b)$ convergent and $\alpha_N\to\alpha$
in $[0,\theta]$. Since $\theta$ is irrational, the measures
$\sum_j p_{N,j}\delta_{t_j}$ converge weakly to $dt/\theta$
on the circle. Indeed summation by parts bounds each fixed
nonconstant Fourier mode by a constant times $p_{N,0}=o(1)$.
On any fixed arithmetic progression in $j$ the same argument
gives uniform measure times the reciprocal modulus.
By compactness, diagonal extraction and domination by the
unrestricted measures we may also suppose, for every $x\ge1$,
$$
        \sum_{j\ge0}p_{N,j}f(T^jx)\delta_{t_j}
                  \longrightarrow q_x(t)\,dt/\theta,\qquad
                         0\le q_x\le1 .
$$
Take the profiles periodic of period $\theta$. Reindexing
by one costs at most $2p_{N,0}$ after shifting phase, by
monotonicity of the weights. Thus $q_{Tx}(t)=q_x(t+1)$
almost everywhere.

Define the bounded function
$$
 F(v)=2^{-v}\sum_{1\le x\le 2^v}
                  (q_x(v-\alpha+1)-p).
$$
For fixed $r$ set $v=\alpha+t+\theta r$ with $0\le t<\theta$.
The weak limit with weights $p_{N,j}$ of
$R_j(\alpha_N+t_j+\theta r)$ at $t_j$ has density
$(F-LF)(v)$ relative to $dt/\theta$. Indeed only finitely
many $x$ occur for this $r$. In $E_{j+1}$ one uses
$q_{Tx}(t)=q_x(t+1)$, while the two shifts in $LE_j$ use
$q_x(t)$ by periodicity. All moving cutoffs can be replaced
by their limits. Away from small neighborhoods of the
finitely many jumps of the integer cutoffs and the endpoints
the scalar weights converge uniformly. The neighborhoods
cost arbitrarily little by the unrestricted weak limit.

Testing against nonnegative continuous functions, (1) gives
$|(F-LF)(v)|\ll_D(1+|v|)^{-D}$ almost everywhere. The same
bound in (1) permits summing over $r$ in (2). Consequently
$$
 \lim E_N(b)=\frac1{2\gamma}\int_{\mathbb R}(F-LF)(v)\,dv .
$$
The integrand vanishes far to the left. Its integral up to
$R$ equals
$$
       \tfrac12\int_{R-1}^R F-\tfrac12\int_R^{R+\theta-1}F .
$$
Averaging $0\le R\le Y$ gives
$\gamma Y^{-1}\int_0^Y F+O(1/Y)$ by boundedness.
In this integral set $u=\log_2 x-v$. For each $x\le2^Y$
extend the lower limit $\log_2 x-Y$ in $u$ to $-\infty$.
This costs $O(2^{-Y})$ per $x$ before dividing by $Y$.
The weight $(\ln2)2^u[u\le0]$ periodizes on $(0,\theta]$
to $w(u)=(\ln2)2^u/2$ by $2^\theta=3$. Thus with
$$
 H_x(v)=\int_0^\theta w(u)q_x(v-u)\,du,\qquad
 v_x=\log_2 x-\alpha+1
$$
we get the formula
$$
 \lim E_N(b)=\frac12\lim_{Y\to\infty}
      \frac1{Y\ln2}\sum_{1\le x\le2^Y}\frac{H_x(v_x)-p}x .     \tag{3}
$$
The mean on the right exists by the cutoff argument. The
functions $H_x$ are continuous by translation in $L^1$ of
the periodic weight of integral one.

## 4. Bounds for the profiles

On an eventually periodic orbit, equidistribution on
arithmetic progressions gives $q_x$ constant and equal to
the cycle frequency of $f$. On the cycle through 1 these
frequencies are $1/2$ for one bit and zero for the pair.
On any other cycle the odd states are at least 5, since
$3$ goes to $5$ and then to $8$. Write $J_n$ for the number
of odd departures in the first $n$ steps. On this cycle the
ratio of successive states at an odd departure is at most
$(16/5)/2$, and at an even departure it is $1/2$. The
product over a period is one. Hence the frequency of odd
departures is at least $1/\log_2(16/5)>1/2$. The frequency
of adjacent odd departures is at least
$2/\log_2(16/5)-1>1/6$, using $(16/5)^7<2^{12}$.
Indeed each even departure can spoil at most two pairs.

On an orbit without a repetition the states tend to infinity.
Set
$$
 L_n(x)=\sum_{0\le i<n,\ T^i x\ {\rm odd}}
                  \log_2(1+1/(3T^i x)).
$$
Then
$$
 \log_2 T^n x=\log_2 x-n+\theta J_n+L_n(x),\qquad L_n(x)=o(n).
                                                                    \tag{4}
$$
Positivity gives $\liminf J_n/n\ge1/\theta$. There are at
least $2J_n-n-1$ adjacent odd pairs among these departures.
The lower limits pass to the weighted averages, since those
are mixtures of prefix averages of lengths $n\ge1$ with
masses $n(p_{N,n-1}-p_{N,n})$ summing to one and tending to
zero on every finite set. It follows that
$$
 \int_0^\theta q_x(t)\,dt\ge a,\qquad
 a=1\text{ for one bit},\quad a=2-\theta\text{ for the pair}.
$$
For every $v$ the least possible $H_x(v)$ subject to this
constraint is
$$
              \int_0^a w(u)\,du=(2^a-1)/2 .
$$
Indeed subtract $[0<u<a]$ from $q_x(v-u)$ and subtract
$w(a)$ from $w(u)$. The differences have the same sign
and the constant term is nonnegative. Equality requires
$q_x(v-u)=[0<u<a]$ almost everywhere by strict increase of
$w$. For a fixed profile this occurs at most once modulo
$\theta$, since a proper interval on the circle has no
nontrivial translation preserving it up to null sets.
The two lower bounds are therefore $1/2$ and $1/6$.

By Section 3 of
[[theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_proof|the proof of L13783]]
the density missing 1 exists on odd starts. It passes to all
positive starts by summing over the initial powers of two,
with a geometric tail. Partial summation gives the same
density with the logarithmic weights of (3). If any start
misses 1, an odd return gives an odd target prime to three
missing 1. By [[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
with no class prescribed, a positive fraction of large
inputs visits that target. Thus $\delta>0$ in this case.

For the pair, $H_x$ is zero on the basin of 1 and between
$1/6$ and 1 everywhere else. Adding $p$ to (3) gives the
two asserted estimates for $B_b$. For a single bit all the
summands in (3) are nonnegative, with equality throughout
under convergence. If there is an additional cycle, L13782
at one odd site of it and the strict frequency bound give
a positive mean.

## 5. Strictness for one bit under escape

Suppose an orbit escapes. Fix an escaping odd site $y$
prime to three, taking one odd return if necessary.
By the shift identity for the profiles and (4), whenever
$T^n x=y$ we have
$$
                H_x(v_x)=H_y(v_y-L_n(x)).                        \tag{5}
$$
We construct two groups of visitors with corrections in
disjoint closed intervals inside $(0,\theta/2)$.

Take arbitrarily large $a$ with $2^a y\equiv4\bmod9$,
possible because 2 has order 6 modulo 9. The integer
$z_a=(2^a y-1)/3$ is odd and prime to three, and takes
$a$ steps to $y$ with only even intermediate states.
No start can visit two such $z_a$, since the first visit
determines the next odd state and $y$ cannot repeat.
Consequently the smallest positive start visiting $z_a$
tends to infinity. The same lower bound applies to every
state up to the visit, and the states are distinct.

Uniformly on finite segments of distinct positive states,
the reciprocal sum from sites above $M$ tends to zero as
$M\to\infty$. Indeed sum the convergent shell majorant of
Section 1 of
[[theory/models_computation/tao_power_rate/L13785_shorter_congruences/_proof|the proof of L13785]]
over the shells meeting $(M,\infty)$. The proof discards
the last $i$ sites in testing shell $[2^i,2^{i+1})$,
paying at most $i2^{-i}$ for them, and only needs distinct
images inside the segment for all earlier sites.
Since $\log_2(1+1/(3x))\le1/(3x\ln2)$, the corrections
up to but excluding arrival at $y$ for visitors to $z_a$
thus tend uniformly to zero. For fixed $a$ they are bounded
below by the positive
term at $z_a$ itself. Choose one $a$ with upper bound below
$\theta/2$, then another with upper bound below the first
lower bound. This gives the claimed disjoint intervals.

The continuous function $H_y-1/2$ is nonnegative with at
most one zero modulo $\theta$. By (5) at least one of the
two groups has $H_x(v_x)-1/2$ bounded below by a positive
constant. By L13782 at its $z_a$, that group has positive
lower logarithmic density, summing the visitor counts on
the disjoint intervals $(4^{j-1},4^j)$. Hence (3) is
strictly positive. Applying the whole argument to a
subsequence attaining the lower limit proves strictness
for $A_b$.
