---
name: theory/models_computation/tao_power_rate/L13786_real_offset_density/_proof
desc: |
  Pairing bits gives Fourier decay at real frequencies.
  Counting possible gap totals upgrades an integral estimate
  to a uniform one. Integer sampling then follows by inversion.
tags: []
sources: []
created: 2026-12-12T06:32:28Z
updated: 2026-12-12T06:32:28Z
---

# theory/models_computation/tao_power_rate/L13786_real_offset_density/_proof

[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|..]]

***

Use $\theta=\log_2 3$, $h=2-\theta$ and $e(t)=\exp(2\pi i t)$.
For one gap $g$ use the real affine map $x\mapsto(3x+1)/2^g$.
Weighting its density pushforward by $2^{-g}$ and summing gives
the operator $L$ on the card. Write $f_n=L^n F$ for $F$ as there.
The expected square root of the slope in one gap is
$$
              \alpha=\frac{\sqrt3}{2^{3/2}-1}<1 .
$$
Subadditivity of the square root shows that $Y$ has finite
half moment, hence converges almost surely. Its law $\mu$ is
stationary by conditioning on the first gap. Under identical
random updates from two initial laws with finite half moments,
the expected square root of the distance contracts by the factor
$\alpha$ per step. In particular $f_n(x)\,dx$ tends weakly to
$\mu$ and the half moments stay bounded.

## 1. A real frequency estimate with the number of ones fixed

For $n$ fair bits in forward order, each bit $b$ acts by
$x\mapsto(3^b x+b)/2$. Let $N_n$ be their sum and $U_n$ the
image of zero. If the ones are at positions
$0\le i_1<\cdots<i_q<n$, then
$$
                   2^n U_n=\sum_{l=1}^q 3^{q-l}2^{i_l}.
$$
These integers are distinct at fixed $q$. The lowest power
of two gives $i_1$, and one can subtract that term and repeat.
For real $\xi$ put
$$
 F_{n,q}(\xi)=\mathbb E[{\bf1}_{N_n=q} e(\xi U_n)],\qquad
 M_n(\xi)=\sum_q|F_{n,q}(\xi)|.
$$
We prove that for each $P>0$ some $\epsilon_P>0$ satisfies
$$
 M_n(\xi)\ll_P D^{-P},\qquad D=\log_2|\xi|\to\infty,\qquad
 n\ge(1-\epsilon_P)2D/h .                                       \tag{1}
$$

Read disjoint pairs starting at the end. Let $B_i$ be the count
in pair $i$ starting at zero and $Q_i=\sum_{l<i}B_l$. Set
$$
 A_i=|\xi|3^{Q_i}4^{-i}/4,\qquad A_{i+1}=3^{B_i}A_i/4 .
$$
Condition on the pair counts and any unpaired bit. Each mixed
pair has two equiprobable orders with the same slope and offsets
$1/4,1/2$. Its factor in absolute value is $|\cos(\pi A_i)|$.
Thus $M_n$ is at most the expectation of the product of these
factors over mixed pairs, using one otherwise.

Call $i$ separated if the distance of $A_i$ from the integers
exceeds $\eta=1/100$. This is known before pair $i$. If $W$
counts these indices and $a=(1+\cos(\pi\eta))/2<1$, the product
times $a^{-W}$ has expectation at most one by successive
conditioning. Indeed the mixed probability at each pair is
$1/2$. It suffices to prove for any fixed $C,P>0$,
$$
               \Pr(W\le C\ln D)\ll_{C,P}D^{-P}                  \tag{2}
$$
with sufficiently small $\epsilon_P$ allowed to depend on $C$
at this step. Then choose $C$ large in terms of $P$.

### Counting the separated indices

Put $T=D/h$. Use $J$ consecutive intervals of indices with
endpoints $\lfloor(1-2^{-j})T\rfloor$ for $0\le j\le J$,
where $J$ will be a large fixed integer. They fit for
$\epsilon_P\le2^{-J-1}$ and large $D$. Throughout them
$$
       \tfrac12 h(T-i)\le\log_2 A_i\le\tfrac32 h(T-i)           \tag{3}
$$
outside probability $O_J(e^{-c_J D})$, since $Q_i$ has law
$\operatorname{Bin}(2i,1/2)$ and $T-i\gg_J D$.
This follows by the binomial tail and a union bound.

In the first quarter of each interval choose
$\lfloor C\ln D\rfloor+1$ disjoint deterministic subintervals
of lengths $\gg_{C,J}D/\ln D$. On the event in (2) at least
one in each interval contains no separated indices. On any such
subinterval the nearest integers $n_k$ to $A_k$ satisfy
$4n_{k+1}=3^{B_k}n_k$ at consecutive indices, since
$(4+9)\eta<1$. At its first index $i$, on (3), we must have
$$
 n_i>0,\qquad D/\ln D\ll_{C,J} R=v_2(n_i)
                  \le\tfrac32 h(T-i)+1 .
$$
The lower bound follows by iterating the integer identity.
Let $l=\lfloor R/2\rfloor$, $\delta=R-2l$ and $u=n_i/2^R$.
For $S=\lfloor(\log_2 D)/10\rfloor$ the test through
$i+l+S$ stays in the original interval. If the left endpoint
is at distance $D_*$ from $T$, then the interval has length
$D_*/2+O(1)$ and the test ends at distance at most
$(1/8+3h/4)D_*+O(\ln D)$ from that endpoint, with coefficient
strictly less than $1/2$.

For each candidate $i$ condition only on the history before
pair $i$. Test the stated bounds on $n_i,R$ then, without
conditioning on the absence of separated indices later.
Now $Q=Q_{i+l}-Q_i$ is a fresh $\operatorname{Bin}(2l,1/2)$
variable. Fix the next $S$ pair counts independently and
write $q_s=Q_{i+l+s}-Q_{i+l}$. For $2\le s\le S$,
$$
         A_{i+l+s}=\frac{u3^{Q+q_s}}{2^{2s-\delta}}+O(e^{-c l})
$$
except on an event of probability $O(e^{-c' l})$. Indeed the
rounding error is at most $3^{Q+2s}4^{-l-s}/2$, exponentially
small for $Q\le1.1l$ in this range.

The law of $Q$ modulo $2^{2S}$ is bounded by a constant times
uniform. A unimodal mass with peak $p$ has mass on any class
modulo $b$ at most $1/b+2p$ by summing variation on consecutive
blocks of length $b$. Here $p\ll l^{-1/2}$ and $2^{2S}\le D^{1/5}$.
With a uniform exponent the powers of three modulo $2^k$ are
uniform on their subgroup for $3\le k\le2S$. Its order is
$2^{k-2}$, by $v_2(3^{2^a}-1)=a+2$ for $a\ge1$, proved by
successive squaring. Thus at each increase of $k$ by two the
conditional law gives four equally spaced lifts. Multiplication
by the known odd number $u3^{q_s}$ preserves these spacings.
For $s=3,\ldots,S$, conditional on the lower $2(s-1)-\delta$
bits of $3^Q$, at most one lift puts the displayed fraction
within $2\eta$ of an integer. These lower bits include the
information used by all preceding fraction tests. By exponential
Markov applied successively, the probability of fewer than $S/4$
fractions farther than $2\eta$ from the integers is $O(e^{-c''S})$.
For example the number within $2\eta$ has exponential moment at
parameter $\ln2$ at most $(5/4)^{S-2}$. The comparison to
uniform costs a constant, and we add back the rounding exception.

It follows that a fixed candidate passing the initial bounds and
seeing fewer than $S/4$ separated indices in its test costs
$O(D^{-c_0})$ for some absolute $c_0>0$, uniformly given the
history at the left endpoint of the interval. The union over
candidates costs at most half this exponent for large $D$.
On (2) and (3) all but at most $4C\ln D/S=O_C(1)$ of the
intervals require such a candidate. Each interval test is
decided by its right endpoint, so the conditional bounds multiply
for any specified intervals. Sum over at most $2^J$ choices,
then take $J$ sufficiently large in terms of $C,P$. This proves
(2) and (1).

## 2. A squared integral and continuous smoothing

For every $P>0$ there is $\delta_P>0$ such that for large $R$,
$$
 \int_R^{2R} M_n(\xi)^2\,d\xi\ll_P(\log_2 R)^{-P}
      \qquad(n\ge(1-\delta_P)2\log_2 R/h).                      \tag{4}
$$
Indeed put $D=\log_2 R$ and take the last $b=\lceil D\rceil+1$
bits in forward order. The affine decomposition gives
$$
 M_n(\xi)\le\sum_q |F_{b,q}(\xi)|M_{n-b}(\xi3^q2^{-b}).
$$
On $|q-b/2|\le c_P b$ the inner log frequency is
$D'=D-hb/2+O(1+\theta c_P b)$. Choose $c_P,\delta_P$ small
enough for (1) at exponent $P+2$ to apply. Indeed $D'\asymp D$
and it suffices that $\delta_P D+\theta c_P b+O(1)$ be at most
$\epsilon_{P+2}D'$. For the other counts use the inner bound one.
Fixed-count injectivity gives by orthogonality
$$
         \int_0^{2^b}|F_{b,q}(\xi)|^2\,d\xi=\Pr(N_b=q).
$$
The interval of integration in (4) lies within this period.
Cauchy-Schwarz over $q$ costs $b+1$ after squaring, and the
discarded binomial tail is exponentially small. This gives (4).

Write $J_n$ for the uniform probability density on
$[0,2^{-n^{1/4}}]$. We claim that for every $A>0$,
$$
                     \|f_n-f_n*J_n\|_1\ll_{A,F}n^{-A}.           \tag{5}
$$
Separate $f_n$ by the total $b$ of its $n$ gaps, calling the
contribution $W_b$. Each gap word has probability $2^{-b}$.
It gives a leading one and then $b-1$ bits of count $n-1$.
The deposit from the leading one is fixed, so with
$a_b=3^n2^{-b}$,
$$
    |\widehat W_b(\xi)|=\tfrac12|\widehat F(a_b\xi)|
                                       |F_{b-1,n-1}(\xi)|.
$$
Use the convention with character $e(\xi x)$.
Restrict to $|b-2n|\le\epsilon n$, costing exponentially small
mass otherwise by the gap tail, for any fixed small $\epsilon>0$.

For each retained $b$ consider the squared integral of
$\widehat W_b(1-\widehat J_n)$. At $|\xi|\le 2^{n^{1/4}/2}$
use $|1-\widehat J_n|\ll2^{-n^{1/4}}|\xi|$ and the unit bound
on $\widehat W_b$. From there to $R_*=2^{(h+2\epsilon)n}$ use
(4) on dyadic intervals and symmetry. Given any required inverse
power, first choose $P$ large and then $\epsilon$ sufficiently
small so that $b-1\ge(1-\delta_P)2\log_2 R_*/h$.
There are $O(n)$ intervals and each log frequency is
$\gg n^{1/4}$. Above $R_*$ use
$|\widehat F(a_b\xi)|\ll_F 1/(a_b|\xi|)$ by bounded variation.
This bound is exponentially small already at $R_*$. The squared
integral of the last factor $F_{b-1,n-1}$ over a period of
length $2^{b-1}$ is at most one. Use this on the first partial
period and sum inverse squares of the period indices thereafter.
This proves any required inverse power for the squared integral.

Apply Plancherel and sum over the $O(n)$ retained totals. To
pass to $L^1$, use Cauchy-Schwarz on a sufficiently large
polynomial length interval and the uniform half moment bound
on its complement. This proves (5). The same proof works for
$f_{n+1}$ with the same $J_n$. Couple both to the stationary law
with identical random gaps. The $L^1$ cost of translating $J_n$
by $v$ is at most $2\sqrt{2^{n^{1/4}}|v|}$. Thus both convolutions
are within $O_F(2^{n^{1/4}/2}\alpha^n)$ of $\mu*J_n$ in $L^1$.
Consequently
$$
                     \|f_n-f_{n+1}\|_1\ll_{A,F}n^{-A}.          \tag{6}
$$

## 3. Only polynomially many partial totals at a fixed point

Fix any real $x>0$. Read $n$ inverse gaps $g_i$ starting at
$x_0=x$, with $x_i=(2^{g_i}x_{i-1}-1)/3$. Use $H_i$ for the
successive totals and $H_0=0$. Consider all paths with
$1\le x_n\le2$. Every intermediate value is positive. Write
$2^{H_i}x=P_i+3^i x_i$, where $P_i$ is an integer. We have
$P_0=0$ and $P_{i+1}=2^{g_{i+1}}P_i+3^i$.
For $i<n$,
$$
 2^{-g_{i+1}}\le 3^i x_i
   =3^i2^{-g_{i+1}}(1+3x_{i+1})\le 2^{B-g_{i+1}},
                  \qquad B=4(n+1).                             \tag{7}
$$
Indeed $x_{i+1}+1\le3(3/2)^n$ by the forward recursion.

Use the binary expansion of $x$ with trailing zeros at dyadics.
Mark the fractional ones whose distance from the preceding
fractional one exceeds $B$, measuring from position zero for
the first. These marks are more than $B$ apart. When
$g_{i+1}>2B$, (7) makes $3^i x_i$ the nonzero fractional part
of $2^{H_i}x$. Its first one has absolute position
$$
                     H_{i+1}-B\le p\le H_{i+1}.
$$
Thus it is a mark and there is no one between $H_i$ and $p$.
In any step at most two marks are passed, also for short steps
of length at most $2B$. Every $H_i$ therefore lies in the union
of the intervals of length $2Bn+B$ starting at zero and at the
first $2n$ marks, using all marks if fewer exist. Indeed take
the last long step before or at $H_i$ and sum the remaining
short ones, or sum only short ones if there is no long step.
Hence for each fixed $x$ there are only $O(n^3)$ possible
values of the partial totals together, uniformly in $x$.

## 4. Uniform convergence

Take $b=\lfloor n/4\rfloor,\ a=n-b$ with $n$ large.
In $f_b$ and $f_{b+1}$ keep only total lengths at most $n$
and call the difference of the resulting functions $G$.
The omitted integrals are exponentially small by geometric
deviations. A term at $k$ gaps has variation
$3^{-k}\operatorname{Var}(F)$, and the number with total
at most $n$ is $\binom nk$ by choosing the partial totals.
Thus (6) gives
$$
        \|G\|_1\ll_{A,F}n^{-A},\qquad
        \operatorname{Var}(G)\ll_F 2^n3^{-b}.                    \tag{8}
$$

For each fixed outer total $H$ in $L^aG(x)$, the sampled
arguments are $(2^H x-P)/3^a$ with different integers $P$
by fixed-count injectivity. Thus their absolute contribution
including $3^{-a}$ is at most
$$
                       \|G\|_1+3^{-a}\operatorname{Var}(G)
$$
by comparing each grid value of $|G|$ with its integral
average on the interval to its right. Only $O(n^3)$ such
totals can contribute by Section 3, since every nonzero term
requires an extension to a full path with $n$ or $n+1$ gaps.
The second term is $O_F((2/3)^n)$ per total.

For the two discarded parts after applying $L^a$, fix the
full total $H>n$ and the full count $N=n$ or $n+1$. The
possible $P$ are distinct integers in an interval of length
$3^N$, since $1\le(2^H x-P)/3^N\le2$. On a discarded path
the first $n$ forward bits have at most $b+1$ ones because
the first $b$ or $b+1$ gaps occupy more than $n$ bits.
Those bits fix $P\bmod 2^n$ by the formula in Section 1,
since the full count $N$ is fixed. The contribution per
full total is therefore at most
$$
 3^{-N}\|F\|_{\sup}(1+3^N/2^n)
                  \sum_{l=0}^{b+1}\binom nl\ll_F e^{-c n}
$$
for an absolute $c>0$. Once again only polynomially many
totals occur at each $x$.

These bounds imply $\|f_n-f_{n+1}\|_{\sup}\ll_{A,F}n^{-A}$.
Each $f_n$ is bounded by the same counting and spacing at
fixed $n$. Sum the differences with a higher power to obtain
the uniform limit $f$ and (1) of the card. It represents
$\mu$ by testing weak convergence against continuous functions
of compact support. Each $f_n$ is left continuous on the line.
Indeed the zero extension is left continuous at zero and each
sum defining the next iterate is locally finite at every
positive point, by the finite upper support bound of the
previous iterate. A discontinuity at a positive point requires
that a finite inverse word take that point to zero. Such
points are of the form $P_i/2^{H_i}$ with $i\ge1$ and $P_i$
odd by the recursion in Section 3. None are integers. The
uniform limit inherits left continuity and continuity at
positive integers. Left continuity also makes this version of
the density independent of $F$.

## 5. Bounds at every point

For large $x$ put $v(x)=x^{-2}-4x^{-3}$. All arguments in
$Lv(x)$ are at least $(2x-1)/3$. Expanding in $1/(2^g x)$
and summing the geometric series gives
$$
         Lv(x)=x^{-2}+(6/7-36/7)x^{-3}+O(x^{-4})\le v(x).
$$
Choose $X>2$ sufficiently large for this to hold above $X$
and for $v$ to be positive from $(2X-1)/3$ onward. By uniform
boundedness choose $C$ so that $f_n\le Cv$ on $[(2X-1)/3,X]$
for every $n$. Also $f_0=0$ above $X$. Induction gives the
same upper bound on the full tail for every $n$.
Hence $f=Lf$ pointwise by dominated convergence.

By left continuity and total integral one, $f\ge\delta>0$
on some open interval in the positive line. From any $x>0$,
apply one inverse gap $G$ then $k$ inverse gaps of size one.
The last argument plus one is
$$
                      (2/3)^k(2^G x+2)/3 .
$$
It can be put inside the chosen interval translated by one.
Indeed the logarithms of $2^G x/3$ modulo $\ln(3/2)$ are dense
by irrationality of $\ln 2/\ln(3/2)$, and the additive two
contributes a vanishing logarithmic perturbation as $G$ grows.
All intermediate arguments are positive. The same choices work
on an open neighborhood of $x$, where iteration of $f=Lf$ gives
the lower bound $3^{-1-k}\delta$. A finite cover gives a positive
lower bound on every compact subinterval of the positive line.
Since $f(x)=f(2x)$ for $0<x\le1/2$ by the equation, this also
bounds $f$ below all the way to zero from the right.

Write $w(x)=x^2 f(x)$. At $x>X$,
$$
             w(x)\ge\sum_{g\ge1}3\cdot4^{-g} w((2^g x-1)/3).
$$
The displayed probabilities have mean gap $4/3<\log_2 3$.
The inverse walk with these probabilities stops almost surely
at or below $X$. Indeed until stopping its logarithm in base
two is bounded above by a walk starting at $\log_2 x$ with
independent increments $g-\log_2 3$ of negative mean.
At stopping the value lies in $[(2X-1)/3,X]$. Iterate the
inequality up to the stop or a fixed horizon, discard the
nonnegative surviving term and let the horizon grow. The compact
lower bound for $w$ proves the required lower bound on the tail.

## 6. Exact sampling

For an odd positive $q$, use the masses $Q_q F(y)=2F(y/q)/q$
on positive odd $y$. A return from the grid at denominator
$3q$ takes numerator $u$ to
$$
                 y=(u+q)/2^g,\qquad g=v_2(u+q).
$$
At fixed $y,g$ the unique candidate input is $2^g y-q$,
odd and with the prescribed gap whenever positive. Therefore
the push of $Q_{3q} F$ is exactly $Q_q LF$. No coprimality
between the displayed numerator and denominator is required.
Iteration sends $Q_{q3^n}F$ to $Q_q f_n$.

The initial total mass is $1+O_F(3^{-n}/q)$ by the variation
bound for the grid sum. For $1\le y\le q n^{A+1}$, use (1) of
the card with exponent $2A+2$ to compare $Q_q f_n$ and $Q_q f$.
For larger $y$ the common quadratic tail bound gives total
$O_F(n^{-A-1})$ for each. This proves the uniform estimate
and total mass one for $Q_q f$. The equivalence on the card
follows from strict positivity at every positive odd integer.
