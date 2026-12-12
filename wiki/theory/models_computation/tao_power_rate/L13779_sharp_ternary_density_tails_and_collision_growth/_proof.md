---
name: theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_proof
desc: |
  Cutting each word at a maximum bounds the sum over compatible
  records. Conditional moments give the critical tail estimate.
  An integrable bound for products from different branches gives
  the collision rate and a renewal equation gives the tail constant.
tags: []
sources: []
created: 2026-12-12T01:03:36Z
updated: 2026-12-12T01:03:36Z
---

# theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_proof

[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|..]]

***

We prove [[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]].
The input from another claim is the mean comparison
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756(a1), equation (E3)]].
All logarithms without a base are natural.

Let $g_i\ge1$ be independent gaps with $\Pr(g_i=a)=2^{-a}$.
Write $P$ for their joint law. Put $H_j=\sum_{i=1}^j g_i$,
$w_j=3^j2^{-H_j}$ and $Y_j=\sum_{i=1}^j w_i/3$, with $w_0=1$.
On the ternary integers,
with Haar probability $m$, put
$$
 R_j(v)=3^j\Pr(Y_j=v\bmod 3^j),\qquad R_0=1.
$$
These are nonnegative martingale densities of mean one since the
terms added after $j$ vanish modulo $3^j$. All congruences below
are ternary. Use $R_\infty$ for the almost everywhere limit.

**Moment and tail bounds.** For absolute positive constants and $T\ge2$,
$$
 \begin{aligned}
 m\{\sup_{j\ge0} R_j>T\}&\ll T^{-2},\\
 m\{R_n>T\}&\gg T^{-2}
        \quad(n\ge K\log T,\ \text{including } n=\infty),\\
 \int R_n^p\,dm&\asymp_p
 \begin{cases}
 1&1\le p<2,\\
 n+1&p=2,\\
 (3^{p-1}/(2^p-1))^n&p>2
 \end{cases}
 \qquad (0\le n<\infty).
 \end{aligned}                                                     \tag{1}
$$
In particular the second moment grows linearly. For this conclusion
we use (E3) to bound the mass of a suffix staying below a
tilted multiplier of one.
The main issue is the number of compatible prefixes over all lengths
and all gap totals. The conditional estimate (5) sums the possible
continuations after **any fixed number of exposed ternary digits**.

## A cut with bounded remainder

Fix a sufficiently small positive rational $c$, to be chosen below.
For length $n$ choose the place $j$ of the maximum of
$L_i=w_i2^{cH_i},\ 0\le i\le n$. There are no ties by unique
factorization after clearing the denominator of $c<1$. Call a
prefix of length $j$ a record if its maximum is at $j$.
The rest of the word has $L_i<1$ on each positive prefix when
read with fresh indices. Uniformly in its length $l$ and its
ternary target $v$, its density satisfies
$$
  \sum_{\substack{|g|=l,\ Y_l\equiv v\ (3^l)\\
                     L_i<1\ (1\le i\le l)}} w_l \le C_c.       \tag{2}
$$
For a retained prefix of $k$ gaps, $w_k<2^{-ck}$ and $Y_k\le B_c$
for a finite constant by geometric summation. At fixed total $h$,
the integers $2^hY_k$ are distinct. Subtract the last summand
$3^{k-1}$, read the last gap from the valuation of what remains,
divide it out and repeat. At length one the known total suffices.
Specifying also the next target $(v-Y_k)/w_k\bmod3^q$ fixes this
integer modulo $3^{k+q}$. Thus summation over retained prefixes
against a nonnegative tail function of period $3^q$ costs
$O_c(k)$ times its Haar mean for $q\le ck/4$. Indeed for
$h\le10k$ the cost per total is at most $B_c+3^q w_k$.
For larger totals use $3^{k+q}\Pr(H_k>10k)$ and the geometric
moment $E_P(4/3)^g=2$. The cost is exponentially small since
$6\cdot3^{c/4}(3/4)^{10}<1$ for small $c$.

Start at a large fixed $k$, set $l_k=\lfloor ck/100\rfloor$
and iterate $k'=k+l_k$. Sum the retained prefixes against
$R_{l_k}$ at the next target. At $k'$, dropping the new
restrictions gives at most the prefix sum at $k$ against
$R_{l_k+l_{k'}}$. The difference from the old sum is
$O_c(k^{-2})$ by the preceding estimate applied to the absolute
difference and the mean comparison (E3) with exponent three.
In detail, for $l\ge b\ge1$
that comparison gives $\|R_l-R_b\|_1\ll b^{-3}$. Here
$b=l_k\asymp_c k$ and $l=l_k+l_{k'}\le ck/4$.
The same holds for intermediate lengths between $k+l_k$ and
$k'+l_{k'}$ by dropping restrictions after $k$. Geometric
summation proves (2). No lower bound for that suffix is used.

By cutting at the maximum and using (2), for every $v$
$$
 R_n(v)\le C_c\sum_{j=0}^n
    \sum_{\substack{\text{record }g,\ |g|=j\\Y_j\equiv v\ (3^j)}} w_j.
                                                                    \tag{3}
$$
Indeed the next target is well defined in the ternary integers
and the weight factors exactly.

## A moment bound at the record itself

Write $P_p$ for the law of independent gaps with probabilities
$(2^p-1)2^{-pa}$ for $a\ge1$, $p\ge2$. Thus
$dP_2/dP=w_j$ on the first $j$ gaps for the original law $P$.
For any fixed $q\ge2$ choose $c$ sufficiently small. Uniformly
in dyadic $A>0$ and $p\ge2$, with $I_A=[A,2A)$,
$$
 \sum_{j\ge0} E_p\!\left[(1+Y_j/w_j)^q
               \mathbf{1}_{\{j\ {\text{record}},\ w_j\in I_A\}}\right]
                                                       \ll_q 1 .  \tag{4}
$$
The same bound holds at a single $j$ without restricting $w_j$.

To prove this, put $U=3\,2^{-g}$.
Under $P_2$, $E_2 U^{-1}=1$ and $a=E_2 U^{-1/2}<1$
by strict concavity. For $p\ge2$ gaps are stochastically smaller
and $E_p U^{-1/2}\le a$. The expected number of visits of
$w_i$ to any interval $[x,2x)$, $x>0$, is bounded uniformly.
After the first entrance the chance of membership $r$ steps later
is at most $\sqrt2\,a^r$. This follows by independence and
Markov's inequality for the inverse square root of the product.
In particular this holds from an arbitrary initial multiplier.

For $0\le r<j$ the last $r$ gaps give the ratio
$D_r=w_{j-r}/w_j$. At a record $D_r\le3^{cr/(1-c)}$, by
the inequality on the last $r$ tilted factors. Therefore
$$
 E_p[D_r^q \mathbf{1}_{D_r\le 3^{cr/(1-c)}}]
              \le \big(a 3^{(q-1/2)c/(1-c)}\big)^r .
$$
Choose $c$ to make the base less than one. For a fixed $r$,
condition on these last $r$ gaps and sum over $j>r$. Membership
of $w_j$ in $I_A$ asks that $w_{j-r}$ belong to one fixed
dyadic-ratio interval, so the preceding expected visit bound applies.
The summation means integrating the same suffix variables against
each independent prefix. Taking $q$-th roots and summing the
geometric bounds by Minkowski on the disjoint union of lengths
proves (4), since $Y_j/w_j=\frac13\sum_{r<j}D_r$. The
single-length assertion drops the interval without the sum over
$j$, with the same proof.

## Conditioning on a fixed prefix of the target

Let $A$ run over powers of two including negative exponents.
Let $D=1,2,4,\ldots$. Write $Z_j(v)$ for the contribution on the
right of (3), without $C_c$, with the additional tests
$$
             w_j\in I_A,\qquad D\le1+Y_j/w_j<2D .
$$
Write $Z=\sum_{j=0}^n Z_j$ at these fixed $A,D$. Integration of
one cylinder converts its weight $w_j$ to its probability under
$P$. By (4) with $p=2$ and $w_j\ge A$,
$$
                         \int Z\,dm\ll_q A^{-1} D^{-q}.
$$
Let $\mathcal F_i$ denote the first $i$ ternary digits. Then
$$
 E_m\left[\sum_{j=i}^n Z_j\mid\mathcal F_i\right]
                              \ll A D(1+\log D) .                 \tag{5}
$$
Indeed a compatible prefix of length $i$ with multiplier $u$
must have $Y_i\le4DA$, since $Y$ is nondecreasing, and
$u\le12 DA$ by $u/3\le Y_i$ for $i>0$. At fixed $H_i$
there are at most $1+4DA/u$ such prefixes by the integer spacing
used in (2). Conditional on the specified digits, the next target
for any one such prefix is Haar uniform. The contribution after
this prefix, including the empty continuation, has mean at most
$$
        u\sum_{r\ge0}P(u w_r\in I_A)\ll u\min(1,u/A).
$$
For $u<A$, the chance ever to reach $A$ is at most $u/A$
by the nonnegative martingale $u w_r$ under $P$. After first
entry into the band the expected visits are bounded because
$E_P U^{1/2}<1$, using the positive square root as in (4).
The latter argument also covers $u\ge A$, starting the count
at the first entry. As $H_i$ varies the $u$'s are geometrically
spaced. The sum below $A$ costs $O(DA)$, and the remaining
$O(1+\log D)$ totals each cost $O(DA)$. For $i=0$, the
terms with $j\ge1$ satisfy the bound by averaging the case
$i=1$ when $n\ge1$. The empty word contributes only for
$A=D=1$, where the bound includes it. This proves (5).

Order the times in the expansion of $Z^3$. In each ordered sum
condition at the penultimate time and apply (5), then repeat for
the two remaining indices. Equal indices are allowed because (5)
includes the present time. Thus
$$
       \int Z^3\,dm\ll_q A D^{2-q}(1+\log D)^2 .
$$
Use $q=8$. Summing $D$ by Minkowski gives a third norm
$O(A^{1/3})$ at each $A$. Summing all $A\le T$ gives third
moment $O(T)$. The sum over $A>T$ has first moment $O(1/T)$.
Markov's inequality at $T$ proves the uniform upper tail of
order $T^{-2}$ in (1) after absorbing the factor $C_c$.
One can let $n\to\infty$ directly in
the **positive sums** in (3), so this includes the full supremum.
The supremum belongs to $L^p$ for $1\le p<2$. Dominated convergence
therefore gives convergence in each of those spaces. The masses on
every ternary cylinder stabilize, so the limit is the density of
the law of $\lim Y_j$ in the ternary integers.

## Matching lower tail

For a large threshold $A$ which is a power of two, stop at the
first $j$ with $w_j\ge A$. This is a record with
$A\le w_j<2A$, since the overshoot factor is at most $3/2$.
Under $P_2$ it occurs by $n\ge C\log A$ with probability at
least $3/4$, since $P_2(w_n<A)\le\sqrt A\,a^n$.
By (4) at least half the probability remains if we restrict to
$1+Y_j/w_j\le D_0$ for a sufficiently large absolute $D_0$.
The sum $Z'$ of the corresponding weighted cylinders has mean
at least $1/(4A)$ under Haar by the change of measure, and
second moment $O(1)$ by (5) and the first-moment estimate,
summing over boundedly many $D$.

For each retained cylinder separately,
$R_n(v)\ge w_j R_{n-j}((v-Y_j)/w_j)$. The next target is Haar.
The upper tail already proved and mean one imply a common lower
bound $m\{R_l>1/2\}\gg1$ for every $l$, including infinity by
uniform integrability. Indeed one may discard values above a fixed
large constant at a cost below $1/4$ in the mean. Therefore
$\int Z'\mathbf{1}_{R_n>A/2}\,dm\gg 1/A$. Cauchy-Schwarz gives
$m\{R_n>A/2\}\gg A^{-2}$. At infinity use the finite cylinder
inequalities followed by almost everywhere convergence. Choosing
$A$ in $[2T,4T)$ proves the second assertion.
Integrating these tails and using $R_n\le3^n$ proves the first
two moment cases of (1).

## Higher moments

Fix $p>2$ and take $q>p+1$ in (4), reducing $c$ if needed.
At a fixed $j$ and a fixed band $D$ sum $Z_j$ over all $A$.
At any $v$ each nonempty band $A$ contributes between $A$
and $O(DA)$ by the same spacing argument, since the dyadic
interval permits at most one total. The largest nonempty $A$
dominates the geometric sum up to $O(D)$. Hence the $p$-th
power of this sum is at most $O_p(D^p)$ times the sum of the
$p$-th powers of the individual word weights at $v$.
On integrating, the individual contributions are
$$
         3^{-j} w_j^p
           =\left(\frac{3^{p-1}}{2^p-1}\right)^j P_p(g_1,\dots,g_j).
$$
The single-length version of (4) bounds the total at this $D$
by $O_p(D^{p-q}(3^{p-1}/(2^p-1))^j)$. Sum the norms over $D$,
then over $j\le n$ by Minkowski. The base exceeds one for $p>2$
by strict log convexity of $E_P U^{p-1}$, equal to one at
$p=1,2$. This gives the stated upper bound. Keeping just the
individual powers in the original unrestricted word sum gives
the matching lower bound.

## The limiting collision increment

Write $R=R_\infty$. For $g\ge1$ put
$$
 u_g=3\cdot2^{-g},\qquad
 L_g f(v)=u_g\mathbf{1}_{2^gv\equiv1\ (3)} f((2^gv-1)/3),
 \qquad L=\sum_g L_g .
$$
For $1\le p<\infty$, put $a_p=3^{p-1}/(2^p-1)$.
Integration is over ternary Haar probability. Each branch takes
its cylinder onto the entire space, so
$\sum_g\int(L_g f)^p=a_p\int f^p$ for nonnegative $f$.
In particular $L$ is a contraction on $L^1$, $R_n=LR_{n-1}$
and $R=LR$ almost everywhere.

**Limiting constants.** Define
$$
 C=\int\sum_{g\ne h}(L_g R)(L_h R),\qquad
 \gamma=\sum_{g\ge1}3\cdot4^{-g}\log u_g
          =\log 3-\tfrac43\log 2>0 .
$$
Then $0<C<\infty$ and
$$
 \begin{aligned}
 \int R_{n+1}^2-\int R_n^2&\longrightarrow C,\\
 \int R_n^2&\sim Cn,\\
 t^2\,m\{R>t\}&\longrightarrow C/(2\gamma).
 \end{aligned}                                                     \tag{6}
$$
For $p>2$, $a_p^{-n}\int R_n^p$ has a finite positive
limit, since it is bounded by (1) and keeping the diagonal
powers shows it is nondecreasing. The notation $m$ in (6) denotes
Haar probability, and the pairs in $C$ are ordered.

## A common bound for products on different branches

Fix the small tilt $c$ used for $q=8$ in (4). Let $B$
be the sum of all record contributions on the right of (3),
including the empty contribution, without the constant $C_c$,
and with no upper limit on the length. That proof gives
$$
  R_n\le C_c B,\qquad m\{B>t\}\ll t^{-2},\qquad
  \|B_{\le t}\|_3\ll t^{1/3}\quad (t>0),                       \tag{7}
$$
where the subscript restricts the **individual multiplier**
$w_j$ to be at most $t$. For a nondyadic $t$ round up to the
next dyadic bound for the last estimate.

Every nonempty record word is a single gap $g$ followed by a record
word, since all comparisons after the first gap cancel its multiplier.
A word obtained by prepending $g$ to a record fails to be a record
only if its total tilted multiplier is at most one. Its untilted
multiplier is then at most one as well. Consequently
$$
              LB=B-1+D,\qquad
              0\le D\le\sum_{g\ge1}L_g B_{\le1/u_g}.
$$
In particular $\|D\|_3\ll\sum_g u_g^{2/3}<\infty$. The empty
suffix is included. This estimates the cost of dropping the
comparison to time zero on **every** branch simultaneously.

For $3/2\le p<2$, (7) gives
$\int B^p\ll(2-p)^{-1}$. Since $a_2=1$,
$$
 \begin{aligned}
 0\le\int\!\left((LB)^p-\sum_g(L_gB)^p\right)
 &= (1-a_p)\int B^p+\int\big((LB)^p-B^p\big)\\
 &\ll 1+\int (B+D+1)(D+1)\ll1 .
 \end{aligned}
$$
The last inequality uses Hölder with $B\in L^{3/2}$ and
$D\in L^3$. The integrands on the left are nonnegative.
For a summable list of nonnegative numbers the sum of its $p$-th
powers is continuous here up to $p=2$, by domination by a constant
times the list at each point. Fatou now gives
$$
                       \int\sum_{g\ne h} L_gB\,L_hB<\infty .    \tag{8}
$$
This step addresses products of conditional averages. Integrability
of just the limiting product would not by itself justify that limit.

Squaring $R_{n+1}=LR_n$, the diagonal contributes exactly
$\int R_n^2$. The other terms converge in integral by (7) and (8)
and dominated convergence on the product of Haar and counting
measures. Branch pullbacks preserve null sets on their cylinders.
The limit is $C$. It is positive by the lower linear bound in
(1) and Cesàro averaging. This proves the first two lines
of (6).

## A renewal equation on the real line

Write $X_g=L_gR$ and
$$
 \psi(x)=e^{2x}m\{R>e^x\},\qquad
 d(x)=e^{2x}\left(m\{R>e^x\}-\sum_g m\{X_g>e^x\}\right).
$$
Let $W$ take $\log u_g$ with probabilities
$u_g^2/3=3\cdot4^{-g}$. It has a finite absolute first moment
and mean $\gamma$. The cylinder change of variables gives exactly
$$
              \psi(x)=E\psi(x-W)+d(x).                         \tag{9}
$$
The function $\psi$ is bounded by (7) and is at most $e^{2x}$
on the left. Also $d\in L^1(\mathbb R)$, with integral $C/2$.
In fact at any point where $S=\sum X_g=R<\infty$, let $M$
be the largest summand, taking zero for an all-zero list. The
positive and negative parts of
$\mathbf{1}_{S>t}-\sum_g\mathbf{1}_{X_g>t}$, integrated against $t\,dt$,
have masses $(S^2-M^2)/2$ and
$(\sum X_g^2-M^2)/2$, respectively. The latter is at most
$M(S-M)/2$, hence both are bounded by a constant times the
pointwise cross sum. Their difference is exactly half that sum.
Tonelli for the two parts and $t=e^x$ prove the assertion.

Here is a direct renewal argument to handle the discrete log steps.
For any $\epsilon>0$ convolve (9) with a continuous nonnegative
kernel of mass one supported in $[-\epsilon,\epsilon]$.
Use $\Psi,d_0$ for the convolved functions. The function $\Psi$
is bounded and uniformly continuous, integrable on each left
half-line. The function $d_0$ tends to zero at positive infinity
and has integral $C/2$.

From any sequence $x_i\to+\infty$ one can pass to a subsequence
on which $\Psi(x_i+\cdot)$ converges locally uniformly to a bounded
continuous $f$. Bounded convergence in (9) gives
$f(x)=E f(x-W)$. This forces $f$ to be constant. Indeed the
sum of $n$ copies of $W$ equals $n\log3-H_n\log2$ under
$P_2$. The integer law of $H_n$ differs in total variation from
its unit translate by $O(n^{-1/2})$. Its masses
$\binom{h-1}{n-1}(3/4)^n(1/4)^{h-n}$, $h\ge n$, are unimodal
by their consecutive ratio, and the peak near $4n/3$ is
$O(n^{-1/2})$ by Stirling. Iterating the harmonic equation gives
$f(x+\log2)=f(x)$. Then one step gives $f(x+\log3)=f(x)$.
These periods generate a dense group by irrationality, so
continuity gives constancy.

To determine that constant, integrate the convolved equation up to
$x_i$. With oriented intervals this gives
$$
     \int_{-\infty}^{x_i}d_0(x)\,dx
                  = E\int_{x_i-W}^{x_i}\Psi(t)\,dt .
$$
The exchanges are valid by left integrability, boundedness and
$E|W|<\infty$. Dominated convergence on the right along the
subsequence gives $C/2=\gamma f(0)$. Thus every smoothed function
has limit $C/(2\gamma)$ at positive infinity.

Finally the tail probability in $\psi$ is nonincreasing in $x$.
Consequently
$$
 e^{-4\epsilon}\Psi(x+\epsilon)
          \le\psi(x)\le e^{4\epsilon}\Psi(x-\epsilon).
$$
Letting $x$ tend to infinity and then $\epsilon$ to zero proves
the third line of (6).

This constant controls overlap in the stationary residue law.
A Collatz trajectory can occupy a particular sequence of nested
arithmetic constraints. The calculation makes no assertion that
such a sequence has positive Haar probability.

## The largest finite density

Put $\lambda=3/2$. Then
$$
                  \lambda^j\le\max_v R_j(v)\ll\lambda^j .
$$
More precisely the contribution from gaps with $H_j-j\ge B$ is
$O(\lambda^j\, 2^{-B/20})$ uniformly in $j,B\ge0$ and in
the target $v$. This uses only integer spacing and composition
counts. No digit mixing or moment input is needed.

Indeed $w_j=\lambda^j2^{-E}$, where $E=H_j-j$ is the excess
over gaps all one. At fixed $j,E$ every compatible word has a
different $Y_j$, and they are spaced at least $w_j$ apart.
Multiply by $2^{H_j}$ and read the gaps backwards by valuations
to see distinctness. The congruence gives spacing $3^j$ for
these integer numerators. Thus a bound $Y_j/w_j\le U$ costs at
most $1+U$ words. In particular $Y_j/w_j\le2^E$, by the sum
of the geometric series with ratio $2/3$.

For $E\ge10$ put $r=\min(j,\lfloor E/10\rfloor)$. First
consider words having at most $9E/10$ excess in the last $r$
gaps. For $i>j-r$ the ratio $w_i/w_j$ is at most
$2^{9E/10}\lambda^{i-j}$. For $1\le i\le j-r$ use
$2^E\lambda^{i-j}$. The second part is empty if $r=j$.
Hence
$$
  Y_j/w_j \ll 2^{9E/10}+2^E\lambda^{-\lfloor E/10\rfloor}
                              \ll 2^{19E/20}
$$
since $\log_2\lambda>1/2$. Spacing gives the same upper bound
for the number of words of this kind.

For the rest, the first $j-r$ gaps have excess $e<E/10$.
Their congruence is already forced modulo $3^{j-r}$, giving
at most $1+2^e$ choices at each fixed $e$, including at most
one empty prefix. Even ignoring the congruence, the number of
choices for the last $r$ gaps is at most
$$
  \binom{E+r}{r}\le(\exp(1)(E+r)/r)^r
                  \le(11\exp(1))^{E/10}\le2^{E/2}.
$$
The penultimate
inequality follows by monotonicity of $t\log(\exp(1)(E+t)/t)$
for $t>0$. Sum over $e$ to get $O(2^{3E/5})$ words.

Multiplication by $\lambda^j2^{-E}$ and geometric summation give
the result, absorbing the bounded values of $E$. Gaps all one
give $Y_j=\lambda^j-1\equiv-1\bmod 3^j$, proving the lower
bound. Moreover, at $v=(1+3z)/2$ the first branch gives
$R_{j+1}(v)\ge\lambda R_j(z)$. Thus the normalized maxima
$\lambda^{-j}\max_v R_j(v)$ increase weakly to a finite
positive limit. This establishes the endpoint order without taking a limit
of estimates at finite $p$.

At a positive odd integer $y$, a compatible lift
$x=(y-Y_j)/w_j$ is a positive odd integer by successive inversion.
Thus $E\ge j\log_2\lambda-\log_2 y$. The resulting gain over
the maximum still allows a contribution proportional to $y$
from a single fixed $x$. The residue $-1$ in the lower bound
comes from the negative fixed point.
