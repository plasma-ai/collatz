---
name: theory/models_computation/tao_power_rate/L14083_hitting_times_from_the_third_endpoint_mass/_proof
desc: |
  Keep a single duration at a rare target and transfer its mass to the late date.
tags: []
sources: []
created: 2026-12-17T22:05:09Z
updated: 2026-12-17T22:05:09Z
---

# theory/models_computation/tao_power_rate/L14083_hitting_times_from_the_third_endpoint_mass/_proof

[[theory/models_computation/tao_power_rate/L14083_hitting_times_from_the_third_endpoint_mass/_index|..]]

***

Use the [[theory/models_computation/tao_power_rate/L14083_hitting_times_from_the_third_endpoint_mass/_index|notation of the statement]].
Write $\theta=\log_2 3$, $g=1-\theta/2$, $\sigma=1/128$.
A unit here means an integer prime to three.

## A duration in an odd progression

Take $B\to\infty$ real. Sample uniformly among odd integers
$x$ of any one class modulo $3^a$ in
$[2^B+D,2^{B+1}+D)$, where $0\le D=o(2^B)$ and
$a\le\epsilon_0 B$ for a sufficiently small absolute
$\epsilon_0$. Take an odd unit $z$ and
$S=B-\log_2 z\ge B/4$. A strict arrival at $z$ in $m$
steps means $T^m x=z$ and $T^i x>2^{\sigma(m-i)}z$
for each $0\le i<m$.

The probability at any given $m$ is $O(1/(z\sqrt B))$.
For $z$ above an absolute constant, any real
$m_0=S/g+O(\sqrt B)$ and either prescribed parity, there
is an integer $m=m_0+O(1)$ of that parity with probability
$\gg1/(z\sqrt B)$. The lower constant may depend on the
fixed clock tolerance.

Use Sections 1 to 4 of the
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|proof of L13814]].
In row $j$ of strict inverse words with $j$ odd departures
let $K_j$ give each start weight $z/x$ at
$$
 v=\log_2(x/z)=m-j\theta+\log_2 D_j ,
$$
where $D_j$ is the product in that proof. Uniformly
$1\ge D_j\gg1$ and $1-D_j\ll1/z$. Let $K_j^*$ restrict
to the prescribed trits and multiply the weights by $3^a$.
On the sample interval the normalized probability per
start is comparable to its new weight divided by $z$.

For $j<c_1 S$, with $c_1>0$ small, the mass in the interval
is exponentially small. Indeed $m\ge S$, and the unrestricted
gap weights give $O(3^a6^j(3/4)^S)$ by the geometric moment
at $4/3$ as in Section 5 there. Choose $c_1$ first and
then $\epsilon_0$. At a fixed $m$ only boundedly many rows
can contribute by the position formula.

Take $j\ge c_1 S$, and a fixed smooth compactly supported
test $\psi(v-S)$. Let $\lambda$ be the law of $G-\theta$
with $\Pr(G=i)=2^{-i}$ for $i\ge1$. Equation (7) there
with only the initial odd bit prescribed, both with and
without the trits, compares both rows to $K_{j-1}*\lambda$
with error $O_\psi(j^{-7})$. The trit condition holds since
$1+a$ is at most a sufficiently small multiple of $j-1$.
By (8) there, for $0\le l\le j/2$, on the same test
$$
 K_j^* = K_l*\lambda^{*(j-l)}
      +O_\psi\big((1+l)^{-5}j^{-1/2}+j^{-5}\big).                \tag{1}
$$
Indeed telescope the defects at rows $l<i\le j$.
After averaging the test against $j-i$ remaining steps,
its supremum and that of its derivative are
$O_\psi((1+j-i)^{-1/2})$, by the largest negative binomial
atom on a translated unit lattice. Multiply by $(1+i)^{-6}$
and sum on each side of $j/2$. With $l=0$ and a majorant
of $[0,2]$ this proves the upper bound.

For the lower bound use $0\le\psi\le1$ supported in $[1/4,3/4]$
and equal to one on $[1/3,2/3]$. Take $z$ sufficiently large
that $|\log_2 D_i|<1/50$ for every strict word. Choose $j$
within bounded distance of $(m_0-S)/\theta$ so that some
integer $m$ of the required parity satisfies
$$
                2/5\le m-j\theta-S\le3/5 .
$$
A fixed finite segment of the irrational rotation by $\theta$
modulo two meets any interval of this length, by compactness.
Then $j=S/(2-\theta)+O(\sqrt B)$ and $m=m_0+O(1)$.

For fixed large $l$ the mass of $K_l$ is uniformly bounded
below by the estimate after (8) in the same proof. At least
a fixed positive mass has gap total $H_l$ bounded in terms
of $l$, by the geometric tail. From every such prefix choose
remaining gap total $m-H_l$. It differs from $2(j-l)$ by
$O(\sqrt B)+O_l(1)$, so Stirling gives mass $\gg B^{-1/2}$
with constant independent of $l$ for large $B$ at fixed $l$.
The convolved position lies on the plateau of the test.
Fix $l$ large enough to absorb the first error in (1), then
increase $B$ to absorb the second. In the actual row the test
forces duration exactly $m$ by the bound on $\log_2 D_j$.
Its support lies inside the shifted sample for large $B$.
This proves the local estimates.

## Restarting the sample

First prescribe a word of length $d$ with $k$ ones, and
a class modulo $3^e$. Put $B=b-d+\theta k$. Parity lifting
specifies one class modulo $2^d$. Thus $T^d X$ is uniform
on one class modulo $3^{k+e}$ in
$[2^B+D,2^{B+1}+D)$, where $0\le D\le(3/2)^k-1$.
Indeed the input stride $2^d3^e$ gives output stride
$3^{k+e}$, and omitting even steps bounds the additive term.
In particular $D/2^B\le2^{d-b}$.

For the exact initial halving count $r$ after this restart,
each $0\le r\le B/4$ has probability comparable to $2^{-r}$
and larger values have exponentially small total probability
by counting the progression. After stripping $r$ the odd
sample has parameters $B'=B-r$, $D'=D/2^r$, $a=k+e$.
For $\epsilon$ small the local bounds apply for $z\le2^{B/2}$.

We may mix such words if some fixed positive fraction of the
probability has $k$ in a common interval of length $O(\sqrt b)$.
For the two descent conditions it suffices to check this at fixed
$d$. Since $3^d<2^b$, for $1\le i\le d$ a multiplier below
one forces strict descent at $i$. Indeed the loss is at least
$2^{b-i}$ and the additive term is below $(3/2)^i$.
A multiplier above one gives no descent. Equality is impossible.
Thus these conditions select whole words. All words have comparable
counts even with the trit restriction. At first descent at $d$,
$k=\lceil(d-1)/\theta\rceil$ if the event is possible, since
the last bit is zero. For no descent through $d\ge1$ at least
$\binom d{k_0}/d$ words qualify with $k_0=\lceil d/\theta\rceil$.
Rotate every such word at a minimum of its running ones count
minus elapsed length divided by $\theta$. Each image has at most
$d$ preimages. Above $k_0$ the binomial counts decrease at least
geometrically by the ratio bound $(d-k_0)/(k_0+1)\le\theta-1$.
Thus a positive fraction has $k=k_0+O(\ln(2+d))$. The empty
word requires no restriction.

## Lower bound from one surviving input

Use $r=0$ and the indicated fraction of words. There
$d+B/g$ is within $O(\sqrt b)$ of one common $L$.
For any sufficiently large odd unit $z\le2^{b/3}$ use the
local lower bound with requested duration
$L-(\log_2 z)/g-d$ and either parity. The actual absolute
arrival dates lie in a common interval of bounded length.
Pigeonholing gives one such date of mass $\gg1/(z\sqrt b)$.
All dates are before $5b$ since $1/g<5$ and $\epsilon$
is sufficiently small. With $z=(4^j-1)/3$ for a fixed
large $j$ prime to three, both parities give masses
$\gg1/\sqrt b$ at the two ordinary sites at $5b$.

If $x\le Y\le2^{b/4}$ has $\tau(x)>6b$, strip its initial
halvings and take one odd return. This gives an odd unit
$u\le2Y$ within $O(\log_2(2Y))$ steps, in fact within
$\log_2(4Y)$ since for $x=2^r w$ with $w$ odd,
$2^r(3w+1)\le4Y$. Enlarge it if needed to a sufficiently large
odd unit $z=(2^i u-1)/3\ll Y$ with bounded $i$, choosing
$i$ modulo six by the order of two modulo nine.
Then $z\le2^{b/3}$ for large $b$ and $\tau(z)>5b$.
The arrival at $z$ supplies a third site outside the ordinary
cycle. Consequently
$$
       Q_b\gg Y^{-1}\quad\text{if some }x\le Y
                  \text{ has }\tau(x)>6b,\quad Y\le2^{b/4}.    \tag{2}
$$
Take a dyadic $b$ between $M Y^{1/\delta}$ and twice
that, or between $M(1+\ln Y)^{1/\gamma}$ and twice that,
with $M$ sufficiently large. This gives both individual
bounds under the respective decay assumptions. A fixed
miss precludes even a zero lower limit.

## Upper bound from the remaining hitting times

Assume every input reaches one. In the odd restarted sample
let $z$ be the first tilted minimum at date $p$, minimizing
$2^{\sigma i}T^i$ applied to the odd start. Apply
[[theory/models_computation/tao_power_rate/L13822_parities_at_first_entrance/_index|L13822 (3)]]
with upper endpoint $2^{B'+2}$ and auxiliary threshold
$2^{B'/2}$. Restricting from the factor-five interval costs
a bounded factor. Prescribe the odd bit and $a$ trits.
Except with exponentially small probability we have
$\log_2 z=O(\eta b)$ and
$\log_2 z=B'-g p+O(\eta b+1)$ for any sufficiently small
fixed $\eta>0$. Indeed take fluctuation parameter $\eta b$
and use the product formula. Its logarithmic correction
is bounded since preceding sites at distance $i$ exceed
$2^{\sigma i}z$. Choose $\eta,\epsilon$ small enough that
$z\le2^{B/2}$ and $d+r+p\le(5-c_0)b$ for fixed $c_0>0$,
using $r+B'/g\le B/g$. The arrival is strict, with an
odd departure, so $z$ is a unit.

For each $z$ a nonordinary site can occur only once on
its remaining path. Hence at fixed $r$ only one $p$
contributes to a given nonordinary endpoint, with
conditional probability $O(1/(z\sqrt b))$ by (1).
Sum over $r$ with its geometric weights and average the
words. With $D^*$ the odd unit heads, those minimizing
their own tilted path at date zero, this gives
$$
 Q_b\ll e^{-c_1 b}+
      \sum_{z\in D^*,\,\tau(z)>c_0 b}1/z .                     \tag{3}
$$
There are at most two ordinary sites. By the opening of the
[[theory/g2_divergence/L14055_rare_heads_and_neighbor_energies/_proof|proof of L14055]]
the reciprocal tail above $Y$ is $O(Y^{-1/25})$.
This gives the qualitative conclusion, both reverse rates
and the asserted $1/(25A)$.

For the optional improvement take $0<\delta<(1-\alpha)/A$,
$\alpha=0.90679804$, and assume $\tau(x)\le B_0 x^A$.
Set $Y=(c_0 b/(2B_0))^{1/A}$. Every start in the sum
stays above $Y$ through date $\lfloor c_0b/2\rfloor$.
Discard $z>Y^M$ by the reciprocal tail, with $M>\max(1,25A\delta)$.
Partition $[1,M]$ into finitely many intervals $[v,w]$
of length below $1-\alpha-A\delta$. Choose $u<1/w$
positive and $\xi>0$ so that
$w(1-(1-\alpha)u+\xi)-v<-A\delta$.
On $Y^v\le z\le Y^w$ apply
[[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|L13886]]
with zero corrections. Its logarithmic horizon fits and
$z^u\le Y$. Charge at most $Y^{-v}$ per start to get
$O(Y^{-A\delta})=O(b^{-\delta})$. Summing gives the claim.
