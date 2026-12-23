---
name: theory/g2_divergence/L14396_odd_excess_on_slowly_growing_paths/_proof
desc: |
  Align the final odd returns. A local bound on the spread of
  the multipliers leaves a finite tree at the last negative
  difference in remaining durations. Project extra odd steps
  to small positive sources and lift visits to one.
tags: []
sources: []
created: 2026-12-23T02:45:30Z
updated: 2026-12-23T05:28:36Z
---

***

For [[theory/g2_divergence/L14396_odd_excess_on_slowly_growing_paths/_index|L14396]]
we use two exhaustive integer checks. They concern the possible
differences between aligned paths and the small sources that
could feed them. Neither check assumes convergence. Only the
last estimate on the cost of a shorter path uses other claims.

## 1. Aligned paths

Use $T(2v)=v$, $T(2v+1)=3v+2$ and count odd departures before
date $t$ by $J_t$. From a positive odd $u$ write
$Uu=(3u+1)/2^a$ with $a=v_2(3u+1)$. The gap $a$ counts shortcuts.
For $u_i=U^i x$ write $a_i$ for its gap, $A_j=\sum_{i<j}a_i$
and $M_j=3^j/2^{A_j}$. Iterating the affine recurrence gives
$$
 u_j=M_j\left(x+\frac13\sum_{i<j}\frac1{M_i}\right).             \tag{1}
$$

Suppose that through $N$ gaps the following two bounds hold.
On every interval of indices $[s,t]\subseteq[0,N]$ with
$t-s\le434$ require
$$
 \frac{\max_{s\le j\le t}M_j}{\min_{s\le j\le t}M_j}
     < R=\frac{3^{12}}{2^{18}} .
$$
For each $0\le s<N$ require
$$
                  \sum_{j=s}^{N-1}M_s/M_j\le1200000 .           \tag{2}
$$
Both bounds pass to any subword by renormalizing its first
multiplier to one. Each gap is one or two, since a single
gap of at least three would give spread at least $8/3>R$.

Compare such a subword of length $h$ with any other positive odd
path $v_i$ of $h$ returns ending at $v_h=u_h$. Restart indices at
zero on the subword. Write $b_i,B_j$ for the other gaps and their
cumulative sums. Put
$$
 d_i=(B_h-B_i)-(A_h-A_i),\qquad w_i=v_i-2^{d_i}u_i .
$$
Then $d_h=w_h=0$ and
$$
 d_{i+1}=d_i+a_i-b_i,\qquad
 2^{b_i}w_{i+1}=3w_i+1-2^{d_i}.                                \tag{3}
$$
On a suffix with all $d_i\ge0$, the offsets $w_i$ are integers
and are nonnegative by backward induction.

Suppose a negative $d_i$ occurs. Restart both paths at its last
occurrence, with $H$ returns left. Since $a_i-b_i\le1$, necessarily
$d_0=-1$, $(a_0,b_0)=(2,1)$ and $d_1=0$. Put $c=2v_0-u_0$.
Then $w_1=(3c+1)/4$ is even and nonnegative, so $c\equiv5\bmod8$
and $c\ge5$. Now $B_H=A_H-1$. Substituting (1) for both paths at
their common endpoint gives
$$
 3c=\sum_{j<H}\frac{2^{A_j}-2^{1+B_j}}{3^j}
      <\sum_{j<H}\frac{2^{A_j}}{3^j}\le1200000
$$
by (2). In particular $c<400000$.

At any subsequent state $(d,w)$ set $p=3w+1-2^d$. For each next
gap $a$ of the reference path,
$$
                  3v+1=2^{d+a}Uu+p .
$$
If $p=0$ the next pair is $(0,0)$. This is also necessary for
the next offset to vanish. If $p<0$, the next offset is negative.
If $p>0$ and $v_2(p)=d+a$, oddness of $Uu$ forces $b>d+a$,
giving a negative next difference. Reject both cases. Otherwise
$p>0$ is even by the parities of $u,v$, and the unique update is
$$
 b=\min(v_2(p),d+a),\qquad (d',w')=(d+a-b,p/2^b).                \tag{4}
$$

The [[theory/g2_divergence/L14396_odd_excess_on_slowly_growing_paths/evidence/_index|first finite check]]
starts at $(0,(3c+1)/4)$ for every such $c$. It tries both next
gaps using (4), testing for zero before pruning by spread. At
depth $i$ store the minimum and maximum multipliers since the
restart as numerators over $2^{A_i}$. Initially they are $3,4$
over $4$. Multiply both numerators by $2^a$, include $3^{i+1}$
in the new extrema, and retain the extension only if the ratio
is strictly below $R$. The check fails on reaching depth 434.
It visits $977349$ nodes, with maximum depth 433 and no zero.
Thus even a rejected extension uses at most 434 gaps. A real
meeting after the last negative difference would have to reach
zero, since the initial offset is positive. This proves
$d_i,w_i\ge0$ on every aligned comparison.

The strict inequality on spread matters here. At $x=124445904889$
and $y=62222952447$, the check obtains $U^{23}x=U^{23}y=170486354603$
and exact reference spread $R$. The sum in (2) is bounded by
$23R$. Nonnegative $d_0,w_0$ would imply $y\ge x$. This example
starts with a gap of two, so it tests only the aligned comparison.

## 2. Extra odd steps

In addition assume $M_i\ge1$ throughout, $A_i=\lfloor i\theta\rfloor$
for $i\le\min(200,N)$ with $\theta=\log_2 3$, and
$\sum_{j<N}1/M_j\le600000$. Take odd $x>1$ realizing the word
with $3^D\mid x-1$, $D\ge1$. By (1) all $u_i$ for $1\le i\le N$
exceed $x$.

Suppose a smaller positive start reaches $u_h$ for $0\le h\le N$.
Removing leading halvings gives an odd $y<x$ with the same odd
count. If it uses $j\le h$ odd returns, align with the last $j$
reference returns. Section 1 gives $y\ge u_{h-j}\ge x$, impossible.

If it uses $h+r$ returns with $1\le r\le D$, let $b$ be the
shortcut duration of the first $r$ returns. Align the last $h$
returns and put $d=d_0$, $w=w_0$, $F=2^d$. By Section 1 and
(1), using $B_j$ for the aligned part only,
$$
 U^r y=Fx+w,\qquad
 0\le w=\frac F3\sum_{j<h}1/M_j
        -\frac13\sum_{j<h}2^{B_j}/3^j\le200000F.                 \tag{5}
$$
Replace $y$ by the integer
$$
                      m=y-2^{b+d}(x-1)/3^r .
$$
The subtracted term is divisible by $2^{b+1}$. Hence the
first $b$ bits and the next parity agree. Indeed each shortcut
divides the difference by two and multiplies by three on an
odd bit. Thus $T^b m=F+w$ is positive and odd. Nonpositive
integers stay nonpositive under the same rule, so $m\ge1$.
Since $y<x$ we get $3^r>2^{b+d}$. The positive additive term in
the first $r$ returns gives
$$
                F+w>(3^r/2^b)m>Fm,\qquad m<200001 .
$$
This already rules out $w=0$, including $h=0$.

The [[theory/g2_divergence/L14396_odd_excess_on_slowly_growing_paths/evidence/_index|second finite check]]
follows every positive odd $m<200001$ until one, checking that
each reaches it within 200 returns. At one the multiplier from
$m$ is at most one by (1), and every further return multiplies
it by $3/4$. At every positive return $r$ up to then, with
duration $b$, take every $d\ge0$ satisfying $2^{b+d}<3^r$ and
retain $(d,U^r m-2^d)$ if the offset satisfies (5). This gives
$106239$ distinct pairs. Advance each on the 200 gaps given by
successive differences of $\lfloor i\theta\rfloor$, computed
as the bit length of $3^i$ minus one. Every pair is rejected
without a meeting, the last on gap 169. A shorter path would
need a zero by its end. A longer one would need to survive the
prefix. Thus the visitor needs more than $h+D$ odd departures.

At any earlier shortcut date, a visitor can continue to the
terminal odd site along the remaining reference steps. This
preserves both the difference of odd counts and the difference
of shortcut durations. In particular the same exclusion holds
at every shortcut date through $A_N$.

## 3. Realizations

For $N\le590000$ take $A_i=\lfloor i\theta\rfloor$. Then
$1\le M_i<2$, the sums in Sections 1 and 2 are at most $2N$
and $N$ respectively, and by (1) all $u_i<2x$ for sufficiently
large $x$ realizing this fixed word.

For arbitrary $N$ take $\delta=1/65536$ and put
$$
 A_i=\lfloor i\theta-\delta(i-200)_+-\nu_i\rfloor,\qquad
 \nu_i=0\ (i\le200),\qquad \nu_i\in\{0,1/128\}\ (i>200).
$$
Each argument of the floor exceeds the preceding one by more
than one and less than two. We have
$\log_2 M_i=\delta(i-200)_++e_i$ with $0\le e_i<1+1/128$.
The local log spread is below $1+1/128+434/65536<65/64$,
and $2^{65}<R^{64}$. Each sum is bounded by
$$
 2^{1+1/128}\left(201+\frac1{2^\delta-1}\right)<600000
$$
by summing the geometric tail from its first decaying term
and using $2^\delta-1>\delta/2$.

Beyond 200 the unperturbed fractional parts follow an irrational
rotation by $\theta-\delta$. A choice changes the floor exactly
in $[0,1/128)$, which has frequency $1/128$. Indeed each
nonconstant integral Fourier mode has average tending to zero
by the geometric sum, and continuous upper and lower approximations
to the interval indicator give the frequency by trigonometric
polynomial approximation. Every changed cumulative count changes
the gap word. Independent choices therefore give
$2^{(1/128+o(1))N}$ different words.

Every word under consideration fixes one odd class for $x$ modulo
$2^{A_N+1}$. Prescribe the departure bits, one followed by
$a_i-1$ zeros per gap, and one final odd bit. At date $j$,
adding $2^j$ to the start preserves all earlier bits and adds
the odd integer $3^{J_j}$ at that date. Thus the two lifts
split the next bit.

Let $k$ be the least integer with $(3/2)^k>(4/3)^D$.
Put $x=1+3^D u$ in that binary class and impose
$4^D u+2\equiv0\bmod3^k$. The moduli for $u$ are coprime,
so infinitely many positive choices exist. Here $u$ is even and
prime to three. With $v=(4^D u+2)/3^k$ the smaller start
$y=2^k v-1$ takes $k$ gaps of one to $3^k v-1=4^D u+1$, then
$D$ gaps of two to $x$. Indeed $v$ is even and successive
sites on the second part are $3^i4^{D-i}u+1$ for $0\le i\le D$.
The inequalities $2^k4^D<3^{D+k}$ and $2(2/3)^k<2$ give
$0<y<x$. Continuing from $x$ gives the same odd excess $D+k$
at every tested date.

Choose $u\le2^{A_N+1}3^k$. For $N=D$ we have $A_N\le\theta D$
and $k\le3D/4+1$ since $(3/2)^3>(4/3)^4$. Hence
$\log_2 x\le(11/4)\theta D+O(1)$. This gives $D>0.22\log_2 x$
for all sufficiently large $D$.

## 4. Joint minimum at the terminal site

Fix a word satisfying Sections 1 and 2, allowing the empty
word. Vary $x=1+3^D u$ over its realizations with $u$ even,
positive and prime to three. Use $A=A_N$. For just one
such realization test integer pairs $(h,b)$ by
$$
 \begin{gathered}
 0\le h\le2D,\qquad 0<b<200001\cdot2^h/3^D,\qquad
 b\not\equiv2\bmod3,\\
 v=2^h u+b,\qquad J_{A+h}(v)=N+D,\qquad T^{A+h}v=T^A x .
 \end{gathered}                                                 \tag{6}
$$
This list is independent of the realization. Two choices of
$u$ differ by $2^{A+1}t$ for some integer $t$. Then $v$
changes by $2^{A+h+1}t$, preserving all its tested bits.
For any successful pair, both endpoints change by exactly
$2\cdot3^{N+D}t$. The list contains $(2D,1)$ since $4^D u+1$
reaches $x$ by $D$ gaps of two. Let $H$ be its least $h$.
Then $2^H>3^D$. Indeed $2^H<3^D$ would give $v<x$ for large lifts
at a minimizing entry, contradicting Section 2 with exactly
$D$ extra odds. Equality of the powers is impossible.

Put $R_D=2^H/3^D$ and let $G$ be the least integer with
$(3/2)^G>R_D$. Consider any visitor from below $x$ to $u_N$.
Strip leading halvings as in Section 2. It now starts at odd
$y\le x-2$ and has $N+D+g$ odd departures with $g>0$.
Cut immediately after the $g$th odd shortcut step, at a site
$v\equiv2\bmod3$. Let $\ell$ be the remaining duration up to
the start of the last $N$ odd returns, or up to the endpoint
if $N=0$. This part from $v$ uses $D$ odd departures. Applying
(5) to the last $N$ returns shows that the site after $\ell$
steps from $v$ is $2^d x+w$ for nonnegative $d,w$ obeying the
offset bound. The last $N$ returns take $A+d$ shortcuts.
Set $h=\ell+d$. Subtracting $2^h u$ from $v$ gives an integer $b$
with $T^\ell b=2^d+w$ and $J_\ell(b)=D$. It is positive as
in Section 2. It is not two modulo three since $3\nmid u$.
Positive carry gives $3^D b<2^\ell(2^d+w)\le200001\cdot2^h$.
If $h\le2D$ this is a listed entry. Otherwise $h>2D\ge H$.
Either way $h\ge H$.

An odd shortcut multiplies the value plus one by $3/2$ and
an even one multiplies it by at most $2/3$. Hence
$$
 (3/2)^g(x-1)\ge (3/2)^g(y+1)\ge v+1
   =2^h u+b+1>2^{h-H}R_D(x-1).                                 \tag{7}
$$
Thus $g\ge G$. The visitor uses $N+D+g$ odd departures
and at least $g+A+h$ shortcuts. The two excesses therefore
have lower bounds $D+G$ and $H+G$ respectively.
When $g=G$, the bound $(3/2)^{G-1}\le R_D$ forces
$h=H$ and excludes any even departure before the cut.
Consequently equality in either lower bound requires a
minimizing entry with
$$
 3^G\mid 2^H u+b+1,\qquad
             y=2^G(2^H u+b+1)/3^G-1<x .                        \tag{8}
$$
Conversely (8) gives a positive odd $y$ taking $G$ successive
odd shortcuts to $v$, followed by the lifted path above.
It attains both bounds. This concerns existence at the given
$x$ since stripping leading halvings may change the visitor.
The congruence in (8) selects a unit class of $u$ modulo
$3^G$ because $b\not\equiv2\bmod3$. It combines with the
binary prescription, and the size inequality holds for every
sufficiently large choice since $(2/3)^G R_D<1$. This proves
simultaneous attainment over the realizations.

## 5. A shorter visit to the start

For the empty word the path test in (6) is simply
$T^h b=1$, $J_h(b)=D$ by shifting the start by $2^h u$.
Write $H_0,G_0$ for its two parameters. At any minimizing
entry $b<2^{H_0}/3^D$ by positive carry. Thus
$(2/3)^{G_0}(b+1)<2$, and the size test in (8) holds even
on the smallest positive lift. This visitor reaches $x$
itself. Since $H_0\le2D$, it has $G_0\le k$.

For the sharper asymptotic bound assume the finite-place
rational Subspace Theorem as used in L13794. Put
$\gamma=1-\theta/2$, fix $0<\lambda<\gamma$, and take
$$
                 l=\lfloor\lambda D\rfloor,\qquad
                 j=D-l,\qquad X=2^{2\gamma j}.
$$
For each integer $0\le a\le\sqrt j$ consider first arrivals
at one with $j-a$ odd departures at $h=\lfloor2j-\theta a\rfloor$.
Apply [[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|L13807 (2)]]
to the singleton target set, which satisfies its summability
condition. The limiting mass of this target is positive by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a,b)]],
since its basin is invariant and one is a fertile head.
The size coordinate $B=h-\theta(j-a)$ is in
$(\log_2 X-1,\log_2 X]$. Thus $B/\gamma=2j+O(1)$ and the
normal argument $2\gamma(h-B/\gamma)/(\theta\sqrt{B/\gamma})$
stays bounded. Each cell has reciprocal mass $\gg1/\sqrt j$
uniformly in $a$.

Each first-hit path has distinct states. For its start $v$,
the exact product gives
$$
 2^B=v\prod_{\substack{0\le i<h\\T^i v\ \mathrm{odd}}}
                      \left(1+\frac1{3T^i v}\right).
$$
The product is bounded above by an absolute constant by
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]
with minimum one. Thus $v\asymp X$ and $v\le X$. The cells
are disjoint. They supply a positive fraction of all starts
through $X$ satisfying
$$
 T^{2j}v\in\{1,2\},\qquad j-\sqrt j\le J_{2j}(v)\le j .
$$
Indeed the remaining $\lceil\theta a\rceil\le2a$ steps
add at most $a$ odd steps on the shortcut cycle $1,2,1$.

By [[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794 (1)]]
the same event has positive proportion for large $D$ in
$v\equiv-1\bmod3^l$. In fact
$\theta l/(2\gamma j)$ has limit strictly below one since
$\lambda<\gamma$. Hence $3^l\le X^\beta$ for some fixed
$\beta<1$, and $2j$ exceeds $(\log_2 3^l)/\gamma$ by at
least a fixed positive multiple of $\log_2 X$.

From $2^l(v+1)/3^l-1$ take $l$ consecutive odd shortcuts to
$v$, then $2j$ steps as above. Append a halving from two
if needed and at most $\sqrt j$ laps at one to give exactly
$D$ odd departures. If the source is two modulo three,
double it and prepend a halving. This gives a candidate for
$H_0$ of length at most $2D-l+O(\sqrt D)$, within the
truncation for large $D$. Let $\lambda$ increase to $\gamma$.
It follows that
$$
 \limsup_{D\to\infty}\frac{H_0}D\le2-\gamma,\qquad
 \limsup_{D\to\infty}\frac{G_0}D\le
             \frac{2-\gamma-\theta}{\theta-1}
             =\frac{\gamma}{\theta-1}<0.3548 .
$$
Combine (8) for the empty word with the binary class of any
prescribed word. At $N=D$ the least positive $u$ gives
$$
 \log_2 x\le A_N+1+\theta(D+G_0)+O(1)
        \le \big(\theta(2+\gamma/(\theta-1))+o(1)\big)D .
$$
The coefficient is below $1/0.267$. Both numerical comparisons
follow from $2^{1054}<3^{665}$ and $3^{200}<2^{317}$.
The asymptotic bound supplies no effective threshold.
