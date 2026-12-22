---
name: theory/models_computation/tao_power_rate/L14124_visitor_fractions_after_a_reflected_cut/_proof
desc: |
  Select a return in a retained interval of binary observations.
  Sum over ranks before averaging the real position, then
  restart at cuts to control all long enough prefixes.
tags: []
sources: []
created: 2026-12-19T17:24:22Z
updated: 2026-12-19T17:24:22Z
---

# theory/models_computation/tao_power_rate/L14124_visitor_fractions_after_a_reflected_cut/_proof

[[theory/models_computation/tao_power_rate/L14124_visitor_fractions_after_a_reflected_cut/_index|..]]

***

## 1. The short mean

Let $(D_t,A_t)$ start at $(d,A)$ with $1\le A\le3^d2^{o(d)}$.
Use a fresh fair $b_t$ at step $t$, numbering from one. Set
$$
 e_t=(A_{t-1}-b_t)\bmod2,\quad D_t=D_{t-1}+e_t-b_t,\quad
 A_t=(3^{e_t}A_{t-1}+e_t+3^{D_t}b_t)/2 .
$$
Count a cut at $d$ for $D_t=d,b_t=1$. Kill at zero.
Use $\theta=\log_2 3$, $\gamma=1-\theta/2$ and
$\alpha=\theta/\gamma$. Write $T$ for the shortcut map,
$J_n$ for its odd count. Work first with a fixed function
$g_d=g$ on positive integers, $|g|\le1$, $g(Tx)=g(x)$,
of ordinary mean $\mu$. Section 6 treats also
$g_d(x)=[S(x)\le w\sqrt d]$ for fixed real $w$, with
$\mu=p\Phi(w/\sqrt\alpha)$ as on the statement page.
In particular $S=2J_n-n$ at a hit of one, infinite otherwise.

The main estimate, for every fixed $0<v<1/2$, is
$$
 \mathbb E_{d,A}\sum_{0<t\le vd}
   [D_t=d,\ b_t=1](g_d(A_t)-\mu)=o(\sqrt d).                  \tag{1}
$$
The level cannot reach zero on this interval.
All limits for the initial intercept hold along every allowed
sequence, hence uniformly for $A\le3^d2^{a_d}$ with any
specified $a_d=o(d)$.

### Visits and moments

The sign of each move is fair given the past, since whether
the next step moves is determined before its bit. The embedded
walk is simple and symmetric. At a state $(l,z)$, $l>0$, the
first $j$ steps are all holds precisely when
$(1+3^l)Y\equiv z\bmod 2^j$ on a uniform binary input $Y$.
Indeed the two inputs $z-3^lY,Y$ must have the same first
$j$ parities, equivalent to equal low bits by parity lifting.
Since $v_2(1+3^l)\le2$, the conditional mean wait through
a move is at most four. Thus killing occurs almost surely.
The expected number of visits to any one level in $h$ dates
is $O(\sqrt{1+h})$ from any start. Charge the full wait
at each embedded visit through $h$ moves and use the binomial
peak bound. Ordering two visit dates and restarting gives
second moment $O(1+h)$.

For a bit word $w_1,\ldots,w_t$ let $V_t(w)$ be the image
of zero using the branches $z\mapsto(3^{w_i}z+w_i)/2$ in order.
Set $V_0=0$. As in [[theory/models_computation/tao_power_rate/L14123_mixing_at_a_fixed_reflected_level/_proof|L14123, proof §2]], the two inputs
have separately fair parity streams $e,b$, with
$$
 \frac{A_t}{3^{D_t}}=3^{J_t(Y)}2^{-t}\frac{A}{3^d}
                     +V_t(b)+3^{-D_t}V_t(e).                  \tag{2}
$$
Here $Y$ has uniform binary digits and either stream can
continue past death for its marginal estimates. On fair words
$\sup_t\mathbb E\sqrt{V_t}<\infty$ by subadditivity and the
mean square root of the slope, $(1+\sqrt3)/(2\sqrt2)<1$.

## 2. Replacing the first steps

For the mean in (1) first work on $u d<t\le v d$ with
$0<u<v<1/2$ fixed. Let $K$ be even with $K/d\to \xi$, a sufficiently
small positive constant below $u/4$, and put
$$
              c=K/2,\qquad q=3^{d-c},\qquad X=q2^K .
$$
Sample $M$ uniformly in $[2^K,2^{K+1})$ on the integers. Run the
first $K$ actual steps with
$$
            Y=-M/3^c,\qquad x=A+qM=A-3^dY .
$$
On rationals with odd denominator use parity by inversion.
Both inputs separately have fair bits through that precision. Let $j=J_K(x)$,
$a=J_K(Y)$, with $J$ counting odd departures. Writing $W=T^K Y$,
the actual and replacement pairs at date $K$ are
$$
 \big(d+j-a,\ T^K x+3^{d+j-a} W\big),\qquad
 \big(d+j-c,\ T^K x\big).                                    \tag{3}
$$
Both now use fresh bits. They can be coupled to agree by $u d$
except with probability $O(\sqrt{K/(u d)})+o(1)$. Indeed use
a common fresh first input on binary periods, as in [[theory/models_computation/tao_power_rate/L14123_mixing_at_a_fixed_reflected_level/_proof|L14123, proof §7]].
The actual second input equals $3^{a-c}$ times the replacement
second input plus $W$. Its offset has denominator dividing
$3^{(c-a)_+}$ because it has odd denominator and
$W=-3^{a-c}M/2^K+V_K(b)$. Its numerator with this denominator
has log size $O(1+|a-c|+\log(1+V_K(b)))$. For $a<c$ reverse
the comparison and multiply the offset by $-3^{c-a}$.
Apply [[theory/models_computation/tao_power_rate/L14123_mixing_at_a_fixed_reflected_level/_proof|L14123, proof §6]] using only [[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]].
For $g=|a-c|$ we are now comparing a uniform second input
$y$ with $3^g y+I$ for an integer $I$. After $l$ steps their
states agree with $J_l(y)=g+J_l(3^g y+I)$ except at cost
$O((1+g+\sqrt{\log(2+|I|)})/\sqrt l)$. Use
$l=\lfloor ud\rfloor-K$, $\mathbb E|a-c|=O(\sqrt K)$ and the bounded
half moment of $V_K(b)$. The count adjustment gives equal final
levels and then equal intercepts. There is no killing here.
By the visit second moment, the error in the expected centered
sum on this interval divided by $\sqrt d$ is
$O((\xi/u)^{1/4})+o(1)$.

The replacement gives a uniform integer progression while keeping
the original clock. Number the fresh fair bits $b$ anew from one
after date $K$. Let $B_p$ count the first $p$ new ones and write
$$
 r_p=\sum_{i=1}^p b_i2^{i-1}3^{-B_i}=2^p3^{-B_p}V_p(b),
 \qquad n_t=A+q(M+2^K r_{t-K}),\qquad t\ge K .                 \tag{4}
$$
For $t<d/2$ the $n_t$ are integers. With $p=t-K$ the replacement
intercept is $T^t n_t$ and the level is $d+J_t(n_t)-c-B_p$.
This follows by taking the second input $-r_p$ from (3), which
has word $b_1,\ldots,b_p$ and ends at zero. Indeed changing
$x$ by $q2^K r_p$ preserves its first $K$ steps of parity
and increases $T^K x$ by $3^{d+j-c} r_p$. Extending the word
changes $n_t$ by a multiple of $2^t$. For invariant $g$ the marks are $g(n_t)$.
A cut needs $b_p=1$ and $J_t(n_t)=c+B_p$. This is an exact count
condition with small probability. We will compare a bounded
choice of a cut before summing. An $o(1)$ error per date would
not suffice.

## 3. Sparse observations with one full interval

For fixed $\xi$ we will estimate the replacement sum on
$ud<t\le vd$ in blocks. Take $s$ even and $l$ divisible by four,
both proportional to $K$, with
$$
             K<s<s+l<d/2,\qquad l/K<10^{-5}.
$$
Call $[s,s+l]$ the active interval. Count cuts only in its
second half $s+l/2<t\le s+l$. These halves can tile the required
dates up to $O(1)$ end dates. Indeed divide $(ud,vd]$ into
sufficiently many equal intervals, their number fixed, and round
the division points to even integers inside the range. Extend
each piece to the left by its own length. The resulting active
intervals satisfy the conditions since $\xi<u/4$. Only the halves
used for counting need to be disjoint.

Fix the word $b$ of fresh bits in (4) through $s+l-K$. Write
$n=n_{s+l}$. For each candidate date in the second half we have
$$
                n_t=n+\Delta_t,\qquad 2^t\mid\Delta_t .          \tag{5}
$$
Indeed the omitted terms of (4) start with a factor $2^t$
and $q$ clears all their denominators. The shifts are fixed
given $b$. We will choose one shift using an observation of the
whole active interval. The estimates here are uniform in $b$.

### The observations

Use the progression construction of
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_proof|L13794, proof §§1 and 2]].
Put $N=\log_2 X=\theta d+\gamma K$ and $\delta=1/2$. Since
$K/N$ has a positive limit, $q\le X^\beta$ for some fixed
$\beta<1$. Its only prime factor is three. Take
$0<\epsilon<\delta/128$ and write $\tau=\gamma\epsilon$.
Choose even times $t_*,t_0$ with
$$
 N-\gamma t_*=\delta K+O(1),\qquad
 t_0=t_*-\epsilon K+O(1).
$$
Both times are proportional to $K$ and $t_0$ exceeds $s+l$ by
at least a fixed multiple of $K$. Partition the real line into
bins of width $2^{(1-\delta-\tau/4)K}$. We keep the bin of $M$
for every shift. We can take $\epsilon$ arbitrarily small after
fixing the length of the active interval as a fraction of $K$.

At even observation times $v$ and for an integer input $z$ put
$$
 \begin{aligned}
 R&=\lceil K^{2/3}\rceil,\qquad d_0=0,\qquad d_v=-R\quad(v>0),\\
 U_v(z)&=3^{v/2+d_v}2^{-v}z,\\
 x_z(v,j)&=\lfloor 3^{v/2+j}2^{-v}z\rfloor .
 \end{aligned}
$$
An ordinary cell $[v,v+a]$ reads $\lfloor U_v(z)\rfloor$
modulo $2^a$. At $s$ we also read the whole active word
$$
             \omega(z)=x_z(s,j)\bmod 2^l
$$
for a deterministic incoming exponent $j=O(\sqrt K)$.

First use a fixed progression $z=qM+\eta$ with any integer $\eta$.
Take the active cell and any fixed number of ordinary cells in
$[0,t_0]$ of total ordinary length at most $\tau K/128$. Cells
have even endpoints and disjoint interiors. Lengths and positive
separations, including from zero, are proportional to $K$.
The ordinary words and $\omega(z)$ have the law of independent
fair words independent also of the bin, up to
$O(2^{-\kappa K})$ in summed absolute mass for some $\kappa>0$.
Here and below $\kappa$ may decrease and depends on the fixed
parameters and subdivision. The word law is for each fixed $j$.

We use a more detailed comparison for local calculations.
Join touching cells into runs. For a run starting at $v$ of
length $a$, retain $\lfloor U_v(z)\rfloor\bmod 2^a$ and its
underlying fractional part $\{U_v(z)\}$ to a partition into
$2^{o(K)}$ intervals, allowed to depend on that low word.
In the comparison law give each run an independent uniform
word and, independently, a uniform fraction on $[0,1)$, using
fraction zero at $v=0$. Apply the partitions to these variables.
The same error bound holds for this law together with the bin.
Without keeping the bin it holds for any such collection of
total length at most $\delta K/32$, counting the active cell
if present. In this version each run must start by $t_*$ but
may end later.

Inside a run we obtain $U_{v+r}$ from $U_v$ by the multiplier
$$
                  3^{r/2+d_{v+r}-d_v}2^{-r}.
$$
The numerator is an odd integer for large $K$ and the multiplier
is at most one. Given the fraction and the first $r$ low bits,
a cell of length $a$ reads the next $a$ bits by an odd multiplier
and a known additive offset modulo $2^a$. For $\omega(z)$ the
extra multiplier $3^{j+R}$ is also odd. Thus the successive
words are independent and fair in the comparison law. The
fraction at $s$ can depend on earlier touching words. For each
full run word an interior floor needs at most one fractional
cut, or $2^{o(K)}$ cuts with the extra multiplier. We can retain
the partitions needed for any fixed finite list of such $j$.

### Spacing and the size of the error

Write $a_0$ for the length of the run starting at zero, or
zero if absent. Prescribe $M\bmod 2^{a_0}$ in each complete
bin. This fixes the initial word, whose law in that bin is
uniform up to exponentially small error by counting and the
oddness of $q$. Incomplete end bins have exponentially small
mass. For the remaining runs with starts $v_i$ and lengths
$a_i$ the circle arguments $U_{v_i}(z)/2^{a_i}\bmod1$ have
frequencies in the step $2^{a_0}$ of $M$ given by
$$
             C_i=q3^{v_i/2-R}2^{-(v_i+a_i-a_0)} .
$$
The intercept $\eta$ affects only the phases.

Write $\star$ for the run containing the active cell. It cannot
be initial since $s>K$. Choose $\lambda>0$ with $2\lambda K$
smaller than each positive separation between runs and from
zero, and with
$$
 \begin{aligned}
 a_0+\sum_{i\ne\star}(a_i+2\lambda K)&\le\tau K/16,\\
 a_0+\sum_i(a_i+2\lambda K)&\le K/16 .
 \end{aligned}
$$
The ordinary length bound and $l/K<10^{-5}$ allow both choices.
For a nonzero vector of integer indices $|f_i|\le 2^{a_i+\lambda K}$
put $F=\sum_i f_i C_i$ and denote distance to the nearest
integer by $\|\cdot\|$.

If $f_\star=0$, omit that entire run. Equation (2) of the
L13794 proof gives $\|F\|>2^{-(1/2-\tau/2)K}$ eventually.
If $f_\star\ne0$, we claim the stronger bound
$$
                         \|F\|>2^{-K/4}.
$$
Indeed $C_\star>1$ eventually since
$$
 \log_2 C_\star
 =\theta(d-K/2)-\gamma v_\star-\theta R-a_\star+a_0,
$$
where $v_\star\le s<d/2$, $K/d<1/8$ eventually and
$a_\star\le l+\tau K/128$. Thus $H=\max_i|f_iC_i|\ge1$.

Suppose the stronger bound fails on a subsequence. Take the
nearest integer $m$ to $F$. Clear the dyadic denominators of
the nonzero coordinates among $f_iC_i,-m$ by the largest of
these denominators. Since $d=O(K)$, the integer vector has
height $2^{O(K)}$. Use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at infinity, two and three. At infinity replace a coordinate
form attaining $H$ before clearing by the sum of all coordinate
forms. Keep the coordinate forms at two and three. Pass to a
subsequence fixing the support and the forms. The product of
the absolute values is bounded by
$$
      \frac{|F-m|}{H}\max(1,|m|)\prod_{f_i\ne0}|f_i|
                     \ll 2^{-K/4+K/16}.
$$
The common multiplier and the factors $C_i$ cancel by the
product formula. Also $\max(1,|m|)\ll H$ even when $m=0$.
In dimension one the product is at least one. Otherwise this
saving forces a fixed rational relation on a subsequence.

Clear the fixed coefficients of that relation. The latest run
occurring has strictly smallest valuation at two. Its denominator
exponent $v_i+a_i-a_0$ exceeds each earlier one by more than
$a_i+2\lambda K$, while $v_2(f_i)\le a_i+\lambda K$. This
comparison includes the integer coordinate with denominator
exponent zero. A nonzero $m$ alone cannot give a relation.
This proves the spacing bound.

Add independent Fejér noise of degree
$\lfloor 2^{a_i+\lambda K}\rfloor-1$ on each circle. Geometric
summation bounds each nonconstant coefficient in absolute value
by $O(2^{a_0-(1/2-\tau/4)K}/\|F\|)$. There are at most
$2^{\tau K/16-a_0}$ indices with $f_\star=0$ and at most
$2^{K/16-a_0}$ with $f_\star\ne0$ for large $K$. The respective
sums of absolute values of nonconstant coefficients are therefore
$$
          O(2^{-3\tau K/16}),\qquad O(2^{-(3/16-\tau/4)K}).
$$
The first sum has no factor counting the active words.

Without the bin, use the full interval of length $2^K$ and
choose $a_0+\sum_i(a_i+2\lambda K)\le\delta K/16$. The version
of L13794 proof §2 without bins gives
$\|F\|>2^{-(1-\delta/2)K}$ for every nonzero index in this
range. The sum is now $O(2^{-7\delta K/16})$.

In either case the smoothed density differs uniformly from one
by exponentially little. The Fejér tail beyond
$2^{-a_i-\lambda K/2}$ costs $O(2^{-\lambda K/2})$. There are
$2^{a_i+o(K)}$ partition boundaries on that circle, so the
smoothed law within this distance of them also has exponentially
small mass. Removing the noise proves the stated comparisons.
The thresholds may be ineffective.

### Choosing a shift from the active word

For fixed $b,j$ let the active word $\omega(n)$ select any
candidate $t=s+i$ in the second half or report absence. Use
$z_t=n_t$ and take $z_t=n$ for absence. Denote the earlier and
later ordinary words by $E$ and $P$, respectively. For each
fixed candidate, (5) gives
$$
 \begin{aligned}
 E(z_t)&=E(n),\\
 \omega(z_t)&\equiv\omega(n)+c_t\pmod {2^l},\\
 c_t&=3^{s/2+j}2^{-s}\Delta_t\in 2^i\mathbb Z .
 \end{aligned}
$$
Indeed every earlier cell ends by $s$. For absence use $c_t=0$.
Apply the fixed progression comparison to $z_t$ and subtract
$c_t$ on the active word. For every candidate the law of
$$
             (\mathrm{bin},E(n),\omega(n),P(z_t))
$$
is within $O(2^{-\kappa K})$ of the same product law. Restrict
each test to the event that $\omega(n)$ selects this candidate
and sum over the $O(K)$ choices. The events partition the word
space. This proves the product comparison with the selected
shift at total cost $O(K2^{-\kappa K})$.

For local comparisons suppose also that choosing $s+i$ is
decided by the low $i$ bits of $\omega(n)$. By the divisibility
of $c_t$ the event of choosing this $t$ is identical when read
on $\omega(z_t)$. For absence this holds by definition. Apply
the comparison without bins to the full partitioned observations
on $z_t$, including the active cell. Restrict by the choice read
on that same input. The common ideal law again sums to its
unconditional value with exponentially small error.

In particular, for a local run from $s$ through $s+l+a$, the
ideal $U_s$ is uniform modulo $2^{l+a}$ before partitioning.
Hence $3^{l/2}U_s/2^l$ is exactly uniform modulo $2^a$. This
is the argument at $s+l$, so its fraction and its next $a$
low bits are independent uniforms in this marginal law. Only
the partitioned comparisons transfer to the integers. We have
summed over choices at the observation step, without conditioning
on the selected date or on the way the incoming exponent was
reached.

## 4. Rounding with an observed cut

Fix the word $b$ and a rank $h\ge1$ among the cuts in the second
half of $(s,s+l]$. At the $h$th cut $t$ take
$g_d(T^t n_t)-\mu$, and take zero if there is no such cut. We
compare the expectation of this bounded test uniformly in $h,b$.
In particular we never divide by the probability of observing
the rank.

### The count and the choice

Use the finite grids of
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_proof|L13794, proof §§3 to 6]]
with the active interval $[s,s+l]$ as one step. Divide $[0,s]$
and $[s+l,t_0]$ into ordinary intervals of nearly equal even
lengths on each side. Take their lengths below $\delta K/512$
and above a fixed positive multiple of $K$. This can be done
with the total number $M_0$ of steps through $t_0$ fixed for
all sufficiently small $\epsilon$. Use an even comparison delay
$r_0$ proportional to $K$, shorter than $l/4$ and every
ordinary interval. Keep the exponent unchanged from $t_0$ to
$t_*$.

The exponent $j$ at time $v$ represents the cumulative odd
count $v/2+j$. Start with $j=0$. On a step of length $a$ with
input $z$ the exact update before rounding is
$$
                  j+J_a(x_z(v,j))-a/2.                       \tag{6}
$$
For an ordinary interval write $\Omega_{v,a}(z)$ for its cell
word, taking any positive representative. Use the map
$$
        j\longmapsto j+J_a(3^{j-d_v}\Omega_{v,a}(z))-a/2.
$$
Use only $j=0$ at time zero. At positive times extend the map
by the identity outside $|j|\le R$. The grid inputs are
$O(\sqrt K)$. L13794 (4) compares this map to (6).

Use $z=n$ up to $s$. Given the incoming grid value $j$ at $s$,
read the active word $\omega(n)$. At $t=s+i$ with
$l/2<i\le l$ test
$$
       b_{t-K}=1,\qquad
       s/2+j+J_i(x_n(s,j))=c+B_{t-K}.                         \tag{7}
$$
Choose the $h$th such $t$. Use $z=n_t$ in (6) on the whole
active interval and in all subsequent steps. If the rank is
absent keep $z=n$ and return zero regardless of later outputs.

For fixed incoming $j$ the event of choosing $t$ uses only the
first $i$ low bits. In fact adding $2^u$ preserves the first
$u$ departure bits and changes the next one, by the odd slope
on the remaining quotient. In particular the departure word
and the low word of the same length determine one another.
By (5) the change in $x_n(s,j)$ is
$$
              3^{s/2+j}2^{-s}\Delta_t\in 2^i\mathbb Z .
$$
Translation therefore permutes each selected class modulo $2^i$
within the full word, even with further bits retained. Absent
words are fixed. We can read the choice and the entire active
update from the **translated** active word $\omega(z)$.

### Local laws after the choice

Fix a deterministic incoming $j$ at $s$. The prefix property
just proved allows the local comparison of §3 on the selected
$z$. On the active step use the $l+r_0$ low bits at $s$ and
the initial fractional cuts needed for rounding. On the first
ordinary step after it, of length $a$, use one run from $s$
through the end of that step and its delay. By §3 the base
word and fractional part at $s+l$ have independent uniform
laws in the ideal marginal. Given the $l+a+r_0$ low bits of
the base at $s$, the multiplier $3^{l/2}2^{-l}<1$ on the
initial fraction gives at most two integer parts at $s+l$
modulo $2^{a+r_0}$. Hence partitions with
$2^{o(K)}$ cuts per subsequent word pull back to partitions
within the same budget. For later intervals with a gap use
separate runs for the active word and the interval with its
delay. The total length in each local application is below
$\delta K/32$, including for the final gap and delay. These
are marginal bounds at fixed $j$. We do not condition on the
date chosen or on how $j$ was reached.

### Rounding errors and the two labels

Write $x=x_z(v,j)$, let $j'$ be the rounded output and put
$x'=x_z(v+a,j')$. Success in L13794 (5) means
$$
 \begin{aligned}
 T^{a+r_0}x&=T^{r_0}x',\\
 j+J_{a+r_0}(x)&=a/2+j'+J_{r_0}(x').
 \end{aligned}
$$
If the rounding distance on the covered range is at most $D'$,
the probability of both staying in range and failing is
$O((1+D')/\sqrt{r_0})+o(1)$. Keeping $j'=j$ without rounding
costs $O((1+\sqrt a)/\sqrt{r_0})+o(1)$. Indeed L13794 (4)
and (5) use just the local law of $a+r_0$ bits and $2^{o(K)}$
fractional cuts per word. For the first comparison use
$$
    x=3^{j-d_v}\lfloor U_v(z)\rfloor+
        \lfloor 3^{j-d_v}\{U_v(z)\}\rfloor .
$$
Removing the last integer offset for the count costs
$O(\sqrt{(1+R)/a})+o(1)$. In the second comparison condition
on the first $a$ bits and the fraction in the ideal law. Then
$T^a x$ and $x'$ have odd slopes on the remaining quotient
with ratio $D=3^{j+J_a(x)-a/2-j'}$. Retain
$|J_a(x)-a/2|\le R$ at cost $o(1)$ by the binomial tails.
Writing $T^a x=3^{J_a(x)}2^{-a}x+V$, we have
$$
       |T^a x-Dx'|/(1+D)\le V+1
$$
by the two floor errors and $3^{J_a(x)}2^{-a}<1$. The mean
of $\sqrt V$ is bounded under the ideal law by the half moment
estimate. These are the hypotheses for the absorption
estimate of
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]]
as applied there. The ideal law bounds the failure probability
using $|j+J_a(x)-a/2-j'|$, which is at most $D'$ on the
retained rounded outputs and has mean $O(\sqrt a)$ when
$j'=j$. Only the bounded event of failure needs to transfer.
On the active step use (6) directly. All starts are positive
since $z\ge X$ and even at $t_*$ their scale is at least
$2^{\delta K-o(K)}$.

Fix $0<\zeta<1$. In time order choose grids with a bounded
number of integers of magnitude $O(\sqrt K)$ at each step.
Round to the nearest point with fixed tie breaking and clip
to the nearest endpoint outside the range.
Given the preceding grid, first enlarge the range using the
centered binomial tails on uniform words. Require total clipping
probability at most $\zeta^2$ in the ideal experiment below and
at most $\zeta^2+o(1)$ on the sampled integers. Then take the
mesh at most $\zeta\sqrt K$ and small enough to give total
comparison cost at most $\zeta+o(1)$ through $t_0$, allocating
the tolerances over the $M_0$ steps. For both bounds sum over
all deterministic incoming values. For every step beginning at
or after $s+l$ also sum over the possible inputs at $s$. The
local comparisons already include the choice, so the absorption
costs have no factor counting the dates.

The probability and mesh bounds use only the fixed bounds on
interval lengths and the delay. Thus the grids can be chosen
independently of $b,h,\epsilon$. Now take $\epsilon\le\zeta^2$
small enough that keeping the
exponent across the final gap costs at most $\zeta+o(1)$ in
all, using $O(\sqrt\epsilon)+o(1)$ per final pair of inputs.
Charge any clipping as a failure. Outside probability
$O(\zeta)+o(1)$ all comparisons succeed.

Before $s$ each delay is shorter than the next step. By induction
the paths from $n$ and $x_n(s,j)$ agree in state and adjusted
count from $s+r_0$ onward. Since $r_0<l/4$, (7) makes the
actual rank choice. Indeed $J_t(n_t)=J_t(n)$ by (5). At a
chosen $t$ the change to $n_t$ adds the same quantity
$3^{J_t(n)}2^{-t}\Delta_t$ to both states there, by the matched
count. Thus $T^t n_t=T^i x_{n_t}(s,j)$ with the adjusted count
in (7).

On each successful step the invariant label agrees at its two
starts. For the score use
$$
                S(x)=2J_a(x)-a+S(T^a x)
$$
for every $a$, since laps at one contribute zero and misses
remain misses. The two success equalities give
$2j+S(x)=2j'+S(x')$. These label equalities compose even if the
final gap is shorter than the delay. Write $j_*$ for the last
grid value and $x_*=x_{n_t}(t_*,j_*)$. With $p'=t-K$ and
$B=B_{p'}$, the labels at the cut satisfy
$$
 \begin{aligned}
 g(T^t n_t)&=g(x_*),\\
 S(T^t n_t)&=S(x_*)+2j_*-2(B-p'/2).
 \end{aligned}
$$
Indeed (7) gives $j+J_i(x_{n_t}(s,j))-i/2=B-p'/2$. This
subtraction uses the count at the cut itself.

### Projection of the ordinary tests

Fix a complete list of grid choices. Let $Z$ be the centered
terminal test given by the last display, set to zero if the
rank is absent or the active output differs from the prescribed
one. Up to $o(1)$ in expectation $Z$ is a bounded function of the
translated active word and the leading bin. In fact for fixed $t,j_*$
the slope inside the terminal floor in $M$ is
$$
       P_*=q3^{t_*/2+j_*}2^{-t_*}
           =2^{-(1-\delta)K+O(\sqrt K)} .
$$
At most $O(1+2^K P_*)$ bins meet a jump or an end of the
sample. Their mass is
$O((2^{-K}+P_*)2^{(1-\delta-\gamma\epsilon/4)K})$,
exponentially small even summed over all candidate dates.
The score correction is known from the chosen date and the
fixed word $b$. Only its threshold test needs to be bounded.

Each remaining factor $H_i$ is an ordinary interval indicator
for its prescribed input and output, using $n$ before the active
interval and $z$ after it. We apply the projection argument of
L13794 §§4,5. Subdivide each ordinary interval into $m$ nearly
equal even cells. Write $o_m(1)$ for a quantity tending to zero
as $K\to\infty$ at fixed $m$. The composition of the ordinary
cell maps, rounding only at the end of the interval, gives the
same indicator except on $o_m(1)$ mass by L13794 §4. Its proof
uses the marginal law of the whole interval and its cells,
available here by the local comparisons above.

On independent uniform words for these $m$ cells write $F$ for
the composed indicator and $F^{(i)}$ for its value on resampling
cell $i$. L13794 (8) gives
$$
            \sum_{i=1}^m\mathbb E|F-F^{(i)}|^2
                  \ll \sqrt m+o_m(1).
$$
Indeed the expected absolute change in exponent at that cell
is $O(\sqrt{K/m})$ by the binomial increments. Both outputs
of that cell have magnitude at most $R/4$ except on $o_m(1)$
mass by the variance bound. For $i<m$ the common independent
suffix of length comparable to $(m-i)K/m$ makes the final
outputs equal except at cost $O((m-i)^{-1/2})+o_m(1)$ by
L13794 (6). Charge one at $i=m$.
Decompose $F$ into orthogonal components on subsets of cells
by averaging outside the subset and applying identity minus
averaging in each of its cells. The sum in the display weights
each squared norm by twice the subset size. Keeping sizes at
most $m^{3/4}$ therefore costs $O(m^{-1/8})+o_m(1)$ in $L^2$.
This bound transfers by the marginal comparison since each
component is bounded by $2^m$.

In any product of distinct interval projections, or its square,
each expanded term uses $O(m^{-1/4}K)$ ordinary bits for fixed
$M_0$. Choose $m$ sufficiently large for the sparse budget of
§3. The ordinary words in each term and the translated active
word then have independent uniform laws independent of the bin
up to $o_m(1)$. At a touching boundary the earlier bits and
initial fraction may determine the fraction at $s$, but the
next $l$ bits enter $x_z(s,j)$ by an odd permutation. The
later words use fresh bits in that same ideal run.

By expansion the squared norm of every partial product of
projections is at most $1+o_m(1)$, since the product law gives
the product of squared norms. Replace the indicators successively
by their projections. Cauchy-Schwarz on the preceding product
and the current difference gives cost $O(m^{-1/8})+o_m(1)$
per replacement against the remaining bounded factors. Expand
the projected product against the active and bin test and use
§3 term by term. Each projection retains the mean on independent
words. Returning from the composition to the single map, and
letting $K$ tend to infinity before $m$ for fixed grids and
gap, gives
$$
       \mathbb E\left[Z\prod_i H_i\right]
           =(\mathbb E^\circ Z)\prod_i\mathbb E^\circ H_i+o(1).
$$
Here $\mathbb E^\circ$ uses independent uniform interval words,
including the translated active word, independent of the bin.
The bin has its original law. Its terminal floor can be restored
by the same boundary estimate. Sum over the finitely many lists.

### The ideal experiment

The expectation of the centered rank test differs by
$O(\zeta)+o(1)$ from that in the following experiment, uniformly
in $h,b$. Keep $b$. Start at exponent zero and use independent
increments of law $\operatorname{Bin}(a,1/2)-a/2$ on ordinary
steps, clipping and rounding as specified. At $s$ use an
independent fair departure word in (7). On selection finish
the active count with fresh fair bits, then clip and round the
full update (6). Keep the last exponent across the gap.

Use an independent uniform $M$ as in §2 for the terminal
integer $x_*=x_{n_t}(t_*,j_*)$. Return $g(x_*)-\mu$ in the
invariant case. For the score return
$$
      [S(x_*)+2j_*-2(B-p'/2)\le w\sqrt d]-\mu .
$$
Return zero for an absent rank in either case. For each rank
separately the remaining bits of one fair active word have the
required fresh law by the prefix choice. Thus in adding these
expectations one may use the same full active word and ordinary
increments for every rank.

## 5. Averaging over the common bits

### From ranks to dates

Keep the grids independent of the common word $b$. Sum the
comparisons of §4 for ranks $1\le h\le L\sqrt K$ in the scored
half of one block, with $L$ large and fixed. Divide the sum by
$\sqrt K$. The cost is $O(L\zeta)+o(1)$. In the replacement
process the number $Q$ of scored cuts has second moment $O(K)$
by §1 from the replacement start in §2, after averaging over $b$.
Thus omitting the higher ranks costs $O(1/L)$ after
normalization, since
$\mathbb E[Q\,{\bf1}_{Q>L\sqrt K}]\le\mathbb E Q^2/(L\sqrt K)$.

In the ideal experiment use one fair active word for all ranks.
Use its own remaining bits to finish the active count. For each
rank separately these bits have the required fresh law, since
the choice is made at the cut. Only expectations are being
added. After averaging over $b$, the difference of the two
counts in (7) evolves throughout the active interval by the
difference of two independent fair bits per step. Indeed the
incoming grid value is independent of $b$ and the two active
words are fresh. From any initial difference the probability
of equality after $a$ steps is $O((1+a)^{-1/2})$ by the binomial
peak. Summing over two ordered dates gives the same $O(K)$
second moment bound for the ideal cut count. We may therefore
restore all ranks in the ideal experiment at cost $O(1/L)$.

Write $E_t$ for the ideal event (7) at $t=s+i$ in the scored
half. Put $p'=t-K$ and $B=B_{p'}$. Conditional on $b$, the
probability of $E_t$ and a terminal grid value $j_*$ has the form
$$
          [b_{p'}=1]\,w_t(B,j_*),\qquad
          \sum_{j_*}w_t(B,j_*)\ll K^{-1/2}.
$$
In fact (7) now requires just one partial count given the
incoming grid value, and $i\ge l/2\asymp K$. The terminal grid
uses the whole active count and subsequent independent
increments. No other part of $b$ enters these probabilities.
This is why we removed the rank restriction before averaging.

### The terminal integer

Given $t,b,j_*$, put $P_*=3^{t_*/2+j_*}2^{-t_*}X$. The terminal
integer to test is
$$
       \left\lfloor P_*(M/2^K+A/X+r_{p'})\right\rfloor .
$$
Use $M=\lfloor 2^K W_0\rfloor$ with $W_0$ uniform on $[1,2]$
independently of the words and grids. Replacing $M/2^K$ by
$W_0$ changes the floor only in cells meeting an integer
crossing, of total probability at most $(P_*+2)2^{-K}$.
This is exponentially small since
$\log_2 P_*=\delta K+O(\sqrt K)$ for fixed grids.
By (4) the resulting integer is
$$
 \begin{gathered}
 \left\lfloor H\left(V_{p'}(b)+3^B2^{-p'}(W_0+A/X)\right)
       \right\rfloor,\\
 H=3^{t_*/2+j_*}2^{-t_*}X\,2^{p'}3^{-B}.
 \end{gathered}                                               \tag{8}
$$
Removing $A/X$ costs at most $2A/X$ in absolute mass by
translation of the input density. This is exponentially small
since $A/X\le 2^{-\gamma K+o(K)}$ at fixed $\xi$.

### A real density with the count retained

Write $Y_m=V_m(b)+3^{B_m}2^{-m}W_0$ and let $F_{m,a}$ be
its subdensity on $B_m=a$. Put $\pi_m(a)=2^{-m}\binom ma$
with zero extension. We will show
$$
              \sum_a\|F_{m,a}-\pi_m(a)f\|_1=o(1)
                     \qquad(m\to\infty),
$$
where $f$ is the real offset density of
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]].
Splitting off the first term in its density equation gives
$f(y)=f(2y)+f((2y-1)/3)/3$, with zero extension to $y\le0$.
Thus $f$ is stationary for one fair bit acting by
$y\mapsto(3^b y+b)/2$. It has finite half moment by its
quadratic tail bound. The half moments of $Y_m$ are bounded
uniformly since the expected square root of the slope is
$\rho=(1+\sqrt3)/(2\sqrt2)<1$.

Use the Fourier transform with character $\exp(2\pi i\omega y)$.
For the input density $F={\bf1}_{[1,2]}$ we have
$$
 \begin{aligned}
 \widehat F_{m,a}(\omega)
   &=\widehat F(3^a2^{-m}\omega)\,P_{m,a}(\omega),\\
 P_{m,a}(\omega)
   &=\mathbb E\big[{\bf1}_{B_m=a}\exp(2\pi i\omega V_m(b))\big].
 \end{aligned}
$$
The squared integral estimate (4) in the
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_proof|proof of L13786]]
gives, for some $\kappa_0>0$ and large $R$,
$$
 \int_R^{2R}\left(\sum_a|P_{m,a}(\omega)|\right)^2d\omega
       \ll(\log_2 R)^{-16}
 \qquad\left(m\ge (1-\kappa_0)\frac{\log_2 R}{\gamma}\right).
$$
Choose $\kappa>0$ so $\gamma+2\kappa<1$ and
$(1-\kappa_0)(\gamma+2\kappa)<\gamma$. Put
$R_*=2^{(\gamma+2\kappa)m}$ and $z=m^{1/4}$. Let $J$ be the
uniform density on $[0,2^{-z}]$.
Discard $|a-m/2|>\kappa m$ at exponential cost in first norm.

Sum the squared integrals of $\widehat F_{m,a}(1-\widehat J)$
over the retained counts. Through $|\omega|=2^{z/2}$ the sum is
$O(2^{-z/2})$ by $|1-\widehat J|\ll 2^{-z}|\omega|$ and
$\sum_a|P_{m,a}|\le1$. From there to $R_*$ the dyadic estimate
and symmetry give $O(mz^{-16})=O(m^{-3})$. Above $R_*$ use
$|\widehat F(u)|\ll1/|u|$. The integral of $|P_{m,a}|^2$ over
one period of length $2^m$ is $\pi_m(a)$ by orthogonality,
since $2^m V_m(b)$ takes distinct integer values at fixed
count as in §1 of that proof. Use this on $[R_*,2^m]$ and
each subsequent period. Including negative frequencies, the
bound per count is
$$
       O\left(\pi_m(a)
          \left((2^m3^{-a}/R_*)^2+3^{-2a}\right)\right),
$$
by summing inverse squares of the period indices. This sums
to exponentially little since
$2^m3^{-a}/R_*\le2^{-(2-\theta)\kappa m}$.

Plancherel and Cauchy-Schwarz over $m+1$ counts and $[0,m]$
now give $O(m^{-1/2})$ in summed first norm. The aggregate
half moment gives the same bound beyond $m$, also after
convolution. Hence $\sum_a\|F_{m,a}-F_{m,a}*J\|_1=o(1)$.

For the convolved output replace the state just before the last
$r=\lceil m^{1/3}\rceil$ bits by an independent draw from $f$.
Keep the actual total count. The displacement $y$ at the end
has $\mathbb E\sqrt{|y|}\ll\rho^r$ by the fresh suffix and the
half moments. Since
$\|J(\cdot-y)-J\|_1\le2\sqrt{2^z|y|}$, the cost in summed
first norm is $O(2^{z/2}\rho^r)=o(1)$. The real output now
depends only on the suffix and independent randomness. In the
count alone replace the suffix count $U$ by an independent
copy $U'$. Telescoping unit translates of the unimodal prefix
law bounds the cost by
$$
       2\max_a\pi_{m-r}(a)\,\mathbb E|U-U'|
                         \ll\sqrt{r/m}.
$$
This leaves the product of $\pi_m$ and $f*J$. Translation
continuity gives $\|f*J-f\|_1=o(1)$, proving the assertion.

### The mean for an invariant function

Apply the density estimate at $m=p'-1$ and append a one.
The subdensity of $Y_{p'}$ at count $B$ with last bit one is
$$
       \tfrac12\pi_{p'-1}(B-1)\psi(y),\qquad
       \psi(y)=\tfrac23 f((2y-1)/3),
$$
up to $o(1)$ in first norm summed over $B$. At fixed $t,j_*$
the cut weight and the test as a function of the real argument
$y$ in $\lfloor Hy\rfloor$ depend on $b$ only through the count
and last bit. Thus after averaging
over $b$ we may replace the terminal integer on $E_t$ by
$\lfloor HY\rfloor$ with $Y$ an independent draw from $\psi$.
We keep the original ideal word and grid law, since the weights
of the count and last bit are unchanged. The cost per date is
$o(K^{-1/2})$ by the bound on $\sum_{j_*}w_t(B,j_*)$. This
calculation requires no conditional estimate at a specified
count. Give both tests arbitrary bounded values at zero.

Drop $|B-p'/2|>K^{2/3}$ at negligible cost by the binomial
tail. On the retained counts
$\log_2 H=\delta K+\gamma p'+o(K)$ uniformly. For the
invariant function $g$ we have
$$
             \int g(\lfloor Hy\rfloor)\psi(y)\,dy\to\mu
                        \qquad(H\to\infty).
$$
For the indicator of a bounded positive interval in place of
$\psi$, the integral is the difference of two partial sums
divided by $H$ up to $O(1/H)$. Use the ordinary
mean and approximate $\psi$ by compactly supported step
functions in first norm. This gives uniform convergence over
the retained scales since their minimum tends to infinity.
Thus the ideal centered expectation is $o(K^{-1/2})$ per
date and $o(\sqrt K)$ over the block.

## 6. The score at a cut

### The score at the terminal scale

First, for the same density $\psi$ and real $H\to\infty$,
$$
 \sup_{a\in\mathbb R}\left|
 \Pr(S(\lfloor HY\rfloor)\le a)
       -p\,\Phi\left(a/\sqrt{(\log_2 H)/\gamma}\right)
                    \right|\longrightarrow0 .
$$
To see this, start with a uniform positive integer through
$2^\lambda$ at real height $\lambda$. Use the stopped walk
comparison of
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790 proof §§1 to 3]].
Its local change holds at real heights, so the same successive
changes apply from real $\lambda$. For a fair sign sum $Z_j$
stop $H_j'=\lambda-\gamma j+(\theta/2)Z_j$ at its first value
at most $R$, at date $\tau$, with $R$ large and fixed. Given
the fair prefix the remaining integer is uniform through
$2^{H_\tau'}$, with $R-1<H_\tau'\le R$. Outside probability
$O(R^{-2})$ the state and cumulative count agree at all
sufficiently late dates with the fair prefix followed by the
trajectory of this integer. The hit events then coincide and
on hits the initial score is $Z_\tau$ plus the residual score.
All finite residual scores are bounded at fixed $R$.

The conditional probability of a residual hit given the fair
prefix is $p+o_R(1)$ uniformly by ordinary density. At fixed
$R$, $\tau/(\lambda/\gamma)\to1$ in probability by the drift.
The maximal inequality on either side of
$\lfloor\lambda/\gamma\rfloor$ and the central limit theorem give
$Z_\tau/\sqrt{\lambda/\gamma}\Rightarrow N(0,1)$.
Send $\lambda$ to infinity and then $R$ to infinity. This gives
the normal limit of mass $p$ on finite scores. Since their total
mass tends to $p$, monotonicity and the two tails give uniformity
over thresholds. Take $\lambda=\log_2(c'H)$ at each fixed
interval endpoint $c'>0$. The variance changes by a bounded
amount from $(\log_2 H)/\gamma$, costing $o(1)$ uniformly.
Subtraction, endpoint rounding and first norm approximation of
$\psi$ give the asserted integral law.

### The count after the cut

Put $I_t=2j_*-2(B-p'/2)$ for the adjustment in §4. From (8)
and $\log_2 X=\theta d+\gamma K$ we have exactly
$$
 \frac{\log_2 H}{\gamma}=v_t+\frac{\alpha}{2}I_t,\qquad
                  v_t=\alpha d+t-t_* .
$$
Here $v_t=\delta K/\gamma+p'+O(1)\gg K$. For the retained
counts and fixed grids $I_t=o(K)$. Thus the variance may be
replaced by $v_t$ at cost $o(1)$ uniformly in the normal
argument, by boundedness of $|x|\Phi'(x)$. By §5 the ideal
expected score indicator at date $t$, counted only on cuts,
is therefore
$$
 \mathbb E\left[{\bf1}_{E_t}\,p\,
         \Phi\left(\frac{w\sqrt d-I_t}{\sqrt{v_t}}\right)\right]
                         +o(K^{-1/2}).
$$
We restored the discarded count tail in this bounded expression.

Realize every ordinary grid increment before rounding as half
a sum of independent fair signs. Use the active word's own bit
signs in its interval. On $E_t$ the rounded incoming exponent $j$
plus the centered count of the first $i$ active bits equals
$B-p'/2$ by (7). Consequently if no clipping occurs then
$$
           |I_t-R_{t_0-t}|\le 2M_0(\zeta\sqrt K+1),
$$
where $R_{t_0-t}$ is the sum of signs strictly after $t$
through $t_0$ and $M_0$ is the fixed number of grid updates.
The difference is twice the sum of rounding errors at the end
of the active interval and at later updates through $t_0$.
There is no update over the final gap.

Take the ranges in §4 large enough that any clipping in the
ideal experiment has probability at most $\zeta^2$, possible
by the binomial tails at each finite list of inputs. Use the
common ideal realization from §5 for all cuts. The expected
number of cuts on paths with clipping is $O(\zeta\sqrt K)$ by
the second moment. Off those paths use the derivative bound
$O(K^{-1/2})$ in the score adjustment and the first visit
moment. Replacing $I_t$ by $R_{t_0-t}$ therefore costs
$O((1+M_0)\zeta)+o(1)$ in the sum divided by $\sqrt K$.

Restore all paths before using independence. At each fixed
date $t$ the remaining signs are independent of $E_t$.
Append $t_*-t_0=\epsilon K+O(1)$ additional independent fair
signs. Their expected absolute sum is at most
$\sqrt{\epsilon K+O(1)}$, so the same derivative bound gives
normalized cost $O(\sqrt\epsilon)+o(1)$. For an independent
standard normal $Z$ we have
$$
 \begin{aligned}
 \mathbb E\,\Phi\left(\frac{w\sqrt d-R_{t_*-t}}{\sqrt{v_t}}\right)
      &=\Pr(\sqrt{v_t}Z+R_{t_*-t}\le w\sqrt d)\\
      &=\Phi(w/\sqrt\alpha)+o(1).
 \end{aligned}
$$
Indeed $t_*-t$ tends to infinity uniformly over the block.
The central limit theorem gives uniform distribution function
error for the sign sum, which cannot increase on adding an
independent variable. The variances add to $v_t+t_*-t=\alpha d$.
This cancels the centering term in expectation up to
$o(K^{-1/2})$ per date by the bound on $\Pr(E_t)$.

### Return to the original process

For either test the absolute value of the expected centered
sum in one replacement block divided by $\sqrt K$ is at most
$$
      O(1/L+L\zeta+(1+M_0)\zeta+\sqrt\epsilon)+o(1).
$$
At fixed $L$ choose the grids for $\zeta$, then take the final
gap parameter small enough for §4 and $\epsilon\le\zeta^2$.
Take the large level limit first, then decrease $\zeta$ and
finally increase $L$. There are only finitely many blocks for
fixed $u,v,\xi$. Thus the replacement expectation on
$ud<t\le vd$ is $o(\sqrt d)$. The coupling of §2 transfers
either test since it matches the intercepts themselves.
After division by $\sqrt d$ the cost is $O((\xi/u)^{1/4})+o(1)$.
Let $\xi$ decrease at fixed $u,v$. The dates through $ud$
cost $O(\sqrt u)+o(1)$ by the first visit moment. Letting
$u$ decrease to zero proves (1).

## 7. From the short mean to all long prefixes

### Sizes at returns

Write $\zeta$ for death, $Q_t=A_t/3^{D_t}$ before death and zero
afterwards. For any start at positive level $u$ and any positive
target level $l$,
$$
 \mathbb E\sum_{t<\zeta,\ D_t=l}(1+\sqrt{Q_t})
       \ll u+\sqrt{Q_0}.                                      \tag{A}
$$
The unweighted estimate follows from $2\min(u,l)$ expected visits
of the embedded walk and mean wait through a move at most four.
Indeed the chance to reach $l$ is $\min(1,u/l)$ and each
embedded visit is the last with probability $1/(2l)$, by ruin.
For the waits use §1. While alive,
$\sqrt{Q_{t+1}}\le \xi_{t+1}\sqrt{Q_t}+1$ with
$\xi_i=\sqrt{3^{b_i}/2}$ and $\mathbb E\xi_i=\rho<1$.
Continue the bits past death. The initial term costs at most
$\sqrt{Q_0}/(1-\rho)$. For each additive term multiplied by the
last $h$ factors, retain only that at $t-h$ the walk was alive
within $h$ levels of $l$. The $h$ factors are fresh there.
Summing over dates costs at most $8u(2h+1)\rho^h$, proving (A).

In particular, if $Q_0\le2^{a_d}$ at level $d$, with
$0\le a_d=o(d)$, the probability of any return to $d$ with
$Q_t>2^{a_d}d^6$ is $O(d^{-2})$. The resulting allowance is still
sublinear on the log scale.

### One block of cuts

For fixed $b>0$ put $L=\lceil b\sqrt d\rceil$ and let $T_L$ be the date of cut
$L$ or infinity if absent. Uniformly in the starting intercept,
for $h\ge1$,
$$
 \Pr(T_L>h)\ll L/\sqrt h + L/d + e^{-c_0 L}                   \tag{B}
$$
with an absolute $c_0>0$. Start an episode on arriving at $d$,
including at time zero. Wait through the next move and stop on
return to $d$ or death. To bound its duration $R$, stop also at
distance $m=\lceil\sqrt h\rceil$ from $d$. After the move the
distance starts at one, with other boundary $m$ on an upward move
and $\min(m,d)$ on a downward move. Ruin gives at most $1/m$
probability of reaching the extra boundary and at most $m-1$
expected further moves. Thus $\Pr(R>h)\le1/m+4m/h$ and
$\mathbb E(R\wedge h)\ll\sqrt h$, conditionally at every start.

Take $4L$ episodes, putting zero durations after death.
The chance of death in these episodes is at most $4L/(2d)$.
The chance their total duration exceeds $h$ is $O(L/\sqrt h)$
by Markov on the sum of truncated durations. Extend the departure
signs after death by independent fair signs. Fewer than $L$ upward
departures cost $O(e^{-c_0 L})$ without conditioning on the durations.
Every completed upward episode gives a cut on return. This proves (B).

Let $F(h)$ denote the centered sum in (1) through date $h$.
For every fixed $C>0$,
$$
 \sup_{0\le h\le Cd}|\mathbb E F(h)|=o(\sqrt d),\qquad
 \sup_{0\le h\le Cd}\mathbb E F(h)^2=o(d).                      \tag{9}
$$
First obtain the mean through $d/3$ by a fixed mesh and the
visit bound on intervening intervals. For larger $C$ divide
into boundedly many intervals of length at most $d/3$. Restart
at the first cut of each interval if present. That term costs
at most two. The conditional remaining mean is $o(\sqrt d)$
under the enlarged allowance, and $O_C(\sqrt d)$ always.
This gives the first estimate for every allowed sequence of
starts. For the second moment the diagonal costs $O_C(\sqrt d)$.
For cross terms condition at the earlier cut. The conditional
mean of the remaining sum is $o(\sqrt d)$ on returning within
the enlarged allowance. The exceptional returns have expected
count $o(\sqrt d)$ by (A), the visit second moment and
Cauchy-Schwarz. On them use the $O_C(\sqrt d)$ bound again.

Let $H=T_L\wedge\lfloor Cd\rfloor$. By (9) the conditional
expectation of $F(\lfloor Cd\rfloor)$ given the history through
$H$ has absolute first moment $o(\sqrt d)$. Subtract the
conditional remaining mean, also this small in first norm
by (9) and (A), to get $\mathbb E|F(H)|=o(\sqrt d)$.
The remaining terms through cut $L$ or death cost at most
$2L\Pr(T_L>Cd)$ in expectation. Letting $d$ grow, then $C$
grow in (B), the expected absolute centered sum in this
possibly truncated block is $o(\sqrt d)$.

### All prefixes

Use stopping times $\tau_0=0$, $\tau_j=T_{jL}\wedge\zeta$.
The starting intercept for block $j$ is the one at $\tau_{j-1}$.
Put $Z_j=0$ if already dead there or above the enlarged allowance.
Otherwise take the absolute centered block sum through $\tau_j$
divided by $2L$. Its conditional mean given $\mathcal F_{\tau_{j-1}}$
is bounded by a deterministic $\epsilon_d\to0$ by the one-block
estimate on the enlarged envelope. This averages over possible
death within the block. Conditioning on completion would be unjustified.

For fixed $\lambda>0$ take $0<\epsilon_d<1$ and
$t=\tfrac12\ln(1/\epsilon_d)$. Conditional convexity gives
$\mathbb E(e^{tZ_j}\mid\mathcal F_{\tau_{j-1}})\le1+\sqrt{\epsilon_d}$.
Consequently for every $n_0\ge1$,
$$
 \Pr\left(\exists n\ge n_0:\ \sum_{j=1}^n Z_j\ge\lambda n\right)
 \le \frac{q_d^{n_0}}{1-q_d},\qquad
 q_d=(1+\sqrt{\epsilon_d})\epsilon_d^{\lambda/2}\to0.          \tag{C}
$$
The bound applies once $q_d<1$. No condition on future moderation
was imposed. Remove the exceptional returns by (A) once, outside
(C). Taking $n_0=1$, the full blocks in any prefix cost at most
$2\lambda$ in the average, and the remainder costs at most
$2L/(r\sqrt d)$ for every allowed prefix. Choose $\lambda,b$ small
at fixed tolerance, then send $d$ to infinity.

Apply this first to each of finitely many component indicators,
using [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]. Taking the limiting mass outside this finite
set arbitrarily small gives total variation convergence, since
the empirical tail mass is one minus the sum on the finite set.
In the score comparison apply the result on a fixed finite grid
of normal quantiles and also to the indicator of hitting one.
This controls both tails by monotonicity and total hit mass.
Refining the grid proves uniformity over real thresholds.
If $p<1$ the fraction missing one tends to $1-p$ on the
stated range. Changing $o(\sqrt d)$ terms changes all those
fractions by $o(1)$.

## 8. Choosing from the history

In the excursion started at $(0,1)$ the first step reaches
$(1,2)$ with probability $1/2$ and kills otherwise. Thus the
chance of reaching $k$ is $1/(2k)$ by ruin. For a selected cut
in the stated band, (A) applied from level one gives
$$
 \Pr(A/3^d>2^{a_k}\mid\text{reaching and selecting})
                \ll k^2 2^{-a_k/2}/s_k .
$$
Indeed charge every cut in the unconditioned excursion.
For $\log(1/s_k)=o(k)$ one can take $a_k=o(k)$ so this tends
to zero. Run the rule on unconditioned histories, treating the
promise of reaching $k$ as a constant. If $k$ is still ahead,
the conditional future law relative to fresh bits has density
at most $k/d\le1/a$, again by ruin. Otherwise it is unchanged.
Section 7 applies uniformly to the retained starts. For immediate
selection only the large-intercept error incurs the factor $1/s_k$.

### Delayed announcement

If the choice uses actual future bits, take the first further
cut at the chosen level strictly after announcement. Use it as
a new start, if present. Charge its size by (A) as above, counting
all cuts for this bound, with the original denominator $s_k/(2k)$.
The fresh-bit comparison still applies there, as this first
further cut is a stopping time. If the cuts consumed through
announcement number $o_{\Pr}(\sqrt k)$ given reaching and
selecting, removing them and one further cut changes every
stated fraction by $o_{\Pr}(1)$, since $d\ge ak$. The remaining
prefixes have length at least $(r/2)\sqrt d$ except on
vanishing probability. When the new cut is absent the original
range is empty except on that same exceptional event.

For a delay of at most $h\ge1$ steps, let $U_h$ count visits
to a prescribed level in $h$ dates. Uniformly in the start,
for absolute $C_0,c_0>0$,
$$
            \Pr(U_h\ge y)\le C_0\exp(-c_0 y^2/h),
                     \qquad 0\le y\le h .                       \tag{10}
$$
In fact ordering $j$ dates, allowing ties, and restarting
gives $\mathbb E U_n^j\le j!(C_1\sqrt n)^j$ for $n\ge1$
by §1, including the current date in the visit bound.
Thus $\mathbb E\exp(U_n/(2C_1\sqrt n))\le2$.
Split $h$ into $m$ intervals of length at most $2h/m$.
By conditional iteration and Markov the probability in (10)
is at most $2^m\exp(-c_1y\sqrt{m/h})$ for $1\le m\le h$.
Take $m=\lfloor c_2 y^2/h\rfloor$ with $c_2>0$ sufficiently
small, using the trivial bound when this rounds to zero.

At each possible cut apply (10) to the fresh continuation
with $y=\epsilon\sqrt k$ for fixed $\epsilon>0$, using zero
if $h<y$. By (A) the expected number of candidate cuts over
the band before conditioning is $O(k)$. The cost after
conditioning is therefore at most
$$
           O(k^2/s_k)\exp(-c_0\epsilon^2 k/h)=o(1)
$$
when $h\log(k/s_k)=o(k)$. This union takes place before the
choice is made and does not presume that the bits used to
make that choice are still fair.
