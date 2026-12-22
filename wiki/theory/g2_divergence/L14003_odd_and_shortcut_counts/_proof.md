---
name: theory/g2_divergence/L14003_odd_and_shortcut_counts/_proof
desc: |
  Compare strict arrivals at each duration. Remove the old
  visitors before estimating the new ones.
tags: []
sources: []
created: 2026-12-16T14:29:39Z
updated: 2026-12-16T14:29:39Z
---

# theory/g2_divergence/L14003_odd_and_shortcut_counts/_proof

[[theory/g2_divergence/L14003_odd_and_shortcut_counts/_index|..]]

***

## 1. Strict arrivals at a fixed duration

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. Write
$\log=\log_2$, $\theta=\log 3$, $\nu=2-\theta$ and
$c=\nu\ln(2)/2=\ln(4/3)/2$. Fix $0<\sigma\le1/128$ and an odd
nonperiodic target $z$. A strict arrival at duration $h$ satisfies
$$
 T^h v=z,\qquad T^i v>2^{\sigma(h-i)}z\quad(0\le i<h).
$$
Include $v=z$ at zero. Let $G_{z,h}$ sum $z/v$ over all such starts,
including initial halvings. Let $F_{z,j}$ sum $z/v$ over odd strict
starts with $j$ odd departures, at any duration. Both rows vanish at
negative indices. Write $\Delta G_{z,h}=G_{z,h}-G_{z,h-1}$.

Uniformly in $z$, there is a common limit $\kappa_z=\kappa_z(\sigma)$
such that for $n\ge0$
$$
 |F_{z,n}-\kappa_z|+|G_{z,n}-\kappa_z|
   +\sum_{h\ge n}|\Delta G_{z,h}|\ll_\sigma (1+n)^{-8}.
$$
We prove this using the extra digit estimate in L13814, proof (6).

### Inverse words and packing

Invert successive odd returns from $x_0=z$ with gaps $g_i\ge1$.
Put $H_i=\sum_{r=1}^i g_r$, $w_i=3^i2^{-H_i}$ and
$Y_i=\sum_{r=1}^i w_r/3$. Then
$$
 x_i=(2^{g_i}x_{i-1}-1)/3=(z-Y_i)/w_i.
$$
Integrality through length $j$ is equivalent to
$Y_j\equiv z\bmod 3^j$ by reducing modulo three and repeating
after the first inversion. Every integral inverse is positive and
odd. The gaps are unique since $3x_i+1=2^{g_i}x_{i-1}$. Strictness
amounts to $x_i>2^{\sigma H_i}z$ for $1\le i\le j$, as intervening
halvings decrease the tilted value. On strict words,
$$
 B_i=\frac{z}{w_i x_i}=\prod_{r=1}^i(1+1/(3x_r))\ll_\sigma1,
 \qquad 0\le B_i-B_p\ll_\sigma 2^{-\sigma p}\quad(0\le p\le i)
$$
by geometric summation. Since $B_i\ge1$, for $i\ge1$ we have
$w_i<2^{-\sigma H_i}$ and $H_i>\alpha i$ with
$\alpha=\theta/(1-\sigma)$. Thus $Y_i\ll_\sigma1$.

For nonnegative $f$ of period $3^m$, $0\le m\le\sigma p/4$, we have
$$
 \sum_{\text{strict length }p}w_p f(x_p)
                  \ll_\sigma p\,\operatorname{av} f\qquad(p\ge1),
$$
where the mean is over one period. At fixed $H_p=h\le10p$ the
integers $2^hY_p=2^hz-3^p x_p$ are distinct. Subtract $3^{p-1}$
and read the last gap by the valuation at two, then divide out
that power and repeat until the total fixes the first gap. Each
residue of $x_p$ fixes the integer modulo $3^{p+m}$ in an interval
of length $O_\sigma(2^h)$. The cost is therefore
$O_\sigma(1+3^m w_p)\operatorname{av} f$ per duration, with
$3^m w_p\le1$. Give independent gaps the law $P(g)=2^{-g}$ for
$g\ge1$. The tail costs at most
$3^{p+m}\Pr(H_p>10p)\operatorname{av} f$, exponentially small
relative to the mean since $\mathbb E(4/3)^{g_1}=2$.

### Comparison at the same integer duration

Let $K_j(h)$ sum $w_j B_j=z/x_j$ over strict words of length $j$
with $H_j=h$. Set $E_0=K_0=\delta_0$ and $E_i=K_i-K_{i-1}*P$
for $i\ge1$, with convolution on durations. We claim
$$
               \|E_i\|_1\ll_\sigma(1+i)^{-9}.
$$
For $i=j+1$ and large $j$, take $q=\lfloor\sigma j/1000\rfloor$,
$p=j-q$, $l=20q$. Then $l+q+1\le\sigma(p-l)/4$.
Replace $B_{j+1}$ and $B_j$ on their respective strict words
by $B_p$. The independent gap has no correction. Packing with
$f=1$ bounds the total cost by $O_\sigma(j2^{-\sigma p})$.

Discard prefixes with $H_p\le\alpha p+2q$. Strictness implies
$H_p-H_{p-l}<\alpha l+2q<1.8l$. Bound $B_p$ by a constant, keep
this duration restriction and drop all strict tests after $p-l$.
For $r\in\{q,q+1\}$ the sum of weights $w_{p+r}/w_{p-l}$ over
these integral extensions has period $3^{l+r}$ in $x_{p-l}$.
For each $r$ its mean is $\Pr(H_l<1.8l)$ since each extension
requires just one residue. This decays exponentially in $l$ by
Markov's inequality applied to $e^{-sH_l}$, as
$e^{1.8s}\mathbb E e^{-s g_1}=1-0.2s+O(s^2)<1$ for small $s>0$.
Packing at $p-l$ makes the discarded mass exponentially small on
both sides, as the independent gap on the second side has mass one.

For retained prefixes every integral extension through $q+1$ gaps
is strict. Indeed for $1\le r\le q+1$,
$$
 H_{p+r}-\alpha(p+r)>2q-(\alpha-1)(q+1)>q
$$
for large $q$. Positivity alone gives $B_{p+r}\le B_p(4/3)^r$.
Hence $x_{p+r}/(2^{\sigma H_{p+r}}z)$ exceeds
$2^{(1-\sigma)q}/(B_p(4/3)^r)>1$.

Let $H'_q,Y'_q$ use only the next $q$ independent gaps, indexed
from one. Define
$$
 \begin{aligned}
 R(v,u)&=3^q\Pr(Y'_q\equiv v\bmod 3^q,\ H'_q=u),\\
 A_g(v,u)&=3^{q+1}\Pr(Y'_q+3^q2^{-u-g}\equiv v\bmod 3^{q+1},
                          \ H'_q=u).
 \end{aligned}
$$
With final gap $g$, integrality of the last inverse requires the
preceding site to be $2^{-g}\bmod3$. Thus at duration $H_p+u+g$
the two frozen contributions are $A_g(x_p,u)$ and $R(x_p,u)$
times $w_p B_p 2^{-g}$, respectively. L13814, proof (6), with
one extra digit $2^{-g}\bmod3$ gives
$$
 \operatorname{av} f\ll q^{-10},\qquad
 f(v)=\sum_{g\ge1}2^{-g}\sum_u|A_g(v,u)-R(v,u)|.
$$
Taking absolute differences at fixed prefix, $u$ and $g$ bounds
the duration norm by the sum of $w_pB_p f(x_p)$ on retained
prefixes. Bound $B_p$ and enlarge to all strict prefixes. Only
$f$ needs period $3^{q+1}$. Packing gives $O_\sigma(pq^{-10})$,
proving the claim. Bounded lengths follow from
$\|K_j\|_1\ll_\sigma3^j$.

### Summation and density

We have $K_j=\sum_{i=0}^j E_i*P^{*(j-i)}$. Thus
$F_{z,j}=\sum_{i=0}^j\sum_{h\ge0}E_i(h)$ tends to
$\kappa_z=\sum_{i,h}E_i(h)$ with error $O_\sigma((1+j)^{-8})$.
Every strict start factors uniquely as $2^e x_j$ with $x_j$ odd.
Initial halvings preserve strictness and contribute weight $2^{-e}$.
Their series times the series for all convolution powers of $P$ is
$$
 \frac1{1-u/2}\frac1{1-u/(2-u)}=\frac1{1-u}.
$$
Hence $\Delta G_{z,h}=\sum_{i=0}^h E_i(h)$, since $E_i(h)=0$
for $h<i$. For $i\ge1$ both terms defining $E_i$ are bounded by
$O_\sigma(3^i\Pr(H_i=h))=O_\sigma(6^i(3/4)^h)$ at date $h$
by the geometric moment bound. Using this for $i\le n/10$ and
the norm estimate above for larger $i$ gives
$$
 \sum_{h\ge n,i\ge0}|E_i(h)|\ll_\sigma
 (6^{1/10}3/4)^n+\sum_{i>n/10}(1+i)^{-9}\ll(1+n)^{-8}.
$$
Since $6^{1/10}3/4<1$, summing the differences gives the same
limit $\kappa_z$ for $G$ with the asserted error.

At $\sigma=1/128$, L13814 (1) and its odd row mass limit give
$\kappa_z=\nu\ln(2)b_z$ and $(b_z+o(1))X/z$ odd strict starts
through $X$ uniformly as $X/z\to\infty$. Here $b_z\asymp1$ for
$3\nmid z$. The count is $O(X/z)$ at all cutoffs since bounded
$X/z\ge1$ bounds $h$ by strictness, leaving boundedly many inverse
words. Summing the odd counts at $X/2^e$ by geometric domination
gives natural density $\mu_z=2b_z/z=\kappa_z/(cz)$ among all
positive integers and the same $O(X/z)$ count bound. If $3\mid z$,
no odd inverse exists. Only $2^e z$ occur, so
$G_{z,h}=2^{-h}$ for $h\ge0$ and $\kappa_z=\mu_z=0$.

## 2. Pairing rows at the same odd target

For the next two sections take $\sigma=1/128$. Write
$E_y$ for the odd sites $z$ reaching $y$ with
$2^{t/128}T^t z\ge z$ through that visit. Include $y$. Each
$z$ has a unique remaining duration $d$ and odd count $i$
since $y$ is nonperiodic. Cutting an incoming path at its first
tilted minimum through $y$ gives exactly a strict arrival at
some $z\in E_y$ followed by this suffix. Indeed a halving
strictly decreases the tilted value, so the cut is odd.
Conversely the suffix inequality allows every strict prefix,
including at a tie for a later minimum. Thus
$$
 R_n(y)=\sum_{z\in E_y}\frac{F_{z,n-i}}z,\qquad
 Q_h(y)=\sum_{z\in E_y}\frac{G_{z,h-d}}z.
$$

Put $\alpha_0=127/(128\theta)$ and $H=H_2(\alpha_0)<.98$
with $H_2$ the binary entropy. For $2^m\le z<2^{m+1}$ let
$t=\min(m,d)$. The first $t$ steps have at least
$\alpha_0 t-O(1)$ odd departures by the tilt condition and
the distinct product bound in L13889. No odd departure is one
or repeated. Each possible word therefore has probability at
least a constant times $2^{-Ht}$ under independent bits
of mean $\alpha_0$. There are $O(2^{Ht})$ words. At $t=m$
each determines at most one start in the octave by parity
bijection. At $t<m$ the word determines the start by inversion
from $y$. Summing over $t$ gives $O(2^{Hm})$ cuts.

The same count holds for the union of $E_v$ over all odd
parents $Sv=w$ of an odd nonperiodic $w$. They are disjoint
since no start visits $w$ twice. For the case $t<m$ the
affine image of the octave at one word has ratio at most two
by its nonnegative intercept. Consecutive possible parents
$(2^g w-1)/3$ have ratio greater than four, so again at most
one start occurs per word. The case $t=m$ is unchanged.

Consequently $\sum 1/z$ over cuts is uniformly bounded. By
the count bound and the row limits of Section 1 we have
$$
 \lambda_y=\sum_{z\in E_y}\mu_z,\qquad
 \lim_{n\to\infty}R_n(y)=\lim_{h\to\infty}Q_h(y)=c\lambda_y.
$$
Here $\lambda_y$ is the natural density of visitors, with
domination at all cutoffs by the summable count bounds.

At the two clocks in the statement the main steps for cut $z$
begin at $n=i$ and at $\theta n>\log y+b+d-1$. Since
$d=\theta i+\log z-\log y+e$ with
$0\le e<\log(29/20)$ by L13889, their signed length difference
is $1+\lfloor(\log z+b+e-1)/\theta\rfloor$. In particular the
two steps disagree at $O(1+|b|+\log z)$ indices. For $.98\le p\le1$
the two profile errors have bounded sums of absolute $p$ powers
by Section 1, since the sampled shortcut indices are distinct.
After division by $z$ and summing the $p$ powers this costs
$$
 \ll\sum_z z^{-p}(1+|b|+\log z)\ll1+|b|.
$$
Subadditivity proves the first bound in the statement. This
also justifies absolute summation of the paired differences,
locally uniformly in $b$, over the full parent union. The two
infinite series of unpaired rows need not converge. Using the
signed length above gives, uniformly in $b$,
$$
 B_y(b)=\frac c\theta\sum_{z\in E_y}\mu_z(\log z+b)
                       +O\left(\sum_{z\in E_y}1/z\right).         \tag{5}
$$

## 3. Removing the last odd departure

For $w=Sy$ nonperiodic and $g=\nu_2(3y+1)$ we have
$\log w=\log y+\theta-g+\epsilon_y$. At odd depth $n$ and
shortcut depth $h=\lceil\theta n-\log w-b\rceil$ the rows
through $y$ are $R_{n-1}(y)$ and $Q_{h-g}(y)$, where
$$
        h-g=\lceil\theta(n-1)-\log y-b-\epsilon_y\rceil.
$$
Their signed sum is exactly $B_y(b+\epsilon_y)$. Also
$B_y(b+\theta)-B_y(b)=c\lambda_y$ by moving the sampled
shortcut index one row back and telescoping at both ends.
Integrating gives $A_y(b+s)-A_y(b)=c\lambda_y s/\theta$
for every real $s$.

Apply this to every odd parent of $w$. The remaining starts
are $2^h w$ for $h\ge0$. The tower contributes $1/w$ at odd
depth zero and subtracts $2^{-h}/w$ at each sampled nonnegative
shortcut depth. Across a cell of length $\theta$ the intervals
swept by $\theta n-\log w-b$ tile the line. Each $h$ has total
length one. This gives the last term $-\nu/w$ in (2). The
tower has density zero, so $\lambda_w=\sum_{Sv=w}\lambda_v$
by the parent union bound.

We need the error in (5) only on the new parents. For a unit
target $v$, meaning $3\nmid v$, we claim
$$
                 \sum_{z\in E_v}1/z\ll\lambda_v.
$$
Unit cuts follow from Section 1. A nonunit cut $z$ must have
first gap one, since a gap at least two violates the tilt by
$3+1/z\le10/3<2^{2(1-1/128)}$. Take $u=Tz$, an odd unit, and
let $z'$ be its first tilted minimum through $v$. This is a
unit cut of $E_v$. The prefix from $u$ to $z'$ is strict. If it
has duration $h$ and $j$ odd departures, then
$$
 u\le2z\le2^{1+(h+1)/128}z',\qquad
 u/z'\gg2^{h-\theta j}
$$
by the tilt at $z$ and L13889. Thus $h\le128\theta j/127+O(1)$.

For fixed $z'$ the sum of $z'/u$ over such prefixes is bounded.
Indeed sum the convolution expression for $K_j$ in Section 1
over these durations. The terms with $i>j/10$ cost
$O((1+j)^{-8})$ by the bound on $\|E_i\|_1$ there. In the
other terms the sum of at least $.9j$ independent gaps of mean
two is at most $128\theta j/127+O(1)$, exponentially unlikely
by the negative exponential moment since $128\theta/127<1.8$.
This is summable in $j$. Use injectivity of $z\mapsto u$ and
$1/z\le2/u$ to prove the claim.

For a nonunit parent $v$ the only cut is $v$. The parent formula
gives $\sum_{Sv=w}1/v\ll1/w$. Also $w$ is a unit, so among gaps
$1\le g\le6$ exactly two give unit parents, by the residues
$2^g w\equiv4,7\bmod9$. At least one differs from $y$ and
contributes $\gg1/w$ from its own cut. Hence
$r=\lambda_w-\lambda_y\gg1/w$. All errors on the other parents
and the tower are $O(r)$.

For each new unit cut $\mu_z\asymp1/z$. In (5) the bounded
shifts $\epsilon_v$ and the replacement of $\log z$ by
$\log(1/\mu_z)$ cost only $O(r)$ in total. Thus
$$
 B_w(b)-B_y(b+\epsilon_y)
 =\frac c\theta\left(br+\sum_{z\in C_y}\mu_z\log(1/\mu_z)\right)
      +O(r),                                                   \tag{6}
$$
where $C_y$ comprises the unit cuts of all parents other than
$y$. The same formula holds for $A$ by integrating. With
$p_z=\mu_z/r$, Jensen's inequality and the octave bound give
$$
 0\le\sum p_z\log(1/p_z)
   \le50\log\sum p_z^{.98}\le49\log(1/r)+O(1).
$$
This proves (3) and the asserted strict increase.

## 4. First visits to a list of odd sites

Choose one odd $x$ per escaping component and put $y_i=S^i x$.
Let $U_{x,i}(h)$ be the sum of $1/n$ over positive integers $n$
whose first visit to $y_0,y_1,\ldots$ is at $y_i$ at shortcut time
$h$. Use zero at negative times and put $\Delta f(h)=f(h)-f(h-1)$.
For $a=.90679804$ and $a<p<1$ we prove, uniformly in the choices,
$$
             \sum_x\sum_{i,h\ge0}|\Delta U_{x,i}(h)|^p\ll_p1.
$$

Let $\mathcal R$ be the union of the full shortcut paths from the
chosen starts. Every $T^j$ is injective there by disjointness and
nonrepetition. Thus for each $\epsilon>0$,
$$
         \#(\mathcal R\cap[1,W])\ll_\epsilon W^{a+\epsilon}.
$$
Indeed L13886, proof (E), bounds the number of distinct images of
$[1,2^m]$ at time $Km$ by $2^{(a+\epsilon)m}$ for some fixed $K$
and all large $m$, taking zero corrections. Use $m=\lceil\log W\rceil$.

For $i=0$ take $u=y_0$ and $g=0$. For $i>0$ set aside the starts
$2^h y_i$. Every other visitor at $i>0$ has a last odd departure from
$u\ne y_{i-1}$ with $Su=y_i$ and gap $g=\nu_2(3u+1)$. Conversely
every start visiting such a parent qualifies. An earlier visit to
the list would force either $u=y_{i-1}$ or a repeated site.

Fix $0<\sigma\le1/128$ to be chosen in terms of $p$. Cut each
remaining path at the first minimum of $2^{\sigma j}T^j n$ through
$u$ inclusive. The cut site $z$ is odd since a halving decreases
the tilted value. Write $t$ for its duration to $u$ and $d=t+g$.
Then $T^j z\ge2^{-\sigma j}z$ through $t$. Each $z$ determines
its label $(x,i,d)$ by its own first visit to the odd list.
Every strict arrival at $z$ extends to a visitor with this cut,
by the suffix inequality and the parent description. Let $Z_{x,i,d}$
be the disjoint sets of cuts. We show
$$
          \sum_{x,i,d}\left(\sum_{z\in Z_{x,i,d}}1/z\right)^p
                     \ll_p1.
$$

For integers $b\ge0$ put $V=2^b$. The octave $[V,2V)$ contains
$O(V^{1-\kappa})$ cuts with $\kappa=.0002$. Put
$l=\lfloor b/100\rfloor$. If $t\ge l$, all sites through $l$
exceed 16 for large $b$. With $k$ odd
departures in these steps, $(49/16)^k\ge2^{(1-1/128)l}$ by the
tilt, hence $k\ge.6l$. Adding $2^j$ preserves the first $j$
parities and flips the next since the numerator of the slope is
odd. Thus each length $l$ word occurs $2^{b-l}$ times in the
octave. The binomial tail bound with binary entropy $H_2(.6)<.98$
gives at most $2^{b-.02l}$ starts.
If $t<l$, then $u\le2^{l+1}V$ and $y_i\le2u$. Each possible
$y_i$ has $O(1+b)$ parents in range by $3u+1=2^g y_i$ for $i>0$.
Including $i=0$, the ray count at exponent $.97$ and inversion
of all words of length below $l$ cost
$O((1+b)2^l(2^{l+2}V)^{.97})=O((1+b)V^{.9897})$.

Put $D=p-a$, $w=.001$. Partition $[0,1]$ into finitely many
intervals $[q,v)$, closing the last at one. Take $[0,w)$ first
and all later widths at most $\delta$, with
$$
 a(1-p)\delta<Dw/4,\qquad (1-a)\delta<D/4,\qquad
 0<\epsilon<\min(Dw/4,D/4,.00002).
$$
Choose $A\ge1$ at least the constants of L13886 (D) for all
positive left endpoints $q$ and this $\epsilon$. Write $v_*$
for the largest right endpoint below one. Take $3A\sigma<1-v_*$
and $H=\lceil A\log(2V)\rceil$. Group cuts for $b\ge1$ by the
interval containing
$$
                \frac{\log\min_{0\le j\le H}T^j z}{\log z}.
$$
For $q>0$ their number $M$ in the interval is
$O_p(V^{1-(1-a)q+\epsilon})$ by (D) with zero corrections,
since the orbit stays at least $z^q$ through $\lceil A\log z\rceil$.

For $v<1$ a minimizing date $j$ must exceed $t$. Indeed
$H\le3A\log z$, so through $\min(t,H)$ the tilt keeps the
orbit above $z^v$. Hence $u\le2^H z$ and $g\le\log(3u+1)$,
so $d=O_p(1+b)$.
If $j<d$, then $T^jz=2^{d-j}y_i$, so $y_i<(2V)^v$ and each
choice of this site fixes $x,i$. If $j\ge d$, the minimum
is a site of $\mathcal R$ below $(2V)^v$. It fixes the ray and leaves
at most $H+1$ choices for $y_i$ among itself and the preceding
$H$ sites. Thus the number $B$ of labels is
$O_p((1+b)^2 V^{av+\epsilon})$ by the ray count.

By subadditivity split the desired sum over octaves and intervals.
Concavity bounds each part by $V^{-p}M^pB^{1-p}$. Apart from
powers of $1+b$, the exponent of $V$ on the first interval is at
most $-p\kappa+(1-p)(aw+\epsilon)<0$. On interior intervals it is
at most $-Dq+a(1-p)(v-q)+\epsilon<-Dw/2$. On the last interval
use $B\le M$, giving at most $-D+(1-a)\delta+\epsilon<-D/2$.
All three exponents are negative, so the octave sum converges
even with the polynomial factors. Each bounded cut has one label.

Finally use the strict duration rows $G_{z,h}$ with weights $z/n$,
including initial halvings. The contribution to $U_{x,i}(h)$ at
one label is $\sum_{z\in Z_{x,i,d}}G_{z,h-d}/z$.
The octave count gives $\sum_z1/z\ll1$ and the strict duration
bound gives $\sum_l|\Delta G_{z,l}|\ll_\sigma1$, so the jumps
sum absolutely. For $h\ge d$ the absolute jump of this group is
$$
 \left|\sum_{z\in Z_{x,i,d}}\Delta G_{z,h-d}/z\right|
          \ll_\sigma (1+h-d)^{-8}\sum_{z\in Z_{x,i,d}}1/z
$$
and it vanishes earlier. Apply $p$-power subadditivity across
$d$ after grouping, then sum over $h$ using $8p>1$ and the
bound on the labels. The starts set aside at $i>0$ give absolute
jumps $2^{-h}/y_i$ for $h\ge0$. Their $p$ powers sum by the
ray count with $\epsilon<p-a$. This proves the claim.

## 5. One offset for all the lists

Fix an escaping $x$ and write $B_i=B_{y_i}$,
$r_i=\lambda_{y_{i+1}}-\lambda_{y_i}$. By L13778 the distribution
of the first global tilted minimum at tilt $1/128$ tends in total
variation to a probability law. The component is invariant, so
its density $\rho_x$ is the mass of its minima. Each such minimum
eventually visits the list and every start with that minimum does
too. Taking finite sets of minima of mass tending to $\rho_x$
shows $\lambda_{y_i}\uparrow\rho_x$. Thus
$$
 R(I)=\sum_{i\ge I} r_i,\qquad
 0<\eta_I=\sum_{i\ge I}\epsilon_{y_i}\ll R(I)
$$
by $r_i\gg1/y_{i+1}$ and $y_{i+1}\le2y_i$.

### A common measure for changes in the offset

Put $W_i(t)=B_i(t+\eta_i)$ and $W_{-1}=0$.
In $W_i-W_{i-1}$ the old visitors cancel exactly, since
$\eta_{i-1}=\eta_i+\epsilon_{y_{i-1}}$ for $i>0$. Thus the
shortcut rows are $U_{x,i}(h)$ with a minus sign, sampled at
$h=\lceil\theta n-\log y_i-t-\eta_i\rceil$. The odd rows are
independent of $t$. Keep both rows paired before summation.

As $t$ increases the jump of this difference at
$$
                t=\theta n-\log y_i-\eta_i-h+1
$$
is $\Delta U_{x,i}(h)$, including the value on the right.
There is one such point per half-open cell of length $\theta$
for each $h$. Subtracting at two offsets and telescoping the
integer thresholds gives exactly the sum of the intervening
jumps. Indeed the jumps are absolutely summable on bounded
intervals by Section 4. Put an atom of size $|\Delta U_{x,i}(h)|$
at each displayed point and add over $i$. This gives a locally
finite measure $\xi$ with finite sum of $p$ powers of atom
masses per cell for any $a<p<1$. It bounds the variation of
every $W_i$.

The old displacement $B_i(b+\epsilon_{y_i})-B_i(b)$ is
$W_i(b-\eta_{i+1})-W_i(b-\eta_i)$. The half-open intervals
$(b-\eta_i,b-\eta_{i+1}]$ for $i\ge I$ are disjoint and fill
$(b-\eta_I,b)$. Thus
$$
 \sum_{i\ge I}|B_i(b+\epsilon_{y_i})-B_i(b)|
                    \le\xi((b-\eta_I,b)).
$$
The right side tends to zero for every $b$, even at an atom.

Off a set of Hausdorff dimension at most $a$ we have
$\xi((b-t,b))=o(t)$ as $t\downarrow0$. Indeed on a compact
interval enlarged by one at both ends the sum of $p$ powers
of masses of half-open dyadic cells of length $l=2^{-k}$ is
bounded by the atom sum. At most $O_{p,\delta}(l^{-p})$ cells
have mass greater than $\delta l$. If $l/2<t\le l$ and the
interval has mass greater than $4\delta t$, one of the at most
two cells meeting it has mass greater than $\delta l$.
Enlarge those cells by $l$ on each side to cover $b$. Summing
the powers of their diameters over all scales converges for
each exponent greater than $p$. Hence the set covered
infinitely often has dimension at most $p$. Take countably many
$\delta$ tending to zero and let $p$ decrease to $a$. Finally
take the countable union over bounded intervals and positive
odd escaping starts. This step uses no bound at $p=a$.

### Summing the new visitors

The limit of $U_{x,i+1}(h)$ as $h$ tends to infinity is $c r_i$
by Section 2 after removing the old shortcut row at its fixed
lag. Therefore $\sum_i r_i^p\ll_p1$ by Section 4. For any
fixed $b$ the new term in (6) is strictly positive eventually
and has size comparable to $r_i\log(1/r_i)$ since $r_i\to0$.
These sizes are summable. In fact for $q_i=r_i/R(I)$, $i\ge I$,
$$
 \sum q_i\log(1/q_i)
 \le(1-p)^{-1}\log\sum q_i^p
 \le\frac p{1-p}\log(1/R(I))+O_p(1).
$$
Thus $\sum_{i\ge I}r_i\log(1/r_i)$ lies between
$R(I)\log(1/R(I))$ and a constant times it for large $I$.

The old and new terms together give convergence at every $b$.
Equivalently the aligned $W_i$ converge locally uniformly by
the same summable bound for (6) on compact intervals. The
unaligned limit at $b$ is the left limit of the aligned function
there, since $\eta_i$ decreases strictly to zero.

Off the exceptional set the old absolute tail is $o(\eta_I)$,
so (6) gives
$$
 B_\infty(b)-B_I(b)
 =\frac c\theta\sum_{i\ge I}\sum_{z\in C_{y_i}}
       \mu_z\log(1/\mu_z)+O_b(R(I)).
$$
The main term is independent of $b$ and dominates $R(I)$
by a factor tending to infinity. This proves (4) and the
ratio limit. Since only old displacements can contribute
to late decreases, it also proves the bound on their sum.
