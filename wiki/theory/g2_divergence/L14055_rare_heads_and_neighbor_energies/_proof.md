---
name: theory/g2_divergence/L14055_rare_heads_and_neighbor_energies/_proof
desc: |
  Stop at a large count gap before marking the head.
  Compare the two clocks and difference the unscaled square.
tags: []
sources: []
created: 2026-12-17T12:34:15Z
updated: 2026-12-17T12:34:15Z
---

# theory/g2_divergence/L14055_rare_heads_and_neighbor_energies/_proof

[[theory/g2_divergence/L14055_rare_heads_and_neighbor_energies/_index|..]]

***

## Conditioning on a short binary prefix

Let $K_i(x)$ count the odd departures through $i$ steps, and
$p(x)$ denote the date of $P(x)$. Every head $z=P(z)$ is odd.
Call it fertile if $3\nmid z$. By
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
and [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
the law $\pi$ is supported on fertile heads with
$\pi(z)=2b_z/z\asymp 1/z$ there. We use the tail bound
$$
 \sum_{P(z)=z,\ z>Y}1/z\ll Y^{-1/25}.
$$
Indeed on octave $l$ a head satisfies
$T^l z\ge2^{127l/128}$, while $T^l z<3\cdot3^{K_l(z)}$
by the affine formula. The additive term is at most
$(3/2)^{K_l(z)}-1$ by deleting all halvings. Thus for large $l$
we need $K_l>5l/8$. The first $l$ bits are fair and independent
by parity lifting, so the fraction is at most $e^{-l/32}$.
Sum the geometric tail.

Fix a sufficiently small absolute $\epsilon>0$ and
$t=\lfloor\epsilon k\rfloor$. Condition $x$ in octave $k$ on a
nonzero class modulo $2^d$ for any $1\le d\le t$.
Strip $r<d$ initial halvings. They strictly decrease the tilted
value. The odd part is uniform on a class modulo $2^{d-r}$ on
octave $k-r$. For each fertile head $z\le 2^{k/2}$ the
conditional probability of $P(x)=z$ is
$(1+o(1))\pi(z)$ uniformly. Indeed a strict arrival at a head
is exactly the first tilted minimum there. Subtract L13814 (1)
at the two ends of the odd-part octave, with
$d-r-1\le \eta(k-r-\log_2 z)$ for its constant $\eta$.
Other small heads are impossible since an odd step and all
subsequent steps avoid multiples of three.

Use [[theory/models_computation/tao_power_rate/L13822_parities_at_first_entrance/_index|L13822]] (3)
with $X=2^{k-r+2}$ on the stripped class and restrict to
the octave at bounded relative cost. For $1\le B\le\sqrt{k-r}$
take $u=B\sqrt{k-r+2}$. Outside probability $O(e^{-cB^2})$,
$$
 p=p(x)\ge d,\qquad
 \log_2 P(x)+\max_{d\le i\le p}|K_i(x)-K_d(x)-(i-d)/2|
 \ll B\sqrt k .
$$
This also bounds $|\nu p-k-L(K_d(x)-d/2)|$ by $O(B\sqrt k)$.
Indeed the logarithmic product correction through $p$ is bounded
by the sum of $1/(3T^ix\ln 2)$ over $i<p$, and
$T^ix>2^{(p-i)/128}P(x)$. Taking $B$ a sufficiently small
fixed multiple of $\sqrt k$ bounds the probability of a head
above $2^{k/2}$ by $O(e^{-c'k})$. Thus on every such class
the conditional mean of the mark is
$(1+o(1))\mu+O(e^{-c''k})$ with uniform constants.

Let $\sigma$ be the first equal state with equal count for
$n,n+1$. The event $\sigma>i$ is measurable modulo $2^i$,
since translating the inputs by $2^i$ translates the endpoints
by the same amount when counts agree. By
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744]] (b1)
its probability is $O(1/\sqrt{i+1})$ for $i\le k$.
Apply the conditional mean estimate with $d=t$ on $\sigma>t$,
paying $2^{-t}$ for the zero class. Since $I_k=1$ implies
$\sigma>k$, we obtain the upper bound of (1) with an additional
$O(e^{-c_0 k})$ valid even without a mass restriction.
Take $\kappa<c_0$ sufficiently small to absorb this error and
to ensure the conditional lower bound $\mu/2$ on nonzero classes.

## Reaching a gap before a return

Given a prefix with absolute count gap one, let $s$ more bits
be available. For integral $\sqrt s\le H\le s/128$ the chance of
reaching $H$ before zero within these bits is at least
$$
 2^{-a}/R,\qquad R=\lfloor s/(128H)\rfloor,\quad
 a=\lceil H/R\rceil\le1+256H^2/s .
$$
For this estimate one can extend the fair bits independently.
Until zero the embedded moves are symmetric. By the holding
estimate in [[theory/models_computation/tao_power_rate/L13875_ordered_pair_comparison/_proof|L13875]],
at any entry to gap $l>0$ the probability of at least $b$
further holds is at most $\min(1,2^{v_2(3^l-1)-b})$.
The expected bits through the next move are at most
$2+v_2(3^l-1)\le4+v_2(l)$, and a fresh bit decides its sign.

First reach $R$ before zero, then successively reach $jR$
before $(j-2)R$ from $(j-1)R$, through $j=a$. Success has
probability $R^{-1}2^{1-a}$. In a stage of width $N$ starting
$i$ above its lower boundary, the expected number of visits
to each interior level is at most $2i$, by stopping the
position capped at that level, with drift $-1/2$ there.
Divide the resulting expected bit cost by the upper exit
probability $i/N$ to bound its conditional cost. Later successes
have constant probability given any successful exit history.
Each interior level is used in at most two stages and $N\le2R$.
Thus conditional on success the expected total cost is at most
$$
 8R\sum_{l\le aR}(4+v_2(l))\le40R(H+R)<s/2.
$$
Markov's inequality proves the claim.

For odd starts use the first bit, and for even starts prescribe
$n\equiv2\bmod4$ with initial words $01,11$. Each gives gap
one and a nonzero class. Take $s=t-2$ and
$H=\lceil\sqrt{2k\ln(8/\mu)}\rceil$. Reducing $\kappa$ if
necessary ensures the indicated range for large $k$.
Let $G$ denote success at the first visit to $H$ before zero
within those $s$ bits, including the initial restriction. It has probability
at least $2^{-a}/(4R)$. It is a union of nonzero classes modulo
$2^t$, so its marked mass is at least $\mu\Pr_k(G)/2$.

At step $k$, for either input of count $j$ the endpoint lies
in $[3^j,3\cdot3^j)$ by the same affine estimate, also for
$n+1=2^{k+1}$. Hence agreement requires equal counts.
The signed count gap is a martingale through $k$ with increments
bounded by one, since the next parity of either input is fair
given the lower bits. Condition only at the first successful
stop, orienting the gap positively there. The probability of
ending at zero is at most $e^{-H^2/(2k)}\le\mu/8$.
Subtract this loss using $f\le1$. Since $1/R\ge128H/s$ and
$a\ll_\epsilon\ln(8/\mu)$, this proves (1).

## Rates for late hits

Write $F(y)=\pi(\tau>y)$. We have
$$
 U_k(b)\ll F(c_2 k)+e^{-c_3 k},\qquad
 U_k(b)\gg F(5k)^C\quad\text{if }F(5k)\ge e^{-\kappa k}.
$$
For the lower bound use (1) and $\tau(n)=p(n)+\tau(P(n))$,
since a hit at one prevents any later tilted minimum.
For the upper bound $1/\nu<5$, so choose $c_2>0$ small.
The probability of $p(n)>(5-c_2)k$ is exponentially small.
Indeed use the conditional clock bound at $d=t$ with $B$ a
small multiple of $\sqrt k$, decrease $\epsilon$ in advance
so $L t/2$ fits within the margin, and discard the zero class.
Apply the upper estimate before imposing the mass restriction.

Every start $x$ reaches a fertile head $z\le 2x$ within
$O(\ln(2x))$ steps. Strip initial halvings and if the odd part
is a multiple of three take one odd step. Use the first tilted
minimum from there, with date at most $128\log_2(2x)$.
Thus $\pi(z)\gg 1/x$. A fixed miss gives a positive tail at all
dates, and under convergence $F(y)\to0$. A power or stretched
exponential saving for $U_k$ at all large dates gives the
corresponding saving for $F$ by the lower estimate, including
masses below cutoff. Taking the tail smaller than the mass of
$z$ gives the individual bounds in (2). Conversely those bounds
and the reciprocal head tail give the stated savings for $F$
and hence for $U_k$.

## Stopped squares

Write $K_i(x)$ for the odd count through $i$ steps and $\sigma$ for the first
date of equal states and equal counts on the two paths. On octave $k$
both hitting times are at least $k$, so octaves $k\ge h$ contribute
zero to $E_h$. For $k<h$ put $y=T^kn$, $y'=T^k(n+1)$ and $m=h-k$.
For $u\ge1$ put
$a_m(u)=\min(m,\tau(u))$ and $b_m(u)=\min(m,\nu^{-1}\log_2 u)$. Then
$$
 |a_m(u)-b_m(u)|\le |V_m(u)|.
$$
Indeed on a hit by $m$ this follows by truncation. Otherwise use
$\log_2 T^m u\ge0$. Equal endpoints contribute zero. Since $1/n\le2^{-k}$,
$$
 E_h\ll J_h+h^{-2}\sum_{k<h}\mathbb E_k
                 |\log_2 y-\log_2 y'|^2 .
$$
For either input $x=n,n+1$ and $i\le k$,
$$
 \log_2 T^ix=\log_2 x-i+LK_i(x)+O(1).
$$
The product correction is bounded since $T^jx\ge2^{k-j}$ for $j<k$.
The signed count gap is a martingale with increments bounded by one
through $k$ and vanishes after fusion. Its second moment at $k$ is at
most $\mathbb E_k(k\wedge\sigma)\ll\sqrt{k+1}$. This gives the upper
bound for $E_h$ in (3).

Let $p$ be the first tilted minimum date of $n$ and $z=P(n)$. The same
logarithmic expansion holds through $p$ since $T^jn>2^{(p-j)/128}z$
for $j<p$. For $t=\lfloor\epsilon k\rfloor$ as in the conditional
clock estimate, put
$$
 Q=|\nu p-k-L(K_t(n)-t/2)|+\log_2 z+
    \max_{t\le i\le p}|K_i(n)-K_t(n)-(i-t)/2|,
$$
with empty maximum zero. On each nonzero class modulo $2^t$,
the conditional second moment of $Q$ is $O(k+1)$. Indeed use the
expansion at $p$ and integrate the tail at $B\sqrt k$ against
$2Bk\,dB$. After stripping $r<t$ halvings the last exceptional set
at $B=\sqrt{k-r}$ costs $O((k+1)^2e^{-c(k-r)})$, using $p\le128(k+1)$.
The event $\sigma>t$ is fixed by the class, contains $I_k=1$ and has
probability $O((k+1)^{-1/2})$. The zero class costs
$O((k+1)^2 2^{-t})$. Also, for $s=t,k$,
$$
 \mathbb E_k I_k |K_s(n)-s/2|^2
 \le \mathbb E_k|K_{s\wedge\sigma}(n)-(s\wedge\sigma)/2|^2
 =\tfrac14\mathbb E_k(s\wedge\sigma)\ll\sqrt{k+1}
$$
by fairness of each next parity through $k$. In particular
$\mathbb E_k I_k Q^2\ll\sqrt{k+1}$.

Set $R=\lfloor(h-k/\nu)_+\rfloor$ and $d=\min(R,\tau(z))$. Since
$p\le\tau(n)$ and $k\le\tau(n)$, additivity up to stopping gives
$$
 V_m(y)-V_R(z)=V_{\min(h,p)}(n)-V_k(n)+V_{(h-p)_+}(z)-V_R(z).
$$
The expansions give $V_i(n)=(L/\nu)(K_i(n)-i/2)+O(1)$ through
$\max(k,p)$. Thus the first two terms are bounded in absolute value by
a constant times
$1+Q+|K_t(n)-t/2|+|K_k(n)-k/2|$. When $p<t$ the
first term is $O(k+1)$ and $Q\ge k-t$.
The last difference costs $O(1+|p-k/\nu|)$ by bounded increments.
Consequently
$$
 \mathbb E_k I_k\big(|V_m(y)-V_R(z)|^2+\log_2^2 z\big)\ll\sqrt{k+1}.
$$
Bounded increments give $|V_R(z)|\ll d$, while $T^dz\ge1$ gives
$d\le V_R(z)+\nu^{-1}\log_2 z$.
Thus
$$
 \mathbb E_k I_k V_m(y)^2\ll\sqrt{k+1}+\mathbb E_k I_k d^2,\qquad
 \mathbb E_k B_b I_k d^2\ll\sqrt{k+1}+\mathbb E_k B_b I_k(V_m(y)_+)^2 .
$$
Moreover $\mathbb E_k I_k(V_m(y')^2-V_m(y)^2)=2^{-k}(1-1/\nu)^2$.
The indicator can be omitted in this difference and the sum telescopes
to the endpoints $1,2$ after $k$ steps.

Put $t_z=\min(h,\tau(z))$, $f(z)=(t_z/h)^2$ and $\mu_h=\pi(f)$.
Since $d\le t_z$, the upper bound on $J_h$ reduces to bounding
$\sum_{k<h}\mathbb E_k I_k f(P(n))$. For $k\ge C_0\ln(2h)$ apply (1)
to $\max(f,e^{-\kappa k})$ and sum over both parities. These octaves
cost $O(\sqrt h\,\mu_h+h^{-1/2})$ for large fixed $C_0$.

On smaller octaves use $2^{-k}\le2/n$. At each fixed date the sum of
$1/n$ over strict arrivals to $z$ is $O(1/z)$ by
[[theory/g2_divergence/L14021_first_crossing_curve/_proof|L14021, Section 2]].
The date is $O(\ln(2h))$ here. Hence heads prime to three cost
$O(\ln(2h)\mu_h)$ since $\pi(z)\asymp1/z$ on them.
For a head $z$ divisible by three the only arrivals are $2^jz$, with
total reciprocal mass $2/z$. Such a head is odd. Group these heads by
the first tilted minimum $v$ of $Tz$ and its date $j$ from $Tz$.
Then $3\nmid v$, $t_z\le1+j+t_v$ and $2z\ge Tz\ge2^{j/128}v$.
Write $m_{vj}$ for the sum of $1/z$ in a group. By injectivity on
odd inputs and the same strict arrival bound, $m_{vj}\ll1/v\ll\pi(v)$.
The reciprocal head tail gives $\sum_v m_{vj}\ll2^{-c'j}$ for some
$c'>0$. At fixed $j$, Cauchy-Schwarz gives
$\sum_v m_{vj}t_v\ll 2^{-c'j/2}h\sqrt{\mu_h}$. Hence
$$
 \sum_{3\mid z,\ P(z)=z}\frac{t_z^2}{h^2z}
 \le \frac1h\sum_{j,v}m_{vj}(1+j+t_v)
 \ll h^{-1}+\sqrt{\mu_h}\ll h^{-1/2}+\sqrt h\,\mu_h .
$$
This proves both upper bounds in (3).

On $h/40\le k\le h/20$ we have $R\ge h/2$ for large $h$, so $d\ge t_z/2$.
If $\mu_h\ge e^{-\kappa h/40}$, the lower bound in (1) and the
positive part estimate give
$$
 \sqrt h\,\mu_h^C\ll J_h^+(b)+h^{-1/2}.
$$
For smaller $\mu_h$ the same inequality is immediate. Since
$J_h^+(b)\le J_h$, either power saving in (4) implies
$\pi(\tau\ge h)\le\mu_h\ll h^{-\min(\eta,1)/C}$. As in (2), every
input $x$ reaches a head of mass $\gg1/x$ in $O(\log(2x))$ steps,
giving the individual polynomial bound. Conversely such a bound and
the head tail give $\mathbb E_\pi\tau^q<\infty$ for some $0<q<2$.
Then $\mu_h\ll h^{-q}$ and (3) gives both savings. Under convergence
$\mu_h\to0$ by dominated convergence. A miss gives a head of positive
mass with infinite hitting time, so both energies in (4) have order
$\sqrt h$.

For the single octave use $f_R(z)=\min(1,\tau(z)/R)^2$.
The upper bound on $V_m(y)^2$ and (1) give
$$
 \frac{\sqrt k}{R^2}S_{h,k}(b)
 \ll k/R^2+\pi(f_R)+e^{-\kappa k}.
$$
If a miss exists, $\pi(f_R)$ stays bounded below. The positive
part inequality and (1) give
$1\ll k/R^2+\sqrt k\, S_{h,k}(b)/R^2$ on each parity.
If every start hits, $\pi(f_R)\to0$ as $R\to\infty$.
This proves the stated separation.

## A floor for the spatial energy

Fix $h/40\le k\le h/20$. Write $K_i(x)$ for the odd count in the first $i$ steps and $p(x)$ for the date of $P(x)$. For odd $n$ restrict to $n\equiv3\bmod8$, and for even $n$ to $n\equiv2\bmod4$. The respective pairs of initial parity words for $n,n+1$ are $(110,001)$ and $(01,11)$. In each case the absolute count gap ends at one without returning to zero.

Take $t=\lfloor\epsilon k\rfloor$ with $\epsilon<1/8$ small enough for the conditional clock and head estimates. For fixed $A\ge1$ stop when the absolute gap first reaches $H=\lceil A\sqrt k\rceil$ before zero and by date $t$. The positive gap estimate with $t-3$ or $t-2$ fresh bits gives probability $\gg_{A,\epsilon} k^{-1/2}$ including the initial restriction. Indeed the available time is comparable to $k$ and $H^2/k$ stays bounded.

Each successful stopped prefix of length $d$ specifies a full class modulo $2^d$. These classes are disjoint. Both inputs lie in nonzero classes in the same octave by the initial restriction. Write $x_-,x_+$ for the inputs of smaller and larger count at $d$, determined in order by the prefix.

Condition on this prefix. For each $x=n,n+1$ the conditional clock estimate gives
$$
 \left|\nu p(x)-k-L(K_d(x)-d/2)\right|\le M\sqrt k
$$
except with probability at most $\pi(1)/8$, for a fixed sufficiently large $M$. The conditional head estimate gives $P(x_-)=1$ with probability at least $\pi(1)/2$ for large $k$. Choose $A$ with $LA>2M+\nu$. By a union bound, with conditional probability at least $\pi(1)/4$ we have
$$
 \tau(x_-)=p(x_-),\qquad
 \tau(x_+)\ge p(x_+)\ge p(x_-)+\sqrt k .
$$
Here a first visit to one cannot precede the first tilted minimum. Also
$$
 \nu p(x_-)\le (1+L\epsilon/2)k+M\sqrt k
$$
so $p(x_-)\le h-\sqrt k$ for large $h$ since $k\le h/20$. Truncating both times at $h$ therefore leaves a difference of at least $\sqrt k$, even if $x_+$ never hits.

As $1/n\ge2^{-k-1}$, this octave alone on the chosen parity contributes $\gg k^{-1/2}k/h^2$ to $E_h$. Summing over the indicated octaves gives the lower bound in (3) for each parity separately.

## The spatial difference

For $2^k\le n<2^{k+1}$ both hitting times are at least $k$ since
$T^i x\ge2^{-i}x$. Thus if $I_k=0$ the times agree, including
the case of a first hit at $k$. Write
$$
 e_{h,k}(x)=[\tau(x)<\infty]\min(h,|\tau(x)-k/\nu|),\qquad
 f_h(z)=[\tau(z)<\infty]\min(1,\tau(z)/h).
$$
By bounded convergence $\pi(f_h)\to0$ even if some starts miss.
For large $k$ apply the upper bound of (1) on both parities to
$\max(f_h,e^{-\kappa k})$. This gives
$$
 \mathbb E_k I_k f_h(P(n))
 \ll k^{-1/2}\big(\pi(f_h)+e^{-\kappa k}\big).
$$
For the first tilted minimum date $p=p(n)$ the clock estimate
used in (3) gives $\mathbb E_k I_k(p-k/\nu)^2\ll\sqrt k$.
Together with $\mathbb E_k I_k\ll k^{-1/2}$ this gives
$\mathbb E_k I_k|p-k/\nu|\ll1$ by Cauchy-Schwarz. On a hit,
$\tau(n)=p+\tau(P(n))$, so
$$
 \mathbb E_k I_k e_{h,k}(n)
 \ll 1+h k^{-1/2}\big(\pi(f_h)+e^{-\kappa k}\big).
$$
The two errors agree when $I_k=0$. Hence
$$
 \mathbb E_k I_k\big(e_{h,k}(n+1)-e_{h,k}(n)\big)
 =2^{-k}\big(e_{h,k}(2^{k+1})-e_{h,k}(2^k)\big).
$$
Using $1/n\le2^{-k}$ and paying $O(h)$ on the finitely many
small octaves, we obtain
$$
 \sum_{k\le h}\sum_{2^k\le n<2^{k+1}}
 \frac{I_k}{n}\big(e_{h,k}(n)+e_{h,k}(n+1)\big)
 \ll h+h^{3/2}\pi(f_h)=o(h^{3/2}).
$$

Put $Z_h=h^2E_h$. On a given edge order the two times as
$r\le s$ and write $d_h=\min(h,s)-\min(h,r)$. Exactly,
$$
 d_{h+1}^2-d_h^2=(2d_h+1)[r\le h<s].
$$
Only $k\le h$ can contribute, with $k=h$ allowed for a first
hit at the cutoff. Let $m=[r<\infty,\ s=\infty]$ and
$w=(h-k/\nu)_+$. Then
$$
 |d_h-mw|\le I_k\big(e_{h,k}(n)+e_{h,k}(n+1)\big).
$$
For two hits compare both truncated times to $\min(h,k/\nu)$.
For one hit compare $(h-r)_+$ to $w$. For two misses both
terms vanish. The square error is at most $2h$ times this bound.
For the first difference we also have
$$
 |d_{h+1}^2-d_h^2-2mw|\le 2|d_h-mw|+I_k
$$
since outside $r\le h<s$ the increment vanishes and at least one
of $d_h,mw$ is zero. Summing with reciprocal weights
costs $O(\sqrt h)$ for the last indicator, and likewise
$a_k\ll(1+k)^{-1/2}$. We conclude
$$
 E_h=\sum_k a_k(1-x_k)_+^2+o(\sqrt h),\qquad
 Z_{h+1}-Z_h=2h\sum_k a_k(1-x_k)_++o(h^{3/2}).
$$
Subtract $(2h+1)E_h$ from $Z_{h+1}-Z_h$ and
multiply by $\sqrt h/(h+1)^2$. Since $A(K)\ll\sqrt K$ for $K\ge1$,
the result is
$$
 \sqrt h(E_{h+1}-E_h)
 =\frac{2}{\sqrt h}\sum_k a_k x_k(1-x_k)_++o(1),
$$
proving (5).

If $A(K)/\sqrt K\to D$, partial summation gives for each of
$g(x)=(1-x)^2$ and $g(x)=2x(1-x)$ on $[0,1]$
$$
 \frac1{\sqrt h}\sum_{k<\nu h}a_k g(x_k)
 \longrightarrow \sqrt\nu\,D\int_0^1 g(x)\,d\sqrt x .
$$
The two integrals are $8/15$ and $4/15$, respectively. If only
$\liminf A(K)/\sqrt K>0$ is known, take a small fixed $\delta>0$.
The bound $A(\delta\nu h)\ll\sqrt{\delta\nu h}$ leaves mass
$\gg\sqrt h$ on $\delta\nu h\le k<\nu h/2$ for sufficiently
small $\delta$. The second kernel is bounded below there by a
positive constant. This proves eventual strict increase.

## The correction from unequal weights

Use the positive shortcut, first hitting time $\tau$ of one, $u_h(x)=\min(h,\tau(x))/h$ and integer $h\ge1$. Put
$$
\begin{aligned}
 E_h &= \sum_{n\ge1}\frac{(u_h(n)-u_h(n+1))^2}{n},\\
 M_h &= \sum_{n\ge1}\frac{(u_h(3n+2)-(u_h(n)+u_h(n+1))/2)^2}{n},\\
 R_h &= \sum_{n\ge1}\frac{(u_h(3n+2)-u_h(n+1))^2}{2n(2n+1)},\\
 \mathcal B_h &= M_h-\tfrac34 E_h+h^{-2}.
\end{aligned}
$$
The sums vanish termwise beyond $n=2^h$. The following identity and certificate are elementary. The limiting and upper rate estimates use the pair survival bound in L13744 (b1). No three-path merger hypothesis is needed.

### Split at the odd child

For $Z_h=h^2 E_h$ we have
$$
 Z_{h+1}=1+h^2(E_h/4+M_h-R_h),\qquad
 \mathcal B_h=R_h+(Z_{h+1}-Z_h)/h^2.                                  \tag{7}
$$
Indeed the edge from one to two contributes one before normalization. For the next two edges from $2n$ to $2n+2$ the three time values are one plus $h$ times the values of $u_h$ at $n,3n+2,n+1$. Replacing the second edge weight $1/(2n+1)$ by $1/(2n)$ overcounts by exactly its term in $h^2 R_h$. The two equal weights give the square at the midpoint plus one quarter of the parent edge square.

For ordered neighbor times $r_n\le s_n$,
$$
 Z_{h+1}-Z_h=\sum_{r_n\le h<s_n}\frac{2(h-r_n)+1}{n}\ge0 .
$$
Only octaves $k\le h$ contribute. On octave $k$, both starts need at least $k$ steps. Equal endpoints at $k$ imply equal times. Thus L13744 bounds the reciprocal mass in the last display by $O(\sqrt h)$ on summation over octaves. In particular
$$
 0\le \mathcal B_h-R_h\ll h^{-1/2}.
$$
This uses the exact first difference before normalization.

### A bound for every start from one date

Starting at $x$, iterate $u\mapsto\lceil u/2\rceil$ until one, in $l=\lceil\log_2 x\rceil$ steps. For $u=2n$ the value $u_h(u)$ is at most $u_h(n)+1/h$. For $u=2n+1>1$ it is at most
$$
  u_h(n+1)+1/h+|u_h(3n+2)-u_h(n+1)|.
$$
The odd edges are distinct. By Cauchy-Schwarz the squared sum of their absolute errors is at most $R_h\sum_{u\ {\rm odd}>1}u(u-1)$ along the chain. Put $\Phi(u)=4(u-1)^2/3+2(u-1)$. This is increasing on $u\ge1$ and $\Phi(u)-\Phi((u+1)/2)=u(u-1)$ for odd $u>1$. Thus the sum of the weights $u(u-1)$ over the odd steps is at most $\Phi(x)<4x^2/3$. Therefore
$$
 u_h(x)\le l/h+\sqrt{\Phi(x)R_h}\le l/h+\sqrt{\Phi(x)\mathcal B_h}.             \tag{8}
$$
For any positive integer $X$ the strict inequality
$$
 \lceil\log_2 X\rceil+h\sqrt{\Phi(X)\mathcal B_h}<h
$$
certifies that every start through $X$ hits by the floor of the left side. One can also substitute $R_h$ for $\mathcal B_h$. This certificate has no demonstrated computational advantage over direct iteration.

### The limiting obstruction

By dominated convergence
$$
 \lim_{h\to\infty}(M_h-3E_h/4)=
 \sum_{n\ge1}\frac{([\tau(2n+1)=\infty]-[\tau(2n+2)=\infty])^2}{2n(2n+1)}.
$$
The sum lies in $[0,1-\ln 2]$. A least miss $m$ is odd and $(m+1)/2<m$ hits one. Its edge contributes $1/(m(m-1))$. Thus an absolute upper bound $o(1)$ on the excess along any unbounded sequence of dates suffices for convergence. In fact sufficiency already follows from (8). Relative accuracy when $E_h$ is large would not give this bound.

A bound $\mathcal B_h\ll h^{-\delta}$ for all sufficiently large dates gives $\tau(x)\ll x^{2/\delta}$ by taking $h$ a large constant times $x^{2/\delta}$ in (8). Conversely if $\tau(x)\ll x^d$, enlarge $d$ to at least one. Split $R_h$ at $n=h^{1/d}$. The smaller terms cost $O(h^{-2}\sum_{n\le h^{1/d}} n^{2d-2})$ and the larger ones $O(h^{-1/d})$. Thus $\mathcal B_h\ll h^{-\min(1/d,1/2)}$ by (7) and L13744.
