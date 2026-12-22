---
name: theory/models_computation/tao_power_rate/L14123_mixing_at_a_fixed_reflected_level/_proof
desc: |
  Keep sparse binary observations while comparing the ternary
  digits, then couple the terminal states.
tags: []
sources: []
created: 2026-12-19T16:25:37Z
updated: 2026-12-19T16:29:18Z
---

# theory/models_computation/tao_power_rate/L14123_mixing_at_a_fixed_reflected_level/_proof

[[theory/models_computation/tao_power_rate/L14123_mixing_at_a_fixed_reflected_level/_index|..]]

***

## 1. The model rows

Start at $(k,A_0)$, where $k$ tends to infinity and
$1\le A_0\le 3^k2^{\lambda k}$ is an integer. Put
$\theta=\log_2 3$, $\gamma=1-\theta/2$ and take $h/k\to C>0$,
with $\lambda\ge0$ and $C$ fixed. At $(d,A)$ draw a fresh fair
bit $b$ and put
$$
 e=(A-b)\bmod 2,\qquad D=d+e-b,\qquad
 a=(3^e A+e+3^D b)/2 .
$$
Write $P$ for the transition to $(D,a)$ killed at level zero.
We use summed absolute mass $\|\cdot\|_1$. For total variation
distance between probability laws divide this norm by two,
putting the killed mass at a cemetery state.

Let $H_i$ be partial sums of independent gaps of law $2^{-g}$
on $g=1,2,\ldots$. Write $f$ for the real density of
$\sum_{i\ge1}3^{i-1}2^{-H_i}$, extended by zero on $x\le0$,
and put
$$
 R_j(a)=3^j\Pr\left(\sum_{i=1}^j3^{i-1}2^{-H_i}
                        \equiv a\bmod 3^j\right).
$$
These periodic functions have mean one. Use the same
$u=\lfloor\sqrt k\rfloor$ at every level. On $k/3\le d\le3k$
normalize the row
$$
 \mu_d(a)=3^{-d}f(a/3^d)R_u(a),\qquad a=1,2,\ldots
$$
to a probability $\nu_d$ on level $d$. Use arbitrary probability
rows elsewhere. For dates $t\asymp k$ write
$$
 q_t(d)=\frac{\exp(-(d-k)^2/t)}{\sqrt{\pi t}},\qquad
 \Pi_t=\sum_{d\ge1}q_t(d)\nu_d .
$$
The sum of the numerical weights is $1+o(1)$ by Gaussian
integration. We normalize them when using $\Pi_t$ as a
probability. This costs $o(1)$ in the estimates below.

### Sampling the real density

By [[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]],
$f(x)\ll(1+x)^{-2}$ for $x>0$, $Lf=f$ pointwise and
$$
 LF(x)=\frac13\sum_{g\ge1}F((2^g x-1)/3),\qquad
 \|L^l F-f\|_\infty\ll_{s,F}l^{-s}\quad(s>0)
$$
for a fixed smooth probability density $F$ supported in $[1,2]$.
Let $q=3^d$, $m=\lceil k^{1/4}\rceil$ and take any positive
integer $p$ with $\Delta=p/q\le3^{-m}$. Uniformly in the row
range and in $r\bmod p$, for each $M>0$ we have
$$
 \left|\Delta\sum_{a\equiv r\bmod p}f(a/q)-1\right|
 +\Delta\sum_{a\equiv r\bmod p}
       |f((a-1/2)/q)-f(a/q)|\ll_M k^{-M}.                    \tag{Grid}
$$
Both sums can run over the whole class by zero extension.

To prove this take $l=\lfloor k^{1/8}\rfloor$. In $L^l F$
keep only gaps at most $D_0=10(d+l+1)$, giving $G$. This
preserves every value on both grids. In fact a contributing
term has $x_0=a/q$ or $(a-1/2)/q$,
$x_i=(2^{g_i}x_{i-1}-1)/3$ and $1\le x_l\le2$.
Reading backwards gives $0<x_i$ and
$x_i+1\le3(3/2)^{l-i}$. The denominator of $x_{i-1}$ divides
$2q3^{i-1}$. Hence $2^{g_i}=(1+3x_i)/x_{i-1}$ forces
$g_i\le D_0$. Also
$$
 \operatorname{Var}(G)\le(D_0/3)^l\operatorname{Var}(F),
 \qquad \int(L^lF-G)\le l2^{-D_0},
$$
by affine substitution, since each gap contributes integral
weight $2^{-g}$.

Cut $G$ to $0<x\le k^{M+2}$. Its variation remains at most
$\exp(O(k^{1/8}\log k))$ since $0\le G\le L^l F\ll1$.
Both in the integral and in either grid sum with weight
$\Delta$, the absolute error against $f$ is $O_M(k^{-M})$.
Inside the cutoff use the supremum estimate with $s$ large
and the omitted integral bound. Outside use the quadratic
tail of $f$. For the cut function the integration error is at
most $\Delta$ times its variation by integrating on successive
cells. The same bound holds for the absolute shift sum since
the shifted intervals have disjoint interiors. This proves
(Grid) without assuming bounded variation of $f$.

Averaging (Grid) with weights $w(r)/p$ for any nonnegative
$p$-periodic $w$ gives the corresponding bounds on the full
grid with weights $w(a)/q$, with main term and error both
multiplied by the mean of $w$. In particular
$\|\mu_d\|_1=1+O_M(k^{-M})$ by $w=R_u$. Taking $p=3^{d-m}$
and using constancy of $R_u$ on each class also gives
$$
 \sum_{r\bmod p}
 \left|\nu_d(a\equiv r\bmod p)-p^{-1}R_u(r)\right|
       \ll_M k^{-M}.                                         \tag{Trits}
$$
On each block $jq<a\le(j+1)q$ for $j\ge0$, the unnormalized
mass is $O((1+j)^{-2})$ by periodicity. Thus
$\nu_d(a/q>L)\ll L^{-1}$ for $L\ge1$.

### Balance and propagation

We use [[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756(a1)]]
(E3) in the form
$$
 3^{-j}\sum_{a\bmod3^j}|R_j(a)-R_i(a)|\ll_s i^{-s}
                    \qquad(1\le i\le j,\ s>0).
$$
Consequently replacing $R_u$ by $R_{\lfloor k^{1/4}\rfloor}$
in a row costs $O_M(k^{-M})$ in absolute mass, also after
normalization. Apply (E3) on each block of length $q$ and
sum the quadratic envelope.

For $k/2\le D\le2k$ take $q=3^D$. The unique possible source
of $(D,a)$ for given $e,b$ has
$$
 d=D+b-e,\qquad A=(2a-e-qb)/3^e,\qquad
 A/3^d=\big(2(a-e/2)/q-b\big)/3^b.
$$
Integrality requires just $3^e\mid 2a-e$, and then the parity
condition holds. Nonpositive $A$ contribute zero. The residue
of $A$ modulo $3^u$ is independent of $b$. Splitting the
first term from $Lf=f$ gives $f(x)=f(2x)+f((2x-1)/3)/3$.
Thus summing over $b$ with the factor $1/2$ for the fresh bit
gives, for $\mu$ the sum of the unnormalized rows in range,
$$
 q(\mu P)_D(a)=\tfrac12R_u(2a)f(a/q)
   +\tfrac32[3\mid2a-1]R_u((2a-1)/3)f((a-1/2)/q).
$$
Use zero for the second summand when the divisibility fails.
On the ternary side the first gap is one with probability
$1/2$, and conditional on exceeding one its excess has the
original gap law. This gives
$$
 R_u(a)=\tfrac12R_u(2a)
        +\tfrac32[3\mid2a-1]R_{u-1}((2a-1)/3).
$$
The weight multiplying the shifted density has period $3^{u+1}$
and mean $1/2$. Removing the shift costs $O_M(k^{-M})$ in
summed absolute mass by (Grid). Replacing $R_u$ there by
$R_{u-1}$ costs the same by (E3), since on the allowed class
$(2a-1)/3$ runs once through all residues modulo $3^u$ per
period. Normalizing only involves the three possible source
levels and the target level. Hence for $\nu=\sum_{d\ge1}\nu_d$,
$$
                    \|(\nu P)_D-\nu_D\|_1\ll_M k^{-M}.
$$
The extended range of rows includes both neighbors even at
the ends of $[k/2,2k]$.

For any interval $I$ of integer levels inside $[k/2,2k]$ put
$\nu_I=\sum_{d\in I}\nu_d$. For $n\ge1$,
$$
 \|\nu_I P^n-\nu_I\|_1\ll_M\sqrt n+n|I|k^{-M}.                \tag{Interval}
$$
Indeed kill also on exit from $I$, giving $K_I$. The positive
part of $\nu_I K_I-\nu_I$ has mass $O_M(|I|k^{-M})$ by
balance and positivity. Telescoping and contraction multiply
this bound by at most $n$ for $K_I^n$. The level is a martingale
up to killing with increments bounded by one. A move occurs
exactly when $A$ is odd, with either sign equally likely.
From distance $r$ to the nearer outside level the exit
probability is at most $\min(1,n/r^2)$ by the maximal
inequality. Summing over starting levels costs $O(\sqrt n)$.
This bounds both the total mass loss and the cost of restoring
paths removed by the extra killing. The absolute norm before
restoration equals twice the positive excess plus the loss,
giving (Interval).

Take $n=\lfloor\epsilon k\rfloor$, $T=h-n$ for fixed
$0<\epsilon<C/2$. The tails of $q_T$ outside $[k/2,2k]$
are exponentially small. Within that interval its nonempty
superlevel sets are intervals, and $\max q_T\ll_C k^{-1/2}$.
Integrating (Interval) over the superlevel thresholds costs
$O_C(\sqrt\epsilon)+o(1)$ since the integral of their
cardinalities is $O(1)$. Also
$\sum_{d\ge1}|\partial_t q_t(d)|\ll 1/t$ for $T\le t\le h$
by the Gaussian second moment, so changing $T$ to $h$ costs
$O_C(\epsilon)$. Thus
$$
              \|\Pi_TP^n-\Pi_h\|_1\ll_C\sqrt\epsilon+o(1).
                                                               \tag{Flow}
$$

## 2. The level and the converse

Use the shortcut $\mathcal T x=(3^w x+w)/2$ for $w=x\bmod2$.
Use the same branches on signed rationals of odd denominator,
reducing modulo two by inversion.
Take $Y$ with uniform binary digits and $X=A_0-3^kY$. At any
finite precision this only needs a uniform binary residue.
Continue both streams even after killing, with departure bits
$e_i,b_i$ respectively and counts $E_t,B_t$ through dates
$0\le i<t$. Each stream
separately has independent fair bits. Indeed on each parity
branch the unread quotient has odd slope, and the initial
slope $-3^k$ is odd. For a bit word $w$ let $V_0=0$ and
$V_{i+1}(w)=(3^{w_i}V_i(w)+w_i)/2$. Then
$$
 \begin{aligned}
 \mathcal T^t X&=A_t-3^{d_t}\mathcal T^t Y,\qquad
 d_t=k+E_t-B_t,\\
 \frac{A_t}{3^{d_t}}&=
  3^{B_t}2^{-t}\frac{A_0}{3^k}+V_t(b)+3^{-d_t}V_t(e).
 \end{aligned}                                                \tag{Pair}
$$
The first equality gives the transition in §1 and the last
follows by expanding both affine iterates. For the unrestricted
streams the same formulas permit signed levels and intercepts
with odd denominator. For either fair word $w$,
$\sup_t\mathbb E\sqrt{V_t(w)}<\infty$ by subadditivity of the
square root and the multiplier mean $(1+\sqrt3)/(2\sqrt2)<1$.
The unrestricted level is still a martingale. By the bounded
increment inequality, through any $O(k)$ dates the probability
of ever leaving $[k/2,2k]$ is exponentially small.
Thus if $T/k\to c>0$ and $\lambda<\gamma c$, then
$A_T/3^{d_T}\le k^{10}$ except on probability $o(1)$.
Indeed the logarithm to base two of the initial term in
(Pair) is at most $\lambda k-\gamma T+O_{\Pr}(\sqrt k)$ by
the marginal binomial law, and the offsets have the stated
moment bound.

### The clock

Given the joint past, both bits are fair and their mismatch
indicator is predictable. In fact the unread part of
$\mathcal T^iY$ is uniform and the slope in (Pair) is an odd
unit. Put $m_t=\sum_{i<t}[e_i\ne b_i]$. We show
$m_t/t\to1/2$ in probability uniformly in the initial
intercept as $t\to\infty$. At any restart the slope
$-3^{d_i}$ is $5$ or $7\bmod8$, whereas every integral power
of three is $1$ or $3\bmod8$, including negative powers.
By [[theory/models_computation/tao_power_rate/L14102_affine_correlations_of_one_parity_bit/_index|L14102]]
(1), the conditional expectation of the product of the two
parity signs at lag $l$ is $o(1)$ as $l\to\infty$, uniformly
in the past. Reduce the slope and intercept modulo $2^{l+1}$
to apply that estimate. Split the $t$ dates into blocks of
length $\lfloor\sqrt t\rfloor$. In each full block the
conditional expected move count is half its length plus
$o(\sqrt t)$ by averaging the lag estimates. Subtract these
conditional means. The resulting martingale differences have
total variance $O(t^{3/2})$, and the unfinished block costs
$O(\sqrt t)$. This proves the assertion.

The centered vector of counts has predictable covariance
matrix with diagonal entries $t/4$ and off-diagonal entries
$(t-2m_t)/4$. Thus
$$
 \frac2{\sqrt t}(E_t-t/2,B_t-t/2)\ \Longrightarrow\ (U,V)
$$
for independent standard normals $U,V$. Indeed, for a fixed
test vector $(v,w)$ each step of the scaled characteristic
function has conditional factor $\cos((v+w)/\sqrt t)$ on
agreement and $\cos((v-w)/\sqrt t)$ on a move. Dividing the
successive complex exponentials by the accumulated factors
gives a martingale of mean one, bounded uniformly for large
$t$ since each factor is $1+O_{v,w}(1/t)$. The product of
the factors tends in probability to
$\exp(-(v^2+w^2)/2)$ by the clock estimate. This gives the
claimed limit on taking expectations. In particular at
$t/k\to c>0$, $(d_t-k)/\sqrt k$ tends to the centered normal
of variance $c/2$, the weak limit from $q_t$. These limits
hold along arbitrary sequences of initial intercepts.

### Two tests on the same sample

Let $\mathcal S_h$ be the actual surviving support at date $h$.
Its size is at most $2^h$. Consider the two events
$$
 (d,a)\in\mathcal S_h,\quad d>h/\theta+k^{1/3},
 \qquad\text{and}\qquad a/3^d>2^{k^{1/3}} .
$$
Both have model probability $o(1)$. For the first, restrict
to the central levels $[k/2,2k]$ and replace $R_u$ by
$R_{\lfloor k^{1/4}\rfloor}$ as in §1. Since $R_i\le3^i$
and $f$ is bounded, the mass on this support is at most
$$
 O\left(2^h3^{-h/\theta-k^{1/3}+\lfloor k^{1/4}\rfloor}\right)
 +o(1)=o(1).
$$
For the second use the row tail bound. On the actual path the
first test only requires the displayed level inequality and
survival. The second holds on survival whenever
$$
 \log_2(A_0/3^k)-\gamma h+\theta(B_h-h/2)>k^{1/3}
$$
by nonnegativity in (Pair).

If $C<\theta$ the first event thus has probability tending
to one for every start, uniformly. The same support argument
works for $h\to\infty$ with $h=o(k)$ since the Gaussian
still has mass $1+o(1)$ concentrated in $[k/2,2k]$.
If $\liminf k^{-1}\log_2(A_0/3^k)>\gamma C$ the second has
probability tending to one. This includes the largest start
$A_0=\lfloor3^k2^{\lambda k}\rfloor$ when $\lambda>\gamma C$.
In either case the total variation distance tends to one.
In particular no fixed $C$ works uniformly over all fixed
exponential bounds on the initial size.

Now suppose $h=Ck+z\sqrt k+o(\sqrt k)$ with fixed real $z$.
For $C=\theta$ include the event
$U-V>2z/(\theta\sqrt C)$ for every start. For
$\lambda=\gamma C$ at the largest start include the event
$V>2\gamma z/(\theta\sqrt C)$. The limiting lower distance
is at least the probability of the union of the applicable
events. Indeed the sufficient inequalities on the actual
sample converge jointly to these tests by (Pair) and the
vector limit, with boundary probability zero. Killing costs
$o(1)$ and the model gives their union vanishing mass.
At the simultaneous boundary with $z=0$ the complement is
$U\le V\le0$ of probability $1/8$, giving the lower bound
$7/8$. This is a lower estimate only within the window.

## 3. A sparse set of binary observations

The starting intercept can still affect the high trits when
the duration is below $2k$. Keep the entire $X$ word in a
single Fourier calculation. The extra observations of $Y$
below will suffice to approximate its total count in §6.
The argument uses the character tests from L13793 and the
projection method of L13794. All errors in §§3 to 6 are
uniform in the initial positive integer $A_0$. Its size
will matter in §7.

Take $T/k\to c>\theta$, $Q=\lceil k+2k^{.6}\rceil$,
$u=\lfloor\sqrt k\rfloor$. Here $T$ is a duration. Use the unrestricted fair
pair through $T$ steps. Let $j=E_T$, $M=2^T V_T(e)$ and
$$
        Z=2^{-T}(M+3^j A_0)\pmod {3^Q}.
$$
The input $Y$ is uniform modulo $2^T$. At the true level
$d=k+j-B_T>0$, the actual intercept agrees with this expression
through $\min(d,Q)$ trits. Further,
$$
          Y\equiv (M+3^j A_0)/3^{k+j}\pmod {2^T}.                \tag{A}
$$
This follows from $X=A_0-3^kY$ and the affine formula on $X$.
All modular divisions use units of the indicated modulus.

Fix a small $\eta>0$. Use finitely many separated intervals
$[t_i,T_i)$ with even endpoints, length $l_i=T_i-t_i$, and
$T_i\le T-\eta k$. Require lengths and nonzero separations,
including from zero, to be proportional to $k$. At $t_i=0$
put $p_i=0$, otherwise put $p_i=t_i/2-\lceil k^{2/3}\rceil$.
Observe
$$
      W_i=\lfloor 3^{p_i}Y/2^{t_i}\rfloor\bmod 2^{l_i}.
$$
Given $c,\eta$, if $\sum_i l_i\le \varepsilon k$ for a sufficiently
small fixed $\varepsilon>0$, the law of $(Z,j,(W_i))$
is within $o(1)$ in absolute mass norm of
$$
          3^{-Q}R_u(z)\ \otimes\ \mathcal L(j,(W_i)).             \tag{B}
$$
There is no independence assumption within the second factor.
Bounds may depend on the fixed subdivision. Touching cells of
a finer regular partition can be joined into one observation at
the left endpoint, with its fractional part retained to the
partitions described below.

It suffices to delete the frequencies of conductor above
$3^{\lfloor .98q\rfloor}$ in the $Z$ coordinate at each of a fixed
number of stages, starting at $q=Q$ and replacing $q$ by
$\lfloor .98q\rfloor$ until $q\le\eta k/10$. Each operation is
uniform lifting, contractive in absolute mass. Thus
$\eta k/20\le q\le Q$ throughout. At the last precision use a
suffix of length $\lfloor\eta k/2\rfloor$, disjoint from all
observations. Its $X$ word is fair independent of earlier bits.
Its first $q$ ones read backwards fit with exponentially small
failure. Read their successive gaps, writing $H_q$ for the
total. Apply L13756 (E2) to keep the duration and the
first $u$ trits while replacing all higher trits through
$q$ by uniform ones at cost $o(1)$. The low trits use only
the first $u$ gaps. Replace the contribution of those gaps
to $H_q$ by an independent copy. The error is
$O(\sqrt{u/q})$ by the $O(\sqrt u)$ mean absolute change
and unimodality with peak $O(q^{-1/2})$ for the remaining
duration. On fitting, add a fresh binomial count for the
remaining dates in the suffix. This makes the trits
independent of the suffix count up to $o(1)$, with density
$R_u$. On fitting, all contributions from earlier
bits and $A_0$ vanish at that precision. This proves (B) once the
deletion step is established.

For $t_i>0$ use a circle observation $3^{p_i}Y/2^{T_i}\bmod1$
and add independent Fejér noise of degree
$\lfloor2^{l_i+\zeta k}\rfloor-1$ for a sufficiently small
fixed $\zeta>0$. The original coordinate is uniform on its full
binary grid. A partition with $2^{l_i+o(k)}$ endpoints is unchanged
except with probability $o(1)$, by the tail bound outside
$2^{-l_i-\zeta k/2}$ and grid counting near the boundaries.
For touching cells in one joined run, the later observations are
floors with multiplier $3^{p_{i'}-p_i}2^{-(t_{i'}-t_i)}<1$
on the real argument at the run start. Given the integer word
there is at most one extra fractional cut per later cell.
At zero keep the discrete observation exactly, since the
fraction is zero. The same error estimates hold after lifting
in the $Z$ coordinate as the observation marginal is unchanged.

With $j$ fixed, the coefficients to delete have absolute value
bounded by the absolute value of the expectation of
$$
        {\bf1}_{E_T=j}\exp(2\pi\mathrm i fM),\qquad
        f=\frac{a}{3^q}+\sum_i\frac{h_i d_i}{2^{T_i}},\qquad
        d_i\equiv3^{-n_i}\pmod {2^{T_i}},\quad n_i=k+j-p_i.      \tag{C}
$$
In (C), $f$ denotes a frequency, distinct from the real density.
Take $a,d_i$ to be least nonnegative representatives.
At this $j$ the initial intercept contributes only a scalar
of modulus one, by (A) and the definition of $Z$. The smoothing
multipliers have modulus at most one. Here $a$ includes the
factor $2^{-T}$ modulo $3^q$, and $v_3(a)<q-\lfloor .98q\rfloor$.
Take $|h_i|\le 2^{l_i+\zeta k}$, with the initial discrete
frequency in $[0,2^{l_i})$. Formula (C) uses (A). We retain only
$|j-T/2|\le k^{.51}$, at negligible cost. Uniformly in this
range $n_i-q\ge\eta k/3$ eventually.

## 4. Choice of cuts and cancellation

Write $b$ for a cut date in this section and the next. Use
binary logarithms unless specified otherwise. Write
$\sigma=\lfloor s k\rfloor$ for fixed $s>0$ sufficiently small
that
$$
  100\sigma<\min(T-\theta Q,\eta k/20).
$$
Take $\sum_i l_i\le10^{-6}\sigma$, and $\zeta k$ smaller
than all positive gaps by a factor of 100 and so small that
$\sum_i(l_i+2\zeta k)\le10^{-5}\sigma$.

Read the $X$ parity word backwards. A cut at original date $b$
has a reversed head of length $L=T-b$. Construct a list of cuts
$b_0<\cdots<b_m$ with
$$
 \theta q+\sigma\le T-b_0\le\theta q+2\sigma,\qquad
 T-b_m=\lfloor\sigma/2\rfloor .
$$
Take $w=\lfloor\omega k\rfloor$ for a small fixed $\omega>0$
and $v=\lfloor w/10000\rfloor$. No observation meets $[b-4w,b)$
or straddles a cut. More precisely, every observation ends by
$b-4w$ or starts at least $w$ after $b$. Consecutive steps
$\Delta$ are between $w/4$ and $w/2$, except when crossing an
observation, in which case $\Delta=l_i+5w$ from $t_i-w$
to $T_i+4w$. One can take $w$ smaller than all positive gaps
and lengths by an arbitrarily large fixed factor and
$(1+\#\{i\})w\le10^{-6}\sigma$. There is room to pick $b_0$
in the indicated interval away from all observations and their
edges, then subdivide each free stretch. After choosing $w$, shrink
$\zeta$ also to satisfy $\zeta k<w/100$. The number of cuts
is bounded independently of $k$.
In particular every $\Delta<10^{-4}\sigma$.

With $J$ the reversed head count, impose at each cut
$|J-L/2|\le(m+2-i)k^{.51}$ at $b_i$. At the shortest head
impose also that its real offset is at most $k$ and split into
layers $[0,1]$ and $(K/2,K]$ as in L13793 proof §2, writing
$K=1$ for the first. Discarded mass is $o(1)$ by binomial
tails and the offset tail there. For every longer selected head
the offset is at most $2K$ since each added piece has length
$\Delta<10^{-4}\sigma$ and the slope at its preceding head
is $2^{-\gamma L+o(k)}$ with $L\ge\sigma/2-O(1)$.
Once a head passes its tests, the unrestricted probability
of failing tests on longer heads is exponentially small in
$k^{.02}$ by the increasing tolerances. This assertion precedes
conditioning on $j$.

Call a cut exceptional at $f$ if for some integer $J$ with
$|J-L/2|\le 2v$ and an integer $D$,
$$
               |2^b3^J f-2^w D|\le 2^v .                     \tag{D}
$$
This classification does not depend on the frequencies of
observations ending by $b-4w$. Two facts are proved below.

* Every frequency (C) has a first nonexceptional cut.
* At any such cut $b$, the points $2^b f\bmod1$, indexed
  only by $a$ and the **late** frequencies ($t_i\ge b+w$),
  have spacing at least $2^{-L}$. Include an index if some
  early frequencies give this first nonexceptional cut.
  Two projected indices may use different early frequencies
  as witnesses. The spacing assertion includes this case.

Fix a projected index by existence of its own witnessing
extension. For the head phase and the fresh bits in the cancellation
test we may now set the early frequencies to zero. This preserves nonexceptionality at $b$ and the head
phase since $2^b$ times the frequency change is a multiple of
$2^{4w}$. It need not preserve exceptionality at earlier cuts.
In §5 we keep the two original extensions when proving spacing.

For the head of count $J$ write $M_H=2^L V_H$ for its integral
numerator, with $V_H$ computed in the original chronological
order. Then
$$
          M=2^b M_H+3^J M_S
$$
with $M_S$ the analogous numerator of the first $b$ original
dates. Thus the head character uses $2^b f$ and the remaining
character uses $3^J f$. At a nonexceptional cut, fix $J$ in
the selected range, $a$ and the late frequencies. For the
remaining expectation at count $j-J$, with the longer-head
tests imposed, the sum of squared moduli over **all early**
frequencies is $O(k^{-1.98})$.

Here are the details. The early characters on $M_S$ are,
up to constants on the count event, characters on
$Y\bmod 2^{b-4w}$ by (A). Indeed $M\equiv3^J M_S\bmod2^b$.
More explicitly, on the prescribed count
$3^J M_S\equiv3^{k+j}Y-3^jA_0\bmod2^b$.
The multiplier for observation $i$ on the suffix is therefore,
up to a unit scalar, $\exp(2\pi\mathrm i h_i3^{p_i}Y/2^{T_i})$.
Equivalently take a fresh fair $Y$ in these $b$ dates and use
$X=A_0-3^kY$. The early characters are orthogonal. In a
nonzero difference the latest nonzero $h_i$ has a uniquely
largest binary denominator after reduction, since the observation
intervals are separated. For a positive start its denominator
exponent is at least $t_i-\zeta k-1$, greater than all earlier
$T_{i'}$. A difference in the discrete initial character
alone is nonzero by the chosen representatives.

Let $f_0$ have all early frequencies set to zero. Let $G$ be
$\exp(2\pi\mathrm i\,3^J f_0 M_S)$ times the indicator of
the count and the remaining longer-head tests. Thus Bessel
bounds the early square sum by
$$
         \mathbb E|\mathbb E[G\mid Y\bmod 2^{b-4w}]|^2.
$$
Removing the longer-head tests costs exponentially little
in this norm by contraction and the unconditional tail
estimate. The count remains an indicator inside the expectation.

The last $4w$ chronological $X$ bits are fresh. Given their
count, the contribution from the fixed earlier word depends
only on that count. For the fresh piece, after $t\le v$ bits
read backwards and $r$ ones, write
$2^{b-t}3^{J+r} f=I+\alpha$ with nearest integer $I$,
$|\alpha|\le1/2$. Necessarily $I\ne0$ and $1+v_2(I)\le w$,
or (D) holds after multiplying by $2^t$. Put $n=1+v_2(I)$.
The next $n$ reversed bits of offset $y$ contribute exactly
$(-1)^{\text{last bit}}\exp(2\pi\mathrm i\alpha y)$, since
$2^n y$ is integral with that parity. When $n=1$ instead
take two bits, whose mixed phases differ by $(I+\alpha)/4$.
Thus the proof of L13793 §3 applies to this real frequency.
For clarity, normalize the continuation, a function of the
count, to have modulus at most one. For $n\ge2$ the mixed
last pair has opposite signs and the same count. Its offsets
differ by a quarter of the preceding slope, of mean one.
Thus its cost after averaging is at most $\pi/16$, in addition
to $1/2$ for equal bits. For $n=1$ the mixed phases are at
least $1/8$ of a turn apart, so the cost including equal bits
is at most $(1+\cos(\pi/8))/2<.97$.

At $n\ge k^{.98}$ freeze the real phase before the last
$m'=\lfloor n/2\rfloor$ bits. The cost is
$O(((1+\sqrt3)/(2\sqrt2))^{n-m'})$ by the half moment in §2
and the square root bound for the change of the exponential.
Given $r'$ ones among these last bits the mean last sign is
$1-2r'/m'$, of mean absolute value at most $1/\sqrt{m'}$.
Thus a large test gives $O(k^{-.49})$ times the maximum
continuation magnitude.
Stop at the first large test or $\lceil100\ln k\rceil$ tests.
Before each test $t=o(k)<v$, and afterwards at least $2w$
fresh bits remain. Their prescribed count costs $O(k^{-1/2})$
by the binomial peak. The resulting $O(k^{-.99})$ bound
uniform in the early bits proves the Bessel assertion.

For a head count $J$ let $F_J$ be the exponential sum in
$M_H$ weighted by $2^{-L}$ over heads in this layer satisfying
the tests through this length. At fixed count the numerators
are distinct by stripping the last reversed bit, as in L13793 §5.
The degree is at most $2^{L+1}K$. The sum of squared $L^2$
norms over counts is $O(2^{-L}/K)$ by the layer mass.
Hence spacing and the same disjoint-arc derivative estimate
as in that proof give
$$
         \sum_{a,h_{\rm late}}\sum_J |F_J(2^b f)|^2\ll 1
$$
in the group using this cut. Cauchy over $O(k^{.51})$ head
counts and the Bessel estimate give $O(k^{.51-1.98})$ for
the sum of squared deleted coefficients at fixed $j$, cut
and layer. For each projected index the head is counted once, using
existence of the earlier witnesses. Enlarge the set of early
frequencies only in the suffix square sum for Bessel. The
earlier exceptional tests need not hold on this enlarged set. Parseval
on the joint grid and circles, then Cauchy and summing over
$j$, cuts and layers, give $O(k^{-.225}\log k)$ in absolute
mass, plus discarded tails. This proves (B) subject to spacing.

## 5. Spacing with the binary observations

Use the finite-place rational Subspace Theorem at $\infty,2,3$
in the following way. All coordinates below are nonzero rationals
with denominators supported on two and three, and numerators and
denominators at most $2^{O(k)}$. Clearing the common denominator
does not alter the product of absolute values over the three
places. With fixed independent forms at each place, a product
$\le 2^{-\delta k}$ for fixed $\delta>0$ forces a fixed nonzero
rational linear relation on a subsequence. In dimension one
the product on a nonzero integer cannot tend to zero. We can
always pass to a subsequence fixing the finite lists of indices,
omitting zero coordinates, and fixing the forms used. Thus
when a list has no fixed relation on any subsequence, a product
saving of this size is impossible.

First record the propagation of (D). For an exceptional initial
stretch choose any witnesses $J_i,D_i$ at its cuts. The $J_i$
strictly decrease by $\Delta/2+O(v)$ at successive cuts.
Put
$$
      U_i=2^{b_i}3^q f-2^w3^{q-J_i}D_i,\qquad
      |U_i|\le 2^v 3^{q-J_i}.
$$
Then
$$
       2^\Delta U_{i-1}-U_i
             =2^w3^{q-J_{i-1}}m_i,\qquad
       |m_i|\le 2^{\Delta+v-w}+2^{v-w}3^{J_{i-1}-J_i}             \tag{E}
$$
with $m_i$ integral. It is zero on each ordinary step.
At a crossing its bit length is at most $\Delta-w+10v+3$.
These estimates also apply when two initial stretches are
subtracted, provided each exponent $J_i$ in the bound and
power of three is replaced by the larger witness at that
cut. Explicitly use $J_i=\max_r J_i^{(r)}$ and
$$
 D_i=3^{J_i-J_i^{(1)}}D_i^{(1)}-3^{J_i-J_i^{(2)}}D_i^{(2)}.
$$
Then $m_i=3^{J_{i-1}-J_i}D_i-2^\Delta D_{i-1}$ is integral.
The error on $U_i$ is at most
$2^{v+1}3^{4v}3^{q-J_i}\le 2^{10v}3^{q-J_i}$.
Thus $m_i$ still vanishes on ordinary steps, and at crossings
one may use $\Delta-w+30v+5$ for the bit length. Keep one set of witnesses when treating a single
frequency, and use this convention throughout for a difference.

Let $b$ be the current cut, after at least one exceptional cut,
$b'$ the last preceding exceptional cut, and $J'$ its count
witness. Define $\Delta_*=b-b'$, and
$$
     H=b-b_0+w,\qquad
     P_i=2^{b-b_i+w}3^{q-J_{i-1}}m_i
$$
for each nonzero crossing term through $b'$. At the last cut
of an all-exceptional list we instead include that cut in the
propagation, putting $b'=b$, $\Delta_*=0$, $J'=J_m$.
The observation terms at $b$ are
$$
                 S_i=h_i\,2^{b-T_i}3^{q-n_i}
$$
for nonzero $h_i$, now allowing frequency differences. Omit
observations ending at or before $b_0-4w$. Each remaining
one is either late ($t_i\ge b+w$) or intermediate (ends by
$b-4w$). The $d_i$ in (C) need only be fixed modulo $2^{T_i}$.
Since $b_0\ge w$, they can be replaced by $3^{-n_i}$ in
the following congruence at two, interpreted on rationals.
Iterating (E) gives
$$
            2^{\Delta_*} U_{b'}+\sum P_i-\sum S_i
                      \equiv0\pmod {2^H}.                       \tag{F}
$$
Here $U_{b'}$ means the $U_i$ at the cut $b'$. In fact the sum
before subtracting the $S_i$ is $2^{b-b_0}U_0$, and its
first term is $2^b3^q f$. The ternary character contributes
a multiple of $2^b$. Every omitted observation contributes a
multiple of $2^H$. If the step from $b'$ to $b$ crosses
an observation, its intermediate $S_i$ is included in (F)
even though the propagation of (E) stopped at $b'$.

Here are useful independence checks. The total log cost
$$
      \sum\log_2|h_i|+\sum\log_2|m_i| < .001\sigma               \tag{G}
$$
follows from the length budgets, even for differences. The
$S_i$ alone admit no fixed relation. Their valuations at two
lie in $[b-T_i,b-t_i+\zeta k+1]$, separated by a positive
multiple of $k$. Similarly the $P_i$ alone have valuations
in $[b-b_i+w,b-b_{i-1}+30v+5]$ with linear separation.
At three each $S_i$ has valuation below $-\eta k/4$ for
large $k$. No fixed nontrivial linear combination of $S_i$
can be integral at three. Otherwise replace one contributing
coordinate form at three by that combination and keep all
other forms coordinate forms. The product is at most
$2^{.001\sigma}3^{-\eta k/4}$ up to a constant, contradicting
independence. All $P_i$ have valuation at three at least
$q-J_0>.18q$. Thus the combined list $S_i,P_i$ is independent
in this same subsequence sense.

**The last cut.** If every cut is exceptional there are no
late observations at the end. Set $E=U_m$. It has valuation
$v_3(a)<.03q$ since the binary part of $f$ acquires $3^q$
and the subtracted multiple contains $3^{q-J_m}$. Thus
$E,S_i,P_i$ remain independent, by first using the assertion
about $S_i$ at three and then comparing $E$ with $P_i$ there.
At two replace the $E$ form by (F), keeping the other forms
at all places, including $E$ at infinity and three. The
log product is at most
$$
     .001\sigma + v+\theta(q-J_m)-H < -.4\sigma ,
$$
since $H=L_0-L_m+w$, $L_i=T-b_i$,
$L_0\ge\theta q+\sigma$ and $L_m\le\sigma/2$. This proves
the existence of a nonexceptional cut.

**Comparison of two projected frequencies.** At a fixed cut $b$ take two
different projected indices $(a,h_{\rm late})$ with the same $j$.
For each choose **its own** early frequencies giving that first
nonexceptional cut. Take their difference $f$ in (C), using the
same $d_i$ in both. Every earlier cut was exceptional for each
full frequency. Apply (E) to the difference of those two lists
of witnesses, including all intermediate binary characters.
No lower bound on the conductor of the difference is used. Suppose
$2^b f=z+\delta$ with $z$ integral and $|\delta|\le2^{-L}$.
Write
$$
         X_*=3^q\delta-\sum_{\rm late}S_i.
$$
It is integral at two, since $2^b 3^q f-\sum_{\rm late}S_i$
is. Its size satisfies
$$
                    |X_*|\le 2\cdot 3^q 2^{-L}.                \tag{H}
$$
Indeed $|S_i|\le 2^{b-t_i+\zeta k+1}3^{q-n_i}$ for late
terms, and $n_i-q\ge (T-t_i)/2-o(k)$ as $q\le Q$.
Thus $\log_2 |S_i|\le-(\theta/2)L+\zeta k+o(k)$,
while $\theta q-\gamma L\gg k$ on these cuts.
If any late term occurs, it is impossible that $X_*=0$
since $X_*+\sum_{\rm late}S_i$ is integral at three.
Without a late term, vanishing would require $a=0\bmod 3^q$
for the difference by coprimality, also excluded.

The list $X_*,S_i,P_i$ has no fixed relation. In a relation
the late $S_i$ have distinct negative valuations at two
separated from each other and all other coordinates by
positive multiples of $k$. Their coefficients must vanish.
At three substitute $X_*=3^q\delta-\sum_{\rm late}S_i$.
The first term is integral there. If there were a late term,
the combination of the $S_i$ at three now forces the coefficient
of $X_*$ to vanish as well. If there is none, $X_*$ is an
integer, all $S_i$ coefficients must vanish, and it remains
to rule out $X_*$ equal to a fixed combination of $P_i$.
Each such term has
$$
 \log_2 |P_i|
 \ge b-b_i+w+\theta(q-J_{i-1})
 \ge \theta q-(\theta/2)L- .001\sigma .
$$
This uses $T-b_{i-1}=L+(b-b_i)+\Delta$ and the bound on
$\Delta$. By (H) the proposed combination is smaller than
each participating term by a factor at most
$2^{1-\gamma L+.001\sigma}$. Replacing a participating
coordinate at infinity by that combination and using (G)
contradicts independence of the $P_i$ since
$L\ge\sigma/2-O(1)$. This proves the claim.

At $b=b_0$ use only $X_*,S_i$ with late terms. Replace the
$X_*$ form at three by $X_*+\sum_{\rm late}S_i$. Its local
absolute value is at most one, and $X_*$ is integral at two.
The log product is at most $1+\theta q-L_0+.001\sigma$,
a contradiction.

At a later cut set
$$
       E=2^{\Delta_*}U_{b'}-\sum_{\rm late} S_i .
$$
The following bounds follow respectively from (D), the
definition of $X_*$ and (F).
$$
 \begin{aligned}
 |E|&\le 2^{\Delta_*+10v+2}3^{q-J'},\\
 v_3(E-X_*)&\ge q-J',\\
 v_2(E+\sum P_i-\sum_{\rm intermediate}S_i)&\ge H .
 \end{aligned}                                                 \tag{I}
$$
In the second line the difference is
$3^q z-2^{\Delta_*+w}3^{q-J'}D'$.
If $E$ is independent of $X_*,S_i,P_i$, use the third line
as the $E$ form at two. At three use $E-X_*$ and
$X_*+\sum_{\rm late}S_i$ for $E,X_*$. All other forms are
coordinates. By (G), (H), (I) the log product is at most
$$
         .001\sigma +3+\Delta_*+10v+\theta q-L-H
                     < -.9\sigma .
$$
This forces a relation. Consequently, after subselection,
$E=\alpha X_*+\sum c_iS_i+\sum d'_iP_i$ for fixed rationals,
including the possible identity $E=0$.
If $\alpha\ne0$, use the last line of (I) as the $X_*$ form
at two on the shorter independent list, and
$X_*+\sum_{\rm late}S_i$ at three. After substitution the change
at two has determinant $\alpha$ and the log product is at most
$1+.001\sigma+\theta q-L-H<-.9\sigma$ by $L+H=L_0+w$.
If $\alpha=0$, use $X_*-E$ after substitution as the
$X_*$ form at three, with determinant one. Use ordinary
coordinates at two. The log product
is now at most
$$
       .001\sigma+1+\theta J'-L<-.05\sigma
$$
since $J'\le(L+\Delta_*)/2+2v$. Both contradict independence.
This proves the asserted spacing, including arbitrary choices
of early frequencies witnessing earlier exceptional cuts.

## 6. From sparse observations to the level

Keep $T/k\to c>\theta$ and the notation of (A) and (B).
Let $\rho_Q(z)=3^{-Q}R_u(z)$ on residues modulo $3^Q$.
The aim is to replace $Z$ by an independent draw from
$\rho_Q$ while retaining the level on a fixed mesh at
scale $\sqrt k$. We use the projection argument of
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_proof|L13794, proof §§3 to 5]]
with the sparse estimate (B).

Write $J_l(y)$ for the odd count in $l$ steps from $y$.
We recall the two comparisons on common bits from
[[theory/models_computation/tao_power_rate/L14121_three_sites_at_prescribed_shifts/_proof|L14121, proof §1]].
They use only
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]].
For $y$ uniform modulo $2^l$ and integers $g\ge0$ and $I$,
the states from $y$ and $3^gy+I$ agree at time $l$ with
$$
               J_l(y)=g+J_l(3^gy+I)
$$
except with probability $O((1+g+\sqrt{\log(2+|I|)})/\sqrt l)$.
Use the pure power comparison from pair state $(g,0)$
and then the integer displacement estimate at $3^gy$,
which is uniform on the same bits. Both equalities pass
through this intermediate row. Lift the common input first.
The count identity makes the final slopes equal, so success
is independent of the lift.

For $y$ and $y+a/3^m$, with integers $a$ and $m\ge0$,
failure of equality in both state and count costs
$O(\sqrt{(1+m+\log(2+|a|))/l})$. Indeed stop at $\sigma$
when either count reaches $m$, capped at $l$. The count
difference is a martingale with steps bounded by one, so
its absolute value $g$ at the stop satisfies
$\mathbb E g^2\le\mathbb E\sigma\le 2m$ by fairness of
either stream. Charge $\sigma>l/2$ by $4m/l$. Otherwise
the counts are $m,m-g$. Subtract $3^g$ times the second
state in this order from the first. The difference is
fixed by the read bits and is integral since it is both
dyadic by the affine formula and of odd denominator. Its
size is at most $|a|+3^m$ by $0\le V_\sigma<3^{J_\sigma}$.
Use the first comparison on the fresh bits of the second
state and average. Its count adjustment gives equal full
counts. For $m\ge l$ use the trivial bound.

### The count on a product of words

Fix small $\eta>0$ and let $T_0$ be the largest even
integer below $T-\eta k$. Divide $[0,T_0)$ into $n$ cells
of nearly equal even lengths $l_i$ starting at $t_i$,
indexed from one. Take $n$ fixed as $k\to\infty$ and
write $o_n(1)$ for errors in this limit. The §3 observations
$W_i$ on all these cells are independent uniform words
under their marginal law. Given the first $t_i$ input
bits of $Y$, the new word is a translate of an odd
multiple of the next $l_i$ bits. We impose no condition
on $j$ or $Z$ here.

Put $R=\lceil k^{2/3}\rceil$. Starting at zero, use
$J_{l_1}(W_1)-l_1/2$ as first output. Each subsequent
cell sends
$$
        a\longmapsto a+J_{l_i}(3^{R+a}W_i)-l_i/2
        \quad (|a|\le R)
$$
and fixes $a$ outside this range. The final output equals
$B_{T_0}-T_0/2$ except with probability $o_n(1)$.
Indeed at a positive boundary $t=t_i$, put $a=B_t-t/2$.
Here $|a|\le R/2$ and $V_t(b)\le k^4$ except with
probability $o_n(1)$ by the binomial and half moment
bounds. Under these conditions the difference
$$
 \mathcal T^tY-3^{R+a}\lfloor 3^{t/2-R}Y/2^t\rfloor
       =V_t(b)+3^{R+a}\{3^{t/2-R}Y/2^t\}
$$
is an integer fixed by the read bits, of magnitude at most
$k^4+3^{2R}$. The two rows have the same odd slope
$3^{B_t}$ on the unread quotient. The next cell counts therefore
agree except at conditional cost $O(\sqrt{(1+R)/l_i})$.
Test each boundary before reading the next cell and sum
the failure bounds. The first cell is exact.

For a suffix of cells after cell $i<n$ of total length
$L'$, two inputs $|a|,|a'|\le R/4$ give equal final
outputs on the same uniform words except at cost
$$
           O((1+|a-a'|)/\sqrt{L'})+o_n(1).
$$
To see this take fresh uniform $y$ modulo $2^{L'}$.
At each relative boundary $s$ use the word of the
next cell length from the low bits of
$\lfloor3^{s/2}y/2^s\rfloor$. These words again have
the product law. For input $a$ follow the true path
from $3^{R+a}y$, putting $a_s=a+J_s(3^{R+a}y)-s/2$.
When $|a_s|\le R/2$ its displacement from the corresponding
cell input before reduction is
$$
          V_s+3^{R+a_s}\{3^{s/2}y/2^s\}.
$$
The same boundary argument works uniformly in the
stated range of $a$ since $|a_s|\le R/2$ except on
$o_n(1)$ mass. Apply it also to $a'$ on this same $y$.
The two true inputs differ by a factor $3^{|a-a'|}$.
The pure power comparison makes their adjusted counts,
hence their output exponents, equal at the stated cost.

### Projection onto small subsets

Take any test bounded by one in modulus of the actual
$B_{T_0}-T_0/2$. Write $F$ for the test on the composed
output and $F^{(i)}$ for its value after independently
resampling word $i$. Given the earlier words, the two
increments are centered binomials or both zero. Thus the
expected absolute difference of exponents just after
this cell is $O(\sqrt{T_0/n})$. Both exponents are within
$[-R/4,R/4]$ except on $o_n(1)$ mass by the variance
bound for the sum of the increments. Condition on these
exponents before taking the common suffix. Its length
is comparable to $(n-i)T_0/n$ for $i<n$. The last
comparison bounds the mean square change of the test by
$O((n-i)^{-1/2})+o_n(1)$ there. Charge four at $i=n$.
Consequently
$$
           \sum_{i=1}^n\mathbb E|F-F^{(i)}|^2
                        \ll\sqrt n+o_n(1)
$$
with leading constant independent of $n$.

Let $D_i$ average over word $i$ alone. Apply $1-D_i$
for $i\in S$ and $D_i$ otherwise to obtain $F_S$.
The commuting orthogonal projections give $F=\sum_S F_S$,
and the last sum of resampling costs is
$2\sum_S |S|\|F_S\|_2^2$. Keeping only $|S|\le n^{3/4}$
therefore costs $O(n^{-1/8})+o_n(1)$ in $L^2$.
Each retained component is bounded by $2^n$ and uses
at most $T_0 n^{-1/4}+O(n^{3/4})$ bits. For all sufficiently
large fixed $n$ this fits the length budget in (B).
Join touching cells as in §3, keeping the fractional
cuts there to read all the selected words.

Compare the original law with the experiment keeping
all input bits and replacing $Z$ alone by an independent
draw from $\rho_Q$. Multiply the count test by any
$\psi(Z,j)$ of modulus at most one. In each experiment
the replacement by $F$ and then its projection costs
$O(n^{-1/8})+o_n(1)$ by the common marginal word law.
Apply (B) separately to each retained component, keeping
the joint law of $j$ and its selected words. Their total
comparison error at fixed $n$ is $o_n(1)$. The original
test of the actual count is independent of the subdivision.
Taking $k\to\infty$ first and then $n\to\infty$ gives
$o(1)$ uniformly in both tests.

Write $d=d_T=k+j-B_T$. Take the count test to be
$\exp(-\mathrm i\xi(B_{T_0}-T_0/2)/\sqrt k)$ for fixed
real $\xi$, and include $\exp(\mathrm i\xi(j-T/2)/\sqrt k)$
in $\psi$. Restoring the last centered $Y$ count costs
$O_\xi(\sqrt\eta)+o(1)$ by its marginal variance.
Let $\eta\downarrow0$. For every $|\phi|\le1$ this gives
$$
 \mathbb E\big[\phi(Z)e^{\mathrm i\xi(d-k)/\sqrt k}\big]
     =\rho_Q(\phi)\,\mathbb E e^{\mathrm i\xi(d-k)/\sqrt k}
           +o(1)
$$
uniformly in $\phi$. By §2 the scaled level tends to
a centered normal of variance $c/2$. The same factorization
holds for indicators of any fixed finite mesh of continuity
intervals. Discard the marginal tails, approximate each
indicator on a compact interval by a bounded continuous
periodic function away from small boundary neighborhoods,
and use its Fejér means. The normal limit controls the
boundary errors in both experiments. These estimates are
in joint mass on the mesh. They give no uniform conditional
estimate at a rare value of the real coordinate.

## 7. Matching the terminal pair

Take $h/k\to C>\theta$ and $\lambda<\gamma C$.
Fix $0<\epsilon<C/2$ small enough that $c=C-\epsilon>\theta$
and $\lambda<\gamma c$. Put $n=\lfloor\epsilon k\rfloor$
and $T=h-n$. Let $(d,A)$ be the actual pair at $T$.
Use the unrestricted law until charging killing, which
costs $o(1)$ by §2. Let $(d^*,Z^*)$ have independent
coordinates of laws $q_T$ normalized on positive levels
and $\rho_Q$. Normalization changes the mass by $o(1)$.
We can couple these variables so that
$$
         \Pr(Z\ne Z^*)=o(1),\qquad d-d^*=o_{\Pr}(\sqrt k).
$$
Indeed the target scaled level has the same normal limit.
On each fixed mesh cell take $\phi$ in §6 to be the sign
of the mass difference at each residue. Summing over the
finitely many cells gives $o(1)$ absolute mass error for
the joint cell and residue. Match this joint record and
sample the remaining variables conditionally. Exhausting
the tails and refining the mesh by a diagonal choice gives
the coupling. Both levels lie in $[k-2k^{.6},Q]$ except
on $o(1)$ mass.

Put $m=\lceil k^{1/4}\rceil$. Uniformly at target levels
$d^*$ in this range, the projection of $\nu_{d^*}$ onto
$d^*-m$ trits differs by $o(1)$ in absolute mass from
the same projection of $\rho_Q$. Indeed $u\le d^*-m\le Q$,
so the projected residue law has mass
$3^{-(d^*-m)}R_u(v)$ at $v$ and (Trits) of §1 applies.
Given $d^*$ alone the law of $Z^*$ is still $\rho_Q$.
Couple the projected classes
at that level, then draw $A^*$ from $\nu_{d^*}$ conditional
on its class. This uses a kernel from $(d^*,Z^*)$ and
preserves the target row law given $d^*$. By (A) and the
trit identity in §3, except on $o(1)$ mass,
$$
             A\equiv A^*\pmod {3^{\min(d,d^*)-m}} .
$$
No conditioning of the target row on the actual level
is needed.

Both $A/3^d$ and $A^*/3^{d^*}$ are at most $k^{10}$
with probability tending to one. In (Pair) the initial term
at $T$ has binary logarithm at most
$\lambda k-\gamma T+O_{\Pr}(\sqrt k)$, negative by a
linear margin with high probability. The other terms
use the half moment bound. For the target use the
quadratic envelope in §1 summed over full trit periods.

### Common input for the last steps

On the retained event order the pairs as $(d_L,A_L),(d_H,A_H)$ with
$d_L\le d_H$ and set $g=d_H-d_L$. Given the pairs take
one fresh $X$ uniform modulo $2^n$ for both and use
$Y_i=(A_i-X)/3^{d_i}$. Each row has uniform low bits.
The matched trits and size bounds give
$$
 Y_L=3^gY_H+\frac{A_L-A_H}{3^{d_L}}
     =3^gY_H+\frac{a}{3^m},\qquad
 a\in\mathbb Z,\qquad
 \log_2(2+|a|)=O(m+g+\log k).
$$
Apply the pure power comparison of §6 to $Y_H,3^gY_H$
and the rational displacement comparison to $3^gY_H,Y_L$.
The failure cost is bounded by one and by
$$
        O\left(\frac{1+g}{\sqrt n}
           +\sqrt{\frac{1+m+g+\log k}{n}}\right).
$$
Its expectation tends to zero for fixed $\epsilon$ since
$g=o_{\Pr}(\sqrt k)$. On success
$\mathcal T^nY_H=\mathcal T^nY_L$ and
$J_n(Y_H)=g+J_n(Y_L)$. The common $X$ count thus gives
equal final levels. The common final $X$ state and equal
final $Y$ states then give equal intercepts. Killing from
either bulk level costs $o(1)$ by the maximal level bound.

Consequently $\|P^h((k,A_0),\cdot)-\Pi_TP^n\|_1=o(1)$
for fixed $\epsilon$. By (Flow) in §1,
$$
  \|P^h((k,A_0),\cdot)-\Pi_h\|_1
       \ll_C \sqrt\epsilon+o(1).
$$
Let $\epsilon\downarrow0$. All comparisons hold along
every sequence of allowed $A_0$,
giving the stated uniformity. Restricting $\Pi_h$ to
$[k/2,2k]$ and normalizing costs $o(1)$ by the Gaussian
tails. This gives exactly $M_{k,h}$ in (1).
