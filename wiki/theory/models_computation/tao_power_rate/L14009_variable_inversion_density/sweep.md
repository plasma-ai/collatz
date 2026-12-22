---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/sweep
title: "Transport with a variable number of odd inversions"
desc: |
  The entropy cost of choosing a row gives a recurrence for failure probabilities.
  At 7108 trits and 170686 shortcuts the deficit exceeds 739.9 bits.
tags: []
sources: []
created: 2026-12-20T04:11:06Z
updated: 2026-12-20T04:11:06Z
---

# Transport with a variable number of odd inversions

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

An inverse row has a fixed duration but may spend different numbers of
ternary digits on different inputs. We minimize the relative entropy
of the outputs, counting the choice of output group as part of the
output. The resulting logarithmic term pays for that choice in (6).
The [input hypotheses](inputs.md) fix the common successful set.

For example, the second 165-step policy with an 81-position
header allows $0,3,10,20$ or $22$ odd inversions. The branch
using three retains 19 more ternary digits than the one using 22.
At the same remaining time those two branches can therefore use
different estimates. The weights in the policy are coefficients
in an inequality. The transport determines the frequencies of
the branches.

## Clocks and input cells

Use $T(x)=x/2$ on evens and $(3x+1)/2$ on odds. All logs are binary
except $\ln$. Write $\theta=\log 3$, $[b]=\{0,\ldots,b-1\}$, and
$U_b$ for fresh independent uniform integer noise on $[b]$.
Use the successful set $F$ modulo $3^{2400}$ of the
[input hypotheses](inputs.md). At precision $n\ge2400$ and time $C$, a
success is any word of $C$ inverse shortcuts with exactly $n-2400$
odd inversions ending in $F$. This depends only on the input modulo
$3^n$. At each fixed unit digit $i=1,2$ write the input as $i+3X$.

Let $X(n,C)$ in formulas with two arguments denote a proved lower
bound in bits on the deficit of failures on **each** unit digit.
That is, the fraction failing is at most $2^{-X(n,C)}$. Every law on
the failures thus has deficit $(n-1)\theta-H(X)\ge X(n,C)$. Conversely
the uniform law on failures attains the deficit given by their fraction.
In particular a proposed bound $D$ can be proved by assuming the
uniform law on failures has deficit $\delta<D$. Its density relative
to uniform on the free group is bounded by $2^D$.

The initial nonzero cells are exactly the fine rows present in
the [fine ledger](inputs.md) at the stated shifted clocks. Cell $(k,a,x)$ gives
$$
               X(2436+13k,187k-276+107a)\ge x/65536 .
$$
These are hypotheses on the common set $F$. Zero always works.
Extra time may be spent on doublings at the beginning, which permute
unit slices. Extra odd inversions may be spent individually in six
shortcuts each while preserving the bound. For a unit $z$ and desired
output unit digit $y$ choose the unique $0\le b<6$ with
$2^b\equiv 2^6 z-3y\bmod9$. On each fixed low slice the remaining
coordinate is sent by an affine permutation. Mixing cannot increase
deficit above the initial one, by the entropy chain rule. This proves
the padding rules used below.

## One row with several possible output groups

Fix a duration $d$, header width $h$, exponent $\beta$ and cutoff $K$
from the [policy file](evidence/assets/policies.txt). A policy is a vector of
nonnegative weights $a_q$ indexed by $0\le q\le22$, omitting zeros,
with the following property. Write $m=d-h$ and let $F_q$ be the
piecewise linear binomial profile in the [integer check](headers.md)
for width $m$ and the radius obtained there for $q,h$. Set $F_q(0)=0$
and interpolate from zero to the first positive node. Each $F_q$
is concave since the ratios of the shifted binomial coefficients to
the original ones decrease, and the first slope from zero is at
least the next slope. The checked property is
$$
      \sum_q a_q F_q(p)\ge \min(p^{1-\beta},p\,2^{\beta K})
      \qquad(2^{-m}\le p\le1).                         \tag{1}
$$
The right side may be replaced by $p^{1-\beta}$ if $K\ge m$.
In particular $A=\sum a_q\ge1$.

The actual row may have any duration $h<d'\le d$. Put $B=2^{d'-h}$.
Write $G$ for the current free group of order a power of three,
$G_q$ for the cyclic group of order $|G|/3^q$, $i$ for the current
unit digit, and $V=2^{d'}X$ in $G$. The chosen output digit $y_q$
is 2 for $q>0$ and $2^{d'}i\bmod 3$ for $q=0$. An [inverse word](headers.md) with numerator
$N$ gives an edge to $(q,Y)$ with
$$
    3^qY=V+t\quad\hbox{in }G,\qquad
    t=(2^{d'}i-3^q y_q-N)/3.                             \tag{2}
$$
Here multiplication by $3^q$ means the injection from $G_q$ into $G$.
The [header construction](headers.md) gives a choice of $t$
depending only on the low slice $v=V\bmod 3^q$ and the chosen low
marks. It has $t\equiv-v\bmod 3^q$. For $q=0$ take pure doublings.
On each slice we have a relation $j\to j'$ on $[B]$ given by
$j+t\equiv j'\bmod B$ with these choices of $t$. Its image on every
set of relative size $p$ has relative size at least $F_q(p)$.
Indeed, modulo $B$, subtract the translation with no low marks.
The differences are sums of powers of two with the ordered odd
coefficients $-3^{-1}3^{q-i'}$ for the successive low marks $i'$,
with the inverse taken modulo $B$. Apply the translated cube bound
[for ordered odd coefficients](inputs.md). For a shorter duration, lift the input and image
sets to all extensions to $m$ bits. Every wider move reduces to an
allowed one because the marks below $d'-h$ form an initial segment.
This preserves both relative sizes.

Take
$$
       D_h=11\ (h=132),\qquad D_h=2500\ (h=70,81).
$$
Restrict choices so that $|t|\le D_h2^{d'}$. In fact for $s$ high marks
use only the first $w$ header positions, where $w$ is the width in
the [table](evidence/assets/headers.txt). Then
$N/2^{d'}\le((3/2)^s-1)2^{w-h}+3^q2^{-h}$ by maximizing the high
marks and bounding the low ones by their geometric sum.
[price.py](evidence/util/price.py) verifies the stated bounds.

### Entropy minimization and the cap

All densities on a single group are with respect to uniform probability.
For input density $p$ on $V$, choose a coupling along the allowed edges
minimizing the output expectation of $\log g_q(Y)$, where $g_q$ is
the density of the joint output with respect to $a_q$ times uniform
probability on $G_q$. Equivalently minimize the sum of $g\log g$
against that reference. The finite minimum exists. Set
$f(V)=\min_{(q,Y)\text{ allowed}} g_q(Y)$. Every used edge attains
that minimum by varying a small amount of mass. This also rules out
a zero minimum at a point with positive input mass. With $\pi_q$
the resulting probabilities of $q$, we have
$$
  \mathbb E_p\log f
   =\sum_q\pi_q\bigl(\operatorname{def}(Y\mid q)+\log(\pi_q/a_q)\bigr).
                                                               \tag{3}
$$
Zero-mass summands are omitted.

If the input density is bounded by $M$, the joint output density
with respect to the **normalized** reference $(a_q/A)$ times uniform
is bounded by $M$ too. Indeed a reference transition chooses $q$
independently with probabilities $a_q/A$ and then one fixed legal
translation per slice. It sends uniform to the normalized reference
by an affine permutation on each slice. All the mass sent by the
minimizer into $\{Ag_q>M\}$ comes from inputs whose every allowed
output lies in that set. Their uniform measure is at most the
normalized reference measure of the set, a contradiction if it is
nonempty. The same argument works for a single translation relation
containing a permutation on a fixed slice.

Consequently, starting with cap $2^D$, at a history $\eta$ of past
choices of $q$ having probability $w_\eta>0$, the conditional density
is bounded by $2^D r_\eta/w_\eta$. Here $r_\eta$ is the product of
the reference probabilities along the history. The policy may depend
on the history. At a fixed row $\sum_\eta r_\eta\le1$ over reached
histories. The preliminary short transport also preserves the cap,
by working conditionally on its low slices and then averaging.

### The row inequality

Fix a history. Take $L$ a positive multiple of $3^{22}$, and
$S\phi(w)=L^{-1}\sum_{l\in[L]}\phi(w+B l)$. For $z\in G$ and
$j\in[B]$ put $f_z(j)=Sf(z+j)$. For fixed $q,v$ let $f_{z,v}(j)$
be the same average restricted to $z+j+B l\equiv v\bmod 3^q$,
renormalized by $3^q$. There are exactly $L/3^q$ such indices, so
the mean over $v$ is $f_z(j)$. Every edge on this slice satisfies
$j+t=j'+Bc$ with $|c|\le P=1+D_h2^h$. Hence
$$
 f_{z,v}(j)\le G_{q,z}(j')=
 \frac{3^q}{L}
 \sum_{\substack{-P\le l'<L+P\\z+j'+Bl'\equiv0\bmod 3^q}}
 g_q((z+j'+Bl')/3^q).
$$
The sum on the right includes all the required terms by taking
$l'=l+c$. It is independent of $v$. The mean over uniform $z,j'$
is $(1+2P/L)\mathbb E_{G_q}g_q$.

For a nonnegative function $b$ on $[B]$ set
$$
       \mathcal L_q(b)=\int_0^\infty F_q(\mu\{b>u\})\,du,
$$
with $\mu$ uniform there. This functional is convex. Sorting the values
of $b$ in decreasing order gives a weighted sum with weights
$F_q(i/B)-F_q((i-1)/B)$ for $1\le i\le B$. The weights decrease by
concavity, so this is a maximum over permutations of linear functionals.
The image bound for each superlevel set gives
$\mathbb E_{j'}G_{q,z}(j')\ge\mathcal L_q(f_{z,v})$.
Average in $v$ and use convexity to replace the latter by
$\mathcal L_q(f_z)$. Summing with weights $a_q$ and applying (1) yields
$$
 \mathbb E_z I_z\le 1+2P/L,\qquad
 I_z=\int_0^\infty \min(p_u^{1-\beta},p_u 2^{K\beta})\,du,\quad
 p_u=\mu\{f_z>u\}.                                             \tag{4}
$$
The positive sizes here are at least $1/B\ge 2^{-m}$. If $K\ge m$
the first term suffices.

Write $m_z=\mathbb E_j Sp(z+j)$, $p_z(j)=Sp(z+j)/m_z$ when $m_z>0$.
Under joint density $Sp(z+j)$ the mean conditional deficit of $j$ is
$$
     \mathbb E_z m_z\operatorname{def}(p_z)
       =H(V+B U_L+U_B)-H(V+B U_L)=:\Delta.
$$
Indeed $j$ is initially uniform independent of $V-B U_L$ and
$z=V-B U_L-j$. Changing the signs of uniform interval noises
only translates their laws. Here and below $\mathbb E_z$ without
a density denotes the uniform average.

By the log-sum inequality applied to the averaging operator $S$,
$$
 \mathbb E_p\log(f/p)
 \le \mathbb E_{z,j}Sp(z+j)\log\frac{f_z(j)}{Sp(z+j)} .
$$
After adding $\beta\Delta$ to the right side it becomes
$\mathbb E_z m_z\mathbb E_{p_z}\log(f_z/(m_z p_z^{1-\beta}))$.
For each $z$ use Jensen and integrate over the superlevel sets of
$f_z$. Hölder and the density cap give
$$
 \int p_z^\beta f_z\,d\mu
 \le I_z \max\left(1,
       \left(\frac{2^{D-K}r_\eta}{w_\eta m_z}\right)^\beta\right).
$$
Indeed on a set of measure $p_u$ the integral of $p_z^\beta$ is
bounded by both $p_u^{1-\beta}$ and
$p_u(2^D r_\eta/(w_\eta m_z))^\beta$. The maximum factor can be
omitted altogether for $K\ge m$.

Now $\mathbb E_z m_z\log(I_z/m_z)\le\log\mathbb E_z I_z$.
For the extra factor use
$\sup_{s>0}s(\log(a/s))_+=a/(e\ln2)$ with $e$ here Euler's number.
After averaging histories, $\sum r_\eta\le1$ bounds its contribution
by $.532\beta\,2^{D-K}$. Thus by (3) and (4) the mean **input
deficit minus output deficit** is at least
$$
 \beta\,\mathbb E_\eta\Delta
 +\mathbb E_{\eta,q}\log(\pi_q/a_q)
 -\mathbb E_\eta\log(1+2P/L)-.532\beta\,2^{D-K}.             \tag{5}
$$
The last charge is zero when $K\ge m$. All conditional probabilities
and weights inside the expectations refer to their own histories.

## Transferring the increments to a common coordinate

Write $Z$ for the free coordinate just after the preliminary short
step, with $n$ trits including the unit digit. Define
$P_u=H(2^uZ+U_{2^u})-H(Z)$. Double $155-h$ times before the main rows.
Rows of duration at most $h$ are simply doublings and can be folded
into the adjacent gaps. If $j$ active rows have preceded the present
row, let $r$ be their total number of odd inversions, $M=3^r$ and $a$
the elapsed time since $Z$. Take
$$
      L=3^{22}\left\lfloor 2^{a+h}/(M3^{22})\right\rfloor .
$$
We have $M\le 2^{35j}$ and $a\ge155-h+(h+1)j$.

For the two entropies in $\Delta$ divide the shorter variable by $B$
in the group. At endpoint $s=h,d'$ the variable is then
$2^s X+U_{2^{s-h}L}$. Multiply by $M$ into the starting group and
add $U_M$. This increases each entropy by exactly $\log M$.
The new lengths $2^{s-h}ML$ differ from $2^{a+s}$ by relative error
at most $2^{-120}$. By conditioning on the extra part of the interval,
the error costs at most $h_2(2^{-120})+12000\cdot2^{-120}$ per endpoint,
where $h_2$ is binary entropy.

Condition on a history. In the starting group $MX-2^a Z$ has, up to
a deterministic translation, representatives in an interval of width
at most
$$
    2^a\,2D_h\,2^{h-155}\sum_{i\ge0}2^{-36i}<2^a\,2^{-18}.
$$
Indeed each earlier (2) contributes its displacement multiplied by
the earlier accumulated power of three and all subsequent powers of
two. The pure doublings give only deterministic terms on this history.
Apply the following coupling to both endpoints
together. The difference of the two entropy increments costs at most
$h_2(2^{-18})$. In detail, use the same uniform noise modulo the
shorter length, shifted to cancel the displacement. Choose the deterministic translation to make the residual
shift nonnegative. Conditional on the pair of starting variables,
the shifted noise remains uniform and the chance of wrapping is
at most $2^{-18}$. The two laws differ by a constant and the
interval length times a binary wrap indicator. Multiply by $B$ and add the same $U_B$ to reach the longer
endpoint. At each endpoint the two entropies conditioned on that
indicator agree, since their difference is then deterministic.
The mutual information with the same indicator decreases
for both processes by amounts in $[0,H(\text{indicator})]$.

The ideal increments obtained this way are conditional on the
history. Their average is at least the unconditional
$P_{a+d'}-P_{a+h}$, since the transition multiplying by $B$ and
adding independent noise decreases information about the history.
This is why adapting the policy does not require independence of
the preceding choices.

In (5) the carry ratios satisfy $2P/L\le 2^{-18-36j}$.
The final noise will cover at least eight periods and has deficit
at most $1/(256\ln2)$ by the two possible residue counts and
$\ln x\le x-1$. Indeed the squared relative deviation from uniform
averages at most one quarter divided by the squared number of periods.
Convolution cannot increase the deficit. There are at most 88 active
rows, $\beta\le.613$, and the final coefficient is at most $.4$.
[price.py](evidence/util/price.py) bounds the total of these smoothing and carry
charges by $.006267<.008$. The separate cutoff charge in (5) remains.

## The sweep recurrence

The state being proved has precision $n+5$ and clock $C$.
After the preliminary short step use a schedule of length $T_n$
from $Z$. The first $155-h$ doublings leave $B_*$ positions, where
$$
    T_n=\lceil 317(n-1)/200\rceil+3,\qquad B_*=T_n-(155-h)
$$
For each phase $i=0,\ldots,d-1$ use duration $i$, then rows of
duration $d$ stopping at $B_*$ and shortening the last row if needed.
Ignore zero durations. A row is active exactly when its length exceeds
$h$. At every position $h\le z<B_*$ exactly $d-h$ phases earn the
increment indexed by $z$ since $(z-i)\bmod d$ must lie in $[h,d)$.
This also counts the initial partial row correctly. Thus after
averaging the coefficient is $g=\beta(d-h)/d$, starting at noise
index 155.

The number of active rows equals
$$
 [i>h]+1+\left\lfloor(B_*-h-1-i)/d\right\rfloor .
$$
It takes at most two adjacent values since the two jumps have opposite
signs. Its sum over phases is $S=B_*+d-2h-1$. The number of phases
with $j$ active rows is consequently $w_j=(d-|S-jd|)_+$, and
$J=\lceil S/d\rceil$ bounds all the counts.

Use multiples of 62 for clock states. Define
$C_0=C-62\lceil(31+T_n)/62\rceil$. At this clock form
$$
 z_0(l)=2^{-X(l,C_0)},\qquad
 z_{j+1}(l)=\min_{a}\sum_q a_q z_j(l-q),\qquad
 H_*=\frac1d\sum_j w_j(-\log z_j(n)).                       \tag{6}
$$
The minimum is over policies with the same $(d,h,K,\beta)$.
Use only sweeps with $n-22J\ge2400$. Any slack in the clock is
filled with doublings. All choices preserve support on failures at
the remaining clocks, since otherwise adjoining the prefix would
give a success at the original clocks.

To see (6), apply (5) successively. At a node with $j+1$ active
rows left, choose a minimizing policy in (6) and then the optimal
transport for that policy. For every possible distribution $\pi$,
$$
     \sum_q\pi_q\left(-\log z_j(l-q)+\log(\pi_q/a_q)\right)
        \ge -\log\sum_q a_q z_j(l-q)
$$
by relative entropy. Iteration bounds the eventual mean deficit
plus all the log terms in (5) from below by $-\log z_{j+1}(l)$.
No truncation of $z_j$ at one is used. This lets each history use
the full strength of its own remaining precision.

Let $\delta_S$ be the deficit of $Z$. Averaging the phases and using
the terminal noise gives
$$
    (1-g)\delta_S\ge H_* -g P_{155}-\epsilon,\qquad
    \epsilon=.008+J\cdot.532\beta\,2^{-b},                    \tag{7}
$$
when the proposed bound $D$ is at most $K-b$.
Omit the second term of $\epsilon$ when $K\ge d-h$.

For the [preliminary comparison](five.md), choose a
short entropy maximizer on each slice. Let $h_S,h_L$ be the average
maximal entropy gains on slices for the short and long options.
Writing $X_S=X(n,C-62)$ and $X_L=X(n,C-186)$, we have
$$
 \delta_S\le\delta-h_S,\qquad
 0\le h_S\le\delta-X_S,\qquad 0\le h_L\le\delta-X_L,\qquad
 P_{155}\le11.75h_L+5h_S+.197 .
$$
The short step spends 31 shortcuts, so the shorter comparison clock
has 31 doublings of slack. Substitute in (7) and put
$u=11.75g$, $v=\max(0,6g-1)$. We get
$$
 (1-g+u+v)\delta\ \ge\ H_*-\epsilon-.197g+uX_L+vX_S .
$$
If $6g-1<0$ we used $h_S\ge0$. It follows by the initial uniform
failure argument that we may offer the bound
$$
 \min\left(900,K-b,
    \frac{H_*-\epsilon-.197g+uX_L+vX_S}{1-g+u+v}\right)        \tag{8}
$$
at $(n+5,C)$. The replay takes the best of such bounds for
$5\le b\le12$, the available cells, zero and the padding rules.

### Integer implementation

[replay.cpp](evidence/util/replay.cpp) reads the [342 policies](evidence/assets/policies.txt)
in 66 families. It stores deficits in units of $1/U$, $U=65536$.
The main and preliminary errors $.008,.197$ are rounded up to
$525/U,12911/U$ respectively. The cutoff charge is rounded up
separately. Each positive quotient in (8) is rounded down.

* For $r=4503551994910841$, [price.py](evidence/util/price.py) verifies
  $r^U<2^{52U-1}<(r+1)^U$. Repeated multiplication on a grid of
  spacing $2^{-52}$, rounding outwards, encloses all $2^{-j/U}$,
  $0\le j\le U$. Use the upper table for $z_0$ and compare with
  the lower table for a lower bound on $-\log z_j$.
* After a policy step a positive upper bound in (6) is stored as $a2^e$ with
  $2^{30}\le a<2^{31}$. Round the weights **up** to denominator
  $2^{30}$ for this arithmetic only. Align all terms to the largest
  exponent of the inputs in the sum, rounding their mantissas up.
  A right shift of 31 bits or more then gives one. The sum of
  the weight numerators is at most $2^{32}$, so their dot product
  with the aligned mantissas fits in 63 bits. Round the result up
  again on returning to a 31-bit mantissa. The minimum of these
  upper bounds is still an upper bound. The entropy proof uses the
  original weights at denominator $2^{56}$.
* The replay computes forward in $C_0$ and queues each numerator
  $dH_*$ for its unique later clock $C$. The delay is strictly
  between zero and the queue length. At a fixed $n$, the delay
  depends only on $n$, so entries from different times do not mix.
  The two phase counts are accumulated with the same precision
  range, with assertions covering the support of $w_j$. Pruning
  skips entire candidate sweeps and leaves all the terms of each
  used offer intact. The recurrence needs no optimality claim.

In the first step of (6) the mantissa of $z_0$ itself may be
below $2^{30}$ when the fractional part of the deficit is positive.
It is at least $2^{29}$. Each policy sum is normalized before
conversion back to bits. Since the largest exponent has a positive
integer weight, the dot product has at least 30 bits. To ensure
the shift is nonnegative, the replay checks it on each sum.

The output is
$$
      X(7108,170686)\ge 48490392/65536=739.9046630859375.      \tag{9}
$$
