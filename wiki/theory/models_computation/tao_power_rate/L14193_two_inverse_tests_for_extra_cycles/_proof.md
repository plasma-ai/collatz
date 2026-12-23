---
name: theory/models_computation/tao_power_rate/L14193_two_inverse_tests_for_extra_cycles/_proof
desc: |
  Recover the source from the ternary congruence, sum the laps
  after a first visit and bound the discarded tails. Count strict
  arrivals to compare the mass with the trapped starts. The two
  moments of the first visit give the limit on odd returns.
tags: []
sources: []
created: 2026-12-22T22:26:32Z
updated: 2026-12-22T22:29:48Z
---

# theory/models_computation/tao_power_rate/L14193_two_inverse_tests_for_extra_cycles/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14193_two_inverse_tests_for_extra_cycles/_index|L14193]].
We first estimate the discounted measures without length cutoffs.
The distinct product bound controls each first visit. The
remaining visits at a given source form a geometric series.
For moving targets we bound first visits at a single depth on
each clock before using the fixed-target limits in (5).

## 1. Reading a retained word

For a forward path of length $t$ from $x$ to $y$ with $j$ odd
departures, iterating $T$ gives
$$
                   2^t y=3^j x+A .
$$
Each odd step at date $i_k$ adds $2^{i_k}$ to the numerator
and the subsequent odd steps multiply it by $3^{j-k}$.
Thus the congruence is necessary.

Conversely, remove the last bit. For a zero replace $y$ by
$2y$ and keep $A$. For a one write $A=3A'+2^{t-1}$.
The congruence gives $3\mid2y-1$ and then
$$
       A'\equiv 2^{t-1}(2y-1)/3\pmod{3^{j-1}} .
$$
Both inverse steps are unique and give positive integers of
the required parity. Induction to the empty word proves the
coding. Multiplying the step ratios gives
$$
 D=1-Z=\frac{x3^j}{2^t y}
   =\prod_{\substack{0\le i<t\\T^ix\ \mathrm{odd}}}
           \frac{3T^ix}{3T^ix+1},\qquad w=\frac D x .
$$
In particular $0<D\le1$.

For odd $x,y$ the word is empty or starts with one, and $S^j x=y$.
Read the gaps between consecutive odd sites in reverse order,
$g_1,\ldots,g_j$. With $H_0=0$ and $H_i=g_1+\cdots+g_i$,
$$
       t=H_j,\qquad Y_j=\frac A{2^t}
               =\sum_{i=1}^j3^{i-1}2^{-H_i}.
$$
Indeed $H_i=t-i_{j+1-i}$. Each list of $j$ positive gaps
specifies one such word before the congruence test. The test is
$Y_j\equiv y\pmod{3^j}$ with powers of two inverted. Under
independent gaps with $\Pr(g_i=a)=2^{-a}$ for $a\ge1$, a list
has probability $2^{-H_j}$. Its weight before discount is this
probability times $3^j/y$.

A first visit to $y\ge3$ has distinct sites up to arrival, since
an earlier repetition would give an earlier arrival. It never
passes through one. The distinct product bound of
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
therefore gives $D>a=20/29$. Every visit to a nonperiodic target
is a first visit, proving the support bound on both clocks.

Each extra cycle has at least one odd site. An odd step gives
a site prime to three and halving preserves this property.
Thus every site of an extra cycle is prime to three. Its odd
sites are at least five. Apply L13889 to the distinct departures
of one least lap, excluding its repeated endpoint. The
[[theory/g0_cycles/L3_cycle_product_identity/_index|cycle product identity and positive-cycle bound of L3]]
give
$$
 \begin{gathered}
 a<r=\frac{3^K}{2^P}<1,\qquad
 \eta=-\ln r=\sum_{u\in C_o}\ln(1+1/(3u)),\\
 3\eta\le\sum_{u\in C_o}\frac1u\le4\eta,\qquad
 \frac PK\le\log_2(16/5)<7/4.
 \end{gathered}                                                   \tag{2}
$$
Here $1/(4u)\le1/(3u+1)\le\ln(1+1/(3u))\le1/(3u)$ and
$2^P=\prod_{u\in C_o}(3+1/u)$. In particular
$r\eta\le1-r\le\eta$.

## 2. Removing the cutoffs

At a fixed shortcut time $t$ every source is at most $2^t B$.
Each appears at most once and $w\le1/x$, so the undiscounted
mass is at most $1+\ln B+t$. This gives absolute convergence
with discount $q^t$. For $N=2000B\ell$ the tail at $t>N$ is
bounded by
$$
 100B q^N(1+\ln B+N+100B)\le220000 B^{-22}<1/(1000B).
$$
Indeed $q^N\le e^{-20\ell}\le B^{-25}$ and $\ell\le B$.

At fixed odd depth $j$ one source still occurs at most once,
as the duration to the $j$th odd return is determined. The part
with $H_j\le8j$ costs at most $1+\ln B+8j$ before discount.
For $h\ge0$ drop the ternary test and use
$\mathbb E(4/3)^{g_i}=2$. The mass with $H_j>8j+h$ is at most
$$
 \frac{3^j}y\Pr(H_j>8j+h)
 \le\frac{(3/4)^h}y\,\rho^j,\qquad
 \rho=6(3/4)^8<601/1000 .
$$
This proves absolute convergence with discount $z^j$.
For $N=30L\ell$ take $h=24\ell$ through $j=N$.
Beyond $N$ use $h=0$ and the short-duration estimate together.
Since $z^N\le e^{-30\ell}\le B^{-30}$, the omitted mass is at most
$$
 \begin{aligned}
 \frac{(3/4)^{24\ell}}{1-\rho}
   +B^{-30}L(2+\ln B+8N+8L)
 &\le \frac{(3/4)^{24\ell}}{1-\rho}+3000000 B^{-25}\\
 &<1/100 .
 \end{aligned}                                                    \tag{3}
$$
The last bound follows at $B=3$, $\ell=2$, and the majorant
decreases thereafter. Both tail estimates tend to zero uniformly
in $y$. They also bound the discarded sums with one extra factor
$D$.

## 3. Means with all laps included

Fix a cyclic $y$ on the relevant clock. Group visits by source
$x$. Let $d$ be its first value of $D$. Every subsequent visit
appends a whole number $m$ of laps. Use $s=z^K$ for odd returns
and $s=q^P$ for shortcuts. The value of $D$ is $dr^m$ and the
discounted weight is its first weight times $(sr)^m$.
The conditional mean of $D$ before the cutoffs is therefore
$$
          d\,\frac{\sum_{m\ge0}(sr^2)^m}{\sum_{m\ge0}(sr)^m}
            =d\,\frac{1-sr}{1-sr^2}.                             \tag{4}
$$

Suppose now $C\subset I$. Then $K\le P\le B$ and $s\ge99/100$
on both clocks. Also (2) gives
$$
              1-r\ge r\eta\ge\frac{rK}{4B}>\frac P{12B},
$$
since $3r>7/4$. On the odd clock
$r(1-s)\le rK/L\le(1-r)/(25\ell)$. Thus $1-sr\le26(1-r)/25$,
and (4) is at most $26/(25(1+r))\le754/1225$.
Each $u\in C_o$ first reaches $y$ in fewer than $K$ returns.
The total unrestricted mass from these sources alone exceeds
$$
 \frac{(99/100)a}{1-sr}\sum_{u\in C_o}\frac1u
       \ \ge\ \frac{99}{100}\,a\cdot3\cdot\frac{25}{26}>1.96 .
$$
Removing mass $\delta$ from total mass $M$ changes any mean of
a function valued in $[0,1]$ by at most $\delta/M$, by splitting
the original mean between the retained and discarded parts.
Using (3) gives
$$
       G(y)>1.9,\qquad R(y)>1-\frac{754}{1225}-\frac1{196}>3/8 .
$$

On the shortcut clock put $b=(1-s)/(s(1-r))$.
Since $1-s\le P/(100B)$ we have $b\le4/33$, so (4) is at most
$$
     \frac{1+b}{1+b+r}\le\frac{1073}{1733}.
$$
The empty word gives unrestricted mass at least $1/B$.
Less than $1/1000$ of the mass is lost. Keeping the unrestricted
numerator for the mean of $D$ and reducing its denominator gives
$$
        m_B(y)>1-\frac{1073}{1733}\frac{1000}{999}>37/100 .
$$

## 4. Upper mass bound at any observed cycle site

Fix $y$ on an extra cycle and use one clock throughout. Call a
positive integer a unit if it is prime to three. Let $f_h(y)$
sum $1/x$ over first visitors at depth $h$. On the shortcut clock
this is the first time $T^h x=y$. On the odd clock $x,y$ must
both be odd and it is the first $h$ with $S^h x=y$.

Among off-cycle unit visitors at that depth the sets of positive
shortcut predecessors are disjoint. If two had a common predecessor,
one would reach the other before visiting $y$. The remaining first
depth would strictly decrease. This also holds on the odd clock
because traveling from one odd site to a later odd site costs at
least one return. By
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
the predecessor set of each such visitor $x$ has density $\gg1/x$.
All are in the basin of $C$. Summing over finite subcollections
bounds the total reciprocal weight by $O(d_C)$. The one possible
cyclic visitor at that first depth costs $O(d_C)$ separately by
the same density estimate.

On the odd clock take one return from each nonunit visitor to
a unit $v$. Since $y$ is a unit, $h\ge1$. The remaining first
depth is $h-1$, and for each $v$,
$$
        \sum_{Sx=v}\frac1x\le\sum_{g\ge1}\frac6{2^g v}=\frac6v ,
$$
since the only candidate with gap $g$ is $(2^g v-1)/3$.
On the shortcut clock write a nonunit visitor as $x=2^i u$,
$u$ odd. The first $i$ halvings preserve divisibility by three,
so $v=Tu$ is a unit at remaining depth $h-i-1\ge0$. For each
$i,v$ at most one such $x$ occurs, with $1/x\le2^{1-i}/v$.
Sum the unit estimate at these respective depths against
$2^{1-i}$. This proves $f_h(y)\ll d_C$ uniformly on both clocks.

The first-visit weights before discount are at most $1/x$.
Summing over depths costs a factor $L$ on odd returns and $100B$
on shortcuts.
Appending laps costs at most $1/(1-r)\ll1/\eta$ by (2).
Restriction to the finite tests only decreases the mass.
This proves the upper bound in (1) even if $C$ crosses the boundary.

## 5. Lower mass bound for a contained cycle

A strict arrival at $v$ after $t$ shortcuts has
$T^i x>2^{(t-i)/16}v$ for $0\le i<t$. For every unit $v$,
odd on the odd clock, the reciprocal mass of strict arrivals
at depth $h$ is $\gg1/v$ for all sufficiently large $h$
uniformly in $v$.

Indeed, by
[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
for large $j$ and $|t-2j|\le\sqrt j$ there are
$\gg 2^t/(3^j\sqrt j)$ such starts with $j$ odd departures.
Each start is at most $2^t v/3^j$. At fixed $t=h$ sum over
$\gg\sqrt h$ disjoint counts. At fixed $j=h$ and odd $v$
sum over $\gg\sqrt h$ durations. These are disjoint before
stripping initial halvings because a strict arrival is first.
Write each start as $2^i u$ with $u$ odd. The suffix from $u$
remains strict and costs $h$ odd returns. Each $u$ accounts
for at most $\sum_{i\ge0}1/(2^i u)=2/u$ of the original weight.
This proves the assertion including the odd-source restriction.

Assume $C\subset I$. Take $H=L$ on the odd clock and $H=B$
on the shortcut clock. Fix $2H\le h\le3H$. For each $u\in C_o$
choose an off-cycle unit $v\asymp u$ as follows.

* On the shortcut clock take $v=3u+1$, the even parent of $Tu$.
  The unique cyclic parent is $u$.
* On the odd clock take $v=(2^g u-1)/3$ with $3\le g\le8$.
  The six powers of two run through the units modulo nine.
  Exactly two choices give odd unit parents, and at most one
  is cyclic.

Append the first path from $v$ to $y$ on the chosen clock.
It costs at most $P\le B$, leaving a prefix depth at least
$h-B\ge H$. Strict arrivals at $v$ therefore give reciprocal mass
$\gg1/v$ at total depth $h$. A path reaching an off-cycle $v$
cannot have visited $y$ earlier. The last off-cycle site on
the chosen clock distinguishes the first visitors for different
$u$. On the odd clock this is the last off-cycle **odd** site,
even if the first shortcut entry into the cycle occurs between
$v$ and $u$. Thus
$$
                      f_h(y)\gg\sum_{u\in C_o}\frac1u\gg\eta .
$$

For $V_B(C)$ call a start trapped if it reaches $C$ without
leaving $I$. Each trapped $2^i u$ with $u$ odd gives a trapped
odd unit $v=Su$, since all later sites stay in $I$. The parent
sum in Section 4 and the initial halvings charge at most $12/v$
to each $v$. The cyclic $v$ cost $O(\eta)$ by (2), so
$$
 V_B(C)\ll\eta+\sum_{\substack{v\ \text{trapped odd unit}\\v\notin C}}\frac1v .
$$
For each $v$ in this last sum append its first path to $y$ to
strict arrivals at $v$ as before. It costs at most $B$ on
either clock because the sites through the first visit to $y$
are distinct and lie in $I$.

Now one source can occur for several $v$. On its actual path
let $t_1\le t_2$ be the first and last selected shortcut dates.
If $t_1<t_2$, strictness of the later arrival gives
$$
 B\ge T^{t_1}x>2^{(t_2-t_1)/16}T^{t_2}x\ge2^{(t_2-t_1)/16}.
$$
Different $v$ require different dates, so the multiplicity is
at most $1+16\log_2 B$. Combining this estimate with the separate
bound from the parents yields
$$
                     f_h(y)\gg\eta+\frac{V_B(C)}{\ln B}.
$$

On this range of $h$ the discounts are bounded below by a
positive absolute constant. First-visit marks $D$ exceed $a$.
Section 3 gives $1-s\ll1-r$ on either clock for contained cycles,
so $1-sr\asymp1-r\asymp\eta$. Summing the first visits and then
appending laps gives unrestricted mass
$\gg H(1+V_B(C)/(\eta\ln B))$. The absolute errors from
Section 2 are uniformly $o(1)$, proving the lower bound in (1).

## 6. The distribution on odd returns

Use only the elementary part of
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]].
It bounds the number of sites through height $X$ in any distinct
segment by $10X^{H_2(\log_3 2)}$, with $H_2$ the binary entropy.
Here $\log_3 2>3/5$ and $H_2(\log_3 2)<H_2(3/5)<49/50$.
The distinct departures on a first visit or on a least lap
are all at least the least basin input $r_C$. Summing reciprocals
on the intervals $[2^i r_C,2^{i+1}r_C)$, $i\ge0$, shows that
$1-d\le-\ln d\ll r_C^{-1/50}$ and $\eta\ll r_C^{-1/50}$,
uniformly in the first visit.

Take $C\subset I$ and odd $y\in C$. In the unrestricted
conditional law of Section 3 the probability that the lap
number is at least $i$ is $(z^K r)^i$. Thus for $0<u<1$,
$$
 \Pr(r^m\le u)
   =(z^K r)^{\lceil-\ln u/\eta\rceil}
   =u^{1-K\ln z/\eta}+O(\eta).
$$
Rounding the exponent costs at most $1-z^K r=O(\eta)$.
Since $\eta\ge K/(4B)$ and $-\ln z\le2/L$, the exponent of
$u$ is $1+O(1/\ell)$. The power differs from $u$ uniformly
by $O(1/\ell)$, using $u|\ln u|\le1/e$.

Scaling by $d$ costs at most $1-d$ in the comparison with the
uniform distribution function. Reflection to $1-dr^m$ takes
left limits, with the same error because the reference law
is continuous. Mixing over sources preserves the bound.
By (3) and the unrestricted mass lower bound in Section 3,
restoring the cutoffs costs $O(1/\ell)$. This proves the
asserted estimate. The least basin inputs tend to infinity
along distinct cycles since one input reaches at most one cycle.

## 7. The two sums

Fix an odd site $y$ of an extra cycle. The first-visit measure
$\mu_y$ exists by
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
and has mass $d_C$ because every member of the basin visits $y$.
By the first-visit bound, $a d_C\le m_1(y)\le d_C$ and
$m_2(y)\le m_1(y)$.

For $i=1,2$ write $b_{i,j}(y)$ for the sum of $D^i/x$ over
positive odd $x$ whose first visit to $y$ is at odd depth $j$.
Include multiples of three. By
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169]],
$b_{i,j}(y)\to\kappa m_i(y)$ as $j\to\infty$. Indeed the
interval convergence there gives these moments by integrating
the masses of $(u,1]$ against $i u^{i-1}\,du$ on $[0,1]$.

Let $M_{i,B}(y)$ sum $z^j D^i/x$ over the finite odd test.
Without the cutoffs each first visit contributes successive
terms of ratio $z^K r^i$. By (3),
$$
 \frac{M_{i,B}(y)}L
    =\frac{1}{1-z^K r^i}\frac1L\sum_{j\ge0}z^j b_{i,j}(y)+o(1)
    \longrightarrow\frac{\kappa m_i(y)}{1-r^i}.
$$
The weights $z^j/L$ sum to one and their mass on every fixed
initial interval tends to zero. Only fixed-target convergence
is used here. Since $G=M_{1,B}$,
$$
      G(y)(R(y)-1/3)_+
            =\left(\tfrac23 M_{1,B}(y)-M_{2,B}(y)\right)_+ .
$$
The ratio of the second limiting mass to the first is at most
$1/(1+r)\le29/49<2/3$. Thus each limiting contribution to $W_B$
is positive and comparable to $d_C/(y\eta)$ by (2).

Nonperiodic sites have zero contribution. Even when only part
of $C$ is in $I$, the contribution at any large $B$ is at most
a constant times
$$
                  \frac{d_C}{\eta}\sum_{y\in C_o}\frac1y
                  \le4d_C
$$
by (1) and (2). Each basin and their union are invariant under
$T$. By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (b)]]
their densities are the masses of a single probability law.
Hence $\sum_C d_C$ over extra cycles is the density of their
union, even for infinitely many cycles. Dominated convergence
and (2) now give the absolute convergence, limit and comparison
in (5).

On each contained cycle $R(y)-1/3>1/24$ at the odd sites.
The lower bound of (1) and $\sum_{y\in C_o}1/y\ge3\eta$ give
the stated lower bound for $W_B$. On the shortcut clock at
most $P-K$ of the $K$ odd sites have even predecessors on
the cycle. Thus at least $2K-P>K/4$ follow odd sites.
Each such target is odd and $2\bmod3$, hence $5\bmod6$.
At all of them $m_B(y)-1/3>37/100-1/3>0$. Applying (1)
gives the stated lower bound for $E_B$.

If there are infinitely many extra cycles, every finite
subcollection is contained in $I$ for all sufficiently large
$B$. The lower bound forces $E_B\to\infty$. For finitely many
extra cycles (1) bounds $E_B$ by a fixed finite sum for large
$B$. This proves the subsequence criterion. Each extra basin
has positive density by L14132. Thus (5) and the shortcut gap
each give the corresponding sufficient test in the roadmap.

## 8. Changing the odd branch

Take positive $c\equiv1\pmod{6^d}$ and use $(3x+c)/2$ at odd
$x$. From a common start the difference of the two states at
date $i\le d$ is divisible by $2^{d-i}$. Indeed this holds at
zero, and for $i<d$ both parities agree, so halving or taking
the two odd steps preserves the induction. For $j\le d$ the
congruence with $cA$ agrees with that with $A$. For all lengths
through $N$, the modified list at residue $y\bmod3^N$ equals
the original list at $c^{-1}y\bmod3^N$ since $j\le N$.
This permutation concerns the residue test alone.

For $K\ge2$ put $P=\lceil K\log_2 3\rceil$ and $b=2^P-3^K$.
Then $b$ is positive and prime to six. Choose $a>0$ with
$ab\equiv1\pmod{6^d}$, set $c=ab$, and for the word
$1^{K-1}0^{P-K}1$ take $y=aA$. We have
$$
                    2^P y=3^K y+cA .
$$
The reverse induction of Section 1 works over the integers
with $(2v-c)/3$ in place of $(2v-1)/3$. It recovers source
$y$ and the prescribed parities. The forward orbit is positive
since $y>0$ and $c>0$. Exactly one circular run of zeros rules
out a proper power of a shorter word, so the least period is
$P$. The first bit gives $y$ odd and the last gives
$2y\equiv c\equiv1\pmod3$, hence $y\equiv5\pmod6$. The lap
product now gives
$$
                  r=\frac{3^K}{2^P}\le\frac{3y}{3y+c}.
$$

At fixed $c,y$, restrict first to the positive sources.
The mark is $D=1-cA/(2^t y)=x3^j/(2^t y)$ and (4) bounds
its unrestricted conditional mean by $(1-q^P r)/(1-q^P r^2)$.
The harmonic tail estimate of Section 2 still applies since
$x\le2^t y$ and $0<D\le1$. The empty word has mass $1/y$.
Thus restoring the length cutoff costs $o(1)$ in the mean.
No zero source reaches $y$. Every retained negative source
has offset $1-D>1$ and can only increase the mean of the offset.
As $q^P\to1$, the modified shortcut mean has lower limit at
least $r/(1+r)$.

By irrationality of $\log_2 3$ there are $K$ for which
$P-K\log_2 3$ tends to zero, so $r\to1$. Along these choices
$y/c\ge r/(3(1-r))$ is unbounded and $r/(1+r)>47/100$
eventually. This supplies the comparison for each $d$.
