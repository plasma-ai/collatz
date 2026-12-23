---
name: theory/models_computation/tao_power_rate/L14453_relative_overlap_at_a_prescribed_odd_root/_proof
desc: |
  Transfer short clock comparisons to one root after stopping
  the inverse process in a bounded interval. Control every
  competing shift together, then identify the atom of the
  stopped difference with exact agreement of both records.
tags: []
sources: []
created: 2026-12-23T02:49:20Z
updated: 2026-12-23T03:13:12Z
---

# theory/models_computation/tao_power_rate/L14453_relative_overlap_at_a_prescribed_odd_root/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14453_relative_overlap_at_a_prescribed_odd_root/_index|L14453]].
We use the real density and Fourier estimate of L13786, the
pair and family estimates of L13744(b1) and L13804, and the
conditional clock limit of L14424. For first visits we also
use the product estimate of L13889. All logarithms are binary
unless marked otherwise.

## 1. One sample and all competitors

Write $T$ for the shortcut map, halving evens and taking
$(3v+1)/2$ on odds, and $J_s$ for its odd count through $s$
steps, excluding the endpoint. The first $s$ departure bits
are in bijection with the low $s$ binary digits. Changing bit
$i$ preserves the earlier parities and toggles parity $i$,
since the preceding slope is an odd number divided by $2^i$.
This works on rationals with odd denominator.

Let $Q_n$ give each $v=q/3^n$, $q$ odd positive, mass
$3^{-n}w(v)$. By L13786 these are probability measures. Write
$I_g(v)=(2^gv-1)/3$ and
$$
             L F(v)=\tfrac13\sum_{g\ge1} F(I_g(v))
$$
with zero extension to nonpositive inputs. Since $Lf=f$,
the inverse transition probabilities sum to one. Write
$q_i=3^i u_i$ and denote the inverse gaps by $g_i$. Then
$$
 q_i=2^{g_i}q_{i-1}-3^{i-1},\qquad
 D_{y,i}=y-\sum_{r=1}^i3^{r-1}2^{-H_r}\pmod{3^i}.
$$
Every positive odd $q_i$ determines its whole earlier history
by forward returns. The inverse path probability is
$3^{-i}w(u_i)/w(y)$. Thus under the initial law $Q_0$,
$u_i$ has law $Q_i$, and $S$ pushes $Q_i$ to $Q_{i-1}$.
For fixed $y$, write $\Pr_y$ for the inverse law. The history
$\mathcal F_i$ through $i$ is determined by $u_i$ alone.

Fix one sample at $y$. By the path formula,
$C_{zy}(e)/w(y)=\mathbb E_y P_{z,d}(2^eD_{y,d})$. In that
histogram each $v$ with $S^d v=z$ contributes $w(v)$ if
$3^d v\equiv 2^{e+G_d(v)}D_{y,d}\pmod{3^d}$. Equivalently,
take all $j\in\mathbb Z$ and integers $l\ge0$ and set
$$
 v=c_d(2^j q_d)+2l,\qquad z=S^d v,\qquad
 e=j+H_d-G_d(v).
$$
This counts each term once. At fixed $v$ the change between
$e$ and $j$ is a translation. It needs no division by a residue.
Use the word *pass* for $|e-\log(z/y)|\le W$ and *exact* for
$(z,e)=(y,0)$. All weights are nonnegative. It suffices to
show that the expected exact weight is $(K+o(1))\sqrt d$
and the expected inexact passing weight is $o(\sqrt d)$.

For a trial $(j,l)$ set
$$
 v_i=S^{d-i}v,\quad T_i=H_d+j-G_{d-i}(v),\quad j_i=T_i-H_i .
$$
Thus $j_d=j$, $j_0=e$, and for $0\le k\le i$,
$$
 \begin{aligned}
 3^i v_i&\equiv2^{j_i}q_i\equiv2^{T_i}D_{y,i}\pmod{3^i},\\
 j_{i-k}&=j_i+G_k(u_i)-G_k(v_i).                               \tag{5}
 \end{aligned}
$$
The first line follows by propagating the numerator recursion.
With $B_i(v)=\sum_{r=1}^i\log(1+1/(3v_r))$ and similarly for
$u$, multiplication along the two paths gives
$$
 \begin{aligned}
 T_i&=\theta i+\log v_i+B_i(v)-\log y+\Delta,\\
 H_i&=\theta i+\log u_i+B_i(u)-\log y ,
 \qquad \Delta=e-\log(z/y).
 \end{aligned}                                                \tag{6}
$$

## 2. A relative transfer estimate

For any fixed $M>0$ there is $\sigma>0$ such that if $F\ge0$
on the positive half-line has integral at most one, pointwise
total variation and upper support endpoint at most $2^{\sigma s}$,
then for odd integers $y$ we have
$$
 \left|L^s F(y)/f(y)-\int F\right|\ll_M s^{-M}
                  \qquad(1\le y\le2^{\sigma s},\ y\ {\rm odd}).
                                                               \tag{7}
$$
The variation includes the zero extension. We give the argument
because taking the absolute approximation for one smooth law
and dividing by $f(y)$ would lose uniformity.

### Integral error

First allow variation and support up to $2^{\sigma_0 s}$ for
a small fixed $\sigma_0$. Set $r=\lfloor s/4\rfloor$,
$a=\int F$, and choose a fixed continuous probability density
$F_0$ of bounded variation supported on $[1,2]$. Then
$$
                 \|L^r(F-aF_0)\|_1\ll_M s^{-M-6}.               \tag{8}
$$
Indeed $L$ propagates real densities under the forward affine
maps $(3v+1)/2^g$ with probabilities $2^{-g}$. The expected
square root of their slope is
$\alpha=\sqrt3/(2^{3/2}-1)<1$. The resulting half moments are
bounded after $r$ steps for small $\sigma_0$, by subadditivity.
Smooth both densities by the uniform probability on
$[0,2^{-r^{1/4}}]$. Coupling the maps identically, the first
norm of the smoothed difference is at most
$$
        O\big(2^{r^{1/4}/2}\alpha^r(1+2^{\sigma_0 s/2})\big),
$$
using the translation cost of the smoothing interval.

To remove smoothing use
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_proof|L13786, Section 2, formula (4)]].
For $b$ the total of $r$ gaps, the Fourier modulus of its
contribution is
$$
       \tfrac12|\widehat F(3^r2^{-b}\xi)F_{b-1,r-1}(\xi)|.
$$
Here $F_{h,q}$ averages the character at frequency $\xi$ of
the affine image of zero on $h$ fair bits, times the indicator
of count $q$. The formula fixes the leading one. The remaining
bits have count $r-1$. Discard $|b-2r|>\epsilon r$ at
exponentially small mass cost. For the smoothing difference
at each remaining total the multiplier is
$O(\min(1,2^{-r^{1/4}}|\xi|))$, sufficient up to
$|\xi|=2^{r^{1/4}/2}$ by the unit Fourier bound. Up to
$R_*=2^{(2-\theta+2\epsilon)r}$ the cited estimate bounds the
squared integral of $F_{b-1,r-1}$ on each dyadic interval
$[R,2R]$ by $O_P((\log R)^{-P})$. Choose $P$ first, then
$\epsilon$ small so $b-1\ge(1-\delta_P)2\log R_* /(2-\theta)$
as required there. Sum the $O(r)$ intervals and reflect.

Above $R_*$ variation bounds the first factor by
$O(2^{\sigma_0 s-\epsilon r} R_*/|\xi|)$. Take
$\sigma_0s<\epsilon r/2$. The second factor has squared integral
at most one per period $2^{b-1}>R_*$ by distinct fixed-count
offset numerators. Use one partial period and sum inverse
squares over the rest. The same bounds hold for $aF_0$.
Plancherel and summation over the retained totals now give
any required inverse power in second norm by the choice of $P$.
Use Cauchy-Schwarz on a sufficiently long polynomial interval
and the half moment beyond it to obtain (8).

### Sampling on a rational grid

Let $v>0$ have denominator dividing $3^h$ with $h=O(s)$.
A contributing inverse path of length $s$ has intermediate
arguments at least $3^{-h-i}$ at step $i$ and final argument
at most $2^{\sigma_0s}+2$. The product formula as in (6)
bounds its total by $O(s^2)$, including when $v<1$.
In $L^r(F-aF_0)$ retain inner totals at most $s$. This loses
exponentially little first norm and leaves variation
$O(2^{s+\sigma_0s}3^{-r})$ by counting subsets of partial totals.
At fixed outer total $b$ the arguments sampled by $L^{s-r}$
are $(2^b v-P)/3^{s-r}$ with distinct integer $P$. Indeed
the offset numerator of a forward bit word with ones at
$i_1<\cdots<i_k$, indexed from zero, is
$\sum_{h'=1}^k 3^{k-h'}2^{i_{h'}}$. Its lowest bit and
successive subtractions recover all positions at fixed count.
Comparing absolute values with integrals on disjoint mesh
intervals bounds each outer total by (8) plus an exponentially
small error and $O(2^{s+\sigma_0s}3^{-s})$.

At a fixed full total, a discarded word has at most $r$ ones
in the first $s$ forward bits. These bits determine $P\bmod 2^s$
for the full count $s$. Since $P$ lies in an interval of length
$O(3^s2^{\sigma_0s})$, its total cost at that duration is at most
$$
 O\left(2^{\sigma_0s}3^{-s}(1+3^s2^{\sigma_0s-s})
                 \sum_{i\le r}\binom si\right).
$$
This decays exponentially for $2\sigma_0<1-H_2(1/4)$ with
$H_2$ binary entropy. Summing over the possible totals and using
L13786 on $F_0$ gives $|L^sF(v)-af(v)|\ll_M s^{-M}$, with
the constant allowed to depend on the bound on $h/s$.

### Stop before dividing

Set $V(v)=(1+v)^{-3/2}/f(v)\asymp\sqrt{1+v}$. The ratio of
the next inverse mean of $V$ to $V(v)$ tends to $\alpha$
as $v\to\infty$, by summation of the geometric series in $g$.
The next mean is bounded on bounded positive inputs because
the viable $2^g v>1$ double successively. Fix
$\alpha<\kappa<1$ and a large $B_0$ giving drift ratio at most
$\kappa$ above $B_0$. Killing at the first entry $\lambda$
into $(0,B_0]$, and also iterating without killing, gives
$$
 \Pr_y(\lambda>i)\ll\kappa^i\sqrt{1+y},\qquad
 \mathbb E_y\sqrt{1+u_i}\ll1+\kappa^i\sqrt{1+y}.
$$
Now $L^sF(y)/f(y)=\mathbb E_y(F(u_s)/f(u_s))$. At
$\lambda\le s/2$ apply the absolute estimate for the remaining
steps, since the new denominator divides $3^\lambda$ and $f$
is bounded below there. Take $\sigma<\sigma_0/2$. On late entry
use $F/f\ll2^{3\sigma s}$ and choose
$2^{7\sigma/2}\sqrt\kappa<1$. This proves (7).

## 3. Low bits and the real coordinate

For fixed $M$, take sufficiently small $\eta>0$ and then
$\delta_0>0$. At $y\le2^{\delta_0 n}$ set $R=\lfloor\eta n\rfloor$.
For every event $E$ on the dyadic cell of length $2^{-R}$
containing $u_n$ and its low $R$ binary digits,
$$
            \Pr_y(E)\ll_M\Pr_*(E)+O_M(n^{-M}).                  \tag{9}
$$
In the comparison law the real input has density $(1+v)^{-2}$
on the positive half-line and the binary digits are independent
of it, fair after a forced odd bit.

The drift restricts $u_n$ to $v\le\lceil n^{2M+4}\rceil$
at the stated cost. Under $Q_n$ any event on at most $n$ low
bits costs at most a constant times fair odd probability.
Indeed the odd numerators for each specified class at $h$ bits
are spaced by $2^h$, so the sum of their weights is $O(2^{-h})$
by the quadratic envelope. By the parity bijection, under
fair odd input the successive gaps between ones are independent
of masses $2^{-g}$. Thus the first $R$ forward gaps have total
$b\le4R$ off exponentially small $Q_n$ mass, by reading $4R+1$
bits. The factor $1/w(y)\ll2^{2\delta_0 n}$ for conditioning on
$S^n u_n=y$ is affordable here by decreasing $\delta_0$.

Fix one such gap list and one half-open cell $I$ in the
truncation. Its forward image $J$ has length $3^R2^{-b}|I|$
and upper endpoint at most $(3/2)^R(\lceil n^{2M+4}\rceil+1)$.
The joint probability is bounded by
$$
   3^{-R}\sup_I f\ \frac{L^{n-R}{\bf1}_J(y)}{f(y)}
       \ll 2^{-b}\int_I(1+u)^{-2}\,du .
$$
Apply (7) to the normalized indicator of $J$, of variation
at most $2^{1+b+R}$, taking $5\eta<\sigma(1-\eta)$ with slack.
The list fixes the tested bits and has fair probability $2^{-b}$.
Summing this multiplicative estimate proves (9).

Write $U_{n,a}=c_n(2^a q_n)$. For $|a|+h+2\le R$, (9) gives
the same fair upper comparison on the low $h$ bits of $U_{n,a}$.
For $a>0$ write $U_{n,a}=2^a u_n+b$ with $b$ odd, chosen to put
the result in $(0,2)$. For fixed $b\bmod 2^{a+1}$ the real
intervals have length $2^{1-a}$ and repeat every two, giving
probability $O(2^{-a})$ under the comparison law. This
controls the first $a+1$ bits and the higher bits are fresh.
At $a=0$ subtract an even translate determined by the real cell.
For $a=-p<0$ use $U_{n,a}=(u_n+b)/2^p$, where
$u_n+b\equiv2^p\bmod 2^{p+1}$ and $0<u_n+b<2^{p+1}$.
The real integer part and low $p+1$ bits determine $b$.
The higher bits again remain fair. On the actual law $3\mid y$
makes $q_n$ prime to three for $n\ge1$, avoiding dyadic
boundaries.

For any fixed real dyadic precision with $|a|$ plus that
precision and two at most $R$, the real cell of $U_{n,a}$
also has probability bounded by a constant times its length
plus $O_M(n^{-M})$. For $a\ge0$ this follows by summing the
preimage lengths per period against the real envelope.
For $a=-p$ the independent low odd bits select uniformly
among the $2^p$ inverse branches on $(0,2)$ of $p$ doublings
in the coordinate $(v-1)/2\bmod1$. The folded real density is
bounded. All these comparisons apply before selecting a trial.

## 4. First bounds on every pass

Put
$$
                 A_0=\lceil d^{2/5}+\log y+W\rceil=o(\sqrt d).
$$
For each numerator $3^d v>3^{3d}$ at most $2W+2$ exponents
$e$ can pass. The total weight there is $O((1+W)3^{-d})$
by summing the quadratic envelope. Otherwise
$3^{-i}\le v_i\le(3/2)^d(1+3^{2d})$ and (6) gives
$|T_i|\ll d^2$ on passes. Each $T_d$ admits a progression
of step two in $v$, with bounded weight and weight $O(d^{-6})$
above $d^6$. Thus we may keep just $v\le d^6$, at cost
$O(d^{-4})$ on every sample. The entire passing weight per
sample is $O(d^2)$, so exceptional probabilities $O(d^{-8})$
are negligible below.

Outside exponentially small probability in $A_0$, all $u_i$
are at most $2^{C A_0}$ with $C$ sufficiently large, by
the $Q_i$ tails and conditioning at cost $1/w(y)\ll2^{2A_0}$.
Then $H_i\ll d^2$ by (6). Test all $|j|\ll d^2$ and $v\le d^6$
before restricting to passes. At each fixed $j$ their expected
counting measure is dominated by $O(d^{12}2^{2A_0}) Q_d$.
Indeed each residue $q_d\bmod 3^d$ has probability
$O(2^{2A_0}3^{-d})$ by summing the envelope on one progression,
multiplication by $2^j$ permutes residues, and $w(v)\gg d^{-12}$
on the retained range. Push forward to $Q_i$ and take a union
bound. This gives $v_i\le2^{C A_0}$ throughout, increasing $C$.
The height bound also applies at every cut of any single
fixed initial trial in this range, without testing passage.

### Small sites

We need $B_r(u),B_r(v)\ll r$ on all retained passes for
$r\ge A_0$, off probability $O(d^{-8})$. At every inverse
state the two parities of the next gap both have probability
at least some absolute $\gamma>0$. For $v\ge1$ use gaps
one and two, and below one use the first two consecutive gaps
starting at the least $g$ with $2^g v\ge2$. The quadratic
bounds on $f$ suffice. By the expression for $D_{y,i}$, given
any prefix, a prescribed string of $l$ further ternary digits
therefore costs at most $(1-\gamma)^l$. The next digit
requires one gap parity. Expose the gap and iterate.

Call $i$ small on a trial if $v_i<1$. At small $i\ge\sqrt r$
suppose the first subsequent small $s$ with $T_s-T_i\ge i$
lies within $\epsilon i$ indices. For the preceding small
index $p\ge i$, $T_p-T_i<i$. Since the intermediate sites
are at least one, the product formula gives
$2^{T_s-T_p}\le4^{s-p}3^p$, using $v_p\ge3^{-p}$ and $v_s<1$.
Thus $i\le T_s-T_i\le3i$ for sufficiently small $\epsilon$.

Fix the trial integer $T_i$ and the gap list from $i$ to $s$.
The requirement $0<v_s<1$ confines $v_i$ to an interval of length
at most $3^{\epsilon i}2^{-i}$. Since $0<v_i<1$, (5) determines
it from the residue $2^{T_i}D_{y,i}\bmod3^i$. Expose the first
$i-l$ reference gaps with $l=\lfloor i/2\rfloor$. The remaining
digits give a translated grid of mesh $3^{-l}$ after division
by $3^i$, since $2^{T_i}$ is a unit. At most one string fits.
There are at most $\sum_{h\le\epsilon i}\binom{3i}{h}$ lists by
counting partial totals. Choose $\epsilon$ small enough that
their exponential rate is less than $-\log(1-\gamma)/4$.
Even summing over all trial integers $|T_i|\ll d^2$ and
indices, the cost is $d^{O(1)}\exp(-c\sqrt{A_0})$. The same
test with $H_i$ covers the reference.

Below $\sqrt r$ use $v_i\ge3^{-i}$ for cost $O(r)$. Above,
sites at least one cost $O(r)$ together. Partition each
dyadic range $[R',2R')$ into $O_\epsilon(1)$ intervals of
length at most $\epsilon R'$. From the first small $i$ to
the last small $s$ in an interval, (6) bounds the correction
after $i$ by $T_s-T_i+\log(v_i/v_s)\le i+\theta s$.
Index $i$ itself costs $O(R')$. Summation proves the claimed
bound on $B_r$, also for the reference.

### Restricting the displacements

For any fixed small $\rho>0$, outside the same order of
exceptional probability,
$$
 |j_i|\le\rho i\quad(i\ge C_\rho A_0),\qquad
 \max_{i\le C_\rho A_0}|j_i|\ll_\rho A_0 .                      \tag{10}
$$
In fact (6) now gives $|j_m|\ll m+A_0$ for $m\ge A_0$,
also below $A_0$ using the correction at $\lceil A_0\rceil$.
For $i\ge C_\rho A_0$ take $m=\lfloor\tau i\rfloor\ge A_0$
with small fixed $\tau>0$. Split $[m,i]$ into a fixed number
of nearly equal parts so each length $k\asymp_\tau i$ has
$4k+1$ below the upper depth of its part. Under the grid law
at that depth, a duration differing from $2k$ by more than
$\rho k/8$ costs $O(\exp(-c_{\rho,\tau}i))$ by fair bits.
Use the counting domination above and sum over all depths.
By (5) the errors add. Choosing $\tau$ small, then $C_\rho$
large to absorb the bottom term and the domination cost,
gives (10).

## 5. The full displacement range

We will use
[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_proof|L13804, Section 2, formula (4) and its iteration]].
For a fair binary input $X$, start all $3^a X+b$ with
$0\le a\le u$, $|b|\le2^u$, integers, $u\ge1$. After $s$
shortcut steps each expression is
$$
                3^{a+J_s}2^{-s} X+w_s .
$$
Keep one copy of each pair of exponent and offset. Equal
pairs remain equal. At a deterministic $s_0=O(u)$ and all
later times the expected sum of $\sqrt{|w_s|}$ over distinct
pairs is $O(u)$. At $s_0+t$ for $t\ge1$ the expected number of
distinct pairs is at most $1+O(u/\sqrt t)$. In particular
failure of simultaneous equality there costs $O(u/\sqrt t)$.
These tests depend only on the low input bits. Computing them
on sufficiently large integer lifts gives the same affine
identities on the rational inputs. Forcing the first bit to be
odd at most doubles a probability.

Here and below one can apply these estimates to a group of
displacements $a_0+h$, $0\le h\le H$. At depth $n$ set
$X=U_{n,a_0}$. Each possible input $V$ of height at most $2^D$
in this group is $2^hX+b$ with $b$ integral by (5).
The first $h$ steps use the low bits of $b$ and give
$3^a X+T^h b$, where $a=J_h(b)$, allowing signed integers for
this algebra. Thus $u=O(1+H+D)$ suffices. If the aligned
expressions coincide with equal adjusted counts, the inputs
agree after any common number of returns beyond those already
used. Their durations then differ by precisely the difference
of the initial shifts $h$. This proves equality of outgoing
displacements in (5).

### Heights on the cuts

Use (9) with $M=100$. Take $\lambda>0$ small compared with
$\eta$, then $\rho>0$ small compared with $\lambda$, and
increase $C_\rho$ in (10) so $y\le2^{\delta_0 n}$ throughout
$n\ge C_\rho A_0$. Use a deterministic chain starting at $d$,
with successive depths $n-k$, $k=\lfloor\lambda n\rfloor$,
until below $C_\rho A_0$. At every starting cut, all retained
passing heights and the reference are at most $2^{\sqrt n}$
outside a further event of probability $O(d^{-8})$.

To see this, the initial bound follows from $v\le d^6$ and
$u_d\le2^{C A_0}$ since $A_0=o(\sqrt d)$. At any cut apply
the alignment above to the entire displacement interval in
(10), including displacement zero. Use the bound $2^{C A_0}$
from Section 4, taking $C_\rho$ large enough that
$u=O(\rho n)$ and $s_0<k/4$. With fair bits, except on an
exponentially small event, every aligned count at every
integer $k/2\le s\le4k$ lies between $9s/20$ and $11s/20$.
Indeed a binomial bound pays for $2^{O(\rho n)}$ functions
by the choice of $\rho$. The $k$th return occurs in this
interval of synchronized time, allowing for the initial
$h\le2\rho n+2$ steps. The real slope term is bounded by two
there since $11\theta/20<1$ and $u/k$ is small. The offset
bound and Markov's inequality over all these times give
failure probability $O(ku\,2^{-\sqrt{n-k}/2})$ for the next
height bound, besides the exponential error. The comparison
in Section 3 transfers this whole low-bit test at the left
end of the interval with additive error $O(n^{-100})$.
We use only $4k+1$ bits there. As $n\ge d^{2/5}$ the sum
over the cuts has the required error. This estimate uses the
rough height bound at each cut and needs no conditioning on
the new height bound.

### Counting changes within a group

At each starting cut now put $B=\lceil\sqrt n\rceil$ and
group the possible shifts by $p=\lfloor j_n/B\rfloor$.
Align at $pB$, using $u=O(B)$ by the height bound. In this
family the maximum of $|J_s-s/2|$ over every track and all
$s\le4k$ has fourth norm $O(\sqrt n)$ under fair bits.
Indeed pay the first $s_0+1$ steps deterministically.
On each following interval from $s_0+t$ to $s_0+2t$, for
dyadic $t\ge1$, the maximum centered increment in absolute
value on any partial interval starting at $s_0+t$ has tail
at $x\sqrt t$ bounded by
$$
             \min(1,C(1+B/\sqrt t)\exp(-c x^2)).
$$
Condition on the past and use the maximal binomial inequality
on each remaining representative, whose future parities are
marginally fair. Then average the number of representatives.
Integrate the bound and sum fourth norms. The sum of
$O(\sqrt{t\ln(2+B/\sqrt t)})$ up to $4k$ is $O(\sqrt n)$ by
geometric summation. The same argument covers the reference
in group zero.

For each group the probability that any track has not
completed $k$ odd returns by $4k$ synchronized steps is
exponentially small in $n$ by the individual binomial tails.
Transfer the whole event and the maximum to $\Pr_y$ as before.
The maximum is capped at $4k$, so the additive error in (9)
is harmless also for its fourth moment. Discard the completion
failures over all groups and cuts. The initial $h$ steps cost
$O(B)$, and at a return with $r$ earlier odd departures
$J_{G_r}=r$. Thus the maximum of $|G_r-2r|$ through $r\le k$
is bounded by twice the count maximum plus $O(B)$ on these
events.

Divide these last bounds by $\sqrt n\sqrt{1+|p|}$ and take
the largest over groups including the reference, calling the
result $Y_n$. Its fourth norm is bounded independently of $n$
by summing $(1+|p|)^{-2}$. On the retained event, for every
pass,
$$
 \max_{0\le r\le k}|j_n-j_{n-r}|
         \ll Y_n\big(\sqrt n+n^{1/4}\sqrt{|j_n|}\big).
$$
For each $C_\rho A_0\le m\le d$ let $J$ be the largest $|j_i|$
over passes up to the smallest cut depth at least $m$, zero
for no passes or off the retained event. Start at that cut,
which is $O(m)$, and sum down to the bottom using (10).
Absorbing half of $J$ gives
$$
 J\ll A_0+\sum_n Y_n\sqrt n+\left(\sum_n Y_n n^{1/4}\right)^2,
 \qquad \|J\|_2\ll A_0+\sqrt m .                                \tag{11}
$$
The sums are over the deterministic chain. The second estimate
uses Minkowski at powers two and four. Since one displacement
has bounded weight, the expected weight of passes with
$|j|>R\sqrt d$, $R\ge1$, is $O(\sqrt d/R)+o(1)$ by (11)
at $d$ and the discarded costs. The constant is independent
of the later choice of cut fraction.

## 6. Conditioning a short comparison on the earlier path

Take $n/d\to\gamma>0$, $k/d\to t>0$, $m=n-k$ and
$j/\sqrt d\to a$, with $t/\gamma$ sufficiently small and
less than $1/16$.
For every Lipschitz test $\varphi$ bounded by one we claim
$$
 \mathbb E_y\left|
 \mathbb E_y\left(\left.\varphi\left(
      \frac{j+G_k(u_n)-G_k(U_{n,j})}{\sqrt d}\right)
                  \right|\mathcal F_m\right)
                -\mathbb E\varphi(Z^a_t)\right|\longrightarrow0, \tag{12}
$$
where $Z^a$ is Brownian motion of variance rate four starting
at $a$, stopped on hitting zero. The conditional assertion is
needed because a displacement entering a cut can depend on
the randomness used there.

### Canonical grid with unused returns

Fix $0<\epsilon<1/4$, put $l=\lfloor\epsilon k\rfloor$,
$p=k-l$ and use only the first $p$ returns in the clock test.
Start with $B$ uniform modulo $3^n$, $X=c_n(B)$,
$Y=c_n(2^j B)$ and $W_0=S^k X$. Apply Section 4 of the
[[theory/models_computation/tao_power_rate/L14424_agreement_at_two_ternary_depths/_proof|proof of L14424]]
with both scale and remaining depth $n$, block length $p$,
base $b=-B$ and delays $0,-j$. Indeed its input at delay $h$
is $c_n(-2^{-h}b)$. Negation permutes the full grid and the
retained classes. The block ratio tends to
$(1-\epsilon)t/\gamma\in(0,1/16)$. Thus the scaled clocks
$$
          \big(G_p(X)-2p,\ G_p(Y)-2p-j\big)/\sqrt d
$$
have limiting rectangle probabilities in $L^1$ given
$B'=B\bmod3^{n-p}$, by the $L^2$ convergence there. On scale
$\sqrt n$ the limiting pair starts at $0,-a/\sqrt\gamma$.
Multiplying by $\sqrt{n/d}$ gives by Brownian scaling the
coalescing pair of variance rate two from $0,-a$ at time
$(1-\epsilon)t$. Moving rectangle endpoints caused by rescaling
are harmless by the continuous normal marginals. The difference
of the limiting clocks has the law of $Z^a_{(1-\epsilon)t}$.

We show that the centered difference test has expectation
$o(1)$ even multiplied by any function of $W_0$ bounded by one,
uniformly over that function. First replace the input $S^p X$
to the last $l$ returns by $c_{n-p}(2^{-G_p(X)}B')$. Their
difference is a nonnegative even integer by the numerator
recursion. The law of $S^p X$ is dominated by a constant times
$Q_{n-p}$, since the initial canonical law is so dominated by
$Q_n$. Truncate to bounded height, then merge the finitely
many possible translates in $\lfloor l/2\rfloor$ shortcuts
using L13744(b1) and the grid bit bound. Thus the change in
$W_0$ has probability $o(1)$, first taking the depth limit,
then increasing the truncation.

For deterministic $h$ define $W_h'=S^l c_{n-p}(2^{-h}B')$.
The probability that $W_h'\ne W_{h+1}'$ is $O(l^{-1/2})$
uniformly in $h$. Indeed the two canonical inputs have form
$V,2V+b$ with a bounded odd integer $b$. Take one shortcut on
the latter to reach $3V+(3b+1)/2$ with one odd departure.
Apply L13744(b1) to the bounded list of offsets at count gap
one over $\lfloor l/2\rfloor$ further shortcuts. The grid has
enough low bits by the restriction on $k/n$. Agreement includes
adjusted counts, so the $l$th returns agree and the durations
differ by one. We use this adjacent comparison below on other
grids as well.

Restrict the scaled clocks to a fixed box and divide it into
rectangles of side at most $\zeta$. Replace $G_p(X)$ in $W_h'$
by a deterministic representative for its bin. The event that
$W_h'$ changes anywhere in the bin is a function of $B'$ alone,
of probability $O((1+\zeta\sqrt d)/\sqrt l)$. For each rectangle
first replace its probability given $B'$ by its limiting mass
in first norm. This multiplies the displayed cost by that mass
before summing. At fixed bins only the cost of replacing
conditional probabilities tends to zero. The record change
costs $O((1+\zeta\sqrt d)/\sqrt l)$ after weighting.
Each deterministic representative gives the same
marginal law for $W_h'$ since $B'$ is uniform. Approximate the
test by constants on the rectangles and apply the conditional
rectangle limit once more.
After the limit in $d$, let $\zeta$ decrease to zero at fixed
$\epsilon$ and then enlarge the box. This proves
the centered assertion.

### Stationary mixture

Now start the reference with $Q_n$. Its possible values over
$B$ are $X+2i$ with weights $w(X+2i)$ relative to the uniform
grid. Truncate $i$ at a large fixed bound, losing uniformly
little by the quadratic envelope. For each retained $i$,
L13744(b1) gives equal state and count for the reference and
$X$ before $p$ returns except on probability $o(1)$. This
preserves both the clock through $p$ and the state at $k$.
The competitor remains $Y$. It remains to include the weight
$$
             P(v)=\sum_{i\ge0}w(v+2i),\qquad 0<v<2 .
$$
This bounded function has mean one for $dv/2$ and is Riemann
integrable. Indeed $f$ is bounded and left continuous. For
each positive threshold, points of oscillation above it are
isolated from the left, hence countable. The sum has uniformly
small tails.

Doubling $B$ on the grid changes both clocks by one in the
same direction and preserves $W_0$ except on $o(1)$ probability
by the adjacent comparison on each track. Thus the weight can
be replaced by the mean of any fixed number of its successive
doublings. The grid transformation is doubling in
$(v-1)/2\bmod1$. For fixed averaging length the mean absolute
difference from one tends by Riemann sums to its continuous
counterpart. This tends to zero with the averaging length by
ergodicity of doubling. The centered assertion follows under
$Q_n$, with $W_0$ now the actual cut state $u_m$. Taking the
sign of the conditional error as the multiplier proves first
norm convergence given $\mathcal F_m$ under the mixture.

### Transfer to the specified root

Center the test through $p$ by its limiting mean, scaling by
one half so its magnitude is at most one. Take a nonnegative
step function $F\le f$ supported on a compact subinterval of
$(0,\infty)$ with integral at least $1-\xi$, using lower
Riemann sums. At cut state $v=u_m$ consider the inverse lists
of $k$ gaps, writing $x=I_{\rm list}(v)$ for their terminal
state $u_n$ and $b$ for the total. Keep only
$$
  2p+\lfloor3l/2\rfloor\le b\le4k,\qquad
  G_p(x),G_p(U_{n,j})\le 2p+\lfloor l/2\rfloor .
$$
Under $Q_n$ these restrictions lose $o(1)$ by fair gap tails
on $4k+1$ bits. The competitor has bounded density relative to
the uniform canonical law by the bounded folded weight. Using
$F$ in place of $f$ loses at most $\xi+o(1)$ by grid summation.

For each list extend the test to real $v$. The list
determines $x$ formally modulo $2^{b+1}$ by applying
the inverse maps to any odd input. Use the real affine value
of $x$ only for the weight and for selecting the integer
translate in Section 3. Thus the low bits needed for both
duration tests are determined, since the margin exceeds $|j|$.
Ignore impossible offsets at endpoints, which cannot occur on
a genuine odd grid by parity. No parity of a general real
number is required.

Let $B_*(v)$ sum $3^{-k} F(x)$ over retained lists. Define
$B_1(v)$ by multiplying each term by the centered test and
taking the absolute value **after summing**. Then
$0\le B_1\le B_*\le L^k f=f$. Both functions have variation
and upper support endpoint at most $2^{Ck}$ for an absolute
$C$ at large depth. Indeed there are at most $2^{4k}$ lists
and each has $O_F(1+2^{|j|})$ pieces from the affine coordinate,
the weight and the translate. The support bound follows from
$v+1\le(3/2)^k(x+1)$.

On the grid, $B_*/f$ gives the conditional retained mass and
$B_1/f$ the absolute retained centered expectation by the inverse
transition formula. Hence, with
$\mathcal R_m B=2\cdot3^{-m}\sum_{q>0\ {\rm odd}}B(q/3^m)$,
the mixture assertion gives
$$
       \mathcal R_m B_*\ge1-\xi-o(1),\qquad
       \mathcal R_m B_1\le\xi+o(1).
$$
Each quadrature differs from the integral by
$O(2^{Ck}3^{-m})$. Take $k/n$ sufficiently small for (7)
at length $m$ to apply to both functions. Since
$\log y=o(\sqrt d)$, the mean absolute conditional error at
the prescribed root is bounded, in the scaled convention, by
$$
     \frac{L^m B_1(y)}{f(y)}+1-\frac{L^m B_*(y)}{f(y)}
                              \le2\xi+o(1).
$$
Let $\xi$ tend to zero. This step avoids dividing the absolute
mixture error by the small root mass.

Finally use all $k$ returns. For each of the two deterministic
initial positions, (9) and Section 3 transfer the fair bound on
the duration of the last $l$ returns minus $2l$. Under fair
bits its first absolute moment is $O(\sqrt l)$ by the variance
of a sum of independent geometric gaps. Truncate at $4k+1$
bits, with negligible failure. For the bounded Lipschitz test
this costs $O_\varphi(\sqrt\epsilon)+o(1)$ also in conditional
first norm, by averaging the absolute error. Continuity of the
stopped motion as $\epsilon\downarrow0$ proves (12).

## 7. From short blocks to exact agreement

Fix $0<\delta<1/2$, $r=\lfloor\delta d\rfloor$. For any
deterministic $j/\sqrt d\to a$ and fixed $l\ge0$ we obtain
$$
     j_r/\sqrt d\ \Longrightarrow\ Z^a_{1-\delta}              \tag{13}
$$
with convergence on bounded Lipschitz tests in conditional
first norm given $\mathcal F_r$. Here we use the unselected
trial. Subdivide the interval from $d$ down to $r$ into a fixed
finite number of proportional blocks as in (12), for example
by a sufficiently fine geometric partition. The initial lift
$U_{d,j}+2l$ can be replaced by the canonical one for the first
block except with probability $o(1)$ by the pair estimate and
Section 3. The actual incoming heights at all cuts are at most
$2^{C A_0}$ with probability tending to one by Section 4,
without needing a pass.

Suppose the assertion holds at depth $n$, and the next block
has $k$ returns. Truncate the scaled incoming displacement to
a compact interval and divide it into bins of width at most
$\zeta$ with endpoints avoiding zero. These are continuity
sets for the limit since the only possible atom is at zero.
The induction hypothesis applies to their indicators by
bounded Lipschitz approximation. Choose one deterministic
integer displacement in each nonempty bin and use its
canonical lift. By the alignment in Section 5, every input
of height at most $2^{C A_0}$ in the bin gives the same
outgoing displacement as this representative, except on an
$\mathcal F_n$ event of probability $O_\delta(\zeta)+o(1)$.
Indeed the whole family has parameter $O(1+\zeta\sqrt d+A_0)$.
Align at the smallest shift in the bin. Use a small fixed
fraction of $k$ synchronized shortcuts so that (9) applies
and even with the initial alignment there are fewer than
$k$ odd departures. Apply the bound for failure of simultaneous
equality in Section 5.

For each bin, weight its exception by the incoming probability
conditional on $\mathcal F_n$, which can be replaced in first
norm by the limiting bin mass. Thus the total error from
these failures is $O_\delta(\zeta)+o(1)$, since the number of
bins is fixed in the depth limit. The outgoing test for each
deterministic representative is itself $\mathcal F_n$ measurable.
The same replacement of bin probabilities therefore applies
to it even multiplied by any bounded test at the lower cut.
Now use (12) at the representatives. By continuity in the
initial position of the stopped Brownian law and the semigroup
property, taking $\zeta$ to zero and removing the compact
truncation proves the induction. This argument does not assume
fresh randomness at a displacement chosen by the incoming path.

At the last cut, (11) and Markov's inequality show that a pass
with $|j_r|>\delta^{1/4}\sqrt d$ costs $O(\sqrt\delta)+o(1)$
in probability. Conversely, if $|j_r|\le\zeta\sqrt r$, use
the whole bin including the reference at shift zero and the
height bound above. Alignment and simultaneous equality over
a small fixed fraction of $r$ shortcuts force both $v_0=y$
and $j_0=0$ except on probability $O(\zeta)+o(1)$. There is
only one such bin. Thus (13) gives
$$
 \begin{aligned}
 \limsup\Pr_y(\text{pass})
   &\le\Pr(|Z^a_{1-\delta}|\le\delta^{1/4})+O(\sqrt\delta),\\
 \liminf\Pr_y(\text{exact})
   &\ge\Pr(Z^a_{1-\delta}=0)-O(\zeta).
 \end{aligned}
$$
Take $\zeta\downarrow0$, then $\delta\downarrow0$. Exact
records always pass. By reflection the common limiting
probability is
$$
                 p(a)=2\Phi(-|a|/2)
$$
for the standard normal distribution function $\Phi$. This
uses actual merger for the lower bound. Weak convergence alone
would not give exact records. The estimates are uniform on
compact scaled displacement intervals by taking subsequences.

## 8. Weights and consequences

First keep $|j|\le R\sqrt d$ by (11). Truncate $l$ at a fixed
large bound by the quadratic envelope, at arbitrarily small
cost relative to $\sqrt d$ for fixed $R$. Section 7 shows that
the inexact passing weight here is $o(\sqrt d)$ in the
successive limits. Equal-count merging with the canonical
lift, as in Section 7, reduces the exact sum to
$$
 \mathbb E_y\sum_{|j|\le R\sqrt d} P(U_{d,j})\,I_j ,
$$
where $I_j$ denotes the exact indicator for the canonical trial.
Neighbors $I_j,I_{j+1}$ agree except on $O(d^{-1/2})$
probability, by the adjacent comparison of Section 6 over a
sufficiently small fraction of $d$ steps and (9). The extra
step on the doubled input accounts for the change of $j$.

Shifting the sum by any fixed number of indices therefore
lets us replace $P(U_{d,j})$ by the average of $P$ over any
fixed number of forward doublings, up to $o(\sqrt d)$.
Boundary indices cost $O(1)$ for fixed shifts. The first norm
of the difference of this average from one under the actual
law is at most a constant times its uniform real first norm
plus $o(1)$, uniformly in these $j$. Use the dyadic interval
comparison in Section 3 and upper Riemann sums for each
fixed average. Ergodicity as in Section 6 now removes the
weight in the limit. Riemann summation over $j$ and then
$R\to\infty$ give the coefficient
$$
          \int_{\mathbb R}p(a)\,da
             =8\int_0^\infty(1-\Phi(v))\,dv
             =8/\sqrt{2\pi}=K .
$$
Section 1 gives (1).

For the normalized columns in (2), the Gram entry with row
$(y,k)$ and column $(z,l)$ is
$C_{zy}(l-k)/(K\sqrt{w(y)w(z)}\sqrt d)$ by invariance
under powers of two. The map $(z,l)\mapsto(z,l-k)$ is
injective in a row and lies in the band of (1). Multiply the
absolute error from the identity by $\sqrt{w(z)/w(y)}$ and
sum. Formula (1) gives $o(1)$ uniformly. Symmetry and the
weighted Schur test prove (2). In particular for coefficients
$a_{z,l}=\sqrt{w(z)}b_{z,l}$ with $|b_{z,l}|\le1$, correlation
of the sum with $V_{y,k}$ divided by $\sqrt{w(y)}$ recovers
$b_{y,k}$ to uniform $o(1)$ by the same row bound.

Finally the congruence defining $F(b,h)$ requires that the
left inverse state at depth $b$ be an integer $z$. Indeed the
first $b$ digits give $2^{-H_b}3^b u_b\equiv0\bmod3^b$.
Its prefix mass is $3^{-b}w(z)/w(x)$ for $S^b z=x$ and the
remaining full label is $3^b2^{-G_b(z)}D_{z,d}$.
The conditional suffix and the right sample are independent.
Thus
$$
 w(x)F(b,h)=
        \sum_{S^b z=x}\frac{C_{zy}(G_b(z)-h)}{w(y)} .
$$
At one each earlier arrival occurs in the preceding sum at
$(b-1,h-2)$ with exactly the same summand, since the lap has
one return and duration two. At five every arrival is first,
as $S(5)=1$. Therefore
$$
 w(x)A(b,h)=
       \sum_{\tau_x(z)=b}\frac{C_{zy}(G_b(z)-h)}{w(y)},
 \qquad \tau_x(z)=\inf\{i\ge0:S^i z=x\}.
$$
All odd departures strictly before such a first visit are
distinct and greater than one. A repeat would prevent a first
visit, and one cannot lead to five. L13889 and the product
formula give
$$
 0\le G_b(z)-\theta b-\log(z/x)<\log(29/20)<1 .
$$
Hence on the band in (3), $e=G_b(z)-h$ satisfies
$|e-\log(z/y)|\le W+1$. Each $(z,e)$ occurs at most once
since $z$ fixes its first date. Apply (1) with width $W+1$
and the triangle inequality. Only $z=y,e=0$ can contribute
the indicated term, proving (3). On a hit the same product
bound forces $G_\tau(y)=h_\tau$ by integrality. Taking just
$h_b$ in (3) with width one proves (4).
