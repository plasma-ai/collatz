---
name: theory/models_computation/tao_power_rate/L14397_class_size_and_rank_on_all_terminal_lifts/_proof
desc: |
  Locate the first crossings of the reciprocal multiplier
  in one class. Count strict continuations after the last
  minimum of a reversed prefix. Erase surplus ones to pass
  from class size to rank. Fair crossings give the lower bound.
tags: []
sources: []
created: 2026-12-23T02:45:11Z
updated: 2026-12-23T03:13:50Z
---

# theory/models_computation/tao_power_rate/L14397_class_size_and_rank_on_all_terminal_lifts/_proof

***

Use $K_m,R_m$ of
[[theory/models_computation/tao_power_rate/L14397_class_size_and_rank_on_all_terminal_lifts/_index|L14397]].
We derive the strict arrival formula of L14031 from the joint
digit estimate of L13756 and use the classes of L14106.
Write $\mathbb P$ for the law of independent bits
with probability $3/4$ of a one and $\mathbb Q$ for fair bits.
All implied constants are absolute. A positive constant $c$
in an exponential bound may decrease from line to line.

## 1. Offsets and strict arrivals

Write $e_s$ for bit $s$, starting at zero, and put
$$
 J_i=\sum_{s<i}e_s,\qquad X_i=2^i3^{-J_i},\qquad
 Z_i=\tfrac13\sum_{s<i} e_s X_s.
$$
The source for a prefix reaching $y$ at date $i$ is
$X_i y-Z_i$. For $h=J_m$ the compatible terminals satisfy
$$
             2^m y\equiv 3^h Z_m\pmod{3^h}.                     \tag{3}
$$
By [[theory/models_computation/tao_power_rate/L14106_finite_classes_at_the_critical_count/_proof|L14106, proof §1]],
every positive $y$ in (3) works. Words with the same length,
count and residue form a class. Distinct members give distinct
integer sources at the same $y$, so their offsets $Z_m$ are
separated by at least one. The conditional law on each class
is uniform since the word mass is $3^h/4^m$. Appending a
common suffix preserves every source difference. In fact
for a cut at $i$, with $Z'$ the offset of the remaining
bits calculated from time zero,
$$
                      Z_m=Z_i+X_i Z'.                            \tag{4}
$$

Read inverse bits from a fixed positive terminal $z$. Write
$k_l$ for the number of ones in the first $l$ inverse steps,
$u_l$ for the site reached and
$$
 w_l=3^{k_l}2^{-l},\qquad
 Y_l=\tfrac13\sum_{\substack{1\le a\le l\\
                          \text{step }a\text{ odd}}}w_a,\qquad
 z=w_l u_l+Y_l.
$$
Call the word strict in multiplier if
$-\log_2 w_l-l/128>0$ for all $1\le l\le t$. For fixed
duration $t$ and count $k$ the number of such inverse words
legal at $z$ is
$$
                         \ll\frac{2^t}{3^k\sqrt{1+t}}.           \tag{5}
$$

**Strict arrival lemma (6).** For every positive integer $z$
and integers $t\ge0$, $0\le k\le t$, let $K_z(t,k)$ sum
$z/u_t$ over inverse paths with $u_0=z$, $k_t=k$ and
$u_l>2^{l/128}z$ for $1\le l\le t$. Include the empty path.
There is no restriction on $l-2k_l$ or on divisibility by
three at any site. Even and periodic terminals are allowed.
There are signed rows $E_{z,i}(a)$ with
$$
 \begin{aligned}
 K_z(t,k)&=\sum_{0\le i\le a\le t}
         E_{z,i}(a)\,2^{-(t-a)}\binom{t-a}{k-i},\\
 \sum_{a\ge n}\sum_{i=0}^a|E_{z,i}(a)|&\ll(1+n)^{-8}
                    \qquad(n\ge0).
 \end{aligned}                                                  \tag{6}
$$
The implied constant is uniform in $z$. Use zero for binomial
coefficients outside the row. This is the display for $K_z(t,k)$
in [[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031, proof §1, A walk on complete blocks]],
before the condition of nonnegative excess. Section 7 below
proves it from L13756 (a1), (E2).

**Deduction of (5).** For $a\le t/2$ the binomial mass
is $O((1+t)^{-1/2})$ by the
central binomial bound. At length $2r$ the maximum is
$\prod_{j=1}^r(1-1/(2j))\le(1+r)^{-1/2}$, and averaging two
adjacent masses gives the next row. For $a>t/2$ use just
the absolute tail. This bounds (6) by $O((1+t)^{-1/2})$.

Replace $z$ by $z+3^k M$ for a large positive integer $M$.
Each $u_l$ increases by $2^l3^{k-k_l}M$, preserving integrality
and all departure parities. Its ratio to the new terminal tends
to $1/w_l$. For every word strict in multiplier this limit
exceeds $2^{l/128}$ at each positive date. One lift suffices
for all the finitely many words at $t,k$. Each contributes
at least $w_t$ to (6) there, since $Y_t\ge0$. This proves
(5), including the empty word.

## 2. A preliminary tail and a comparison of counts

The walk $\log_2 X_i$ has bounded independent increments.
Its mean increment at bias $p$ is $1-p\log_2 3$, negative
under $\mathbb P$ and greater than $1/128$ under $\mathbb Q$.
We use exponential bounds for deviations by a fixed amount
per step. For a bounded increment $U$ of negative mean,
$\mathbb E\exp(sU)<1$ for small fixed $s>0$. Taking powers
and bounding the probability of a nonnegative sum proves
these estimates after shifting or negating the increments.

Under either law, after $\log_2 X_i$ first enters an interval
of length one, the conditional chance of at least $r$ visits
is $O(e^{-cr})$. Indeed a visit $l$ steps after entry needs
displacement of absolute value at most one. This costs
$O(e^{-cl})$ by the nonzero drift. Sum over $l\ge r-1$,
including the entry as a visit. Further, under $\mathbb P$
the probability of reaching $X_i\ge v$ by any fixed horizon
is at most $1/v$. On stopped prefixes ending at first passage
the likelihood relative to $\mathbb Q$ is $1/X_i\le1/v$.

Put $H=\max_{0\le s\le m}X_s$. For dyadic $v\ge1$ and
real $D\ge1$,
$$
       \mathbb P(v\le H<2v,\ Z_m>Dv)\ll e^{-cD}/v.              \tag{7}
$$
On this range of $H$, count visits of $X_s$ to
$[v2^{-q},2v2^{-q})$ for $q\ge0$. Each interval has length
one on the base-two log scale. If every count is at most
$c_0D2^{q/2}$, then $Z_m\le Dv$ by geometric summation for
small absolute $c_0>0$. The probability of entry is at most
$2^q/v$. The visit estimate now gives a total at most
$$
             \frac{C}{v}\sum_{q\ge0}2^q e^{-cD2^{q/2}}
                         \ll e^{-c'D}/v .
$$
Using $D=u/v$ for $v\le u$ in (7) and discarding $H>u$ gives
$\mathbb P(Z_m>u)\ll1/u$ for $u\ge1$. For $u\ge4$ a class
of size at least $u$ has at most $1+u/4\le u/2$ offsets
in $[0,u/4]$. Conditional uniformity thus gives
$$
                  \mathbb P(K_m\ge u)\ll 1/u\quad(u\ge1).       \tag{8}
$$

For $g\ge1$, the chance that **some** compatible terminal
admits a word with at least $g$ additional ones is
$$
                              O(3^{-g/2}).                       \tag{9}
$$
For an exact surplus $d\ge g$ first discard classes larger
than $3^{d/2}$ by (8). Each competing word determines the
sampled count and the sampled residue by reducing (3).
There are at most $3^{d/2}$ remaining sample words for that
competitor. Each has probability $3^{-d}$ times the
competitor's word probability. Sum over competitors, then
over $d$. This counts the event without fixing any lift.

## 3. Locating the crossing within a class

Fix $v,D$ as in (7). Among words with $v\le H<2v$ let $i$
be the first date with $X_i\ge v$. Thus $v\le X_i<2v$,
since a single step increases $X$ by a factor at most two.
Read the first $i$ bits backwards and let $b$ be the last
minimizer on $0\le l\le i$ of
$$
             E_l=-\log_2 w_l-l/128,\qquad w_l=X_{i-l}/X_i .
$$
Discard a word if any of the following holds.

* $Z_m>Dv$.
* $b>D$.
* Another word of its class first reaches $v$ at a date $i+d$
  with $d>D$.

The total probability discarded in this range of $H$ is
$O(e^{-cD}/v)$. The first condition is (7). In bounding the
other two, impose first passage at $i$ but drop the upper
bound on the eventual maximum.

For the second, change to fair bits through $i$, at cost
at most $1/v$. A minimum at $b>0$ has $E_b\le E_0=0$, so
$$
        \log_2 X_{i-b}\in[\log_2 v-b/128,\log_2 v),\qquad
        \log_2 X_i-\log_2 X_{i-b}\le b/128.
$$
For fixed $b$, under $\mathbb Q$ the expected number of visits
to this strip is $O(1+b)$ by covering it by intervals of
length one. At any deterministic date in the strip the next
$b$ increments satisfy the second inequality with probability
$O(e^{-cb})$, since the fair drift exceeds $1/128$. Sum over
the possible dates $i-b$ and then over $b>D$.

For the third, work under $\mathbb P$ after first passage.
The following bits still have their independent law. Fix
$D<d\le m-i$. Except with probability $O(e^{-cd})$, the
next $d$ bits have at least $2d/3$ ones. Write $J'_{i+d}$
for the count of the later crossing word. Since its value
of $X$ at $i+d$ is at least $v$ and $X_i<2v$,
$$
                J'_{i+d}\le J_i+(d+1)\log_3 2 .
$$
The two full words have equal counts. Thus after $i+d$ the
competing suffix beats the sampled suffix by at least
$$
                   (2/3-\log_3 2)d-\log_3 2
$$
ones at a common compatible terminal. The coefficient of
$d$ is positive since $9>8$. Apply (9) to the fresh sampled
suffix, enlarging the constant for bounded $d$. This costs
$O(e^{-c'd})$ even though the competing suffix may depend
on the sample. Sum over $d>D$ and use the bound $1/v$ on
the probability of first passage.

## 4. Counting the remaining members

Fix a class and one of its positive terminals $y$. Within
the range $v\le H<2v$ there are at most $1+Dv$ remaining
members by spacing. For $D\le(\log_2 v)/2$ we also have
$$
                     O(D^5 v/\sqrt{\ln v}).                    \tag{10}
$$

All remaining crossing dates lie within $D$ of the earliest
remaining one, by the third discard. At fixed $i$ the interval
$[v,2v)$ fixes $J_i$, since adjacent counts give a ratio of
three. Thus each suffix after $i$ has the same length and
count, ends at $y$ and has offset $Z'\le D$ by (4).
Spacing leaves at most $1+D$ such suffixes. Each fixes
the intermediate terminal $z$ for the reversed prefix.

For fixed $b,k_b$ the first $b$ inverse bits from $z$ give
$$
               0\le Y_b=z-w_b u_b\le Y_i=Z_i/X_i\le D.
$$
The sites $u_b$ are distinct for distinct choices of those
bits, so these offsets are spaced by at least $w_b$.
For $b>0$ the last inverse bit into the minimum must be
one, since a zero increases $E_l$ by $127/128$. That one
contributes $w_b/3$ to $Y_b$, so $w_b\le3D$, also true for
$b=0$. There are at most $1+D/w_b\le4D/w_b$ choices.

By the last minimum property every later $E_l$ exceeds $E_b$.
The remaining $i-b$ inverse steps from $u_b$ are therefore
strict in multiplier, with final multiplier
$w_i/w_b=1/(X_i w_b)$. By (5) there are
$O(X_i w_b/\sqrt{1+i-b})$ continuations for each $u_b$.
Multiplying cancels $w_b$. There are $O(D^2)$ pairs $(b,k_b)$,
$O(D)$ suffixes per date and $O(D)$ dates. Since $i\ge\log_2 v$
and $b\le D$, this proves (10).

Choose a large $V$ and remove all peaks $H\ge V$. For the
dyadic ranges $v<V$ take $D=(V/v)^{1/12}$. Including the
large peaks, the discarded probability is
$$
       \ll\frac1V+\frac1V\sum_{v<V}\frac Vv e^{-c(V/v)^{1/12}}
       \ll\frac1V .
$$
For $v\le V/(\ln V)^2$ the direct bounds $1+Dv$ sum to
$O(\ln V+V/(\ln V)^{11/6})$. At larger $v<V$ we have
$D\le(\ln V)^{1/6}\le(\log_2 v)/2$ for large $V$. Here
$\ln v\asymp\ln V$ and $D^5v=V^{5/12}v^{7/12}$. Summing (10)
geometrically leaves $O(V/\sqrt{\ln V})$ members per class
in total.

Take $V=\delta B\sqrt{\ln(2B)}$ with a sufficiently small
fixed $\delta>0$. For all large $B$ each class of size at
least $B$ has lost at least half its members. Conditional
uniformity bounds the probability of all these classes by
twice the probability discarded. Increasing the constant
for bounded $B$ gives
$$
            \mathbb P(K_m\ge B)\ll\frac1{B\sqrt{\ln(2B)}}.       \tag{11}
$$

## 5. Counting arrivals with at least the sampled count

Let $P_l$ count members of the sampled class with at least
$l$ initial zeros, $0\le l\le m$. Conditional on the class,
the chance of these zeros is $P_l/K_m$. Conditional instead
on those zeros, $P_l$ is the size of the suffix class of
length $m-l$. Indeed deleting the zeros preserves the count
and terminal, and any such suffix can be prefixed by zeros.
The suffix bits are independent under that conditioning.
On classes with $P_l\ge u$ and $K_m\le 2^l u$ the conditional
chance of the zeros is at least $2^{-l}$. Their unconditional
chance is $4^{-l}$. Thus for $u\ge1$,
$$
 \begin{aligned}
 \mathbb P(P_l\ge u)
   &\le\mathbb P(K_m>2^l u)+2^{-l}\mathbb P(K_{m-l}\ge u)\\
   &\ll\frac{2^{-l}}{u\sqrt{\ln(2+u)}} .
 \end{aligned}                                                  \tag{12}
$$
The last bound holds also for $0<u<1$ by using it at one.

At any compatible terminal take a competing word with
$h+d$ ones. Replace its prefix through the $d$th one by
zeros, leaving it unchanged if $d=0$. This gives a member
of the sampled class, since a prefix of $a$ zeros can reach
any positive site $x$ from $2^a x$. For an image with
exactly $l$ initial zeros, all preimages have the same
suffix after $l$ steps. At the fixed terminal that suffix
determines its source. There are at most three inverse
paths of length two from any site. Indeed, if an odd
parent exists then the site is $2\bmod3$, so its double
is $1\bmod3$ and has only one parent. If no odd parent
exists there are at most two paths. Hence at length $l$
there are at most $2(\sqrt3)^l$ choices. This argument
works separately on every lift with the same upper bound,
$$
                 R_m\le 2\sum_{l=0}^m(\sqrt3)^l P_l .           \tag{13}
$$

Fix $\sqrt3/2<q<1$. If $R_m\ge B$, some $P_l$ is at least
$u_l=B(1-q)(q/\sqrt3)^l/2$. By (12) the union costs
$$
           \ll\frac1B\sum_{l=0}^m
             \frac{(\sqrt3/(2q))^l}{\sqrt{\ln(2+u_l)}} .
$$
Through $l\le c\ln B$ for small fixed $c>0$ the logarithm
is $\gg\ln(2B)$. The remaining geometric tail saves a fixed
power of $B$. This gives (1) since $K_m\le R_m$.

## 6. Matching lower bound

Now read forward under $\mathbb Q$ to the first $i$ with
$X_i\ge M$, where $M=a B\sqrt{\ln(2B)}$ and $a$ is a large
absolute constant. Write $L=\ln M$ and $\mu=\ln2-\tfrac12\ln3$.
With probability at least $3/4$ this crossing occurs at one
of the dates
$$
                    |i-L/\mu|\le C_1\sqrt L                      \tag{14}
$$
for an absolute $C_1$ and all large $L$. Indeed the centered
walk $\ln X_i-i\mu$ through $\lceil2L/\mu\rceil$ has maximum
absolute value at most $C_2\sqrt L$ except with probability
at most $1/4$ for large $C_2$. Its final second moment is
$O(L)$ and dominates the second moment stopped at the first
violation, by independence and centering of later increments.
On this event of bounded deviations the walk crosses by the
given horizon, with $M\le X_i<2M$, proving (14).

At each date in (14) at most one count $j$ can give a first
crossing, since $M\le X_i<2M$ and consecutive counts give
a ratio of three. There are at most $3^j$ classes at this
count. Here $K_i$ counts the entire prefix class at length $i$,
even words that crossed earlier. Thus the fair probability
of first crossing there with $K_i<B$ is at most
$B3^j/2^i\le B/M$. Summing costs $O(B\sqrt{\ln M}/M)$,
at most $1/4$ uniformly for $B\ge1$ by taking $a$ large,
since $\ln M\ll\ln a+\ln(2B)$. On the remaining stopped
prefixes of total fair probability at least $1/2$, the
likelihood under $\mathbb P$ relative to $\mathbb Q$ is
$1/X_i>1/(2M)$. These prefix events are disjoint and
common extension gives $K_m\ge K_i\ge B$ for every $m\ge i$.
Taking $m\ge A\ln(2B)$ with $A$ large enough to cover
(14) gives (2).

Both variables are at most $2^m$. Summing (1) over integer
thresholds up to $2^m$, and (2) up to $e^{m/A}/2$ for large
$m$, gives the mean bounds by integral comparison. Both
counts are at least one for the bounded initial range.
By common extension $K_m$ is nondecreasing. Thus (8) alone
gives almost sure finiteness of its limit, also a consequence
of L14106 at bias $3/4$. Since the counts are integers, the
events $K_m\ge B$ increase to $K_\infty\ge B$ for each fixed
$B$, giving the two limiting bounds.

## 7. Proof of the strict arrival lemma

Fix $z\ge1$. Throughout this section strictness means the
height inequalities in (6). Set $\sigma=1/128$ and
$\alpha=(\log_2 3)/(1-\sigma)$. Group the inverse bits up
to each successive one into gaps $g_j\ge1$. Write
$$
 H_j=\sum_{a=1}^j g_a,\quad W_j=3^j2^{-H_j},\quad
 V_j=\tfrac13\sum_{a=1}^j W_a,\quad
 x_j=(2^{g_j}x_{j-1}-1)/3=(z-V_j)/W_j,\quad x_0=z.
$$
Here $x_j=u_{H_j}$ and $H_0=V_0=0$, $W_0=1$.
All inverse steps through gap $j$ are integral exactly when
$V_j\equiv z\bmod3^j$, using inverses of two. Reduce first
modulo three to obtain $x_1$ and then repeat. Every integral
$x_j$ for $j\ge1$ is positive and odd. The $g_1-1$ inverse
doublings before $x_1$ work also for even $z$. Each doubling
preserves strictness, so it suffices to require
$x_j>2^{\sigma H_j}z$ at each positive gap index. This
precludes earlier visits to $z$ even when $z$ is periodic.

### The signed rows

Let $A_i(a)$ sum $z/x_i$ over strict lists of $i$ gaps
with $H_i=a$, setting $A_0=\delta_0$. Let $P(g)=2^{-g}$
for $g\ge1$ and zero otherwise. With convolution in duration,
take
$$
 E_{z,0}=A_0,\qquad E_{z,i}=A_i-A_{i-1}*P\quad(i\ge1).
$$
These rows vanish for $a<i$. Expand
$A_k=\sum_{i=0}^k E_{z,i}*P^{*(k-i)}$. Any inverse word
with $k$ ones consists of these $k$ gaps followed by $d\ge0$
doublings with relative weight $2^{-d}$. For $r=k-i\ge0$
the coefficient at duration $b=t-a$ for the free gaps and
doublings is
$$
 [s^b]\frac{(s/(2-s))^r}{1-s/2}
   =[s^b]\frac{(s/2)^r}{(1-s/2)^{r+1}}
   =2^{-b}\binom br .
$$
This proves the identity in (6), including $k=0$.

### A bound for periodic tests

On integral gap lists write
$$
 D_j=\frac{z}{W_j x_j}=\prod_{a=1}^j(1+1/(3x_a)).
$$
On strict lists $W_j<2^{-\sigma H_j}$ and $H_j>\alpha j$
for $j\ge1$. Thus $V_j\ll1$, $1\le D_j\ll1$ and
$D_j-D_p\ll2^{-\sigma p}$ for $j\ge p$. The product bounds
follow by summing $1/x_a\le2^{-\sigma a}$.

For any $p\ge1$ and nonnegative $f$ of period $3^b$ with
integer $0\le b\le\sigma p/4$, we have
$$
 \sum_{\text{strict lists of }p\text{ gaps}}W_p f(x_p)
                           \ll p\,\operatorname{av} f,          \tag{15}
$$
where the mean is over a full period. For fixed $H_p=h\le10p$
the integers $2^h V_p=2^h z-3^p x_p$ are distinct. When
$p>1$, subtract $3^{p-1}$ and read $g_p$ as the exponent
of two in the remainder. Divide by $2^{g_p}$ and repeat.
The remaining duration gives $g_1$. Each residue of $x_p$
fixes $2^h V_p$ modulo $3^{p+b}$ in an interval of length
$O(2^h)$. Multiplying the count in each residue by $W_p$
and summing costs $O(1+3^b W_p)\operatorname{av}f$ for
this duration. Here $3^b W_p\le1$ whenever the list is strict.

For the tail take independent gaps of law $P$. Their joint
mass is $2^{-H_p}$, and $\mathbb E(4/3)^{g_1}=2$.
Using $f\le3^b\operatorname{av}f$ and dropping the path
restrictions costs at most
$$
 3^{p+b}\Pr(H_p>10p)\operatorname{av} f
 \le 3^{p+b}2^p(3/4)^{10p}\operatorname{av} f
$$
on those durations, exponentially small. This proves (15).

### Comparison with one free gap

We show $\|E_{z,j+1}\|_1\ll(1+j)^{-9}$ uniformly. For
large $j$ set $q=\lfloor\sigma j/1000\rfloor$, $p=j-q$
and $l=20q$. Then $l+q+1\le\sigma(p-l)/4$.
In $A_{j+1}$ and $A_j*P$ replace $D_{j+1}$ and $D_j$
respectively by $D_p$ before appending any free gap.
By (15) with $f=1$ this costs $O(j2^{-\sigma p})$ in
total absolute mass.

The prefixes with $H_p\le\alpha p+2q$ have
$H_p-H_{p-l}<\alpha l+2q<9l/5$. Bound $D_p$ by a constant
and drop strictness after gap $p-l$. For $r=q,q+1$ the sum
of the relative weights $W_{p+r}/W_{p-l}$ over integral
extensions satisfying this last duration bound is a function
of $x_{p-l}$ of period $3^{l+r}$. Each list of $l+r$ gaps
is allowed at just one residue, so its contribution to the
mean is its independent gap probability. The whole mean is
at most $\Pr(H_l<9l/5)\ll e^{-cl}$ for fresh gaps since
$\mathbb E e^{s(9/5-g_1)}=1-s/5+O(s^2)$ near zero.
By (15) at $p-l$ the discarded mass is exponentially small
on both sides. The extra free gap on the second side has
total mass one.

For retained strict prefixes every integral extension through
$q+1$ gaps remains strict. Indeed for $1\le r\le q+1$,
$$
 H_{p+r}-\alpha(p+r)>2q-(\alpha-1)(q+1)>q
$$
for large $q$. Since $D_{p+r}\le D_p(4/3)^r$, we have
$x_{p+r}/(2^{\sigma H_{p+r}}z)>2^{(1-\sigma)q}/(D_p(4/3)^r)>1$.

Use fresh independent gaps for $H_q,V_q$ in the following
two densities on residues $v\bmod3^{q+1}$ and durations $u$,
$$
 \begin{aligned}
 F(v,u)&=3^q\Pr(H_q=u,\ V_q\equiv v\bmod3^q),\\
 G_g(v,u)&=3^{q+1}\Pr(H_q=u,\
             V_q+3^q2^{-u-g}\equiv v\bmod3^{q+1}).
 \end{aligned}
$$
For a retained prefix, duration $u$ and final gap $g$,
the two contributions at time $H_p+u+g$ are
$W_p D_p 2^{-g}$ times $G_g(x_p,u)$ for the integral
extension and $F(x_p,u)$ for the free final gap.
Indeed the last inverse adds precisely $3^q2^{-u-g}$
to the offset of the fresh gaps.

Apply [[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (a1), (E2)]]
with $j=q$, one extra digit, $C=1$ and exponent $10$.
It bounds the sum of absolute differences between the law
of $(H_q,V_q\bmod3^{q+1})$ and the law with its last trit
uniformly redrawn by $O(q^{-10})$. At each $u$ the translation
by $3^q2^{-u-g}$ preserves the redrawn law and permutes each
set of three lifts. Thus for every $g$,
$$
             \operatorname{av}_v\sum_u|G_g(v,u)-F(v,u)|
                              \ll q^{-10}.
$$
The same bound holds for the mean of
$$
                f(v)=\sum_{g\ge1}2^{-g}\sum_u|G_g(v,u)-F(v,u)|.
$$
Taking absolute differences before pooling the durations
costs at most $\sum W_p D_p f(x_p)$ on retained prefixes.
Bound $D_p$ and use (15) with $b=q+1$ to get
$O(pq^{-10})=O(j^{-9})$. The bounded initial range follows
from $\|A_j\|_1\ll3^j$ by summing unrestricted gap weights.

### The duration tail

Each term defining $E_{z,i}(a)$ is at most a constant times
$3^i\Pr(H_i=a)$, by the bound on $D_i$ or $D_{i-1}$ for
$i\ge1$ and directly for the empty row $i=0$.
The same geometric moment as in (15) gives
$|E_{z,i}(a)|\ll6^i(3/4)^a$. Sum this for $a\ge n$ and
$i\le n/10$, and use the row norms above for $i>n/10$.
The total is
$$
        \ll (6^{1/10}\,3/4)^n+
                \sum_{i>n/10}(1+i)^{-9}\ll(1+n)^{-8},
$$
since $6<(4/3)^{10}$. This proves (6) with an absolute
constant for every positive terminal.
