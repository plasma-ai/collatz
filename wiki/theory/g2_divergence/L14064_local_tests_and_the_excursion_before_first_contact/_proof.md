---
name: theory/g2_divergence/L14064_local_tests_and_the_excursion_before_first_contact/_proof
desc: |
  Localize smaller visitors and resample the middle.
tags: []
sources: []
created: 2026-12-17T16:10:52Z
updated: 2026-12-17T16:10:52Z
---

# theory/g2_divergence/L14064_local_tests_and_the_excursion_before_first_contact/_proof

[[theory/g2_divergence/L14064_local_tests_and_the_excursion_before_first_contact/_index|..]]

***

## Set up

The [[theory/g2_divergence/L14061_residue_coverage_in_height_intervals/_proof|proof of L14061]]
supplies the size bounds, parity lifting, formula (2) and the
ballot estimate (2a). Only the elementary parts are needed, including for
the final application to list size. For the path limit use the interior bridge
argument of [paper 89](https://rstation.ai/problems/collatz/papers/89),
sections 5.2 to 5.4. Its population is different. We need to
justify resampling when contact at arbitrary dates is forbidden.

Write $X=X_n=2^n n^{512}$, $W=W_n=2^{hn}n^{510.5}$,
$b=1-a$, $\lambda=-\log_2 b$, $\chi=\lambda-h>0$ and
$\rho=2^{h-1}<1$. Write $\Pr_a$ for independent bits of bias $a$.
For $Z_i=\ell J_i-i$, set
$$
 R_t(x)=\frac13\sum_{0\le i<t,\ T^i x\ {\rm odd}}2^{-Z_i}.
$$
Then $T^t x=2^{Z_t}(x+R_t(x))$. A length $t$ word ending
at height $z$ has probability $2^{-ht+\chi z}$ under $\Pr_a$.
A positive start belongs to $D_n$ precisely when it is in the
stated size range and has no descent through date $n$. Membership
in this domain is given to the tests. All cutoff constants are
chosen before letting $n$ grow.

## Near durations

Take $N=n+j$ with fixed $j\ge0$. Consider all $1<x\le X$ with
$T^i x\ge x$ through $N$. A visitor here is a last smaller site
$1\le w<x$ with
$$
 |t-N|\le B,\qquad T^t w=T^N x,\qquad T^i w\ge x\quad(1\le i\le t).
$$
Put $p=(N-t)_+$, $q=(t-N)_+$ and $u=N-p=t-q$. Let $\tau$ be the
first $i\ge0$ with $T^{p+i}x=T^{q+i}w$, so $\tau\le u$.
For any fixed $A>0$ and $M\ge2$,
$$
 \#\{x:\text{some such visitor has }\tau\ge M\}
 \ll_{A,B,j} W M^{-A}+n^2 .
$$
In particular, up to arbitrarily small fixed multiples of $W$,
existence of a visitor in this duration range is a test of bounded
initial parities and $x$ modulo a bounded power of three. This
statement concerns the duration measured from the last smaller site.

### Prefix transfer on the whole no-descent set

Set aside $x\le n^2$. All prefix heights through $N$ are at least
$-1$ by L14061 (2). For a length-$L$ prefix event $D$, $L\le N$,
count lifts of full words, each with at most $O_j(n^{512})$ lifts.
Divide by $W$ and remove word probabilities as in L14061 (3a).
The resulting bound for the count divided by $W$ is
$$
 \ll_j N^{3/2}\sum_{v\ge-1}2^{-\chi v}
 \Pr_a(D,\min_{i\le N}Z_i\ge-1,Z_N=v),
 \qquad \chi=-\log_2(1-a)-h>0 .
$$
Here and below terminal values are spaced by $\ell$. This is at most
$O_j(N^{3/2})\Pr_a(D)$. For $L\le N/2$ apply (2a) on the suffix
starting at height $s=Z_L\ge-1$, with floor $-(1+s)$ for the
increments and terminal increment $v-s$. Its conditional cost is
$O((2+s)(2+v)(1+N-L)^{-3/2})$. Summing $v$ gives the improved
bound $O_j(1+L)\Pr_a(D)$ since $s\le L$. No isolation or sample
lower bound entered this count.

### Relations indexed by the time of the first meeting

Fix the lag and $m\le\tau<2m$. The first departure of $w$ must be
odd, so $w\ge(2x-1)/3$. Both paths remain above their own starting
values, giving $R_i(x),R_i(w)\ll i$ at all relevant dates by (2)
and the offset formula. Since the common tail has length $u-\tau$,
$$
 d=J_N(x)-J_t(w)=J_{p+\tau}(x)-J_{q+\tau}(w).
$$
At this meeting the affine formula gives
$$
 w=F x+c,\qquad F=2^{q-p}3^d,\qquad
 c=F R_{p+\tau}(x)-R_{q+\tau}(w).
$$
In fact $F=(w+R_{q+\tau}(w))/(x+R_{p+\tau}(x))$ lies in $[1/2,2]$
for large $n$, uniformly in the scale. Thus $|d|\ll_B1$,
$|c|\ll_B 1+m$ and the denominator of $c$ divides
$2^p3^{(-d)_+}$ by integrality. There are $O_B(1+m)$ choices.
This list need not require that a potential relation actually
produces a meeting.

For each relation fix the parities in the first $p$ and $q$ steps.
Writing $U_i=T^{p+i}x$ and $V_i=T^{q+i}w$, alignment gives
$$
 V_i=3^{k_i} U_i+c_i,\qquad
 k_i=d+J_{q+i}(w)-J_{p+i}(x).
$$
The initial intercept $c_0$ is fixed by these choices and has odd
denominator whenever the alignment is possible, since $U_0,V_0$
are integers and $3^{k_0}$ has odd denominator. Ignore impossible
even-denominator choices. Under independent biased parities of $x$
we may now simply simulate $V_i$ in the 2-adic integers. The
intercept and exponent before each step depend only on prior bits.
Indeed given the next bit $e$ of $U_i$, that of $V_i$ is
$f=e+c_i\bmod2$, and
$$
 k_{i+1}=k_i+f-e,\qquad c_{i+1}=(3^f c_i+f-3^{k_{i+1}} e)/2 .
$$
This preserves odd denominators. Ignoring the other consistency
conditions can only enlarge exceptional sets.

### Excluding long delays

Use the prefix of length $L=p+\min(2m,u)$. All the following
exceptions are events on this prefix under $\Pr_a$. Fix any
$D>0$. For each candidate, outside probability $O_{B,D}(m^{-D})$,
the following bounds hold for a genuine meeting in the indicated
range.

1. There are $O_{B,D}(\log m)$ mismatches before $\tau$.
   Mismatch is predictable from $c_i$. On a mismatch the exponent
   changes by $1-2e$, with $e$ of bias $a>1/2$. At $\tau$ we
   have $k_\tau=0$ exactly. If there were $r$ mismatches, the
   first $r$ entries of an independent mismatch tape would have
   sum $(r+k_0)/2$. For large $r$ this costs $\exp(-\Omega(r))$
   by a binomial tail since $k_0=O_B(1)$. Sum over $r$ beyond
   a sufficiently large multiple of $\log m$. Equivalently the
   prefix event asks whether the simulation returns to exponent
   zero with that many mismatches. The tape bound never conditions
   on use of those entries.

2. Every run of agreements with $k_i\ne0$ has length
   $O_{B,D}(\log m)$. A run of length $v$ from $i$ implies
   $(3^{k_i}-1)U_i+c_i=0\bmod 2^v$ by parity lifting.
   For $0<|k_i|\le O_B(1+m)$ the valuation of $3^{k_i}-1$
   is $O_B(\log m)$ by successive squaring, also for negative
   exponents. Conditional on the past this forces all but
   $O_B(\log m)$ of the first $v$ bits, at cost at most
   $a^{v-O_B(\log m)}$. Union over starts of runs.

3. All prefix heights through $L$ have absolute value
   $O_{B,D}(\sqrt{m\log m})$ by bounded increment concentration
   and a union bound. At each $i<\tau$ with $k_i=0$,
   $V_i-U_i$ is a nonzero integer and
   $$
    V_i-U_i=2^{Z_{p+i}(x)}
       \left((c+R_{q+i}(w))/F-R_{p+i}(x)\right).
   $$
   Its absolute value is at most
   $O_B(1+m)2^{O_{B,D}(\sqrt{m\log m})}$.
   A run of $v$ agreements forces $2^v\mid V_i-U_i$.
   Thus every such run has length $O_{B,D}(\sqrt{m\log m})$.
   Only the height exception is probabilistic here. The nonzero
   difference and offset bounds are applied to actual pairs.

Between mismatches $k_i$ is constant. The resulting upper bound
$O_{B,D}(\sqrt m(\log m)^{3/2})$ for $\tau$ is below $m$ for
large $m$. Union over $O_B(1+m)$ relations and the boundedly many
lag and initial parity choices. Transfer costs $O_{B,j}(m)$
when $L\le N/2$, otherwise $O_{B,j}(m^{3/2})$ since $N<2L$.
Taking $D>A+4$ and summing dyadic scales proves the stated tail,
enlarging the constant for bounded $m$.

### The finite test

For $\tau<M$ enumerate the lag and both short words of lengths
$p+\tau$ and $q+\tau$. The given prefix selects the first word.
Their terminal equality gives exactly the rational affine formula
for $w$ above. Check integrality and the second parity word by
testing the numerator modulo its denominator times $2^{q+\tau}$.
This requires only a bounded binary residue of $x$ (known from
initial parities) and a bounded ternary residue. Positivity,
$w<x$, and the intermediate comparisons $T^i w\ge x$ through the
meeting are affine inequalities in $x$. For the finite list their
truth stabilizes as $x\to\infty$, including equal slopes by checking
the constant term. After meeting the rest is automatic by no
descent of $x$. An earlier meeting than the enumerated one does
no harm. This gives the asserted local test with no false positives
on the retained domain.

## Cutoffs on all starts without descent

All error counts below are on $D_n$. We first test membership
in $S_n$, so the observation stops before departure $n$.

Discard $x\le n^2$ at negligible cost. The walk then stays above
$-1$ by the product formula. At length $l$ the number of words
above this floor ending at a given height $z$ is at most
$$
 C (2+z)(1+l)^{-3/2} 2^{hl-\chi z}.
$$
The same bound up to a constant holds for the sum of $R_l$ over
those words. Indeed, at each cut $i$ and height $s$, apply (2a)
with distances above the floor $1,s+1$ on the first piece and
$s+1,z+1$ on the second. Multiply by $2^{-s}$ and sum. The
height sum of $2^{-s}(2+s)^2$ is bounded by spacing, and the
convolution of the two duration factors is $O((1+l)^{-3/2})$.
Remove the common word weight. Summing over terminal heights gives
the same order with the factor $(2+z)2^{-\chi z}$ removed.

Thus discarding $x<\delta X,\ Z_n>K,\ R_n>C_0$ costs at most
$$
 O\big(\delta+n^{-512}+(2+K)2^{-\chi K}+1/C_0\big)W+o(W).
$$
This uses at most $\delta n^{512}+1$ lifts per word in the small
range. For retained starts $y=T^n x$ is between $x$ and $2^{K+1}x$.
At each possible terminal count $r=J_n(x)$, the identity
$x=2^{n}3^{-r}y-R_n(x)$ gives at most $1+\lfloor C_0\rfloor$
starts per endpoint. There are $O_K(1)$ counts. Denote the resulting
multiplicity bound by $M$.

For any fixed $q$, each length-$q$ extension has at most
$n^{512}2^{-q}+1$ lifts of the initial word. A fair extension has
at most $9q/16$ ones except with probability $e^{-\Omega(q)}$.
Its gain is then at most $2^{-q/10}$, with additive output error
at most $(3/2)^q$. Choose $q$ large after $\delta,K$. This gives
$T^q y<\delta X$ outside $O(e^{-\Omega(q)}+2^q n^{-512})W$
exceptions. This cut is for counting only.

## Long visits and the cost per source

Sharing by date $n$ is equivalent to a visit to $y$ at any time
from a smaller start. On such a path take the last $w<x$ before
$y$. Then $w\ge(2x-1)/3$, and all $t\ge1$ states following
$w$ through $y$ are at least $x$.

Fix this integer $w$ across all retained starts for which it can
serve. Take the earliest eligible endpoint time $t_0$ from $w$.
At $t_0+q$ its path is below $\delta X$. No time at or beyond
that date can serve, because every retained threshold $x$ is at
least $\delta X$. Hence $w$ accounts for at most $qM$ starts,
even when thresholds differ or a value repeats. This uses the
last exit condition. A bound for all visits along an arbitrary
continuation would not follow.

For $t>n+B$, $w$ has no descent through $n+B$, with
$w\ge\delta X/2$. The word estimate and $X/2^{n+B}+1$ lifts
bound the loss by
$$
 O(qM)(\rho^B+2^{hB}n^{-512})W.
$$
Choose $B$ after $q,M$.

## Middle durations

For $B<t<n-B$, the visitor walk stays above $-1$ and ends at
$v=\ell j-t\in[-1,K+3]$, since $w\ge x/2$ and the product
correction is small. Write $z=\ell r-n$. Both $j$ and $r-j$
are $\gg B$ for large $B$ depending on $K$. At each $j$
there are $O_K(1)$ choices of $t$ and
$O_K(2^{h\ell j}(1+j)^{-3/2})$ visitor words altogether.

Cut the sampled word immediately before its last $j$ ones, at
length $i$ with height $s=\ell(r-j)-i\ge-1$. The visitor word
fixes the endpoint class modulo $3^j$. At fixed $i,j,r$, the
sampled suffix has fixed gain, and its offset is at most $2^s C_0$.
As in L14061, two such suffixes can be lifted to a common large
endpoint in the class. Their offsets differ by an integer and are
distinct for distinct words. Thus there are $O_{C_0}(2^s)$
suffixes, also for $-1\le s<0$.

Multiplying by the prefix bound and the $n^{512}$ lifts, using
$i+\ell j=n+z-s$, gives a loss divided by $W$ at most a
constant depending on $K,C_0$ times
$$
 n^{3/2}\sum_{i,j}
 \frac{(2+s)2^{-(\lambda-1)s}}
 {(1+i)^{3/2}(1+j)^{3/2}} .
$$
For $s>n/2$ the sum is exponentially small. Otherwise one of
$i,j$ is $\gg n$. Extract that denominator and sum over its
index using the spacing in $s$. If the remaining index is $j$,
its tail is $O(B^{-1/2})$. If it is $i$, use $i+s=\ell(r-j)
\gg B$. Either $i\gg B$, giving the same tail, or the height
sum has an exponentially small tail in $B$. This last split is
needed because the cut length need not be large. The result is
$O_{K,C_0}(B^{-1/2})W$ without any visitor lift factor.

## Short visits and the remaining test

One must ensure the last $j\le B$ ones are visible. For fixed
$L$ discard all words with at most $B$ ones in their last
$L$ bits. At a fixed terminal height $z$, a suffix containing
$k\le B$ ones requires prefix height $z+L-\ell k$.
Apply (2a) there, multiply by the independent suffix probability,
then remove the full word weight. For $n\ge2L$ the loss is
$$
 O_K\left((2+L)\sum_{k=0}^{B}\binom Lk a^k b^{L-k}\right)W.
$$
It tends to zero relative to $W$ as $L$ grows after $B$.

Reverse every word of length $1\le t\le B$ from $y$. An even
predecessor is twice the current value. An odd one is $(2y'-1)/3$
at current value $y'\equiv2\bmod3$. Thus $y\bmod3^B$ suffices
and follows from the observed suffix. The recovered source is
$$
 w=2^{t-n}3^{r-j}(x+R_n(x))-R_t(w).
$$
For bounded $t$, its slope differs from one by at least $2^{-n}$
since $r>j$ and $t<n$. The additive term is $O_{K,B,C_0}(1)$
and $x2^{-n}\ge\delta n^{512}$, so the slope decides $w<x$.
Positivity holds for large $n$. It is harmless to accept any
smaller source even without verifying last exit.

For $|t-n|\le B$ use the near-duration test with $N=n$ and
sufficiently large fixed meeting cutoff. Take the union of
the two detections of smaller sources, then complement it.
The losses sum to an arbitrarily small multiple of $W$ by
taking the cuts in the order given. All retained tests for
$H>n$ read only the stated data. The post-deadline drop used
in counting long visits is never part of this decision.

## The end event

Allow bounded extra parities after $n$. For arbitrarily small
relative loss, force an odd site below $x$ among dates
$n,\ldots,n+Q-1$ for a fixed large $Q$. Indeed, in a fair
extension every prefix of length $l\in[Q/2,Q]$ has at most
$9l/16$ ones except with exponentially small probability in $Q$.
Then all those states are below $\delta X$ by the same gain
bound. Require at least one odd bit in the last half as well.
The lift bound transfers both exceptions. On the retained range
the sign of $T^{n+l}x-x$ is determined by the total gain from
date zero, since the
gain differs from one by at least $2^{-n-Q}$ and all offsets
and gains involved are bounded in terms of the cutoffs.

Search the whole extension for the first $d\ge n$ with $T^d x$
odd and below $x$. This site is shared automatically.
Test $H>n$, and if there is an odd date in $[n,d)$, test
$H>i$ for the last such date $i$. Sharing persists, so these
conditions are necessary and sufficient. All states through $i$
are at least $x$, since any earlier even descent remains below
$x$ until the next odd site. No test is needed at a later even
date. Apply the preceding approximation separately at the finitely
many $i=n+l$, with errors chosen after $Q$, using $X_n\le X_i$
and $W_i/W_n=O_Q(1)$. This requires no observation beyond a
bounded enlargement of the terminal window.

## Cells and the obstruction for any fixed lookahead

For every fixed integer $e\ge0$ there is $c_e>0$ such that
for every fixed ternary precision $D$, for all $n\ge n_0(e,D)$,
any decision using $n$, all $n+e$ bits and $x\bmod 3^D$ errs on
at least $c_e W_n$ starts of $D_n$ for $E_n$. This includes $e=0$
with absolute constant and $e=1$ when terminal parity is read.

Set $m=n+e$ and $u=2^{-e-3}$. Retain $\gg W_m$ members of $E_m$
with positive gains above one at every positive prefix length,
$Z_m\le K$ and $R_m\le C_0$, by the size bound and cuts. Indeed at
$x\ge\delta X_m$ a gain below one loses at least $2^{-m}x$ against
an offset at most $C_0$. The three word restrictions just listed
imply $D_m$ for every lift in the size range above one.

There are $\gg_e W_m$ such members in $[uX_m,2uX_m]$. To see this,
let $c_0'>0$ be a lower count constant before restricting the interval.
Use the positive $E_m$ approximation already proved with error
$<u c_0'W_m/4$. On the word restrictions every accepted extended
word and test residue has fraction $u+o(1)$ of its lifts in the
interval, uniformly by coprimality, since both extra precisions are
fixed. Subtracting the approximation errors gives the count.
The whole interval lies below $X_n$ for large $n$, since
$2uX_m/X_n\to1/4$. Thus these members of $E_m$ also belong to $E_n$.

Group this interval by the observed $m$ bits and ternary residue.
In any cell containing a retained member all lifts have no descent through $m$ and the
same gain $G\in(1,2^K]$. Start the extension **at $m$**, the first
unobserved bit. Choose $p\ge1$ and even $k\ge2$ with
$1.1<G(3/2)^p2^{-k}<1.4$. The irrational rotation by $\log_2(3/2)$ modulo two and
a finite subcover of $[1,2^K]$ give uniformly bounded choices.
Prescribe $1^p0^k1$. At date $m+p+k$ the odd site $z'$ lies strictly
between $x$ and $3x/2$ for large $n$, and the preceding rise and
halvings have stayed above $x$. The last odd step and $k$ halvings
give $z'\equiv 2^{-(k+1)}\equiv2\bmod3$. Its positive odd parent
$(2z'-1)/3<x$ certifies sharing before any odd descent. These lifts
fail $E_n$ regardless of any earlier sharing.

The cell count is $u m^{512}/3^D+O(1)$. The extension selects
fraction $2^{-(p+k+1)}+o(1)$ uniformly in the cells at fixed $e,D$.
Accepting a cell thus loses at least a fixed fraction of its size.
Rejecting loses at least the selected $E_m$ members in it. Sum the
smaller bound using $W_m\asymp_e W_n$.

## Tightness

Use $\sigma^2=\ell-1$, the variance of $\ell w-1$ for a bit of bias
$a=1/\ell$. For attainable $0\le z\le B$ let $\mathbb P_z$ denote the
ordinary bridge of length $n$ to $z$. Its conditioning atom under the
independent law has mass $\asymp_B n^{-1/2}$ uniformly, since the number
of ones differs from $an$ by at most $B/\ell$. All constants below can
be chosen uniformly on this range, even as $z$ tends to zero.

Here is a direct moment check. A block of $m<n$ positions under this
bridge samples without replacement. In the martingale of the conditional
expected block count as the block is revealed, difference $i$ is
$(n-m)(w_i-p_{i-1})/(n-i)$, where $p_{i-1}$ is the remaining population
fraction of ones before draw $i$. Its magnitude is at most one. The
bounded difference tail integrated to order four gives fourth central
moment $O(m^2)$. For $m=n$ the count is deterministic. The mean walk
increment is $mz/n$. Hence the fourth moment of the scaled increment
is $O_B((m/n)^2)$. This extends to arbitrary times with $m/n$ replaced
by their distance, by splitting off the two partial mesh intervals.
A partial interval of length $v\le1/n$ contributes at most
$O(n^2v^4)=O(v^2)$. The ordinary bridges are tight on $C[0,1]$.

A cyclic cut is good when the rotated word stays nonnegative.
Let $G_i$ indicate a good cyclic cut and $K=\sum_{0\le i<n}G_i$.
Cutting at the minimum gives $K\ge1$. The independent probability of
$G_0G_i=1$ with terminal height $z$ is at most
$$
C_B(1+i)^{-3/2}(1+n-i)^{-3/2}.
$$
Both pieces must stay nonnegative from their own origins. Their terminal
increments are $s,z-s\ge0$, with only $O_B(1)$ choices by spacing.
Apply L14061 (2a) twice, allowing the empty piece at $i=0$. Thus
$$
\mathbb E_z K^2=n\sum_i\mathbb E_z(G_0G_i)
\ll_B n^{3/2}\sum_i(1+i)^{-3/2}(1+n-i)^{-3/2}=O_B(1).
$$
For the walk $f$ scaled by $\sigma\sqrt n$ and its modulus $\omega_f$, cyclic rotation of
increments gives $\omega_{\mathrm{rot}_i f}(v)\le2\omega_f(v)$, by
splitting at the wrap and retaining the terminal displacement. Rotation
invariance and Cauchy-Schwarz give
$$
\mathbb P_z(\omega_f(v)>\eta\mid G_0=1)
\le \frac{\mathbb E_z[K\,1_{\{\omega_f(v)>\eta/2\}}]}{\mathbb E_zK}
\ll_B\mathbb P_z(\omega_f(v)>\eta/2)^{1/2}.
$$
This counts cuts with multiplicity, so repeated rotations are harmless.

At $i=\lfloor un\rfloor$, $0<u<1$, the independent probability of
survival with $Z_i=s$ and $Z_n=z$ is $O_{B,u}((1+s)^2n^{-3})$ by (2a).
The second piece starts at $s$ and ends at $z$. The survival and
terminal event has probability at least $c_B n^{-3/2}$ by
$\mathbb P_z(G_0=1)=\mathbb E_z K/n$. Summing over $0\le s\le v\sqrt n$ for $v\ge0$
gives the $O_{B,u}((v+n^{-1/2})^3)$ conditional small-height
bound. Interpolation changes the scaled height by $O(n^{-1/2})$.

## Passing to the local tests

Use a diagonal choice of the local tests. For accuracy $1/k$ take
the test with width $M(k)$ and postpone its use until it applies and
$M(k)\le\ln n$. Choose increasing thresholds tending to infinity.
This gives $M_n\le\ln n$ and $o(W)$ total errors on $D_n$.

Let $\mathcal P_n$ be the words with all positive-time walk heights
positive. Nonnegative and positive agree by irrationality. Every lift
of a word in $\mathcal P_n$ with $1<x\le X$ belongs to $D_n$. Conversely
on $D_n$ with $x\ge X/n$, the product correction is at most
$\exp(n/(3x))=1+o(2^{-n})$. A subunit gain is at most $1-2^{-n}$,
so the word belongs to $\mathcal P_n$. The starts of $D_n$ below $X/n$
cost $o(W)$ by the floor $-1$ ballot bound and at most $n^{511}+1$
lifts per word, setting aside $x\le n^2$. This also couples actual and
walk log heights with unscaled error $O(n/x)$ outside negligible mass.

Use all lifts through $X$ on $\mathcal P_n$. For a fixed extension of
$M_n$ bits and a fixed residue modulo $3^{M_n}$, the count per word
is $n^{512}/6^{M_n}+O(1)$ by the parity lift and coprimality. Excluding
$x=1$ is harmless. By (2a) and the inverse word weight,
$$
\#\{w\in\mathcal P_n:Z_n=z\}\ll
2^{hn}n^{-3/2}(1+z)2^{-\chi z}.
$$
Thus summing the absolute rounding errors costs
$O(W6^{M_n}/n^{512})=o(W)$. The approximating word weights are
$n^{512}$ times the fraction of extension and residue pairs accepted.
They depend only on the two end blocks and $J_n$ within $\mathcal P_n$.
No offset, drop or visitor cutoff may remain as an additional condition.
The sample lower bound $\gg W$ gives $o(1)$ total variation on words.

In particular the approximating weights are at most $n^{512}$ per
word before normalization. The displayed terminal count gives a
uniformly small tail as $B$ grows. On $[0,B]$, domination by the
positive bridges at the finitely many attainable heights transfers
tightness and the interior small-height estimate. Every subsequential
limit $F$ has $F(0)=F(1)=0$ and $\Pr(F(u)>0)=1$ at each fixed
$0<u<1$. For the latter statement apply the bound to open intervals
about zero, then let their radii decrease and $B$ grow.

## Identifying the law

Fix $0<u<1/2$ and cut at $\lfloor un\rfloor$ and
$\lfloor(1-u)n\rfloor$. For large $n$ the
outside bits contain both test blocks. Conditional on those bits and
$J_n$, the two cut heights are fixed. All positive middle fillings
with the required count have equal weight. Positivity after the second
cut depends only on its height and the fixed outside bits.

Write $d_n$ for the cut separation divided by $n$, so $d_n\to d=1-2u$.
Parametrize the middle on $[0,1]$ and divide its already scaled heights
by $\sqrt{d_n}$ to use the unit-time bridge input. Along a converging
subsequence its endpoint pair tends in law to
$(F(u),F(1-u))/\sqrt d$. By paper 89 section 5.2 these positive bridges converge to
Brownian bridges conditioned to stay positive. This convergence is uniform on compact subsets of
positive endpoint pairs by the converging-sequence criterion and
continuity of the Brownian kernel. This continuity also follows by
coupling ordinary Brownian bridges by linear endpoint shifts and
conditioning on positivity, since the minimum has no atom at zero
for positive endpoints. Truncate to such compacts with arbitrarily
small omitted probability. Testing bounded continuous functionals
therefore gives the corresponding mixture of positive bridges for
$F(u+d\,\cdot)/\sqrt d$.

Take any sequence $u\downarrow0$. The two random endpoints converge
almost surely to zero. The radial comparison in paper 89 section 5.3 and bounded convergence give
the excursion law as the limit of the mixtures. On the same continuous
path $F$, the restricted and rescaled functions converge uniformly to
$F$. Thus every subsequential limit is standard excursion. The word
comparison and the path coupling give the conclusion for both actual
samples.

By the formula for optimal list success in L14061, if $t/n\to u\in(0,1)$ and
$$
\frac{\log_2 L-h(n-t)-511\log_2 n}{\chi\sigma\sqrt n}\to r,
$$
the limiting success probability is
$\Pr(\sqrt{u(1-u)}\,\|G\|\le r)$ for $G$ a standard three-dimensional
normal. Continuity gives the same conclusion for moving thresholds
with that limit. The excursion argument supplies no quantitative rate.

## Conditioning on growing observations

Use the diagonal choice of $M_n$ above, postponing each increase of
precision until sufficiently late that
$$
 B_n=2^{\max(M_n,d_n)}\operatorname{lcm}(3^{M_n},q_n)=o(n^{512}).
$$
This is possible since for each fixed $M$, the modulus product
is bounded by $6^M 2^{d_n}q_n$.
Use the larger extension and modulus in the lift count and retain
both coordinates in the comparison. Reveal the larger of $r_n$
and $M_n$ bits at each end of the original word. For any fixed
interval $I\subset[0,1]$ the lift count with $x/X\in I$ in each
cell is
$$
 |I|n^{512}/B_n+O(1).
$$
The errors sum to $O(WB_n/n^{512})=o(W)$ on the positive words,
even retaining all indicated observations. Their joint law with
the word and membership in $I$ is therefore within $o(1)$ in
total variation of the accepted model with an independent
uniform real coordinate tested for membership in $I$.

Consider any sequence of observation events whose probabilities
are bounded below by a positive constant. Tightness and positivity
at each fixed interior time pass to the conditioned approximations
by domination. For the cuts at fixed fractions $u$ and $1-u$ the
outside bits include both observed blocks eventually. Conditioning
also on the extension, residue and total count leaves the middle
uniform over positive bridge fillings. The preceding identification
argument thus gives the same excursion under this conditioning on
events. The real coordinate remains independent in the model.
The interval comparison transfers the result for products of a
bounded continuous path test and an interval indicator. Tightness
and uniform continuity on compact sets then give the joint weak
limit. The actual log heights still differ uniformly from the
walk heights by a quantity tending to zero in probability, since
conditioning increases the exceptional probability by a bounded
factor.

If the claimed conditional expectations failed to converge in
$L^1$, one sign of their difference from the proposed constant
would have positive part of expectation bounded away from zero
on a subsequence. By boundedness the corresponding sign event
would have probability bounded below and a different limiting
mean along a further subsequence. This contradicts the preceding
conditioned limit.
