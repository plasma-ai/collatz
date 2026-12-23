---
name: theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/signed_row
desc: |
  At the first tilted minimum, keep the suffix fixed while
  subtracting consecutive dates. Summable errors in the
  prefix give one estimate for every larger box. Comparing
  the mass at the ordinary cycle with delayed arrivals gives
  a deadline in terms of the positive part of the difference.
tags: []
sources: []
created: 2026-12-22T21:26:57Z
updated: 2026-12-22T21:26:57Z
---

# theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/signed_row

***

We prove (A) and its corollaries (B) and (C) in
[the statement](_index.md). Use $\mu_j=A^jh$, $h(x)=1/x$,
$\theta=\log_2 3$ and $c=\tfrac12\ln(4/3)$. The two possible
predecessors give, at $1\le y\le2^n$,
$$
 D_n(y)=(A^{n-1}(Ah-h))(y)
       =\sum_{T^{n-1}v=y}
        \left(\frac{3[v\equiv2\bmod3]}{2v-1}-\frac1{2v}\right).
$$
By (5) of the statement, this is $B_n(y)$ plus the sum of the
last positions of the source paths for date $n$. The increment
$B_n$ vanishes on the entire range once $n\ge3$. We need a
quantitative bound on the cancellations when these positions
are grouped by a stopping rule.

In bounds with $E$, we may first work at a strictly larger exponent
below $\lambda_*$. This absorbs any fixed polynomial factor and a
change of argument from $t$ to a fixed positive multiple of $t$,
or to $\lfloor t/(\ln t)^3\rfloor$ for large $t$.

## 1. Strict arrivals

Fix $0<\sigma\le1/128$. Constants may depend on this tilt.
A head is a site $v$ satisfying $2^{\sigma i}T^i v\ge v$ for
all $i\ge0$. Every head is odd since a halving decreases the
tilted value. For every positive $v$ let
$$
 \Gamma_v(h)=\sum_{\substack{T^h x=v\\
       T^i x>2^{\sigma(h-i)}v\ (0\le i<h)}}\frac vx
 \quad(h\ge0),\qquad \Gamma_v(h)=0\quad(h<0).
$$
In particular $\Gamma_v(0)=1$. Put
$\Delta\Gamma_v(h)=\Gamma_v(h)-\Gamma_v(h-1)$. We need,
uniformly in $v$ and integers $m\ge2$,
$$
 \sum_{h\ge m}|\Delta\Gamma_v(h)|\ll E(m),\qquad
 \sup_h \Gamma_v(h)\ll1.                                             \tag{1}
$$

Use the packing and duration comparison of
[[theory/g2_divergence/L14003_odd_and_shortcut_counts/_proof|L14003, Section 1]].
There the target is odd and nonperiodic. We detail the extension
to every terminal, following
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, Section 1]]
for the terminal conventions and retaining the tilt as a parameter.

### Inverse words

Invert from $x_0=v$ with positive integer gaps $g_i$ and set
$$
 H_i=\sum_{k=1}^i g_k,\qquad w_i=3^i2^{-H_i},\qquad
 Y_i=\sum_{k=1}^i3^{k-1}2^{-H_k},\qquad
 x_i=\frac{2^{g_i}x_{i-1}-1}3=\frac{v-Y_i}{w_i}.
$$
Integrality through $i$ is equivalent to $Y_i\equiv v\bmod 3^i$
by reduction modulo three followed by successive inversions.
Integral inverses are odd and positive. The first gap ends at $v$
even when $v$ is even. Its intervening sites are $2^a v$ for
positive $a$ and satisfy strictness. Later gaps end at odd sites.
Along a halving the tilted value decreases.
Testing $x_k>2^{\sigma H_k}v$ for $1\le k\le i$ therefore suffices.
A strict arrival cannot visit $v$ earlier. These rules include
periodic targets.

On strict words put $\alpha=\theta/(1-\sigma)$. Then
$$
 C_i=\frac{v}{w_i x_i}=\prod_{k=1}^i\left(1+\frac1{3x_k}\right)
 \ll1,\qquad 0\le C_i-C_r\ll 2^{-\sigma r}\quad(0\le r\le i).
$$
This follows by geometric summation. In particular
$w_i<2^{-\sigma H_i}$ and $H_i>\alpha i$ for $i>0$.

For a nonnegative function $f$ of period $3^a$, $a$ an integer
with $0\le a\le\sigma i/4$, the sum over strict words of $i\ge1$
gaps satisfies
$$
             \sum w_i f(x_i)\ll i\,\operatorname{av}f,            \tag{2}
$$
where the mean is over one period. Indeed $Y_i\ll1$ by the bounds
on $w_k$. At fixed $H_i=h$, the integer $2^hY_i=2^h v-3^i x_i$
recovers the gaps. Subtract $3^{i-1}$ for $i>1$ and read the last
gap from the valuation at two, then divide out that power and
repeat. The remaining duration fixes the first gap. Each residue
of $x_i$ fixes this integer modulo $3^{i+a}$ in an interval of
length $O(2^h)$, leaving $O(1+2^h/3^{i+a})$ choices. Since
$3^a w_i\le1$, summing over residues at each $h\le10i$ costs
$O(1+3^a w_i)\operatorname{av} f=O(\operatorname{av} f)$.
Under independent gaps of law $P(g)=2^{-g}$, $g\ge1$,
$\mathbb E(4/3)^g=2$. The remaining cost is at most
$3^{i+a}2^i(3/4)^{10i}\operatorname{av} f$ by the moment bound
and $\max f\le3^a\operatorname{av}f$. This proves (2) since
$2\cdot 3^{1+1/512}(3/4)^{10}<1$.

### Comparing adjacent gap counts

Write $L_i(h)$ for the sum of $w_iC_i$ over strict words of
$i$ gaps at duration $h$. Use $L_0=\delta_0$ also for
even $v$. With convolution on durations set $Z_0=L_0$ and
$Z_i=L_i-L_{i-1}*P$ for $i\ge1$. We show
$\|Z_{j+1}\|_1\ll E(j)$ for large $j$.

Put $q=\lfloor\sigma j/1000\rfloor$, $r=j-q$ and $l=20q$.
Then $l+q+1\le\sigma(r-l)/4$ for large $j$. Replace $C_{j+1}$
and $C_j$ by $C_r$ on the respective words at cost
$O(j2^{-\sigma r})$ by (2). When $H_r\le\alpha r+2q$,
strictness gives $H_r-H_{r-l}<\alpha l+2q<1.8l$. On these
strict words first bound $C_r$ by a constant. Then drop all
strictness tests after $r-l$ while retaining the last duration
restriction. Each extension by $b\in\{l+q,l+q+1\}$ gaps specifies
one residue of $x_{r-l}$ modulo $3^b$. The extension weight
relative to $w_{r-l}$ is its probability times $3^b$.
Thus the mean of the restricted extension sum is
$\Pr(H_l<1.8l)$. This is exponentially small by applying
Markov's inequality to $e^{-sH_l}$ for small $s>0$, since
the mean gap is two. The free final gap in $L_j*P$
has total mass one. By (2) at $r-l$ the discarded cost is
exponentially small in $j$.

On retained prefixes all integral extensions through $q+1$ gaps
are strict. For $1\le k\le q+1$ we have
$H_{r+k}-\alpha(r+k)>2q-(\alpha-1)(q+1)>q$ for large $q$.
Positivity gives $C_{r+k}\le C_r(4/3)^k$, so
$x_{r+k}/(2^{\sigma H_{r+k}}v)>2^{(1-\sigma)q}/(C_r(4/3)^k)>1$
for large $q$, since $2^{1-\sigma}>4/3$.

For the next $q$ independent gaps reset $H,Y$ at zero. At fixed
last gap $g$ and partial total $H_q=b$ the frozen comparison,
after factoring out $w_r C_r 2^{-g}$, is between
$$
 \begin{aligned}
 A_g(a,b)&=3^{q+1}\Pr(H_q=b,\ Y_q+3^q2^{-b-g}\equiv a\bmod3^{q+1}),\\
 R(a,b)&=3^q\Pr(H_q=b,\ Y_q\equiv a\bmod3^q)
 \end{aligned}
$$
at $a=x_r$. Both have duration $H_r+b+g$ including the prefix.
Let $m_{b,u}=\Pr(H_q=b,Y_q\equiv u\bmod3^q)$ and condition
on this event. For $0\le u<3^q$ let $p_i$ be the conditional
probability of the lift $u+i3^q$ modulo $3^{q+1}$. At
$a=u+t3^q$ the shift just permutes these lifts. Writing
$s=2^{-b-g}\bmod3$ and reading subscripts modulo three gives
$$
 A_g(a,b)-R(a,b)=3^{q+1}m_{b,u}(p_{t-s}-1/3).
$$
A cell of mass zero contributes zero. Averaging
$\sum_b|A_g(a,b)-R(a,b)|$ over $a\bmod3^{q+1}$ gives
$\mathbb E\sum_i|p_i-1/3|$. By Cauchy-Schwarz this is at most
$\sqrt{\mathcal F_{q+1}}$, where
$\mathcal F_{q+1}=\mathbb E\,3\sum_{i=0}^2(p_i-1/3)^2$.
By [[theory/g2_divergence/L14005_signed_crossing_rows/_proof|L14005, proof (5)]],
after taking square roots and converting to natural logarithms,
for each fixed $D>2/(2-\theta)$,
$$
 \sqrt{\mathcal F_{q+1}}\le
 \exp\left(-\frac{(\ln q)^2}{4\ln D}+O_D(\ln q\ln\ln q)\right).
$$
This estimate on gaps has no tilt or terminal restriction.
Take absolute values at each prefix, $b$ and $g$ before grouping
by duration. The sum over $b$ averaged over $g$ with weights
$2^{-g}$ has period $3^{q+1}$ in $a$. Bound $C_r$ on retained
prefixes, extend to all strict prefixes of length $r$ and use
(2) since $q+1\le\sigma r/4$. The duration norm costs
$O(j\sqrt{\mathcal F_{q+1}})$ in addition to the exponential
errors. Choose $D$ so $1/(4\ln D)>\lambda$. Since $q$ is
proportional to $j$, this proves the claim. At bounded lengths
$\|L_i\|_1\ll3^i$ suffices.

### Summing over durations

Finally every strict path is obtained once by adjoining initial
halvings to a gap word. The empty word with $e$ halvings represents
$2^e v$. The generating factor for those halvings and all convolution
powers of $P$ in $L_i=\sum_{j=0}^i Z_j*P^{*(i-j)}$ is
$$
              (1-z/2)^{-1}(1-z/(2-z))^{-1}=(1-z)^{-1}.
$$
Thus $\Delta\Gamma_v(h)=\sum_{i=0}^h Z_i(h)$. For $i\ge1$ both terms
in $Z_i(h)$ are $O(3^i\Pr(H_i=h))=O(6^i(3/4)^h)$.
For $h\ge m$ sum this over $i\le m/10$, using
$6^{1/10}(3/4)<1$. Sum the norm bounds for $i>m/10$ at a
slightly larger exponent. This proves (1), including the supremum
since $\Gamma_v(1)=1/2$.

For heads put $a_v=\lim_{h\to\infty}\Gamma_v(h)/v$. At $\sigma=1/128$,
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, proof (6)]]
with unit costs for both departures gives $a_v=c\pi(v)$. A head at
smaller tilt is still a head at $1/128$, while a prefix strict
at $1/128$ remains strict at the smaller tilt. Thus
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]]
gives the lower bound for heads prime to three, and (1) gives
the upper bound. Only halvings lead to a multiple of three,
giving $\Gamma_v(h)=2^{-h}$ there. At every allowed tilt the
head weights thus satisfy
$$
       a_v\asymp 1/v\quad(3\nmid v),\qquad a_v=0\quad(3\mid v).  \tag{3}
$$
We do not identify individual $a_v$ at smaller tilt with $c\pi(v)$.

## 2. Keeping only small heads

A parity word of length $k$ occurs exactly once per $2^k$
consecutive starts. Indeed the two lifts of a word modulo $2^k$
give opposite next parities since their images after $k$ steps
differ by $3^j$ for $j$ odd departures. If $v\ge2^k$ and
$2^{\sigma k}T^kv\ge v$, the affine expansion has an additive
term at most $3^j\sum_{i<k}2^{i-k}<3^j$. Thus
$$
 2^{-\sigma k}v\le T^kv\le3^j(v/2^k+1),\qquad
 j\ge ((1-\sigma)k-1)/\theta.                                   \tag{4}
$$
The coefficient $(1-\sigma)/\theta$ of $k$ in the lower bound
exceeds $1/2$. The binomial tail bounds the fraction of qualifying
sites in a full period by $O(e^{-\epsilon k})$ for
some $\epsilon>0$. Taking $k=b$ in $[2^b,2^{b+1})$ gives
$\sum_{v>V,\ v\ {\rm head}}1/v\ll V^{-\delta}$ for some $\delta>0$.

We can choose a fixed tilt with
$$
                    \sum_{v\ {\rm head}}v^{-p}<\infty.           \tag{5}
$$
For $p>H_2(1/\theta)$ take $\sigma$ small enough that
$H_2((1-\sigma)/\theta)<p$. The word count in that octave is
at most $2^{b H_2((1-\sigma)/\theta)+o(b)}$. For $p=0.906311$ use
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_proof|L14098, Section 6]].
For some fixed positive integer $K$ and $\xi<p$, there are at
most $2^{\xi b}$ endpoints of $T^{Kb}$ from $[1,2^b]$ for all
large $b$. Choose $0<\sigma\le1/128$ with $\xi+\sigma K<p$.
For a head $2^{b-1}\le v<2^b$ and $j$ odd departures in $Kb$
steps, all departing sites are at least $v2^{-\sigma Kb}$. Thus
$$
 0\le 2^{Kb}3^{-j}T^{Kb}v-v
 \le v\big(\exp(Kb\,2^{\sigma Kb}/(3v))-1\big)
 \ll_K b2^{\sigma Kb}.
$$
Each endpoint and count therefore allows $O_K(b2^{\sigma Kb})$
integers $v$. Summing over $Kb+1$ counts and the endpoints
bounds the contribution of this octave to (5) by
$O_K(b^2 2^{-(p-\xi-\sigma K)b})$, which is summable.
The other parts of the argument need only the reciprocal tail
from (4).

### Subtracting at a common cutoff

Let $\ell_v$ be the largest $d$ with $2^{\sigma i}T^i v\ge v$
for every $0\le i\le d$, with $\ell_v=\infty$ for a head.
Cut each path at the first tilted minimum **through its endpoint**.
The prefix arriving at $v$ is strict and the suffix can have
any duration $d\le\ell_v$. Conversely these two tests characterize
the cut. Hold the suffix fixed when subtracting the two dates.
With $\delta_y$ a unit mass,
$$
 D_n=\sum_{\substack{v\ge1,\ h,d\ge0\\h+d=n,\ d\le\ell_v\\
                            T^d v\le2^n}}
                  \frac{\Delta\Gamma_v(h)}v\,\delta_{T^d v}.          \tag{6}
$$
The convention $\Gamma_v(-1)=0$ includes the new suffix at $h=0$.
Different suffix lengths reaching the same site all contribute.

Put $m=\lceil n/2\rceil$, $V=2^{\sigma n/4}$. For each fixed tilt,
$$
 \begin{aligned}
 A_n&=\sum_{\substack{v\le V\\v\ {\rm head}}}\frac1v
                \sum_{0\le h<m}\Delta\Gamma_v(h)\,\delta_{T^{n-h}v},\\
 \|D_n-A_n\|_1&\ll E(n).
 \end{aligned}                                                   \tag{7}
$$
In (6), $v\le2^{2n}$ by the halving bound. The terms $h\ge m$
cost $O(n)$ times the tail in (1) since each $(v,h)$ gives at
most one output. For $h<m$ and $v>V$, use (4) with
$k=\lfloor\sigma n/8\rfloor$ since $d\ge n/2$. Each octave
meeting $(V,2^{2n}]$ consists of full binary periods for large
$n$. Bounding partial octaves by whole ones gives exponentially
small reciprocal mass even after summing the $O(n)$ octaves.
Use (1) to sum absolute differences over $h$. For $v\le V$ a
first violation would occur before $\log_2(v)/\sigma\le n/4$
since sites are positive. Thus the retained cuts are heads.
Conversely every retained head stays below $2^n$ through date $n$
for large $n$, by $T^iv+1\le(3/2)^i(v+1)$ and
$\log_2(3/2)+\sigma/4<1$. This proves (7).

### Transport and grouping

As $s$ increases from $n$, the pairs $(v,h)$ in (7) are nested.
A retained atom moves by $T^{s-n}$ without changing weight.
The extra heads cost $O(V^{-\delta})$ by (4) and (1), and
extra durations cost $O(E(n))$ by (1) and reciprocal summability.
Pushforward contracts the first norm, proving the transport
estimate in (A). In particular
$$
                    P_s\le P_n+O(E(n))\qquad(s\ge n)             \tag{8}
$$
since $\{1,2\}$ is forward invariant.

For $B\ge2^n$ every retained $T^{n-h}v$ has label $F_B(v)$.
This holds also after absorption or a repeat. Grouping (7) thus
telescopes the contribution of $v$ to $\Gamma_v(m-1)/v$. Replacing
it by $a_v$ costs $O(E(n))$ in total by (1), and adding the
omitted heads costs $O(V^{-\delta})$. At tilt $1/128$ this gives
the label estimate in (A). In particular $\sum_yD_n(y)=c+O(E(n))$.
Summing (7) at each other fixed tilt and letting $n$ grow shows
$\sum_{v\ {\rm head}}a_v=c$ at that tilt as well.

For the last line of (A) use the tilt of (5).
The first two differences are $1,-1/2$ and (1) gives
$|\Delta\Gamma_v(h)|^p\ll E(h)^p$ for $h\ge2$. These bounds
are summable. By subadditivity of $p$-powers,
$$
 \sum_y|A_n(y)|^p\le
 \sum_{v\ {\rm head}} v^{-p}\sum_{h\ge0}|\Delta\Gamma_v(h)|^p\ll1.
$$
For $y>2$ the maximum $J_n$ of the actual positive parts gives
$$
 (D_n(y))_+\le\min(J_n,|A_n(y)|)+|D_n(y)-A_n(y)|
          \le J_n^{1-p}|A_n(y)|^p+|D_n(y)-A_n(y)|.
$$
On summing, the error in (7) enters only in first norm.

## 3. Actual masses in a box

Use $\sigma=1/128$ throughout this section. Let $v(x)$ be the
first global tilted minimum site from $x$. It exists since the
tilted values tend to infinity. A strict arrival at a head $v$
is equivalent to $v(x)=v$ at that arrival. For $v\le B$ a head,
strip the initial halvings and apply
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (2)]]
at cutoff $B/2^a$ with its identity
$2b_v=v\pi(v)$ to obtain
$$
 \sum_{\substack{x\le B\\v(x)=v}}\frac1x
 =\sum_{0\le a\le\log_2(B/v)}
     2^{-a}\frac{b_v\ln(B/(2^a v))+O(1)}v
 =\pi(v)\ln(B/v)+O(1/v).
$$
The geometric sum supplies the factor two, with bounded errors
from its truncated tail and $\sum_{a\ge0}a2^{-a}$. For $3\mid v$
only initial halvings occur. The reciprocal tail
from (4) implies $\sum_{v\ {\rm head}}\ln(2v)/v<\infty$.
Thus the vector of head masses differs from $(\ln B)\pi$ by
$O(1)$ in first norm, including the tail above $B$.

We bound the cost of a first exit above $B$ before the global
minimum. For any start at most $B$ with such an exit at date $t$,
cut at the earliest tilted minimum through $t$, at site $w$ at
date $i<t$. Put $s=t-i$. Then
$$
                 B2^{-s}<w\le B2^{-\sigma i},\qquad
                 i<s/\sigma,\qquad s\le\log_2(w)/\sigma .
$$
The first two inequalities use $Ty\le2y$ and minimality.
For the last, if the global minimum occurs at date $g>t$,
then $2^{\sigma g}\le2^{\sigma i}w$. In the octave of
$w$ use (4) at $k=\min(s,\lfloor\log_2 w\rfloor)\ge\sigma s-1$.
The suffix satisfies the required weak inequality. The reciprocal
sum of possible $w$ in that octave is $O(e^{-\epsilon' s})$
for some $\epsilon'>0$. Each $w,i$ costs at most $\Gamma_w(i)/w\ll1/w$.
There are $O(1+s)$ octaves and $O(1+s)$ choices of $i$, so the
total is $O(1)$, with a power saving in $B$ for $t>(\log_2 B)/4$
since $t<(1+1/\sigma)s$. At any one landing, for earlier dates
there are at most $2^t$ preimages and each exceeds $B2^{-t}$.
Summing $4^t/B$ through those dates costs $O(B^{-1/2})$.
Thus for each landing $z>B$ the reciprocal mass of premature
exits with $F_B(x)=z$ is $O(B^{-\epsilon''})$ for some
$\epsilon''>0$, uniformly in $z$. This estimate concerns the
actual landing. We need no such estimate after grouping the
premature exits by $F_B(v(x))$.

Without a premature exit the labels of $x$ and $v(x)$ agree.
Deleting $1,2$ costs $O(1)$, and changing a label costs at most
twice the moved mass. Consequently
$$
                  \|w_B-(\ln B)(F_B)_*\pi\|_1\ll1 .
$$
By the label estimate in (A),
$$
             c\pi\{v:F_B(v)\ne *\}\le P_n+O(E(n))                \tag{9}
$$
since the nonabsorbed labels exclude $1,2$. This proves the
bound for $W(B)$.

To remove the logarithmic error for $M(B)$, move each nonabsorbed
start just past its first odd departure to $u$. This preserves
the label, and $3\nmid u$. For a fixed $u$ all such starts have
the form $2^a(2u-1)/3$, so their total weight is at most
$6/(2u-1)$.
Immediate landings $u>B$ cost $O(1/B)$ per label. For $u\le B$
apply the preceding estimate to exits before the minimum from $u$.
On the remaining paths the head $v$ has the same label and is prime
to three. The strict arrival time is at most $\log_2(B/v)/\sigma$.
By (1) the mass per such head is
$O((1+\ln B)/v)\ll(\ln B)\pi(v)$. Thus at each $z\ne *$,
decreasing $\epsilon''$ if needed,
$$
 w_B(z)\ll(\ln B)\pi\{v:F_B(v)=z\}+B^{-\epsilon''}.
$$
Apply (9) and use $B\ge2^n$ to absorb the power saving into
$E(n)$. This completes (A).

## 4. From one row to a deadline

For any fixed tilt in the allowed range use
$R_t=\sum_{v\ {\rm head},\ \tau(v)>t}a_v$ and set $R_t=c$ for
negative times. This agrees with (B) at $1/128$. Put
$I_t=\sum_{\tau(x)=t}1/x$. For $t\ge2$,
$$
 I_t=\mu_{t-2}(4)=D_{t-1}(1)+D_{t-1}(2).
$$
Indeed the last steps of a first hit are $4,2,1$. A visit to
four cannot follow a visit to one. The difference of mass on
the ordinary cycle counts just the first entries at $2$.
By (8) and the total of $D_{t-1}$,
$$
                     I_t\ge c-P_n-O(E(n))\qquad(t>n).            \tag{10}
$$
The first global minimum of a path hitting one occurs by the hit,
and a strict arrival cannot visit one earlier. Thus
$$
          I_t=\sum_{\substack{v\ {\rm head}\\\tau(v)\le t}}
                           \frac{\Gamma_v(t-\tau(v))}v .              \tag{11}
$$

The weights $a_v$ vanish at multiples of three. To control their
finite contributions, send each such head $v$ to the first global
tilted minimum $w$ from $Tv$, at distance $d$ from $v$ including
the initial odd step. Every site from $Tv$ on is prime to three.
Send each head prime to three to itself with $d=0$. In both cases
$$
 \tau(v)=d+\tau(w),\qquad v\le2^{\sigma d}w\le4v.
$$
For $d>0$ the upper bound follows from $2^{\sigma d}w\le2^\sigma Tv$,
and hitting one before that minimum would give a smaller tilted
value. The lower bound uses that $v$ is a head. The equality of
times includes misses.

For some $\eta>0$ we have the joint estimate
$$
             \sum_{v\mapsto(w,d)}1/v\ll e^{-\eta d}a_w          \tag{12}
$$
uniformly in **both** $w$ and $d$. By comparison,
[[theory/g2_divergence/L14054_summable_errors_of_cycle_profiles/_proof|L14054, Section 4]]
uses exponential decay after summing over the heads.
Fix the number $j$ of odd departures through $d$ steps.
Since $\sum_{i<d}1/T^iv\ll 2^{\sigma d}/v\le4/w$, the product
of the odd factors $1+1/(3T^iv)$ gives, for some fixed $C$,
$$
 0\le 2^d3^{-j}w-v\le v\big(\exp(C 2^{\sigma d}/v)-1\big)
 \ll 2^{\sigma d}.
$$
For large $d$ put $k=\lfloor\sigma d\rfloor-2$. Then $v\ge2^k$
and the interval just found is covered by $O(1)$ full periods
of $2^k$ integers. By (4) there are $O(2^k e^{-\epsilon k})$
possible $v$ per count. Sum over $d+1$ counts, use
$1/v\le4\cdot 2^{-\sigma d}/w$ and apply (3). The cost is
$O((d+1)e^{-\epsilon k}a_w)$, giving (12) for large $d$.
For bounded $d$ the interval bound and (3) suffice.

Subtract $c-R_t$ from (11). Each difference has absolute value
$\ll(1+h)^{-8}/v$ at $h=t-\tau(v)\ge0$, by (1). For an integer
$L\ge2$ the terms $h>L$ cost $O(E(L))$ by (1) and reciprocal
summability. The terms $d>L$ cost exponentially little by (12).
Put $q_i=R_{i-1}-R_i$. For $h,d\le L$ group by
$\tau(w)=t-h-d$ in (12) to get
$$
 \begin{aligned}
 |I_t-(c-R_t)|
   &\ll E(L)+\sum_{h=0}^L(1+h)^{-8}\sum_{d=0}^L q_{t-h-d}\\
   &\ll E(L)+R_{t-2L-1}-R_t .
 \end{aligned}                                                  \tag{13}
$$
The inner sum is $R_{t-h-L-1}-R_{t-h}\le R_{t-2L-1}-R_t$,
and the outer weights have bounded sum independent of $L$.

For $t>n$ and $2\le L\le n$, combine (10) and (13). Moving the
term proportional to $R_t$ to the left and dividing gives
$$
          R_t-P_n\le r(R_{t-2L-1}-P_n)+O(E(L))
$$
where $r=C/(1+C)$ for a fixed positive constant $C$ on the
difference of tails in (13). From $t=n+u$ iterate back
$\lceil u/(2L+1)\rceil$ times to the first date at most $n$.
For large $u$ use $L=\lfloor u/(\ln u)^3\rfloor$.
The accumulated error is $O(E(L))$ by geometric summation and
the initial upper bound $c$ is multiplied by at most
$\exp(-\Omega((\ln u)^3))$. Taking a slightly larger exponent
first gives $R_{n+u}\le P_n+O(E(u))$. Bounded $u$ follows by
increasing the constant.

Conversely in (7) discard pairs with $h>u/3$ or $d>u/3$, where
$d$ is the distance in (12). The cost is $O(E(u))$ by (1), (12)
and $\sum_w a_w=c$, using the larger exponent first.
For the remaining pairs with $T^{n-h}v>2$,
we have $\tau(w)>n-h-d\ge n-u$. Sum absolute differences over
$h$ using (1), then apply (12) and sum the geometric series in
$d$. The resulting cost is $O(R_{n-u})$, proving (B).

Finally use tilt $1/128$. Strip initial halvings from $x\le X$
and take one odd step to a site prime to three of size at most
$2X$. This takes at most $1+\log_2 X$ steps. The first global
minimum from there is a head $w\le2X$ prime to three and occurs
within $128\log_2(2X)$ more steps. The whole trip takes at most
$129\log_2(2X)$ steps. Under the delay hypothesis
in (C), $\tau(w)>n+u$, hence $R_{n+u}\ge c\pi(w)\gg1/X$.
Equations (B) and (A) give (C). If $\liminf J_n=0$, take $u=n$
along such a subsequence. A fixed miss would contradict (C).
Conversely, if every start hits one then $R_t\to0$ by summability,
and (B) with $u=\lfloor n/2\rfloor$ gives $J_n\le P_n\to0$.
