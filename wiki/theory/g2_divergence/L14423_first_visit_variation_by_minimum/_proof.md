---
name: theory/g2_divergence/L14423_first_visit_variation_by_minimum/_proof
desc: |
  Count tilted minima by rewinding short visits from a
  common image date. Update the ordinary minimum when
  subtracting the next visit. Parity words above a line
  give a sparse set with divergent variation.
tags: []
sources: []
created: 2026-12-23T03:04:27Z
updated: 2026-12-23T03:06:01Z
---

# theory/g2_divergence/L14423_first_visit_variation_by_minimum/_proof

***

Use the notation of the [statement](_index.md). The image
estimate of L14098 counts possible cuts. The strict arrival
estimates in L14003 and L14006 control the cost of each cut.
The last section constructs the example independently.

## 1. Counting possible cuts

Choose
$$
             \max(\alpha,1/2)<\xi<s'<s .
$$
By the definition of the image exponent in
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]],
there is a fixed positive integer $K$ such that for all large
integers $m$,
$$
             \#T^{Km}(\{1,\ldots,2^m\})\le 2^{\xi m}.
$$
Indeed choose a common schedule bound with limiting upper
exponent strictly below $\xi$ and use the zero schedule.
Now take $0<\tau\le1/128$ with $\xi+K\tau<s'$. We do not
need a single tilt for all choices of $s$.

For each positive $z$ write $[0,\ell_z]$ for the maximal
initial interval of integer dates on which
$$
                       2^{\tau i}T^i z\ge z.
$$
Allow $\ell_z=\infty$. Retain $z$ in a set $Z$ if it visits
$Y$ in this interval. We claim
$$
           \#\{z\in Z\mid 2^{m-1}\le z<2^m\}\ll 2^{s'm}.       \tag{4}
$$
For such $z$ let $t$ be the earlier of its first visit and
$Km$. If $t=Km$ the displayed image bound applies to $T^t z$.
If $t<Km$ then $T^t z\in Y$. For each image at $Km$ there
are at most $B(Km-t)$ choices of this target by (1). The
maximum of $B(j)$ over $0\le j\le Km$ is $2^{o(m)}$ since
$B$ is fixed and $K$ is constant.

Let $J_i$ count odd departures before date $i$ from $z$ and
put $L_i=3^{J_i}2^{-i}$. Through date $t$,
$T^i z\ge 2^{-K\tau m}z$. Thus
$$
 \begin{aligned}
 \frac{T^t z}{zL_t}
   &=\prod_{\substack{i<t\\ T^i z\ {\rm odd}}}
                       \left(1+\frac1{3T^i z}\right),\\
 0\le\frac{T^t z}{L_t}-z
   &\le z\left(\exp\left(\frac{Km\,2^{K\tau m}}{3z}\right)-1\right)
     \ll_K m2^{K\tau m}.
 \end{aligned}
$$
The exponential argument tends to zero since $K\tau<1$.
For fixed $t,J_t,T^t z$ this bounds the length of the
interval of possible starts. The two counters have $O_K(m^2)$
choices together. Hence the count is at most
$2^{(\xi+K\tau)m+o(m)}$, proving (4) with small $m$ absorbed
in the constant. In particular $\sum_{z\in Z}1/z$ is bounded
uniformly for the given envelope.

## 2. The strict arrival estimate

A strict arrival at $z$ has duration $h$ and start $x$ with
$$
 T^h x=z,\qquad T^i x>2^{\tau(h-i)}z\quad(0\le i<h).
$$
Let $G_z^{P,Q}(k)$ sum $z/x$ over strict arrivals of cost $k$,
including the empty path. Extend by zero for $k<0$. We use a
bounded number $\kappa_z$ independent of the costs such that
$$
 rG_z^{P,Q}(k)=\kappa_z[k\ge0]+e_z^{P,Q}(k),\qquad
 |e_z^{P,Q}(k)|\ll_{\tau,P,Q}(1+k)^{-8}\quad(k\ge0),           \tag{5}
$$
with $e_z^{P,Q}(k)=0$ for $k<0$. Brackets denote indicators.

Here are the inputs and the passage to (5). Before adjoining
initial halvings let $K_i(h)$ sum $z/x$ for strict arrivals
from odd starts with $i\ge1$ odd departures and duration $h$.
Set $K_0=\delta_0$ for the empty path for every $z$.
With $P_0(g)=2^{-g}$ for $g\ge1$ and zero otherwise put
$$
           E_0=K_0,\qquad E_i=K_i-K_{i-1}*P_0\quad(i\ge1),
$$
where convolution is in duration. The absolute tail in
[[theory/g2_divergence/L14003_odd_and_shortcut_counts/_proof|L14003, §1, Summation and density]]
is
$$
           \sum_{i\ge0,\ h\ge n}|E_i(h)|\ll_\tau(1+n)^{-8}
                 \qquad(n\ge0).                               \tag{6}
$$
That proof takes any fixed $0<\tau\le1/128$ at odd nonperiodic
terminals. The extension to all terminals in
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, §1]]
applies to the same tail. Indeed strictness precludes an earlier
visit to $z$, and at an even terminal the first inverse gap
$g$ ends at $z$ after a last odd departure from $(2^g z-1)/3$.
This is positive and odd whenever integral. All later inverse
gaps are full odd returns. The gap congruence is unchanged,
and the duration fixes the first gap after the others have
been recovered. Tilted height decreases on intervening
halvings. Thus the packing, product and duration estimates
in L14003 use the same inequalities for this whole range
of tilts. No identification with a density at a particular
tilt is needed.

Send $E_i(h)$ to the cost $Pi+Q(h-i)$ and sum to obtain
$A_z(k)$. Since $h\ge i$ on the support and the cost is at
most $\max(P,Q)h$, its absolute tail obeys (6) up to a
constant depending on the costs. Set
$\kappa_z=\sum_k A_z(k)=\sum_{i,h} E_i(h)$.
Each additional gap has generating function $u^P/(2-u^Q)$
in cost. Adjoining any number of initial halvings preserves
strictness and supplies the factor $(1-u^Q/2)^{-1}$.
For $0<u<1$, the geometric series for extra gaps converges
even at $P=0$. Expanding the recurrence for $K_i$ gives
$$
 \sum_{k\ge0} G_z^{P,Q}(k)u^k
 =\frac{2}{2-u^P-u^Q}\sum_{k\ge0}A_z(k)u^k .
$$
Absolute convergence follows from (6) and the two geometric
series. The rational factor minus $1/(r(1-u))$ has exponentially
decaying coefficients. Indeed its only possible pole on the
closed unit disk before subtraction is at one by coprimality,
and the derivative of $2-u^P-u^Q$ there is $-2r$. For
$(P,Q)=(0,1)$ the rational factor is exactly $2/(1-u)$.
The pole contributes the partial sums of $A_z$ after scaling
by $r$. Their differences from $\kappa_z$ are bounded by the
tail. In the remaining convolution split the index of $A_z$
at $k/2$, using exponential decay below the split and the
tail above it. This proves (5) uniformly in $z$.

## 3. Keeping the exact minimum at subtraction

For $z\in Z$ keep the first visit from $z$ to $Y$ with sign
$+1$. If $\ell_z$ is finite, also keep with sign $-1$ the
first visit strictly after $\ell_z$, if present. For each
kept term $(z,t,\varepsilon)$, with $t$ the visit date from
$z$, define
$$
      y_t(z)=T^t z,\qquad w_t(z)=\min_{0\le i\le t}T^i z,\qquad
      c_t(z)=PJ_t+Q(t-J_t).
$$
Then
$$
 C_{y,w}(k)=
 \sum_{\substack{(z,t,\varepsilon)\ {\rm kept}\\
                  y_t(z)=y,\ w_t(z)=w}}
         \frac{\varepsilon}{z}G_z^{P,Q}(k-c_t(z)).              \tag{7}
$$
For $F$ use $(P,Q)=(1,1)$ and $c_t(z)=t$.

To justify (7), first keep the total duration and odd count
separate. At any visit from $x$, cut at the earliest minimum
of $2^{\tau i}T^i x$ through that visit. The prefix is a strict
arrival at some $z$. The suffix is a visit from $z$ at a time
$t\le\ell_z$. Conversely every such pair gives that cut,
including ties after the cut. Every earlier prefix state
exceeds $z$, so the exact minimum is $w_t(z)$.

Subtract each visit at its next visit, if any, advancing both
counters and recomputing the site and minimum there. This
removes each nonfirst visit exactly once, even if the cut has
changed. For example, with $Y=\{1,2\}$ the subtraction from
the visit at 2 for $x=2$ has mark 1. For a fixed strict prefix
the visits within $[0,\ell_z]$ now cancel after the first one.
Only the last such visit, if there is one, can leave a negative
term beyond $\ell_z$. Its updated mark is again computed from
the suffix since that suffix includes $z$. This gives the two
signs and in both cases $w_t(z)\le z$.

At fixed duration and site only finitely many starts are
possible by inversion. After cancellation, at each cost the
absolute contributions of both signs sum to at most a constant
times $\sum_{z\in Z}1/z$ by (5). Thus summing the identity in
the two counters over all pairs giving the prescribed cost
is valid also when odd departures are free.

## 4. Differences and the change of clock

For each sign the $p$th powers of the first differences of
either translated row sum to $O(z^{-p})$ by (5). The step
has just one jump and $8p>1$. To compare clocks, put
$y=y_t(z)$ and $w=w_t(z)$. Replacing both scaled strict rows
by their steps in the last difference of (2) costs
$O(z^{-p})$ in summed $p$th powers of the errors. Indeed
each sampled index $k(n,y,w)$ occurs at most
$1+\lceil 1/a\rceil$ times since $a>0$.

Let
$$
 E=\sum_{\substack{0\le i<t\\ T^i z\ {\rm odd}}}
                     \log(1+1/(3T^i z)).
$$
The positive term has distinct sites before its visit. The
negative term has distinct sites from $\ell_z+1$ until just
before the visit, since a repeat would prevent a first visit
in that interval. If the tilt fails, its first failure is
before $(\log z)/\tau$ since all sites are at least one.
The uniform reciprocal sum on a distinct segment from
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, §3]]
therefore gives $0\le E\ll_\tau1+\log z$ for either sign.
Taking logarithms gives
$$
 \log(y/z)=\theta J_t-t+E,\qquad
 c_t(z)=at+b(\log(y/z)-E).
$$
The shortcut step starts at $n=t$. Since $c_t(z)$ is
integral, the sampled cost step satisfies
$$
 k(n,y,w)\ge c_t(z)
 \quad\Longleftrightarrow\quad
 n\ge t-\frac ba\big(\log(z/w)+E\big).
$$
Both steps have height $\varepsilon\kappa_z/z$. They disagree
on at most $O(1+\log z)$ dates since $1\le w\le z$.

Apply $|\sum_i u_i|^p\le\sum_i|u_i|^p$ to (7) and to the
errors and step differences. Only $z\ge D$ can contribute.
By (4) the total in (2) is at most a constant times
$$
 \sum_{\substack{z\in Z\\ z\ge D}}z^{-p}(1+\log z)
 \ll \sum_{\substack{m\ge1\\2^m>D}}(1+m)2^{(s'-p)m}
 \ll D^{s-p},
$$
where $s'<s$ absorbs the logarithm.

## 5. Sparse targets with large variation

For every positive multiple $m$ of three take all length $m$
parity words with $J_m=2m/3$ and $J_i\ge2i/3$ in every prefix.
There are at least $\binom m{2m/3}/m=2^{hm-o(m)}$ such words.
Indeed rotating after a minimum of $3J_i-2i$ gives the prefix
condition, and each word has at most $m$ rotations. The
exponent follows from the binomial coefficient with
$h=H_2(2/3)=\log 3-2/3$, where $H_2$ is binary entropy.

For each word take the unique start $x\in[2^m,3\cdot2^m)$
with this word and with $T^m x$ odd. To see uniqueness and
existence, the first $d$ parities specify one class modulo
$2^d$ by induction. The two lifts separated by $2^d$ have
images after $d$ steps differing by the odd number $3^{J_d}$.
The interval contains exactly one representative of each
class modulo $2^{m+1}$. Let $Y_m$ consist of the sites $T^m x$
so obtained and take $Y=\bigcup_m Y_m$. Every terminal is odd
and prime to three, since the last odd departure gives a unit
modulo three and halvings preserve that property.

For $L_i=3^{J_i}2^{-i}$ along each chosen path, we have
$L_i\ge2^{(\lambda-1)i}$ through $m$, with $\lambda>1$.
Dividing the additive half units by the successive multipliers
gives
$$
 0\le\frac{T^i x}{L_i}-x
   =\frac12\sum_{\substack{0\le j<i\\T^j x\ {\rm odd}}}
                 \frac1{L_{j+1}}
   \le\frac12\sum_{j\ge1}2^{-(\lambda-1)j}=O(1).               \tag{8}
$$
Thus $T^i x>x$ for $1\le i\le m$. Even if
the first visit to the union occurs earlier, its minimum is
exactly $x$.

At this scale an interval of $R\ge1$ consecutive integers
contains $O(R^h)$ chosen starts. For $R\le2^m$ take
$d=\lceil\log R\rceil$. The first $d$ parities distinguish
the starts there. Under independent bits of mean $2/3$, every
prefix with at least $2d/3$ ones has probability at least
$2^{-hd}$, giving the bound. For $R>2^m$ use this word count
at $d=m$ and one lift per word.

Since $L_m=2^{(\lambda-1)m}$, (8) puts $Y_m$ in
$[2^{\lambda m},4\cdot2^{\lambda m}]$ for large $m$. If an
interval $I$ of $V$ consecutive integers meets $Y_m$, the
corresponding starts lie in an interval of
$O(1+V2^{-(\lambda-1)m})$ integers. When $V<2^{\lambda m}$
this is $O(V^{1/\lambda})$, so the contribution is
$O(V^{h/\lambda})$. Only boundedly many such ranges can
meet $I$ since consecutive scales $2^{\lambda m}$ differ
by a factor of nine. For $2^{\lambda m}\le V$ sum the full
bounds $2^{hm}$ geometrically. This proves (3). For the
numerical comparisons $3^{12}>2^{19}$ and $3^{29}<2^{46}$
give $h>11/12>0.91$ and $h/\lambda=3/2-1/\theta<0.87$.

Fix the first hit site, its date $i\le m$ and its odd count
$J_i$. By (8) only $O(1)$ starts are possible. Thus at least
$2^{hm-o(m)}$ distinct first hit sites occur at this scale
after allowing the polynomially many pairs of counters. For
each such $y$, $U_y$ reaches at least $1/(3\cdot2^m)$. By
telescoping from zero and subadditivity,
$$
          \sum_{n\ge0}|\Delta U_y(n)|^p
          \ge \left(\sup_{n\ge0} U_y(n)\right)^p
          \qquad(0<p\le1).
$$
The full sum is therefore at least $2^{(h-p)m-o(m)}$ for
each $m$, and diverges for $p<h$. No disjointness between
the first hit sites at different scales is required.

Finally the chosen starts have distinct marks $w=x\ge2^m$.
Telescoping the individual rows at power one gives a total
of at least $2^{(h-1)m-o(m)}$ above this floor. Since
$h>0.906311$, this proves the claimed failure of the tail
bound.
