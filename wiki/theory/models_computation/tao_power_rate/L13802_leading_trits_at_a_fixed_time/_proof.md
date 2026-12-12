---
name: theory/models_computation/tao_power_rate/L13802_leading_trits_at_a_fixed_time/_proof
desc: |
  Compress equal affine images and count only those above
  a cutoff. The resulting bound forces the leading digit
  on distinct high trajectories. Average phases on cycles.
tags: []
sources: []
created: 2026-12-12T16:34:30Z
updated: 2026-12-12T16:34:30Z
---

# theory/models_computation/tao_power_rate/L13802_leading_trits_at_a_fixed_time/_proof

[[theory/models_computation/tao_power_rate/L13802_leading_trits_at_a_fixed_time/_index|..]]

***

Use $J_j(x)$ for the number of odd departures in $j$ steps.
The two elementary identities behind the tests are
$$
 \begin{aligned}
 Q_j(x)&=\frac{2^jT^jx}{3^{J_j(x)}x}
   =\prod_{\substack{0\le i<j\\T^i x\ {\rm odd}}}
                \left(1+\frac1{3T^ix}\right),\\
 \left\lfloor T^jx/3^{J_j(x)}\right\rfloor
       &=\lfloor x/2^j\rfloor .                                 \tag{4}
 \end{aligned}
$$
The first follows by multiplying the ratios. For the second
write the current state as $3^J a+r$, $0\le r<3^J$, with
$J$ odd departures so far. If the next parity is $e$,
then $0\le 3^e r+e<3^{J+e}$. The new quotient after
division by $3^{J+e}$ has integer part $\lfloor a/2\rfloor$.
Induct from $J=0$.

## 1. A reciprocal bound

Let $P$ consist of positive integers prime to three, all
at least $2^h$. First suppose $T$ maps $P$ injectively into
$P$. We also allow $P$ to be a single finite list of distinct
consecutive departures, with no condition on the next arrival.
Put $F(V)=\#(P\cap[1,V])$. We prove
$$
 \sum_{z\in P}\frac1z=\int_1^\infty F(t)t^{-2}\,dt
    <\begin{cases}1.556&h=24,\\ .224&h=68.\end{cases}            \tag{5}
$$
The equality follows by summing the integrals from each $z$
to infinity. For a cut at depth $j$, in the finite case
omit the last $j$ departures or all of them if shorter.
The remaining states have distinct $j$-step images in $P$
and all intermediate states belong to $P$. We still use
$F$ for the full set.

### Counting distinct images

At depth $D=20$ write
$$
 T^D(2^D a+r)=3^k a+c,\qquad 0\le r<2^D.
$$
Here $k$ is the odd count and we can take zero as a formal
even input. Group equal pairs $(k,c)$, recording in each
group the set of residues of $r$ modulo three. Start at
depth zero with the pair $(0,0)$ and set $\{0\}$. To pass
from depth $i$ to $i+1$ write $a=2a'+b$, $b=0,1$. For
$d=3^k b+c$ and $e=d\bmod2$ the new pair is
$$
           \left(k+e,(3^e d+e)/2\right).
$$
Translate the set by $2^i b$ modulo three, taking unions
at equal pairs. This proves the construction by induction.

Charge one image per pair for a single $a$. For three
consecutive $a$ charge two images if the set is a singleton
and three otherwise. Indeed a singleton forbids one value
in each triple since the input must be prime to three.
For a further bit, the odd slope gives one choice for each
new parity. Each of these branches keeps the same two
charges since its residue set is translated and the input
slope is still a power of two. Further coincidences may
be ignored. Thus after depth $D$ copy the charges at $k$
to both $k$ and $k+1$, adding at equal counts.

For $x\le V$ the upper bound at depth $j$ with at most
$k$ odd departures is
$$
       W(V,j,k)=\lfloor V3^k/2^j\rfloor+\lceil3^k/2^k\rceil
$$
by [[theory/g0_cycles/L13496_collective_cycle_margin/_proof|L13496]]
Lemma 2.2. At any depth from $D$ on we may remove
the charges for a count $k$ with $W(V,j,k)<2^h$ before
proceeding, since every retained input must still be in
$P$ at that depth. Denote the sums of the two charges
at depth $j$ and count $z$ by $S_z,U_z$, respectively.

At a cut $(j,k)$ put $W=W(V,j,k)$ and pay $F(W)$ once
for all images at most $W$. For larger images the count
$z$ exceeds $k$. The free upper part $\lfloor x/2^j\rfloor$
then lies in the first $L=\lceil V/2^j\rceil$ nonnegative
integers. The only possible extra input is $x=V$ when
$2^j$ divides $V$, which has count zero. By (4) all
upper parts below $\lfloor(W+1)/3^z\rfloor$ give images
at most $W$. Hence write
$$
     L-\lfloor(W+1)/3^z\rfloor=3a_z+b_z,\qquad 0\le b_z<3.
$$
The left side is nonnegative since
$W+1\le3^k L+3^k+1\le 3^z L$. The remaining list is
consecutive, so injectivity gives
$$
        F(V)\le F(W)+\sum_{z>k}(a_z U_z+b_z S_z)+E_j,           \tag{6}
$$
where $E_j=0$ in the forward closed case and $E_j=j$ in
the finite case.

### Integration

The [finite calculation](evidence/_index.md) uses $E_j=0$.
Start with zero at $2^h-1$. In each octave $e=h,\ldots,400$
use the sixteen right endpoints $V=i2^{e-4}$ for
$i=17,\ldots,32$. Use the optional removals for $e\le112$.
For each $V$ minimize (6) over
$$
 \max(D,e-6)\le j\le e+1,\qquad
 k=\lfloor63093j/100000\rfloor-i',\quad 0\le i'\le4 ,
$$
using only cuts with $W$ at most the preceding grid point.
For $F(W)$ take the bound at the first grid point at least
$W$. All these are upper bounds by induction. Use the bound
at each right endpoint throughout the preceding interval,
including the first interval from $2^h-1$. The exact upper
sums through $2^{401}$ are below $1.555$ and $.223$,
respectively.

For a finite list use the very same cuts. A chain of
recursive calls never repeats a grid point. Each octave
$r$ adds at most $16(r+1)$ to a bound, and only on
intervals above $2^r-1$. Thus the added integral is at most
$$
 16\sum_{r\ge h}\frac{r+1}{2^r-1}
 \le \frac{32(h+2)}{2^h-1}<.00005 .
$$

For the tail, L13496 Section 3 at $j=\lfloor\log_2 V\rfloor$
bounds the number of inputs up to $V$ with image at least
$V/3$ by $(289/50)V^{19/20}$. For lower images use
$F(V/3)$. At $V\ge2^{24}$ the possible endpoint error
$j$ is at most $(11/50)V^{19/20}$ since
$V^{-19/20}\log_2 V$ decreases there. Below $2^{24}$
the count vanishes. Thus $F(V)\le10V^{19/20}$ by induction
on $\lfloor\log_3 V\rfloor$, using $10\cdot3^{-19/20}+6\le10$.
The tail integral is at most
$200\cdot2^{-401/20}<.0002$. This proves (5).

## 2. From reciprocal mass to the two leading digits in time

For a finite list of distinct departures at least $2^h$,
skip through the first odd departure if present. This costs
at most $2^{-h}/3$ in $\ln Q$ and leaves only units modulo
three. For the collective version all cycles consist of
units since each contains an odd departure and units stay
units. Adjoin to each ray starting at $z$ all $2^i z$,
$i\ge1$. No such site can meet the ray since this would
return to $z$. Different components cannot intersect.
Then $T$ permutes the resulting union.

On either resulting $P$ sum $1/Tz-1/z$. The sum is zero
in the permutation case by (5), and at least $-2^{-h}$
on a finite list by telescoping. The even summands are
$1/z$, while the odd summands are
$-(z+1)/(z(3z+1))\le-1/(3z)$. It follows that the original
sum of logarithms, including any skipped terms, is at most
$$
         \tfrac14\sum_{z\in P}1/z+(1/3+1/4)2^{-h}.
$$
By (5) this is below $42/107$ and $2/35$, respectively.
Use $\ln r>2(r-1)/(r+1)$ for $r>1$ to obtain (3).

Every positive integer below $2^{24}$ reaches one by
[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628]]
part (1a). Every escaping trajectory therefore satisfies
the segment hypothesis at every time. At $n=5b-i$ for
$i=0,1$,
$$
        \frac{T^nx}{3^{J_n(x)-3b}}=2^i\frac{x}{X}Q_n(x).
$$
When (3) at $h=24$ applies to these departures, the right
side is in $(2^i,2^i\cdot3/2)$, since
$(129/128)(64/43)=3/2$. Thus it is $M(T^nx)$.
This gives the two claimed leading trits.

## 3. Observing cycles at the prescribed times

Put $\theta=\log_2 3$ and $\gamma=1-\theta/2$. We give the
density and phase argument since the observation times
depend on the sample.

At real height $v$ average over the positive integers up
to $2^v$. First take $A(v)$ to be the distribution of
the component in the space of absolutely summable vectors,
and $\zeta=1$. Alternatively fix a cycle of least period
$l$, number its sites in order modulo $l$, and choose a
nonidentity $l$-th root of unity $\zeta$. In its basin
let $g(x)=\zeta^{a-t}$ if the orbit is at site $a$ of the
cycle at time $t$. This is well defined. Extend by zero
elsewhere, so $g(Tx)=\zeta g(x)$. In this case take $A(v)$
to be the mean of $g$.

In both cases Section 1 of
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790]]
gives, for every $L>0$,
$$
 A(v)=\zeta^{-1}\frac{A(v-1)+A(v-1+\theta)}2+O_L(v^{-L}).       \tag{7}
$$
Indeed it couples a true start with a fair step and fresh
start at the resulting height, giving identical states at
a common later time off an event of the stated size.
The norm of either observable is at most one.

Iterate (7) a fixed $d$ times. Shifting $v$ by $\theta$
shifts the binomial weights by one. The limiting upper
bound for $\|A(v+\theta)-A(v)\|$ is at most twice the
largest weight, which tends to zero with $d$. Thus
$A(v)-\zeta^{-1}A(v-1)\to0$. Taking as many steps as the
order of $\zeta$ gives asymptotic invariance under an
integer shift as well. Together with $\theta$ these shifts
generate a dense group. A change by $s$ in height changes
the mean by at most $2(1-2^{-|s|})+o(1)$ uniformly for
bounded $s$, by comparing the two intervals. Approximation
by a finite net now gives asymptotic invariance uniformly
on compact sets of shifts. For $\zeta\ne1$, (7) implies
$A(v)\to0$.

For the vector case iterate down to height at most $R$
using steps $-1,-1+\theta$ independently with equal
probabilities. The drift is $-\gamma<0$, so this happens
almost surely, with final height in $(R-1,R]$. Expected
visits to any unit interval are uniformly bounded. Restart
at its first visit and sum
$\Pr(j-\theta\operatorname{Bin}(j,1/2)\le1)$ over $j\ge0$,
which converges by the binomial tail. Truncating at a deterministic time and passing to
the limit in (7) by boundedness and summability of the
expected errors gives, uniformly for $v>R$ and $L>1$,
$$
 \|A(v)-A(R)\|
   \le O_L(R^{1-L})+
       \sup_{-1\le s\le0}\|A(R+s)-A(R)\|=o_R(1).
$$
Thus the component densities exist and sum to one. These
limits and the vanishing character means hold on the row
of the claim by subtraction at its endpoints.

For the late states enlarge the sample to all integers
through $2^d$ with $d=\lceil\log_2(129X/128)\rceil$. This
costs a bounded factor on exceptional probabilities. At
fixed large $R$, Section 2 of L13790 couples the orbit
with a restart at a site up to $2^R$ at the time $\tau$
when the same walk from $d$ first reaches height at most
$R$. Outside an event of probability $O_L(R^{-L})$ the
states agree at times $n\ge\tau+C R^{1/8}$ for an absolute
$C$, with the restart run for $n-\tau$ steps. By the
strong law $\tau/d\to1/\gamma$ in probability. Both our
times have
$$
                  n/d\longrightarrow5/(5-3\theta)>1/\gamma .
$$
So $n-\tau$ tends to infinity in probability. Among the
finitely many restart sites with eventual cycles the time
to reach the cycle is bounded for fixed $R$. Agreement
forces the same eventual component. Letting $b$ then $R$
grow proves that the proportion of eventually cyclic
starts still transient tends to zero.

On each cycle the character means at time $n$ differ
from the initial means by factors $\zeta^n$ up to the
vanishing transient error. Finite Fourier inversion gives
uniform limiting weights on that cycle times its basin
density. Truncation to finitely many cycles is justified
by convergence of the component distribution in norm.

## 4. The three frequencies

For a site $y$ on a cycle other than that of one, put
$m=\lfloor\log_3 y\rfloor\ge15$. Take $j=2,4,1$ and
$q=\lfloor j/\theta\rfloor=1,2,0$, respectively. By (4),
$$
 \lfloor\log_3 T^j y\rfloor=m+J_j(y)-q-[M(y)<2^j/3^q].
$$
Indeed $y/2^j$ lies between $3^{m-q-1}$ and $3^{m-q+1}$
with the upper endpoint excluded. It lies below $3^{m-q}$
exactly in the indicated case. All three powers are
integers, so taking integer parts preserves the comparisons.

If $p$ is the fraction of odd sites on this cycle, averaging
the identity gives the three frequencies
$(2p-1,4p-2,p)$. Moreover $p>5/8$ by multiplying the ratios
$Ty/y$ over a lap and using $(3+2^{-24})^5<2^8$.
The cycle of one gives $(1/2,1/2,1/2)$. Escape gives
$(0,0,0)$ by Section 2. At the later time the frequency
for the single trit is unchanged on each cycle and is one
on escapes. Substitution proves (1) and (2).

Finally any exception to reaching one supplies an odd
exception prime to three by taking an odd departure and
halving its image until odd. The precision zero case of
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
then gives positive lower density of exceptions. Hence
$\rho=1$ suffices for full convergence.
