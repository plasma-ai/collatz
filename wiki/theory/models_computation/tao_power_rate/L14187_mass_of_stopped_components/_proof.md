---
name: theory/models_computation/tao_power_rate/L14187_mass_of_stopped_components/_proof
desc: |
  Split at a minimum of the tilted multiplier. Count short
  suffixes by ternary residues and bound the remaining mass
  by parity words. Climbs before contact give distinct exits
  with enough strict arrivals to make the cutoff sharp.
tags: []
sources: []
created: 2026-12-22T21:29:43Z
updated: 2026-12-22T21:32:50Z
---

# theory/models_computation/tao_power_rate/L14187_mass_of_stopped_components/_proof

***

We prove [[theory/models_computation/tao_power_rate/L14187_mass_of_stopped_components/_index|L14187]].
The upper count uses two inverse word estimates from L13779.
For the lower count we combine L14059 with L13814. We then
use the invariant set law of L13778 to identify the limit.

Label a start in $[1,B]$ by its first site above $B$ if it
exits, and by its eventual cycle otherwise. The label is
constant along each retained edge. A site above $B$ has at
most one predecessor inside the interval, since the even
predecessor lies outside and the odd branch is injective.
Thus all paths with the same exit join at the last site
inside. Paths with the same cycle also belong to one weak
component. This proves the label description on the card.

## A bound on distinct paths

Write $x_i=T^i x$ and let $J_i$ count odd departures before
time $i$. Put $G_i=3^{J_i}2^{-i}$. Multiplication gives
$$
 x_i=xG_i\prod_{\substack{0\le l<i\\x_l\ {\rm odd}}}
                       (1+1/(3x_l)).
$$
On any segment of distinct sites this product is bounded
by an absolute constant $C_0$. We prove this while recording
the parity count used below.

As $y$ runs over $[2^d,2^{d+1})$, the first $d$ departure
bits run through all words once. Indeed adding $2^i$ preserves
the first $i$ bits and changes the next site by $3^{J_i}$,
so the two lifts of each class modulo $2^i$ give opposite
next bits. For $1/2<\beta<1$ at most $2^{dH_2(\beta)}$ words
have at least $\beta d$ ones. Under independent bits with
mean $\beta$ each such word has probability at least
$\beta^{\beta d}(1-\beta)^{(1-\beta)d}=2^{-dH_2(\beta)}$.

Take $\beta=3/5$. Among sites $y$ in this interval on the
segment, at most $d$ have fewer than $d$ steps left. The rest
have distinct images $T^d y$ on the segment. If there are
fewer than $\beta d$ odd departures in these steps, then
$$
 T^d y\le 3^{J_d(y)}(2^{-d}y+1)\le 3^{1+\beta d}.
$$
Indeed after dividing by $3^{J_d(y)}$ the addition at step $l$
contributes at most $2^{l-d}$, and these sum to less than one.
Thus the reciprocal sum on the segment is bounded by
$$
 \sum_{d\ge0}2^{-d}\big(d+2^{dH_2(3/5)}+3^{1+3d/5}\big)<\infty,
$$
since $H_2(3/5)<1$ and $3^3<2^5$. Taking logarithms bounds
the product.

## The minimizing time

Fix a sufficiently small positive rational $\sigma$ for each
estimate. Set aside any component with an internal cycle
containing an odd site $y$ with $1+1/(3y)\ge2^\sigma$.
There are $O_\sigma(1)$ such components and their minima
are bounded in terms of $\sigma$, since $y$ itself is bounded.

For each remaining start minimize the tilted multiplier
$F_i=2^{\sigma i}G_i$ from time zero through the first exit,
including the exit. If the path stays inside, take the minimum
over the whole future.
On every remaining internal cycle of length $l$ the ratio of
$F$ over one lap is
$$
  2^{\sigma l}\Big/\prod_{y\ {\rm odd\ on\ the\ cycle}}
                               (1+1/(3y))>1 .
$$
Thus the minimum occurs before the first repeat. An exiting
path has no repeat through the exit. Distinct times have
distinct $F_i$ by unique factorization after clearing the
denominator of $\sigma$. Write $h$ for the minimizing time
and $v=x_h$. If a step remains, $v$ is odd since a halving
decreases $F_i$.

Read a path backwards from a target $y$. Group $g_i-1$
doublings followed by one odd inverse into a step
$u\mapsto(2^{g_i}u-1)/3$ with integer $g_i\ge1$. For a word
of these gaps put
$$
 H_j=\sum_{i=1}^j g_i,\qquad w_j=3^j2^{-H_j},\qquad
 Y_j=\sum_{i=1}^j w_i/3,\qquad L_j=2^{\sigma H_j}w_j,
$$
with $H_0=Y_0=0$ and $w_0=L_0=1$. The recovered site after
$j$ gaps is $(y-Y_j)/w_j$ by substitution. Call the word
compatible with $y$ if $y\equiv Y_j\bmod 3^j$. The congruence
ensures integrality at each step by reduction modulo smaller
powers of three. An integral inverse of a positive integer
under a gap is positive and odd.

## Mass arriving at the minimum

Let $M(v)$ sum $1/x$ over the starts under consideration
with $x_h=v$. We claim
$$
 M(v)\ll_\sigma \frac{1+\ln^+(B/v)}{v},
 \qquad \ln^+ u=\max(0,\ln u).                                  \tag{3}
$$
Read the path backwards from $v$ to $x$. After $j$ gaps there
may remain $e$ doublings, corresponding to initial forward
halvings. We have $h=H_j+e$, $G_h=2^{-e}w_j$ and
$$
 L_i=F_h/F_{h-H_i}<1\qquad(1\le i\le j).
$$
The product bound and $F_h\le1$ give
$$
 \frac1x\le C_0\,2^{-e}w_j/v,\qquad v\le C_0 B2^{-\sigma h}.
$$
By [[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_proof|L13779 proof (2)]],
at each $j$ the sum of $w_j$ over compatible words with
$L_i<1$ for $1\le i\le j$ is $O_\sigma(1)$ uniformly in $v$.
This includes the empty word. Given $v$, the word and $e$
determine $x$. Sum $2^{-e}$ at cost two and use
$j\le h\ll_\sigma 1+\ln^+(B/v)$ to obtain (3).

## Exits after at most $k$ further odd departures

Put $k=\lceil\log_3(2B)\rceil$. At an exit $z=x_t$ let $s_z$
sum the weights $1/x$ of starts with $J_t-J_h\le k$. Reverse
the suffix from $z$ to $v$. A nonempty suffix starts forward
at an odd site, so its $j=J_t-J_h$ gaps cover it completely.
The minimizing time makes this word a record, meaning
$$
 L_j=F_t/F_h>F_t/F_{t-H_i}=L_i\qquad(0\le i<j).
$$
Include the empty suffix as a record of weight one. Let
$U_k(z)$ sum $w_j$ over all compatible records of $0\le j\le k$
gaps. This depends only on $z\bmod 3^k$. There are finitely
many such words since a nonempty record has
$(1-\sigma)H_j<j\log_2 3$.

Each actual suffix determines $v$. The product bound on it
gives $B/v<z/v\le C_0w_j$. By (3) the mass from this suffix
is at most a constant times $B^{-1}w_j(1+\ln^+(C_0w_j))$.
Sum over the suffixes and use $U_k(z)\ge\max(1,w_j)$ for
each to get
$$
             s_z\ll_\sigma B^{-1}U_k(z)\ln(2U_k(z)).             \tag{4}
$$

For ternary Haar probability $m$,
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_proof|L13779 proof (7)]]
gives $m\{U_k>L\}\ll_\sigma L^{-2}$ for $L\ge1$. It bounds
the positive sum over records of all lengths, which dominates
$U_k$. A supremum over individual depths alone would not give
this estimate. The choice of moment order eight in that proof
permits every sufficiently small fixed rational tilt.

The exits $B<z\le(3B+1)/2$ have distinct residues modulo $3^k$,
where $2B\le3^k<6B$. If $R\ge1$ and $s_z\ge R\ln(2R)/(2B)$,
then (4) forces $U_k(z)\gg_\sigma R$, since for $U_k(z)<R$
the logarithm in (4) is at most $\ln(2R)$. Summing over one
full period of residues yields
$$
 \#\{z\mid s_z\ge R\ln(2R)/(2B)\}\ll_\sigma B/R^2,\qquad
 \sum_z s_z\ll_\sigma 1 .                                       \tag{5}
$$
For the sum, the bound is a constant times
$(3^k/B)\int U_k\ln(2U_k)\,dm$. Since $U_k\ge1$,
$$
 \int U_k\ln(2U_k)\,dm
   =\ln 2+\int_1^\infty (1+\ln(2L))m\{U_k>L\}\,dL\ll_\sigma 1.
$$
Taking $R=Bt$ in (5) and using
$\ln(2Bt)\le2\ln B$ gives
$$
 \#\{z\mid s_z/\ln B\ge t\}\ll_\sigma (Bt^2)^{-1}
                \qquad(1/B\le t\le1).                           \tag{6}
$$

## All remaining starts

Assign $s_G=s_z$ to the component exiting at $z$ and $s_G=0$
to one with an internal cycle. Write $d'_G=w_G-s_G$. Set
$a=H_2((1-\sigma)\alpha)$, taking $\sigma$ small enough that
$(1-\sigma)\alpha>1/2$. For $a<b\le1$ and $K\ge1$ we claim
$$
 \sum_{\substack{G\in\mathcal G_B\\m_G>K}}
       (d'_G/\ln B)^b\ll_{\sigma,b} K^{a-b}.                     \tag{7}
$$

Outside the components set aside earlier, each start contributing
to $d'_G$ has $v$ inside the box. In $V=2^d\le v<2V$ there are
at most $V^a$ such sites. Indeed if at least $d$ steps remain,
then $F_{h+d}\ge F_h$, so at least $(1-\sigma)\alpha d$ of
the next $d$ departures are odd. If fewer steps remain, the
suffix to the exit already has more than $k\ge\alpha d$ odd
departures. Extend the parity word to $d$ bits by continuing
the full map. The parity count gives the assertion in both cases.

Each such $v$ fixes one component and $m_G\le v$. By (3) its
contribution divided by $\ln B$ is $O_\sigma(1/V)$. Subadditivity
of the $b$ power bounds the cost by $O_{\sigma,b}(V^{a-b})$
per interval. Sum over dyadic $V>K/2$. The components set aside
have bounded minima and bounded normalized masses and so satisfy
(7) as well.

As $\sigma\downarrow0$, $a\to1-\eta$. For the $r$ in (1),
$(1-2r)/(1-r)>1-\eta$, so we can choose $\sigma$ and $b$ with
$$
                    a<b<\frac{1-2r}{1-r}.
$$
Every $G\in\mathcal G_B$ has $m_G>1$. By (7) with $K=1$ the
number with $d'_G\ge R\ln(2R)/(2B)$ is at most
$$
 O_{\sigma,b}\left(\left(\frac{B\ln B}{R\ln(2R)}\right)^b\right)
                   =o(B/R^2)
$$
uniformly for $1\le R\le B^r$, since $b-1+r(2-b)<0$.
Together with (5) this proves the upper bound in (1).

## Many distinct exits of the required mass

Let $\tau(n)$ be the first date on the orbit of $n$ reached
at any nonnegative date by any smaller positive start. Put
$\tau(n)=\infty$ if there is no such contact. The elementary
range of
[[theory/g2_divergence/L14059_moving_heights_before_first_contact/_index|L14059 (1)]]
gives an absolute $c>0$ with
$$
 cX/L\le
 \#\{1\le n\le X\mid T^i n>Ln\text{ for some }0\le i<\tau(n)\}
 \le (1+o(1))X/L
$$
uniformly for $2\le L\le L_0(X)$ whenever
$L_0(X)=o(X^\eta(\ln X)^{3/2})$. Here we drop the later descent
condition in the lower bound and use the weak crossing for the
upper bound.

Fix $H>\max(1,4/c)$. For a sufficiently large fixed $C$ let
$$
                    X=B/(CR),\qquad L=HCR.
$$
Put $\rho=r/(1-r)<\eta$. For both $Y=X$ and $Y=X/H$ we have
$$
 Y\ge B^{1-r}/(HC),\qquad L\le HC B^r\le (HC)^{1+\rho}Y^\rho .
$$
Thus the elementary range applies uniformly to both counts.
Subtract the upper bound through $X/H$ from the lower bound through $X$.
At least $(c-2/H)X/L$ starts $X/H<n\le X$ remain for all
sufficiently large $B$.

Each reaches above $Ln>B$ before contact. No two have the same
first exit, since the smaller start would reach that exit and
give contact for the larger. Both $n$ and $u=Tn$ must be odd.
An even $n$ falls at once. An odd $n>1$ with even $u$ falls
below $n$ at time two without first exceeding $2n$. Either fall
gives contact with a smaller start. Hence $3\nmid u$ and
$u\le2X<B$.

Take $D=u(B/u)^{1/130}$. Consider the positive odd starts
$x\le D$ with $T^\ell x=u$ and
$T^i x>2^{(\ell-i)/128}u$ for $0\le i<\ell$, including $x=u$
at $\ell=0$. Every site through their arrival is at most
$$
              2^\ell D\le D(D/u)^{128}\le B ,
$$
since $T(y)\le2y$ and the strict condition at $i=0$ gives
$2^\ell\le(D/u)^{128}$, also true for $\ell=0$.
These starts belong to the same exit component as $n$.
By [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (2)]]
their reciprocal mass is at least
$$
               \frac{b_*\ln(B/u)/130-C_*}{u}
$$
for absolute $b_*>0,C_*>0$. This uses the uniform additive
error for all $D\ge u$, including bounded ratios $D/u$.
Choose $C$ with $b_*\ln(C/4)/130\ge C_*$ and $Cb_*/260\ge1$.
Since $B/u\ge CR/2$,
$$
 \frac{b_*\ln(B/u)/130-C_*}{u}
 \ge \frac{b_*\ln(2R)}{130u}
 \ge \frac{Cb_*}{260}\frac{R\ln(2R)}B
 \ge \frac{R\ln(2R)}B .
$$
Finally $X/L=B/(HC^2R^2)$, proving (1).

## The limiting sum

Fix $p$ as in (2) and choose $\sigma$ so that $a<p$. From
(5) and (7) with $b=1$,
$$
              \sum_{m_G>K}u_G\ll_p (\ln B)^{-1}+K^{a-1}.        \tag{8}
$$
Each full component $C$ is invariant since $x$ and $Tx$ belong
to the same component. By
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (b)]]
it has natural density $d_C$, so partial summation gives
$$
             \frac1{\ln B}\sum_{\substack{x\in C\\x\le B}}
                       \frac1x\longrightarrow d_C .
$$
For $C\in\mathcal C$ and fixed $K\ge\min C$, the sites of $C$
through $K$ lie together in the cut component containing $\min C$
for all large $B$, by finitely many connecting paths. All other
pieces of $C$ have minimum above $K$. By (8), taking $B$ to
infinity and then $K$ to infinity, the normalized mass of the
piece containing $\min C$ tends to $d_C$. The same connectivity
argument joins every site through $K$ in the full component of
$1$ to $1$ in the cut graph. Thus for fixed $K$ the pieces in
$\mathcal G_B$ with $m_G\le K$ eventually correspond exactly
to the $C\in\mathcal C$ with $\min C\le K$.

Since $s_G/\ln B\to0$ uniformly by (5), the limits for
$d'_G/\ln B$ on these pieces are also $d_C$. Apply (7) at
$b=p$, $K=1$ to any finite list of these pieces and then
exhaust $\mathcal C$ to get $\sum_C d_C^p<\infty$.

For $2/B\le t\le1$ we have the sharper bound
$$
       \sum_{\substack{m_G>K\\u_G\ge t}}u_G^p
              \ll_p K^{a-p}+B^{-1}t^{p-2}.                      \tag{9}
$$
Where $d'_G\ge s_G$, use $u_G\le2d'_G/\ln B$ and (7) at $b=p$.
Otherwise $s_G/\ln B\ge t/2$ and $u_G<2s_G/\ln B$. Group
$s_G/\ln B$ in bins $[v,2v)$ with $v=t/2,t,2t,\ldots$ up
to $v\le1$. These suffice since the omitted component contains
$1,2$, so $w_G\le1+\ln B-3/2<\ln B$. By (6) each bin costs
$O_p(B^{-1}v^{p-2})$. The geometric sum proves (9).

If $B^qt_B\to\infty$ then eventually $2/B\le t_B\le1$ and
$B^{-1}t_B^{p-2}=(B^qt_B)^{p-2}\to0$. At each fixed minimum
the truncated contribution converges to $d_C^p$, even when
$d_C=0$. Apply (9) and then send $K$ to infinity to obtain
the limit in (2).

## Necessity of the cutoff

We have $1-q=(1-p)/(2-p)<\eta/(1+\eta)$. Fix $r$ strictly
between these numbers, depending only on $p$. For any fixed
$A>0$ put $R=A B^{1-q}$. Eventually this lies in the range
of (1). There are $\gg_p A^{-2}B^{2q-1}$ exit components with
$$
 u_G\ge A B^{-q}\frac{\ln(2A)+(1-q)\ln B}{\ln B}
             \ge \tfrac12 A(1-q)B^{-q}.
$$
The implicit constant is independent of $A$. For fixed $K$,
removing the at most $K$ components with $m_G\le K$ leaves
at least half this count for all sufficiently large $B$.
The remaining contribution to the sum of powers is
$\gg_p A^{p-2}$ since $2q-1=pq>0$.

If $B^qt_B$ fails to tend to infinity, pass to a subsequence
where it is bounded above. Choose $A$ large enough to retain
all these exits there. Add the contributions from $m_G\le K$
and take the lower limit on this subsequence. Sending $K$ to
infinity gives a strict excess over $\sum_C d_C^p$. If
$B^qt_B\to0$, every fixed $A>0$ works on the full sequence.
Letting $A$ decrease to zero after taking the lower limit
proves divergence.
