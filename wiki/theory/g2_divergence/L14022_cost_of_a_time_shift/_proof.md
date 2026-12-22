---
name: theory/g2_divergence/L14022_cost_of_a_time_shift/_proof
desc: |
  Align the strict arrivals to one site. For the limit,
  recover the initial count fluctuation from the final label.
tags: []
sources: []
created: 2026-12-16T19:28:46Z
updated: 2026-12-16T19:28:46Z
---

# theory/g2_divergence/L14022_cost_of_a_time_shift/_proof

[[theory/g2_divergence/L14022_cost_of_a_time_shift/_index|..]]

***

## 1. The sign of the difference

Use the [[theory/g2_divergence/L14022_cost_of_a_time_shift/_index|statement's notation]].
Set $\sigma=1/128$ and
$e_n(x)=\log_2(T^n x)+n-\theta J_n(x)-\log_2 x$.
At odd departures the contribution to $e_n$ from $u$ is
$\log_2(1+1/(3u))$. Suppose $T^n x>2$. Every input through
128 reaches $\{1,2\}$ in fewer than 128 steps, by direct
iteration (maximum 74, attained at 97). Hence only the last 128 departures can be that
small. Thus
$$
 e_n(x)\le n\log_2(1+1/384)+O(1)< jL-1
$$
for all large $b$, using $(1+1/384)^{64}<4/3$.
A common atom of $P,Q$ outside the ordinary cycle would require
$e_n(x)-e_n(y)=\log_2(y/x)\ge jL-1$ for the two inputs.
This is impossible. On the ordinary sites $Q'$ dominates $Q$
coordinatewise since each ordinary lap fixes the shifted label.
Writing total variation as one minus the sum of minima gives
$$
 R_b\ge\sum_{v>2,k}\min(P(v,k),Q'(v,k))\ge0.                 \tag{5}
$$
The upper bound on $R_b$ in (2) follows by coupling $Q,Q'$ on the
same input and applying the triangle inequality. In particular
one must handle the actual positive overlap. An additive
approximation to either entire law would obscure small charges.

## 2. Aligned strict arrivals

Let $w$ be odd and prime to three, $w_0\le w\le X^{3/5}$ with
$w_0$ a sufficiently large absolute constant. A strict arrival
at positive time $h$ has $T^h u=w$ and all earlier values
$T^i u>2^{\sigma(h-i)}w$. Include the empty arrival. Let $K_i(h)$ sum $w/u$ on strict
odd starts with $i$ odd departures and duration $h$. Then for
each fixed $C>0$,
$$
        K_i(h)\gg_C i^{-1/2}\qquad (|h-2i|\le C\sqrt i)       \tag{6}
$$
uniformly for large $i$. In fact with $P_0(g)=2^{-g}$ for
integers $g\ge1$, Section 1 of L14003 and its extension to
periodic targets in L14006 give
$\|K_i-K_{i-1}*P_0\|_1\ll (1+i)^{-9}$.
By L13814 proof Section 4 the mass of $K_p$ is bounded below
uniformly on such units for large $p$. With $p=\lfloor i^{1/4}\rfloor$
the replacement of $K_i$ by $K_p*P_0^{*(i-p)}$ costs $O(p^{-8})$
in total norm. The part of $K_p$ beyond $10p$ is exponentially
small by the geometric moment estimate in L14003. For every
remaining duration $v$ the probability
$\binom{h-v-1}{i-p-1}2^{-h+v}$ is $\gg_C i^{-1/2}$ by Stirling.
This proves (6).

Put $A=\log_2(X/w)$. Take $|i-A/L|\le\sqrt b$ and integer
$h$ with
$$
                 1/3\le h-\theta i-A\le2/3.                 \tag{7}
$$
There are $\gg\sqrt b$ such indices by equidistribution of the
irrational rotation by $\theta$, uniformly in the translate.
Indeed the interval contains a whole cell of a fixed fine grid. The same condition holds on the
larger side with $i+j,h+2j,A+jL$. Both durations are central
for (6), since $(h+2j)-2(i+j)=h-2i=O(\sqrt b)$ and $i\asymp b$.
Also $h\le4.9b$ eventually. On strict arrivals
$0\le e_h(u)\ll1/w$ by geometric summation. Taking $w_0$
large makes this less than $1/4$, so every start for (7)
lies in $(X,2X]$. This applies equally on the larger side.
After conversion to uniform sampling each row on either side
has probability at least $c/(w\sqrt b)$ by (6). The rows
through a fixed $w$ are disjoint by strictness.

## 3. Keeping the given input

For $x$ satisfying the hypotheses on $u$ in (1), let $d=v_2(x)$. After removing $d$ halvings,
one odd step and all following halvings to the next odd site
$z$, we have
$$
                   2^a z=3x+2^d,\qquad 3\nmid z,\qquad a<n .
$$
Choose a sufficiently large absolute integer $C_0$ and
$a+C_0\le t\le a+C_0+5$ with $2^t z=4\bmod9$.
Then $w=(2^t z-1)/3$ is an odd unit, $w\asymp x$,
$w\ge w_0$ and $T^t w=z$. The last path is strict since
$w>2^{\sigma t}z$ and the other departures are repeated
halvings. We do not need $h+t\le n$. At date $n$
the smaller side is either still strictly before $z$, or
at most $n-a$ steps past $z$. In either case it is outside
$\{1,2\}$ since $T^n x>2$ and $z>2$. Its partner at $n+2j$
is at exactly the same site with $j$ more odd departures.
Every matched pair of rows therefore counts in (5). Summing
their smaller masses gives (1). When rows merge at a label
the minimum of the sums dominates the sum of minima.

For (2), start instead from each $z$ in its sum, choosing
$t$ between $C_0$ and $C_0+5$ with the same congruence.
These $z$ are odd, since an even site decreases at once
under the tilt. The concatenated paths are strict to $z$.
Because $z\in\mathcal H$, the first global tilted minimum occurs
exactly there. Hence different $z$ give disjoint starts
on each side. At the same $z$ different $i$ give distinct
arrival counts, so summation proves the first inequality of (2).

## 4. Repeated drops at actual records

Put $W=Y$. For any odd $z$ the probability of a strict
arrival at $z$ from $y$ is $O(1/z)$, including time zero.
Indeed, for an odd start through $U\ge z$ the count is
$O(U/z)$ by L13814 (1) with no digits fixed as $U/z$ grows.
For bounded $U/z$ use $h\le128\log(U/z)$ and the finite
number of inverse words of bounded length. This applies
also to periodic targets. Summing over the initial halvings
of $y$ with $U=2W/2^e$ gives the claim. If $3\mid z$ only
starts $2^e z$ can arrive.

Call a positive odd $z$ bad if, for $k=\lfloor\log z\rfloor$,
$$
 J_k(z)>(1/2+2^{-13})k .
$$
The first $k$ parities run through all binary words on the
full octave $[2^k,2^{k+1})$ by the usual triangular bijection
(adding $2^i$ flips the next bit after $i$ prescribed steps).
Thus at most $2^k\exp(-2^{-25}k)$ integers there are bad by
the fair binomial upper tail. No conditioning on a record is
made in this count. Put $U_0=X^{1/32768}$. The probability of
any bad odd strict record $z\ge U_0$ is at most
$$
 C\sum_{k\ge\lfloor b/32768\rfloor}\exp(-2^{-25}k)
 \ll X^{-2^{-40}/\ln 2}.
$$
Here $2(2^{-13})^2=2^{-25}$.

At any good $z\ge U_0$ the inequality $T^i z\ge2^{k-i}$ through
$k$ gives
$$
 \log(T^kz/z)\le -\gamma k+\theta\,2^{-13}k+1/(3\ln2)
                 \le -d k,\qquad d=\gamma-1/4096,
$$
for large $b$, by summing the log corrections. Let $a$ be
the first minimum date of $2^{\sigma i}T^i z$ through $k$.
Then $1\le a\le k$ since $d>\sigma$, and
$$
 \log(T^a z/z)\le -d k+\sigma(k-a)\le-d a .
$$
If the minimum site is even, continue through all initial
halvings there until odd. Every added step is a strict record
and decreases log height by one. The resulting odd site is
therefore a new strict record relative to the original input,
with log height loss at least $d$ times the elapsed duration.
This uses transitivity of strict comparisons. No assertion
about the intervening phases is needed.

Let $P_*(y)$ be the site at the first minimum of
$2^{\sigma i}T^i y$ over all $i\ge0$, and $h(y)$ its date.
The minimum exists by positivity. Start at the odd part of $y$, charging its initial halvings
at rate one. Outside the bad-record event we can repeat until
the first selected odd record $v<U_0$. Heights strictly decrease
at the selected dates, so this terminates. At that record
the elapsed time is at most $\log(y)/d$. The first global
tilted minimum cannot precede it and is at most $128\log v$
steps later by positivity. Its site is at most $v$. Hence
$$
 h(y)\le
 \left(\frac{1+5\log(4/3)/64}{\gamma-1/4096}
               +\frac{128}{32768}\right)b+O(1)<4.99 b
$$
for large $b$. The coefficient is below $4.986$ using
$1.58496<\theta<1.58497$.

By L13778's tilted minimum definition, $z=P_*(y)$ is odd
and belongs to $\mathcal H$. If $3\mid z$ and $z<U_0$, the inputs $2^e z$ number
at most one per $z$ in this half-open octave, costing $O(U_0/W)$.
Otherwise $T^n y>2$ implies $T^{\lfloor b/100\rfloor}z>2$
since the ordinary cycle is closed. Apply the strict record
charge once more to the indicated heads. This proves (2).

## 5. Rates

In $[2^m,2^{m+1})$ use the same parity bijection.
Since $T^m z\le 3^{J_m(z)}(2^{-m}z+1)$ by iteration,
$z\in\mathcal H$ forces $J_m(z)\ge127m/(128\theta)-1$.
The coefficient exceeds $1/2$. Thus the reciprocal sum on
$\mathcal H$ above $U$ is $O(U^{-\eta})$ for some $\eta>0$
by the binomial bound and geometric summation.
For $s\ge500b$, every head through $\sqrt X$ still unfinished
at $\lfloor s/100\rfloor$ is unfinished at $5b$. Use (2) at
$s$ and at $b$, bounding all larger heads by this reciprocal
tail. This gives the asserted uniform bound on later $R_s$.

For (3) take $b$ the ceiling of a large constant times
$(1+\log x)^{1/a}$. Then $x\le2^{b/2}$ and the proposed upper
bound is smaller than the lower bound in (1) for all large
$x$. A fixed miss of any size is excluded by sending $b$ to
infinity. Conversely the time bound forces every head counted
on the right of (2) to exceed $2^{c' b^a}$ for some $c'>0$
and large $b$. Apply the reciprocal tail again.

Likewise $R_b\ll b^{-c}$ gives $\tau(x)\ll 1+x^{2/c}$
by (1). The converse $\tau(x)\ll x^C$ forces the heads in
the upper bound to be $\gg b^{1/C}$, giving $R_b\ll b^{-\eta/C}$.
Varying the exponents gives the remaining assertion.
Hitting one takes at most one further step after entry.

## 6. The common continuation

Write $I_u=(2^u,2^{u+1}]$ and sample its integers uniformly.
The law $\pi$ of the limiting tilted site in L13778 implies
that the component law on $I_u$ tends in TV to the probabilities
$d_C=\pi(C)$, by subtraction of initial intervals and projection.
These sum to one. Each $C$ contains a positive-mass head. Indeed start
at the odd part of $3w+1$ for an odd $w\in C$. This is prime to three,
and so is the whole subsequent path. Its first tilted minimum is odd
since halving an even site decreases the tilted value.

Set $t=\lfloor b/\gamma-b^{2/3}\rfloor$ and $h=n-t$. The following
one-step version of the prefix comparison of L13904 suffices. At log height $w$
and with $m$ departures left, replace the first departure by a fair bit
$\xi$, add $\xi$ to the count and use a fresh uniform input on
$I_{w-1+\theta\xi}$ for the $m-1$ remaining departures. If
$m-1\ge w+2$, this changes the joint final law by $O(w^{-2})$ in TV.
Indeed the bit probabilities cost $O(2^{-w})$. On the odd branch the
image is the progression $2\bmod 3$ in $(3/2)I_w+1/2$. Removing the
translation costs $O(2^{-w})$. L13897 (1) with $A=2,c=1,d=1,q=3$
then removes the residue on the entire new interval of
$2^{w-1+\theta}+O(1)$ integers. The even branch is exact conditional
on its bit. An additive offset in the total count preserves the estimate.
This compares final laws only. The fair bits represent the replacement process.

Use $(B,s)=(b,t)$ or $(b+jL,t+2j)$ and run exactly $s$ such replacements
with $h+s$ total departures. Under fair bits let $K_i$ count ones and put
$w_i=B-i+\theta K_i$. Since
$$
 B-\gamma s=b-\gamma t=\gamma b^{2/3}+O(1),
$$
the means at time $i$ are $b-\gamma t+\gamma(s-i)$ on both runs.
Except on a set of probability $o(1)$, all
$|\theta(K_i-i/2)|\le\gamma b^{2/3}/2$ for $0\le i\le s$, by the
binomial tail and a union bound. On these prefixes $w_i\gg b^{2/3}$
and $h+s-i-1\ge w_i+2$, since $h=(5-1/\gamma)b+b^{2/3}+O(1)$ and
$5-1/\gamma>0$. Stop replacing at the first bad prefix. Telescoping
the replacements costs $O(b\cdot b^{-4/3})$, plus the probability of
a bad prefix to complete the ideal run arbitrarily there. This uses
fair prefix probabilities before imposing any test on the final label.
In particular there is no unused final block or random rounding error.

Write $\mu_0=\mathcal L(K_t)$, $\mu_1=\mathcal L(K_{t+2j}-j)$.
Both output laws are thus within $o(1)$ of the same kernel mixed
against $\mu_0,\mu_1$ respectively. At count $k$ draw $v$ uniformly
on $I_{u(k)}$ and output
$$
 u(k)=b-t+\theta k,\qquad (T^h v,k+J_h(v)).                   \tag{8}
$$
The equality of the real interval endpoints follows from
$jL-2j+\theta j=0$. Define the kernel arbitrarily for empty intervals.
With probability $1-o(1)$ on both sides,
$\gamma b^{2/3}/2\le u(k)\le 2\gamma b^{2/3}$. No assumption on the
fractional parts of $u(k)$ is needed.

Let $z_k=(2k-t)/\sqrt t$. Both counts lie on the same integer lattice,
including when $t$ is odd. Their standardized limits have variances
$1$ and $\lim (t+2j)/t=V$. Stirling's formula uniformly on bounded
$z_k$ gives their two masses as $2/\sqrt t$ times the respective
normal densities at $z_k$, with errors $o(1/\sqrt t)$. Truncate in
$z_k$, sum by Riemann sums and let the truncation grow using the
binomial tails. Thus $d_{\rm TV}(\mu_0,\mu_1)\to D$.

At typical $k$ the probability of $C$ in (8) is $d_C+o(1)$ uniformly
by the octave law. Conditioning the mixture on $C$ therefore changes
the mixing count probabilities by $o(1)$ in TV. The conditional
continuation remains a common kernel. Since $d_C>0$, the preceding
$o(1)$ errors remain $o(1)$ after conditioning on this fixed $C$.
Contraction gives the upper bound $D+o(1)$.

## 7. A statistic of the label

For a cyclic component take $p$ equal to its cycle odd fraction. For
an escape take $p=0$. There is a real function $f$ on $C$ with
$f(Tv)-f(v)={\bf1}_{v\ {\rm odd}}-p$. Assign zero at one fixed site,
extend along its forward path and then backwards from a meeting.
A whole lap has zero increment, and on an escape all later meetings
extend the first common tail. Thus the definition is consistent.
Write $\lambda=1-\theta p>0$. For a cycle this follows by multiplying
the exact growth ratios, since at odd departures they strictly exceed
$3/2$. For $v\in C$ set
$$
 H_w(v)=\frac{w-\theta f(v)}{\lambda},\qquad
 H_w(v)=s+H_{w-s+\theta J_s(v)}(T^s v).                       \tag{9}
$$
For a uniform $v$ in $I_u$ conditional on $C$, as real $u\to\infty$,
$$
                    H_u(v)=u/\gamma+O_{\Pr}(\sqrt u).         \tag{10}
$$
To prove (10), iterate the one-step comparison directly on
$(C,H_u)$. Define the potentials on all components once. Membership
and $H_u$ are functions of a joint label at any sufficiently late
date by (9), so their one-step recursion replaces them, up to
$O(u^{-2})$ in TV, by membership and $1+H_{u-1+\theta\xi}$ at a
fresh uniform input. Use fair bits down to the first time $\tau_R$
that $w_i=u-i+\theta K_i\le R$ for large fixed $R$. The total error
is $O(1/R)$. Indeed, starting at first visit to any unit interval,
the probability of returning $l$ steps later is exponentially small
for large $l$ by the negative drift and the binomial tail. Hence the
expected number of visits is uniformly bounded. Sum $O(w_i^{-2})$
over the intervals above $R$, first truncating the recursion at a
finite date and then using almost sure passage.

At the stop $R-1<w_{\tau_R}\le R$, so the residual $H$ is bounded
by a constant depending on $R$ on a finite set of possible inputs.
The fair walk has $\tau_R=u/\gamma+O_{\Pr}(\sqrt u)$ at fixed $R$.
For example, bound the maximum centered deviation up to
$\lceil 2u/\gamma\rceil$ by the second moment maximal inequality and
use the drift on this event. Choose $R$ first to make the TV error
small, then let $u$ grow. Restriction to a fixed component gives (10).

From the output $(y,i)$ alone, on either side, compute
$$
 W_b(y,i)=\frac{2\gamma}{\theta\sqrt t}
       \left(n+\frac{b-n+\theta i-\theta f(y)}{\lambda}
                     -\frac b\gamma\right).
$$
In the common kernel the first two terms in parentheses equal
$t+H_{u(k)}(v)$ exactly. Thus $W_b=z_k+o_{\Pr}(1)$ by (10), since
$\sqrt{u(k)/t}=O(b^{-1/6})$ on typical counts. This recovers the
standardized mixing count. It does not assert recovery of the actual
early parities. Even though $f$ need not be computable, this is a
valid TV test on countable labels. The event $|W_b|<a_*$ achieves
limiting difference $D$ by continuity of the two limiting laws.
This proves the matching lower bound on every fixed component.

## 8. The limits

The two normal densities cross at $\pm a_*$ by direct
comparison. The integral of their positive difference gives
$D$ as in (4). With $\phi=\Phi'$ we have
$\sup_{x>0}x\phi(x)=\phi(1)<1/4$. Hence
$0<D\le\phi(1)\ln V<1/100$, since $5L/64<0.033$.

For fixed $C$ the overlap of $P,Q'$ on $C$ tends to
$d_C(1-D)$ by Sections 6 and 7, since both component
masses tend to $d_C$. Sum first on a finite collection of
components, then exhaust the total mass one.

On the component of one, apply (9) at the first entry time
$\tau$ of $v$ into $\{1,2\}$. The correction $e_\tau(v)$
is $O(\log(2+\tau))$ by harmonic summation over distinct
sites before entry. Hence for $v\in I_u$ in this component,
$$
 u-\tau+\theta J_\tau(v)=u-\log v+\log(T^\tau v)-e_\tau(v),
 \qquad H_u(v)=\tau+O(\log(2+\tau)).
$$
By (10) the larger input here enters by $n$ with conditional
probability tending to one, since
$(b+jL)/\gamma=(1/\gamma+10/64)b+O(1)$ is below $5b$
by a fixed linear margin. Thus $\Pr(T^ny>2)\to\delta$,
and the contributions on this component to the overlaps
of $P$ with $Q,Q'$ differ by $o(1)$. On every other
component $P,Q$ have disjoint supports by Section 1.
Therefore their total overlap tends to $(1-\delta)(1-D)$.
This proves (4). A single missed input would give an entire
component of positive density by Section 6, so both tests
in the statement follow.
