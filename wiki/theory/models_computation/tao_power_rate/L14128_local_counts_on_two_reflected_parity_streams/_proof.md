---
name: theory/models_computation/tao_power_rate/L14128_local_counts_on_two_reflected_parity_streams/_proof
desc: |
  Separate the terminal runs and count the candidates still
  distinct halfway through. Use both invariant labels in the
  predicted lower bounds.
tags: []
sources: []
created: 2026-12-19T19:42:55Z
updated: 2026-12-19T19:42:55Z
---

# theory/models_computation/tao_power_rate/L14128_local_counts_on_two_reflected_parity_streams/_proof

[[theory/models_computation/tao_power_rate/L14128_local_counts_on_two_reflected_parity_streams/_index|..]]

***

## 1. A local estimate before testing the component

Use binary logs and the shortcut $T(x)=(3^w x+w)/2$ for
$w=x\bmod 2$. Write $J_i(x)$ for the number of odd departures
in $i$ steps from $x$. Fix $0<u<v<1/2$, put $Q=3^d$ and take
$ud<t\le vd$. For any positive integer $A$ sample
$$
        Y\ \text{uniform on }\{1,\ldots,2^t\},\qquad
        X=A+Q(2^t-Y).
$$
Write $e,b$ for the departure words of $X,Y$ through $t$,
numbering from one. Each word separately is fair. Both inputs
are uniform modulo $2^t$ and adding $2^i$ to an input toggles
the next parity after $i$ steps while preserving the first $i$.

Write $D_i=J_i(X)-J_i(Y)$ for the displacement. The reflected
process from $(d,A)$ has level $d+D_i$ and intercept $A_i$.
Its cut event at date $t$ is $C_t=\{D_t=0,\ b_t=1\}$.
Indeed $X$ has the same first $t$ parities as $A-QY$. Apply
[[theory/models_computation/tao_power_rate/L14123_mixing_at_a_fixed_reflected_level/_proof|L14123, proof §2 (Pair)]]
with this signed input. The level stays positive since $t<d$.
Writing $V_i$ for the image of zero under the first $i$ specified
branches, we have for $0\le i\le t$
$$
 \begin{aligned}
 T^i X+3^{d+D_i}T^iY
     &=A_i+2^{t-i}3^{d+J_i(X)},\\
 A_i/3^{d+D_i}
     &=3^{J_i(Y)}2^{-i}A/Q+V_i(b)+3^{-d-D_i}V_i(e).
 \end{aligned}
$$
The extra term in the first line comes from adding $Q2^t$ to
the signed input. Thus on $D_t=0$ the positive iterate $T^tX$
gives $A_t$ modulo $3^d$. The second line uses the original $A$.

For prescribed words $U,V$ of the same length $a=o(t)$ and
any integer $r$ put $\Delta=r-|U|_1+|V|_1$, counting ones.
We first prove
$$
 \Pr(D_t=r,\ e\text{ ends in }U,\ b\text{ ends in }V)
    =4^{-a}\left(\frac{\exp(-\Delta^2/t)}{\sqrt{\pi t}}
                         +o(t^{-1/2})\right).                    \tag{1}
$$
The density in (1) is $g_t$ of variance $t/2$. The error is
uniform along all such sequences. Put $P_*=4^{-a}/\sqrt t$.
Choose the integer
$$
              R=\left\lceil t^{3/4}(a+\log(2t))^{1/4}\right\rceil .
$$
Then $R=o(t)$ and $R^2/(t(a+\log(2t)))\to\infty$. The event
that either count deviates from its mean by more than $R/2$
at any date through $t$ costs $O(t\exp(-R^2/(2t)))=o(P_*)$
by the two marginal binomial bounds.

Put $H=100$. Take $s$ a multiple of $2H$ in $[.98t,.99t]$,
$l=t-s$ and $v_i=is/H$ for $0\le i\le H$. The estimates are
uniform in this choice. Section 2 separates two terminal words
of length $l$ from sparse earlier observations. Section 3 bounds
the cost of keeping several possible counts at $s$. Section 4
uses sparse observations to test the earlier counts. In §5
we average over $s$ to control large offsets, always keeping
the date $t$ fixed.

## 2. Terminal bits and earlier observations

For $Z=X,Y$ and even starts $v'$ use
$$
 p_0=0,\qquad p_{v'}=v'/2-R\quad(v'>0),\qquad
 U_{v'}(Z)=3^{p_{v'}}2^{-v'}Z .
$$
A cell $[v',v'+b']$ reads the low word
$\lfloor U_{v'}(Z)\rfloor\bmod 2^{b'}$. All positive starts
are proportional to $t$, so $p_{v'}\ge0$ eventually. On either
row separately this word is uniform given the first $v'$ input
bits, hence also given the fraction $\{U_{v'}(Z)\}$. Indeed
the unread quotient enters with the odd multiplier $3^{p_{v'}}$.

For positivity in auxiliary floor calculations use $Z+2^t$
throughout a row. This adds $3^{p_{v'}}2^{t-v'}$ to the base.
The same holds with exponent $v'/2+j$ at a positive start for
$|j|\le R/2$, and with exponent zero at zero. All fractions,
low words and departure bits through the available length are
unchanged. After $b'$ more steps the coefficient of the lift
from a grid floor is $3^{v'/2+j+J_{b'}}2^{t-v'-b'}$, with
$J_{b'}$ taken from that floor. Thus equality of adjusted counts
at a common date gives equal coefficients. State comparisons
with that count equality are independent of the common lift.

Use the terminal cells $[s,t]$ on both rows, allowing odd $l$.
Keep also any fixed number of earlier cells ending by $s$, of
total length at most $.1t$ across both rows. As in
[[theory/models_computation/tao_power_rate/L14124_visitor_fractions_after_a_reflected_cut/_proof|L14124, proof §3]]
join touching or overlapping cells within each row into runs.
Use fixed subdivisions with lengths and positive gaps within
each row proportional to $t$. Earlier cells may read their
starting fractions to partitions into $2^{o(t)}$ intervals
for each of their own low words. At zero the fraction is zero.
Keep $f_Z=\{U_s(Z)\}$ on one such partition per row fixed
independently of the terminal words. In particular we can read
all $\lfloor 3^{R+j}f_Z\rfloor$ for integers $|j|\le R/2$ at
once, using only $2^{O(R)}$ cuts.

We claim that replacing the two terminal low words by independent
uniform words independent of all retained data costs exponentially
little in total variation. We keep the actual joint law of the
earlier readings and the two partitioned fractions. The exponent
may depend on the fixed subdivision.

### Frequencies involving a terminal run

For run $i$ starting at $w_i$ of length $b_i'$ the circle
$U_{w_i}(Z)/2^{b_i'}\bmod1$ has frequency in $Y$
$$
      C_i=c_i3^{p_{w_i}}2^{-(w_i+b_i')},\qquad
      c_i=-3^d\ (X),\quad c_i=1\ (Y).
$$
The intercept affects only the phase. All denominators divide
$2^t$. The two runs containing terminal cells start at or after
$.88t$. Choose $\lambda>0$ with $2\lambda t$ below all positive
run starts and gaps within each row and
$\sum_i(b_i'+2\lambda t)<.2t$. This is possible since the total
length is at most $.1t+2l\le .14t$. At positive starts use
indices $|h_i|\le 2^{b_i'+\lambda t}$. At zero use the discrete
indices $0,\ldots,2^{b_i'}-1$.

If either terminal run index is nonzero then $\sum_i h_i C_i$
cannot be integral for large $t$. Suppose otherwise along a
subsequence. Fix the support and omit zero terms. On each row
the valuations at two of $z_i=h_iC_i$ lie in
$$
                   [-w_i-b_i',-w_i+\lambda t].
$$
These intervals are separated by linear margins. Thus the latest
term in any nonempty fixed integral combination on that row has
uniquely least valuation eventually. In a fixed relation between
rows multiply by $2^t$. All $X$ terms become integers divisible
by $3^d$. The $Y$ side is an integer of size
$O(2^{(1+\lambda)t})=o(3^d)$ since $3^{p_{w_i}}\le 2^{w_i}$
and $d>2t$. Both sides would vanish. This excludes any fixed
rational relation even on a further subsequence.

Use coordinate forms at infinity and three. At two replace a
participating terminal coordinate form by the sum, keeping the
other coordinate forms. Fix this choice on the subsequence.
The forms at each place are independent.
For the chosen coordinate $i$ we have $|z_i|_2\ge 2^{w_i-\lambda t}$.
By integrality of the sum the product of the absolute values
of the forms is therefore at most
$$
          2^{-w_i+\lambda t}\prod_j |h_j|\le 2^{-.6t}.
$$
Indeed the factors $C_j$ cancel by the product formula. Clear
the dyadic denominators by $2^t$, leaving the product unchanged.
Since $d=O_u(t)$ the integer vector has height $2^{O_u(t)}$.
In dimension at least two apply the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
with a sufficiently small fixed exponent. This would force a
fixed rational relation on a further subsequence. In dimension
one the product is at least one. This proves nonintegrality.

### Returning to the words

Add independent Fejér noise of degree
$\lfloor 2^{b_i'+\lambda t}\rfloor-1$ at each positive start.
Keep the runs starting at zero discrete. Summation over the
complete period of $Y$ kills every retained coefficient involving
a terminal run by the nonintegrality just proved. The smoothed
law is exactly the product of two independent uniform terminal
run circles and the smoothed joint marginal of all other runs.

Within run $i$ consider a cell at $w=w_i+r$ of length $n$.
Write the base at $w_i$ as $B+2^r C+f$, where $0\le B<2^r$
and $C$ are integers and $0\le f<1$. At $w$ the base is
$$
         3^{p_w-p_{w_i}} C+3^{p_w-p_{w_i}}2^{-r}(B+f).
$$
Given $B,f$ the reading uses just $C\bmod 2^n$, with an odd
integral multiplier. The multiplier of $f$ is at most one, so
the cell floor changes at most once for a fixed low run word.
Pulling back the cell partitions thus requires only $2^{o(t)}$
cuts per low run word. The original circle at each positive start
is uniform on a grid of mesh $2^{-w_i-b_i'}$ by the odd slope.
With radius $\rho_i=2^{-b_i'-\lambda t/2}$ the mass within
that distance of any partition boundary on this circle is at
most
$$
          2^{b_i'+o(t)}O(\rho_i+2^{-w_i-b_i'}).
$$
This is exponentially small, as is the Fejér tail
$O(2^{-\lambda t/2})$ beyond $\rho_i$. The same boundary bound
holds for a continuous uniform circle. Thus on the specified
readings we may compare the original law to two independent
uniform terminal run circles times the original marginal of
the other runs, at exponentially small cost.

Within each uniform terminal run expose the starting fraction
and the first $s-w_i$ low bits. These determine all earlier
readings in that run and $f_Z$. The remaining $l$ bits give
the terminal low word by the odd multiplier $3^{p_s-p_{w_i}}$
and a known shift modulo $2^l$. Thus both terminal words in
this comparison are fair and independent of each other and
the retained readings. Taking the marginal on the retained
readings and restoring its actual law costs at most the same
error again. This proves the claimed comparison.

## 3. Keeping the possible continuations

On row $Z$ consider a block of length $n\asymp t$ starting
at even $v'>0$ with $v'+n\le t$. Fix the fraction
$f=\{U_{v'}(Z)\}$ and take a uniform
low word $W$ of length $n$ as in §2. For an integer interval
$I\subset[-R/2,R/2]$ and a fixed positive integer $M$ use the
choices
$$
 x_{j,h}=3^{R+j}W+\lfloor3^{R+j}f\rfloor+h,\qquad
 j\in I,\quad h=0,\ldots,M .
$$
Use a common positive lift of $W$ modulo $2^n$ for all choices.
If $j=J_{v'}(Z)-v'/2$ lies in $I$ and $V_{v'}\le M-1$ on this
row, some choice gives the true next $n$ departures. Indeed for
$y=3^{v'/2+j}2^{-v'}Z$,
$$
 T^{v'}Z=\lfloor y\rfloor+\lfloor\{y\}+V_{v'}\rfloor,\qquad
 y=3^{R+j}U_{v'}(Z).
$$
This gives the required input modulo $2^n$. The initial block
at $v'=0$ needs only $x_{0,0}=W$.

### Agreement on one row

Use $b$ locally for the number of steps into the block. Group
choices by equality of both
$$
                  T^b x_{j,h},\qquad j+J_b(x_{j,h}).
$$
Agreement persists. The partition depends only on $f$ and the
low $b$ bits of $W$. Indeed these bits determine the departures
so far, and at $v'>0$ the slope of the state on the unread
quotient is $3^{R+j+J_b(x_{j,h})}$. At zero it is $3^{J_b(W)}$.
Equal adjusted counts give equal slopes.
Thus the partition is unchanged by the common lift. Select
one representative per class using only the exposed data. Each
representative has fair remaining departures by the odd slope
and parity lifting. Representatives on one row can be dependent.

Write $N_b$ for the number of classes and $|I|$ for the number
of integers in a nonempty interval. Uniformly in $f$ and
$0\le b\le n$,
$$
                 \mathbb E(N_b-1)\ll_M |I|/\sqrt{1+b}.          \tag{2}
$$
Join consecutive $j$ at $h=0$ and consecutive $h$ at each $j$.
The former edges compare $x_{j,0}$ and $3x_{j,0}+c$ with
$c\in\{0,1,2\}$. The latter compare integers differing by one.
By [[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_proof|L13794, proof §1]]
from [[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]],
each edge fails agreement with probability $O((1+b)^{-1/2})$.
In the tripling case the count equality there is
$1+J_b(x_{j+1,0})=J_b(x_{j,0})$, exactly the adjustment here.
Removing the failed edges from this tree leaves at least $N_b$
components. Thus $N_b-1$ is bounded by the number of failures
among $(M+1)|I|-1$ edges, proving (2).

### Terminal tests

At fixed fractions take independent uniform terminal words of
length $l$ on the two rows. A pair of inputs $x_X,x_Y$ with
indices $j_X,j_Y$ passes if the departures end in $U,V$ and
$$
            j_X+J_l(x_X)-j_Y-J_l(x_Y)=r .
$$
Expose $b=\lfloor l/2\rfloor$ bits on each row. Since $a=o(t)$,
the suffixes are still ahead. The test is constant on each
pair of classes. For each pair of representatives the remaining
words are conditionally independent and fair. The probability
of passing is at most $4^{-a}\max\pi_{2(l-b-a)}\ll P_*$, by
complementing the free bits on one row. Here $\pi_n$ denotes
the fair binomial mass, extended by zero.

The class counts $N_b^X,N_b^Y$ are independent at fixed fractions.
If $|I_X|,|I_Y|\le 1+L\sqrt t$, (2) gives
$\mathbb E(N_b^XN_b^Y)\le(1+C_M(L+t^{-1/2}))^2$. Summing the
conditional bound over class pairs gives
$$
          \Pr(\text{some pair passes})\ll_M(1+L)^2P_* .        \tag{3}
$$
For $L=\delta$ with $0<\delta<1$, the expected number of class
pairs beyond the one containing a prescribed pair is
$O_M(\delta+t^{-1/2})$. Thus testing some pair instead of the
prescribed pair adds at most $O_M(\delta+t^{-1/2})P_*$ to the
probability. Requiring each row to have just one class by halfway
loses at most this much of the prescribed pair's success mass.
Indeed the probability of more than one class pair is bounded by
the expected excess, and the conditional peak bound still applies.

For a pair prescribed before exposure, the exact probability
of passing is
$$
 \begin{aligned}
 &4^{-a}\pi_{2(l-a)}(l-a+\Delta-j_X+j_Y)\\
 &\qquad=4^{-a}g_l(\Delta-j_X+j_Y)+o(P_*),\qquad
 g_n(z)=\frac{\exp(-z^2/n)}{\sqrt{\pi n}} .
 \end{aligned}                                                \tag{4}
$$
This time complement all $l-a$ free bits of the second row.
For $m=l-a$ use Stirling's formula at deviations at most $m^{3/5}$
and the binomial tail beyond. This gives $g_m$ up to $o(t^{-1/2})$
uniformly. Its difference from $g_l$ is $O(a/l^{3/2})$ by
differentiation in the variance since $a=o(l)$.

### Large increments

For an earlier block and $|I|\le 1+4L\sqrt t$, $L\ge1$, we have
$$
 \Pr\left(\max_{j,h}|J_n(x_{j,h})-n/2|\ge L\sqrt t/H\right)
        \ll_M (1+L)\exp(-cL^2).                               \tag{5}
$$
This includes the single choice at zero. Use the successive ages
$b_i=\lfloor n2^{-i}\rfloor$ down to the first zero. On the piece
from $b_{i+1}$ to $b_i$ test the absolute centered increment against
$(1-2^{-1/4})2^{-i/4}L\sqrt t/H$. These thresholds sum to at
most $L\sqrt t/H$, so some test must pass on the event in (5).

Expose only through $b_{i+1}$. Choices in one class then give
identical increments on this piece even when their earlier raw
counts differ. By (2) the expected number of trials is
$O_M((1+L)2^{i/2})$ since $1+b_{i+1}\gg t2^{-i}$, including
the last piece. Its length is $O(t2^{-i})$. Hoeffding's
inequality on the free bits of each representative and a union
bound give a total cost on this piece of
$$
           O_M((1+L)2^{i/2}\exp(-c' L^2 2^{i/2})).
$$
Summing gives (5), with constants allowed to depend on $H$ and
the fixed block proportions.

## 4. Earlier counts under a terminal test

Let $\Phi$ be an indicator on the two terminal low words and the
partitions of $f_X,f_Y$ in §2. Fix the partitions independently
of those words. Write $q=q(f_X,f_Y)$ for its mean on independent
uniform terminal words at the given fractions. Suppose $q\le CP_*$
everywhere for fixed $C$. For $Z=X,Y$ let $F_Z$ be any indicator
of $J_s(Z)-s/2$ and the last $k=o(t)$ departure bits through $s$.
Then
$$
              \mathbb E[F_X F_Y(\Phi-q)]=o(P_*).                \tag{6}
$$
The two earlier counts keep their actual joint law.

For every nonnegative bounded test $B$ of earlier cells fitting
§2 we have
$$
 \begin{aligned}
 |\mathbb E[B(\Phi-q)]|&\ll \|B\|_\infty 2^{-c t},\\
 \mathbb E[B(\Phi+q)]&\le 2C P_*\mathbb E B
                           +O(\|B\|_\infty 2^{-c t}).
 \end{aligned}                                                 \tag{7}
$$
Indeed §2 keeps the earlier data and the partitioned fractions.
The first bound holds also for signed tests and does not use
the bound on $q$. The exponent $c>0$ can depend on the fixed
subdivision. Put $\rho=(\Phi+q)/P_*$. Its mean is bounded since
$P_*^{-1}=2^{o(t)}$. We approximate each $F_Z$ in the norm
$\|G\|_{2,\rho}=(\mathbb E[\rho|G|^2])^{1/2}$ by a finite sum of bounded
terms, each using less than $.03t$ earlier bits on its row.

### Rounding one row

Use the $H$ intervals $[v_i,v_{i+1}]$ of length $n=s/H$ and
the common lift of §2 on this row for positivity.

At $v'=v_i$ start the interval at
$$
 x=x(v',j)=\lfloor 3^{v'/2+j}2^{-v'}Z\rfloor,\qquad
 y=j+J_n(x)-n/2 .
$$
Use $j=0$ at zero. Round $y$ to an integer $j'$ on a finite
grid in units of $\sqrt t$, clipping outside its range. In the
last interval use $y$ without rounding and test it together with
the last $k$ departures from this interval. All input lists have
fixed size and $|j|=O(\sqrt t)$.

We check the delay estimate of
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_proof|L13794, proof §3 (5)]]
on the single row. Given the fraction of $U_{v'}(Z)$, the low
bits of its floor through $t-v'$ places are uniform. Indeed each
row is uniform modulo $2^t$ and the multiplier on the quotient
above $v'$ bits is odd. Thus $x$ gives fair departures. Given
also the first $n$ base bits, put $x'=x(v'+n,j')$. On the
remaining quotient $T^n x$ and $x'$ have odd integral slopes
of ratio $A'=3^{y-j'}$. On covered outputs $P=3^{J_n(x)}2^{-n}<1$
for large $t$, since $y,j=O(\sqrt t)$. For the fractions $\omega$
and $\omega'$ lost in the floors giving $x$ and $x'$ we have
$$
     \frac{|T^n x-A'x'|}{1+A'}
        =\frac{|V_n-P\omega+A'\omega'|}{1+A'}\le V_n+1 ,
$$
where $V_n$ is the affine offset from $x$. Its square root has
bounded expectation by the geometric sum of suffix half moments
with ratio $(1+\sqrt3)/(2\sqrt2)<1$.

Use an even delay $r_0=2\lfloor n/4\rfloor$. For rounding within
$\eta\sqrt t+1$, the probability of coverage and failure of
$$
 T^{n+r_0}x=T^{r_0}x',\qquad
 y+J_{r_0}(T^n x)=j'+J_{r_0}(x')
$$
is $O(\eta+t^{-1/2})$. Indeed apply
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]]
as in L13794, proof §1, on the fresh delay bits. Average
$O((1+|y-j'|+\sqrt{1+V_n})/\sqrt{r_0})$ on coverage. The
failure test reads one run of length $n+r_0<.015t$. Indeed the
first floor needs at most $3^{2R}$ fractional pieces at a
positive start. On each piece the second floor needs at most
one further cut since $3^{n/2+j'-j}2^{-n}<1$. At zero the
fraction is fixed. The adjusted equality removes dependence on
all higher bits.

As in L13794, proof §6, given each incoming list enlarge the
next grid range by the binomial tail bound, then decrease its
mesh. Thus the sum of clipping and delay failure probabilities
over all deterministic inputs can be made arbitrarily small.
By (7) the same holds with weight $\rho$, applying it separately
to each local event. On success each change preserves the
adjusted final count and the last $k$ bits, since even the last
delay ends before those bits. Hence the grid test approximates
$F_Z$ to arbitrary accuracy in the stated norm.

### Projection within an interval

Expand the grid test over its finitely many histories. Each
factor in one product tests a single interval at a deterministic
input. Subdivide it into $n_0$ nearly equal even cells, fixing
$n_0$ as $t$ grows. The cell words are exactly independent and
uniform on this row by the odd multipliers of §2 on successive
groups of input bits. Use the composition of
[[theory/models_computation/tao_power_rate/L14123_mixing_at_a_fixed_reflected_level/_proof|L14123, proof §6]].
Start at $j$. At a positive cell start with word $w$ of length
$L$ send
$$
            \beta\longmapsto \beta+J_L(3^{R+\beta}w)-L/2
$$
on $|\beta|\le R$, fixing other inputs. Use positive word lifts.
At zero start with $J_L(w)-L/2$. Keep also the last $k$ bits
of the final cell when requested, assigning arbitrary bits if
the input is outside the range.

Here $R=o(t)$ and $R/\sqrt t\to\infty$. Write $o_{n_0}(1)$ for
errors tending to zero with $t$ at fixed $n_0$. Follow the
trajectory of $x$ from the interval start. At elapsed time
$u'$ at a cell boundary write $\beta=j+J_{u'}(x)-u'/2$. Except on
$o_{n_0}(1)$ mass, $|\beta|\le R/2$ and $V_{u'}\le t^4$ by the
binomial and half moment bounds. At each such boundary compare
$T^{u'}x$ with $3^{R+\beta}\lfloor U_{v'+u'}(Z)\rfloor$ when the
cell start is positive. Their difference has magnitude at most
$t^4+1+3^{2R}$ by the two floor errors and the affine formula.
Indeed $3^{J_{u'}(x)}2^{-u'}\le1$ at retained positive elapsed
times. At elapsed time zero just use the initial floor error.
Both inputs have the same odd slope on the unread quotient,
namely $3^{v'/2+j+J_{u'}(x)}$ on the quotient of $Z$.
Test the bounds at this boundary before exposing the next bits.
The displacement bound of L13744(b1) gives equal states and
counts by halfway through the next cell except at cost
$O(\sqrt{(1+R)/L})=o_{n_0}(1)$. Thus the composition agrees
with the single interval test up to $o_{n_0}(1)$, including
the last bits since $k=o(L)$.

For a nonempty common suffix of cells of total length $L'$ after
a resampled cell, two entering exponents $|\beta|,|\beta'|\le R/4$
give the same final exponent and last bits except at cost
$$
             O((1+|\beta-\beta'|)/\sqrt{L'})+o_{n_0}(1).
$$
As in [[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_proof|L13794, proof §4 (6)]],
generate the suffix words from a single uniform $L'$-bit input
$z$ using $\lfloor3^{u'/2}2^{-u'}z\rfloor$ at relative starts
$u'$. These words have the product law. The preceding boundary
argument applies to both true paths from $3^{R+\beta}z$ and
$3^{R+\beta'}z$, uniformly on the stated range. Compare the
two inputs by L13744(b1) through half the suffix, leaving room
for the last $k$ bits. Their adjusted counts agree on absorption.

Write $G$ for the composed test and $G^{(i)}$ for its value
after resampling word $i$. Given the previous words the two
increments are centered binomials or both zero. Thus the outputs
of this cell differ in mean absolute value by $O(\sqrt{n/n_0})$.
Both lie in the stated range except on $o_{n_0}(1)$ mass since
the total variance of the increments is at most $n/4$. Given
these outputs the suffix words are still independent and fair.
For $i<n_0$ we have $L'\asymp (n_0-i)n/n_0$, so the mean squared
change is $O((n_0-i)^{-1/2})+o_{n_0}(1)$. Charge one at the
last cell. The leading constants here are independent of $n_0$.
For the orthogonal components $G_S$ on subsets of words,
$$
  2\sum_S |S|\|G_S\|_2^2
    =\sum_i\mathbb E|G-G^{(i)}|^2\ll\sqrt{n_0}+o_{n_0}(1).
$$
Indeed apply one minus averaging in each word in $S$ and average
in the others. The projections commute and resampling counts
twice the squared norm of each component using that word.
Keeping $|S|\le n_0^{3/4}$ costs $O(n_0^{-1/8})+o_{n_0}(1)$
in second norm. Every component is bounded by $2^{n_0}$.

The squared difference of the original factor and this projection
is readable on the whole interval with the fractional cuts of §2.
By (7) its weighted mean is bounded by $2C$ times its ordinary
mean plus $o_{n_0}(1)$. Thus the error is arbitrarily small in
the weighted norm. Replace the factors in order, choosing each
precision after bounding the preceding projections in supremum
norm. All later indicators are bounded by one. Choose subdivisions
fine enough that each retained term uses less than $.03t/H$ bits,
since its length is at most $n n_0^{-1/4}+O(n_0^{3/4})$. Use
consistent even rounding of the finitely many subdivision points.
This gives the asserted finite approximation on one row.

Replace $F_X,F_Y$ in (6) by the two approximations. Weighted
Cauchy-Schwarz bounds the cost in units $P_*$ to arbitrary
accuracy since both weighted norms stay bounded. Each expanded
term now uses less than $.06t$ earlier bits. Apply the first
bound in (7) to each at the fixed precisions and let $t$ grow.
This proves (6).

## 5. Central counts and tails

Write $E$ for the event in (1), $\mathcal S$ for the list of
allowed $s$, and $j_{Z,i}=J_{v_i}(Z)-v_i/2$. Call $s$ eligible
if on both rows $V_{v_i}\le M-1$ for every $i$. We first bound
the contribution from eligible splits, then show why they
suffice for an upper bound at the prescribed date $t$.

### Central counts

Fix $L\ge1$, $0<\delta<1$. For a given $s$ consider eligible
outcomes with $\max_{Z,i}|j_{Z,i}|\le L\sqrt t$. Partition the
integers in this range into bins of size at most $1+\delta\sqrt t$
using $O(1+L/\delta)$ bins. For large $t$ these lie inside
$[-R/2,R/2]$. In each pair of bins for $j_{X,H},j_{Y,H}$ let
$\Phi$ test whether some pair from these bins and shifts through
$M$ passes the terminal test. Use the common fraction partitions
of §2 for every trial. On the outcomes under consideration $E$
implies this test. Keep just the two bin indicators with $\Phi$,
dropping eligibility and the earlier count restrictions.

By (3) we can apply (6) to replace $\Phi$ by $q$. At each pair
of fractions compare to a fixed pair in the bins by §3. The
error $O_M(\delta+t^{-1/2})P_*$ is multiplied by the **actual**
bin probability, and these probabilities sum to at most one.
In (4) replace $j_X-j_Y$ by $D_s$ in the bins at cost
$O(\delta)P_*$ since $\sup|g_l'|\ll 1/t$. Sum the $o(P_*)$
errors over the fixed list and enlarge the nonnegative main
term to all counts. The upper bound is
$$
        4^{-a}\mathbb E g_l(\Delta-D_s)
                   +O_M(\delta)P_*+o(P_*).                     \tag{8}
$$

### Large counts

Discard the global exception of §1 at cost $o(P_*)$. For a shell
$$
 L'\sqrt t<\max_{Z,i}|j_{Z,i}|\le2L'\sqrt t,\qquad
 L'=2^kL,\quad k\ge0,
$$
use the integer interval $[-2L'\sqrt t,2L'\sqrt t]$ intersected
with $[-R/2,R/2]$. One of the $2H$ ordinary blocks has absolute
centered increment greater than $L'\sqrt t/H$ by telescoping.
Test each block for such an increment using all choices from
this interval and shifts through $M$. For eligible $s$ these
trials include the true input modulo $2^{s/H}$. The test uses
one earlier cell and has marginal probability
$O_M((1+L')\exp(-cL'^2))$ by (5), since its low word is uniform
given the fraction on that row.

Use the same enlarged interval on both terminal rows. Apply the
first comparison in (7) directly to the earlier cell test and
the terminal union, then bound $q$ by (3). The cost of the shell
for eligible $s$ and $E$ is at most
$$
        O_M((1+L')^3\exp(-cL'^2))P_*+O(2^{-c't}).
$$
The absolute comparison error is uniform over shells. The tests
are bounded by one, the cell locations are fixed for each $s$
and the cuts for all $|j|\le R/2$ fit the same partitions. This
uses no growing bound on $q/P_*$ in (6). There are $O(\log t)$
nonempty shells. The sum in units $P_*$ tends to zero as $t$
grows and then $L$ grows at fixed $M$.

### Large offsets

Fix $0<\epsilon<1/2$. On one row write $Z'_i=\log(V_i+C)$
with $C\ge1$. Given the past on this row, the two equiprobable
ratios for $V_i+C$ are
$$
 1-z/2,\qquad 1+z/2+1/(2(V_i+C)),\qquad z=V_i/(V_i+C).
$$
Both lie in $[1/2,2]$. Their product is at most
$1-z^2/4+1/(2C)$. The conditional mean $\mu_i$ of the log
increment therefore satisfies
$$
 \mu_i\le\frac{1}{4C\ln 2}-\frac{[V_i\ge C]}{32\ln 2},
$$
using $\ln(1+x)\le x$ and $z\ge1/2$ when $V_i\ge C$.
The martingale $\mathcal M_n=Z'_n-Z'_0-\sum_{i<n}\mu_i$
has increments bounded by two. Since $Z'_t\ge Z'_0$,
$$
 \frac{\#\{i<t\mid V_i\ge C\}}{32\ln 2}
          \le \frac{t}{4C\ln 2}+\mathcal M_t .
$$
For any fixed $\eta>0$ choose $C\ge16/\eta$. More than $\eta t$
such dates force $\mathcal M_t\ge\eta t/(64\ln 2)$, of probability
$O(\exp(-c_\eta t))$ by the bounded martingale difference inequality.

Use both marginal bounds and take $M>C+1$. For each $i>0$
the map $s\mapsto v_i$ is injective and $v_i<t$. At zero the
offset vanishes. Choose $\eta$ so $2H\eta t\le\epsilon|\mathcal S|$,
possible since $|\mathcal S|\gg t$. Thus outside the exceptional
set at least a $1-\epsilon$ fraction of splits are eligible.
The event $E$ is the same for every split, so
$$
 (1-\epsilon)\Pr(E)\le
 \frac{1}{|\mathcal S|}\sum_{s\in\mathcal S}
 \Pr(E,\ s\text{ eligible})+o(P_*).
$$
Only the internal split was averaged.

### Lower bound

Fix one split and use central bins only at $s$. For each row also
require the offset from zero of the last
$k=\lceil\sqrt{t(a+\log(2t))}\rceil$ departures up to $s$ to be
at most $M-2$. The omitted part of $V_s$ is $V_{s-k}$ times
the suffix slope. Its expected square root is $O(\chi^k)$ by
independence within the row and the half moment bound in
[[theory/models_computation/tao_power_rate/L14124_visitor_fractions_after_a_reflected_cut/_proof|L14124, proof §1 (2)]],
where $\chi=(1+\sqrt3)/(2\sqrt2)<1$. Since $k=o(t)$ and
$k/(a+\log(2t))\to\infty$, this omitted part exceeds one with
probability $o(P_*)$. Each suffix test rejects marginal mass
$O(M^{-1/2})$.

In each pair of bins let $\Phi$ require a fixed pair to pass
and all choices on each row to agree by halfway. With the bin
and offset tests this implies $E$ outside the omitted error.
By (6) we may use $q$ with the joint bin and suffix indicators.
Now (2) to (4) and the derivative estimate give the main term
of (8) on the retained outcomes, up to $O_M(\delta)P_*+o(P_*)$.
Only now extend the main term to all outcomes, charging rejected
suffixes and count tails. Since $\sup g_l\ll t^{-1/2}$ and the
marginal counts have variance $s/4$, the lower bound is
$$
 4^{-a}\mathbb E g_l(\Delta-D_s)
       -\big[O_M(\delta)+O(M^{-1/2}+L^{-2})+o(1)\big]P_* .
$$

### The clock

By [[theory/models_computation/tao_power_rate/L14123_mixing_at_a_fixed_reflected_level/_proof|L14123, proof §2]],
$D_s/\sqrt s$ tends in law to a centered normal of variance
$1/2$ along all allowed sequences. Its clock argument uses
[[theory/models_computation/tao_power_rate/L14102_affine_correlations_of_one_parity_bit/_index|L14102 (1)]]
at each restart. The slope $-3^{d+D_i}$ is $5$ or $7$ modulo
eight, outside the powers of three, and the unread quotient
is uniform at the required binary precision. Thus no bound on
the size of $A$ enters this limit.

It follows uniformly that
$$
             \mathbb E g_l(\Delta-D_s)=g_t(\Delta)+o(t^{-1/2}).
$$
Indeed pass to a subsequence on which $s/t$ converges. If
$\Delta/\sqrt t$ has a finite limit, multiply by $\sqrt t$ and
use weak convergence with the bounded Gaussian kernels. Their
variances add to $1/2$ in the scaled variable. If instead
$|\Delta|/\sqrt t\to\infty$, tightness gives zero on both sides
after scaling. These alternatives suffice by subsequences.

For given $\epsilon$ take $M$ large enough for eligibility and
the lower bound, then $L$ large, then $\delta$ small. Take the
projection errors arbitrarily small for these fixed bin lists.
Let $t$ grow first. Since $4^{-a}\sup g_t=O(P_*)$, division by
$1-\epsilon$ in the upper bound costs only $O(\epsilon)P_*$
on the main term. Sending the tolerances to zero proves (1).

## 6. Both counts and the order of conditioning

Write $h_n(x)=\sqrt{2/(\pi n)}\exp(-2x^2/n)$. Given integers
$j_X,j_Y$, put $z_X=j_X-t/2-(|U|_1-a/2)$ and
$z_Y=j_Y-t/2-(|V|_1-a/2)$. Then
$$
 \begin{aligned}
 &\Pr(J_t(X)=j_X,\ J_t(Y)=j_Y,\
              e\text{ ends in }U,\ b\text{ ends in }V)\\
 &\hspace{12mm}=4^{-a}\big(h_t(z_X)h_t(z_Y)+o(t^{-1})\big).
 \end{aligned}                                                 \tag{9}
$$

To prove this, replace $P_*$ throughout §§1 to 5 by $4^{-a}/t$.
The initial count tail is still negligible. Each remaining pair
in §3 now pays two independent binomial peaks on the second half,
after reserving both suffixes. In (4) the linear combination of
the free counts is replaced by their two individual values. For
representatives with incoming centered counts $j'_X,j'_Y$ the
product of their fair probabilities, apart from $4^{-a}$, is
$$
          h_l(z_X-j'_X)h_l(z_Y-j'_Y)+o(1/t).
$$
Indeed each free count has $l-a$ trials and $a=o(l)$. The
individual uniform local limits cost $o(1/\sqrt t)$ each
against the opposite peak. Both partial derivatives of the
product are $O(t^{-3/2})$. Moving from representatives to the
actual inputs in the central bins thus costs $O(\delta)P_*$
in total, up to $o(P_*)$. The bounds for extra pairs, earlier
tests and large offsets apply with the new $P_*$, since the
only use of the original peak was in the estimate for a
remaining pair. The last convolution now uses the joint limit
of the two centered counts at $s$ from L14123, proof §2.
After division by $\sqrt s$ both limiting variances are $1/4$
and the limits are independent. Pass to subsequences on which
both standardized arguments converge in the extended real line.
Convolving gives (9), using tightness if either limit is infinite.

### An equivalent observation at the beginning of the words

Put $n=t-a$. Let $u_U,u_V$ be the residues modulo $2^a$
producing $U,V$ respectively. They exist uniquely by the
triangular parity rule of §1. Put $k=r-|U|_1+|V|_1$. We may
restrict to $|k|\le n$ since beyond this range the event is
empty and the Gaussian is negligible. Then
$$
 \begin{aligned}
 &\Pr(D_t=r,\ e\text{ ends in }U,\ b\text{ ends in }V)\\
 &\hspace{6mm}=2^{-a}\Pr(D_n=k,\
                 A_n\equiv u_U+3^{d+k}u_V\bmod 2^a).
 \end{aligned}                                                 \tag{10}
$$
Given the first $n$ input bits, the remaining bits make
$T^nY$ uniform modulo $2^a$. The first identity of §1 determines
$T^nX$ from it there. The same calculation works when both
counts are fixed, subtracting the suffix counts separately.

As $u_U$ varies, (1) and (10) therefore give, uniformly in
the residue $c$ and the integer $k$,
$$
          2^a\Pr(D_n=k,\ A_n\equiv c\bmod 2^a)
                       =g_n(k)+o(n^{-1/2}).
$$
Indeed $n/t\to1$, so $\sup_k|g_n(k)-g_t(k)|=o(n^{-1/2})$.
Use a slightly enlarged fixed band for the reverse substitution
$t=n+a$. Likewise (9) gives $h_n(i-n/2)h_n(j-n/2)+o(1/n)$
for $2^a$ times the joint probability of the residue and counts
$i,j$ at $n$.

Conditioned on central counts at $n$, each within a fixed
multiple of $\sqrt n$ of $n/2$, every pair of next words
has probability $(1+o(1))4^{-a}$. Use (9) at $n$ without
suffixes for the denominator and at $n+a$ with the required
count increments for the numerator. This allows any imbalance
in these next words. It does not condition on the entire past,
which would fix $A_n$.

If instead we require $D_t=0$ at the **end** of the words,
(1) gives conditional word mass
$$
          4^{-a}\left(\exp(-(|U|_1-|V|_1)^2/t)+o(1)\right).
$$
The ratio to $4^{-a}$ tends to one uniformly over all words
exactly when $a=o(\sqrt t)$, as witnessed in the other direction
by $U=1^a,V=0^a$. The total variation distance still tends to
zero throughout $a=o(t)$ by averaging over two independent
fair words, whose count difference has second moment $a/2$.

## 7. A specified first word with a real test

Now assume $1\le A\le 3^d2^{a_d}$ with $a_d=o(d)$ nonnegative.
Take $B>0$ fixed, $d^{-B}\le w\le1$ and any interval $I$ of
length at most $w$. Use the cut $C_t=\{D_t=0,\ b_t=1\}$.
Put $E_U=\{e\text{ ends in }U\}$ and $z_U=|U|_1-a/2$.
Write $p$ for the ordinary density hitting one. We prove
$$
 \begin{aligned}
 &\Pr(C_t,E_U,\ A_t/3^d\in I,\ A_t\text{ misses one})\\
 &\hspace{8mm}=2^{-a}\left(\frac{1-p}{2}g_t(z_U)\int_I\psi
                             +o(w/\sqrt t)\right).              \tag{11}
 \end{aligned}
$$
Use units $P=2^{-a}w/\sqrt t$. First omit the miss test.
Let $h=\lceil\sqrt{d(a+\log d)}\rceil$, so $h=o(t)$ and
$h/(a+\log d)\to\infty$. On a cut use §1 to replace
$A_t/3^d$ by the offset from zero on the last $h$ bits
of $b$. For $D_1>B+3$ a displacement beyond $d^{-D_1}$ costs
$o(P)$ in probability. Indeed the expected square root of a
fair slope is $\chi=(1+\sqrt3)/(2\sqrt2)<1$. Fair offsets
have bounded half moments by the square root inequality.
The discarded terms have total half moment
$O(\chi^h+2^{a_d/2}\chi^t+3^{-d/2})$ on the cut, by bounding
each with its unconditional marginal. Enlarge or trim $I$
by $d^{-D_1}$ at both ends.

Apply (1) with suffix length $h$ and $r=0$, summing over the
$h-a$ extra first bits and all allowed second words ending
in one. Under the product of the two fair word laws this
selection costs $O(2^{-a}w)$. Indeed drive the same last $h$
steps from an independent draw with the stationary density $f$
of [[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786 (1)]]. The output with last bit one has density
$\psi(y)=2f((2y-1)/3)/3$ conditional on that bit. It is bounded.
The discrepancy costs $O(d^{-D_1}+d^{D_1/2}\chi^h)$ before
multiplying by $2^{-a}$, by contraction and the boundary
estimate. Thus the uniform errors in (1) sum to $o(P)$.

In this fair product sum shorten the real test again to
$k=\lfloor d^{1/4}\rfloor$ last driver bits. By the same coupling
the cost is $o(w)$ times $2^{-a}\sup g_t$. Given $U$, the
mean absolute deviation of the Gaussian argument from $-z_U$,
weighted by the shortened test, is $O(w(\sqrt h+k))$. The
extra $h-a$ first bits and the $h-k$ earlier driver bits
are independent and fair, and the remaining count deviation
is bounded by $k$. Since $\sup|g_t'|=O(1/t)$, replacing the
argument costs $o(P)$. The driver probability is
$\frac12\int_I\psi+o(w)$. This proves the unmarked formula
with coefficient $1/2$ in place of $(1-p)/2$.

### Lower bounds for both labels

It remains to get the lower bound of (11) and the corresponding
one with $p$ for hits. Their sum is the unmarked main term, so
subtraction will prove (11). We may assume $|z_U|\le L\sqrt t$
for fixed $L$, since on subsequences with $|z_U|/\sqrt t\to\infty$
the unmarked mass is $o(P)$.

Use [[theory/models_computation/tao_power_rate/L14127_lower_bounds_on_thin_intervals_at_reflected_cuts/_proof|L14127, proof §§5 to 10]], with its local notation.
The proof there works for either invariant indicator. For hits
subtract the ordinary interval mean (2a) from one, and in (9b)
take the complement on positive integers. Only positive inputs
occur on the support in that step. We detail the changes needed
to keep the small factor $2^{-a}$ in the error.

* In §5 test that active departures $i-a+1,\ldots,i$ equal
  $U$ in place of the trit test. Use the present $h$ in both
  driver readings. Keep this test as an indicator and identify
  it with $E_U$ only on certified paths.
  The fair suffix weight $G_t(b)$ becomes $2^{-a}$ times
  the trimmed real test with last bit one. Its mean is
  $O(2^{-a}w)$. The free count in (5a) still has length
  $i-r_0-a\gg K$ since $a=o(K)$ at fixed $\xi$. For (5b)
  fix the active word and last $h$ fresh bits, pay the free
  driver peak, then average both indicators. The bound is
  $O_u(P)$, with the constant independent of $\xi$. The real
  trimming error costs $o(P)$ since $h/(a+\log d)\to\infty$.
* In §6 the projection (6a) holds for every active indicator.
  Each exponential remainder at fixed mesh is $o(P)$. For
  clipping the active increment in the local fair comparison,
  fix $U$ and split the first $i-a$ bits in halves. The last
  $l-i$ bits give a third block. Enlarge the fixed grid range
  for the deterministic shift $z_U=O_{L,\xi}(\sqrt K)$. Test
  any large deviation on one block, reserving another of the
  first two for the peak. Thus the tail is multiplied by
  $O_l(2^{-a}w/\sqrt K)$ after averaging the driver. Keep
  this factor also on deviations beyond $K^{2/3}$.
* For the delay bound in §6 split the active offset at $i$.
  The offset of the last $l-i$ bits is independent of the
  test and has bounded half moment. Given $U$, the earlier
  offset has half moment $O((3/2)^{a/2})$ by the fair bound
  before those bits. Its remaining contribution costs at most
  $O(\chi^{l-i}(3/2)^{a/2})$ in half moment, exponentially
  small since $l-i\asymp K$. Transfer only the bounded failure
  test. Incoming and later failures use (5a) as before.
* The first driver comparison (7a) reads the whole active
  word. It permits the last $h=o(K)$ driver bits because they
  fit in the last half of every fixed final subdivision, and
  shortening a common suffix by $h$ preserves its proportional
  length. The discarded first driver offset in §8 costs
  $O(\chi^h)=o(P)$. Apply the new (5b) on the remaining count,
  offset and coupling failures. The common first input is
  retained by the coupling, which ends at $K+\ell<t-a$.
  The incoming comparison on the first row gives agreement
  by $s+r_0<t-a$. The prescribed bits are therefore those
  of the actual first row throughout the suffix.
* In §9 the ideal weight for this one suffix at each driver
  word is $O_l(2^{-a}/\sqrt K)$. Keep that factor on the
  boundary errors, the summed density comparison (9a), the
  driver count tail and the ordinary mean (9b). The interval
  is common across counts and the shift of the active count
  changes none of these bounds.

In §10 retain $2^{-a}\pi_{i-a}(k'-|U|_1)$ for required count
$k'$ through $i$. The peak and adjacent difference bounds on
$i-a$ pay for removing incoming clipping and rounding with
the multiplier $O(2^{-a}w)$. The first count now uses $t-a$
free bits. Complementing the first $p'-1$ fresh driver bits
gives exactly
$$
        2^{-a-1}\pi_{2t-K-a-1}(c+p'-|U|_1).
$$
The deviation from its center is $c-K/2+1/2-z_U$. By Stirling
this is $2^{-a-1}(g_t(z_U)+o(t^{-1/2}))$ in the iterated limit
$d\to\infty$ then $\xi\downarrow0$ at fixed $L,B_0$. Use the
order of tolerance choices in §10 there, with the enlarged
range at each fixed $\xi$. This proves both required lower
bounds and completes (11).

## 8. Individual residues

Take independent positive gaps of law $2^{-g}$ at $g\ge1$.
Let $H_i$ be their partial sums with $H_0=0$ and set
$$
 Z_m=\sum_{i=1}^m3^{i-1}2^{-H_i}\pmod{3^m},\qquad
 \lambda_m(z)=\Pr(Z_m=z),\qquad
 \omega_{t,m}(z)=\mathbb E[{\bf1}_{Z_m=z}\exp(-(m-H_m/2)^2/t)],
$$
using the inverse of two. Use the one-point law at $m=0$.
Let $M_{A,t,z}(I)$ be the mass of misses as in L14127 (1).
For $m=o(d)$, uniformly on the support of $\lambda_m$,
$$
 M_{A,t,z}(I)=\frac{1-p}{2\sqrt{\pi t}}\omega_{t,m}(z)\int_I\psi
               +o(\lambda_m(z)w/\sqrt t).                      \tag{12}
$$

Indeed every unit $z$ has $\lambda_m(z)\ge2^{-6m}$.
Choose $1\le g\le6$ making $2^g z\equiv4\bmod9$ on a unit
lift, since two generates the units modulo nine. Repeat from
$(2^g z-1)/3$, again a unit, for a total of $m$ steps.

Take $a=24m+\lceil d^{1/4}\rceil$. Fewer than $m$ ones in
the last $a$ first-row bits cost at most $2^{-a/2}$ by the
fair binomial bound since the binary entropy at $1/24$ is
less than $1/2$. This is $o(2^{-6m}w/\sqrt t)$. Otherwise
those bits determine $T^t X$ modulo $3^m$ by erasing the
input coefficient, hence also $A_t$ there on a cut.
Reading backwards to the $m$th one gives exactly $Z_m$.

Apply (11) separately to the words giving $z$. Their fair
probabilities sum to at most $\lambda_m(z)$ by extending
backwards with fair bits. After the first $H_m\le a$ bits
in this reading, the remaining bits are independent and fair.
Their centered count has first absolute moment at most $\sqrt a$.
The function $\exp(-x^2/t)$ has derivative $O(1/\sqrt t)$, so
replacing $z_U$ by $m-H_m/2$ in that factor costs at most
$O(\lambda_m(z)\sqrt{a/t})$ in the weighted coefficient.
The omitted event $H_m>a$ costs at most the same shortage
bound. This proves (12) and similarly its hit and unmarked
versions.

For $m=o(\sqrt t)$ we have $a=o(\sqrt t)$ and hence
$\omega_{t,m}(z)=(1+o(1))\lambda_m(z)$ uniformly on the
support. For $m=O(\sqrt t)$ the same truncation bounds the
ratio below by a positive constant.

Finally $\sum_z(\lambda_m(z)-\omega_{t,m}(z))\le m/(2t)$
since $H_m$ has mean $2m$ and variance $2m$. For $m>0$ no
nonunit occurs in the gap law. Even summing the shortage
bound over all $3^m$ possible residues costs $o(w/\sqrt t)$.
Thus over the entire stated range of starts and $m=o(d)$,
$$
 \sum_z\sup_A\sup_{|I|\le w}
     \left|M_{A,t,z}(I)-\frac{(1-p)\lambda_m(z)}{2\sqrt{\pi t}}
                          \int_I\psi\right|=o(w/\sqrt t).
$$
This permits minimizing the mass over all allowed starts
separately for each residue.
