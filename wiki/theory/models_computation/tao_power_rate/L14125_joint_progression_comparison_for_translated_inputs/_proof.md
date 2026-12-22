---
name: theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_proof
desc: |
  Use a common binary observation for all the inputs in
  each interval. Absorb the different carries and resample
  the common observation once.
tags: []
sources: []
created: 2026-12-19T17:42:08Z
updated: 2026-12-19T17:42:08Z
---

# theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_proof

[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|..]]

***

Use the sparse observation lemma of
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_proof|L13794, proof §2]].
We give the changes to the rest of that proof for the joint
observation. Resampling a common word follows the method of
[[theory/models_computation/tao_power_rate/L13860_simultaneous_forgetting_on_a_rational_grid/_proof|L13860, proof §§1 to 4]].
Here the restriction is to an integer progression of full
span. The slopes need not be powers of three.

Use both estimates of
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_proof|L13744(b1)]]
as stated in L13794 §1. For two positive integer affine
values $z,z'$ on a uniform low word of length $r$, with
odd slopes in ratio $A=3^d$, the cost of failing either of
$T^rz=T^rz'$ and $d+J_r(z)=J_r(z')$ is
$$
 O\left((1+|d|+\sqrt{|z-Az'|/(1+A)})/\sqrt r\right).
$$
For equal slopes it is also $O(\sqrt{(1+\log(1+|z-z'|))/r})$.
Any large positive lifts of the word may be used. Once the
adjusted counts agree, equality of the endpoints is
independent of that lift.

Write $K=N-\log q\ge(1-\beta)N$, and let $b$
be the fixed number of forms. We keep the numbers (3) to (7)
for the counterparts of the comparisons in L13794.

## 1. Common input and sparse words

First suppose every $s_i$ is odd. Translate the base interval to
$(X,2X]$, updating all $a_i$ and the class. Use this same translation
for both samples. Delete the first $\lfloor cX\rfloor$ points for fixed
small $c>0$, at cost $O(c+q/X)$ in each sample. Every retained $Y_i$
is then at least $cX$ by positivity and the integral slopes. Write
$x=q(v+\phi)$, $v$ integral, $0\le\phi<1$.

Take $0<\delta<1$ with $(1-\delta)/\nu<\eta/3$,
$t_*$ even nearest $(N-\delta K)/\nu$ and
$t_0=t_*-\epsilon K+O(1)$ even. Keep
$0<\epsilon<\delta/128$, $\nu\epsilon<(1-\delta)/2$, with further
smallness chosen after the grids. The interval $[0,t_0]$ has length
comparable to $K$ uniformly over small $\epsilon$. Put
$$
 R=\lceil K^{2/3}\rceil,\quad d_0=0,\quad d_t=-R\ (t>0),\quad
 B_t=3^{t/2+d_t}2^{-t},\quad W_{t,l}=\lfloor B_t x\rfloor\bmod 2^l .
$$
All cell starts and lengths are even. At positive observation dates
$t\gg K$ for any fixed subdivision. Write $\rho_t=\{B_t x\}$. For
$t\le t_*$ and $|j|\le R$ the real quantity
$3^{t/2+j}2^{-t}Y_i(x)$ is at least $2^{\delta K-o(K)}$. Thus the
floors used on the retained sample are positive.

Apply L13794 §2 only to $x$. For a fixed selection of cells in $[0,t_0]$
with total length at most $\nu\epsilon K/32$ and all positive lengths
and gaps proportional to $K$, the $W_{t,l}$ are within $o(1)$ in total
variation of independent uniform words independent of the bin of $v+\phi$
of width
$$
                    H_0=2^{(1-\delta-\nu\epsilon/4)K}.
$$
Without the bin the budget is $\delta K/32$ and joined runs may finish
after $t_*$ if they start by $t_*$. A whole run can be read as one word
and an independent uniform starting fraction, zero at time zero. Only
the indices of partitions with $2^{o(K)}$ intervals per word may be
transferred for that fraction.

In that construction touching cells use multiplication by
$3^{u/2+d_{t+u}-d_t}/2^u$ at internal boundaries $u>0$. Its numerator
is odd integral and the multiplier is below one. Conditional on the
earlier bits and starting fraction the next word is obtained from the
next bits by an invertible affine map modulo the word size. With
the whole word fixed, each boundary adds at most one division
of the starting fraction. At zero the initial word of length
$l_0$ uses $qv+q\phi$ modulo $2^{l_0}$. This is uniform up to
$o(1)$ on complete bins since $q$ is odd and $2^{l_0}=o(H_0)$.
Incomplete bins have mass $O(H_0/2^K)=o(1)$.

## 2. Exact floors, the carry and the delay

For one coordinate put
$$
 Z_i(t,j)=\lfloor 3^{t/2+j}2^{-t}Y_i(x)\rfloor,\qquad
 w_i=(s_i W_{t,l}+\lfloor B_t a_i\rfloor)\bmod 2^l .
$$
Use the map
$$
             F_{i,t,l}(j)=j+J_l(3^{j-d_t}w_i)-l/2 .          \tag{3}
$$
Only $j=0$ is used at time zero. Otherwise use $|j|\le R$ and extend
by the identity outside. Any positive representative works for the
count. At a fixed $j$ the increment on a uniform word is centered
binomial by odd slopes and parity lifting. The shift in $w_i$ depends
only on the parameters, including $t$, and is identical across classes.

The actual lift at $j$ is
$$
 Z_i(t,j)=3^{j-d_t}(s_i\lfloor B_t x\rfloor+\lfloor B_t a_i\rfloor)+I,
 \qquad
 I=\lfloor 3^{j-d_t}(s_i\rho_t+\{B_t a_i\})\rfloor .
$$
Thus $0\le I<3^{j-d_t}(s_i+1)$, including for negative $a_i$.
At time zero $I=0$. Otherwise $\log(1+I)=o(K)$ and its partition
cost is $2^{o(K)}$. Conditional on the ideal starting fraction the
two arguments differ by a fixed integer and have the same odd slope
on the base word. L13744(b1) gives count disagreement probability
$O(\sqrt{(1+R+\log(1+s_i))/l})=o(1)$ for $l\asymp K$.
Transfer the bounded event using that partition. This gives
L13794 (4) in this setting for deterministic
$|j|\le R/2$,
$$
       F_{i,t,l}(j)=j+J_l(Z_i(t,j))-l/2
       \quad\text{except on probability }o(1).                \tag{4}
$$

For (5), take $l,r\asymp K$, $l+r<\delta K/32$, $t+l\le t_*$.
Use a single run of $l+r$ bits. For $|j|=O(\sqrt K)$ let
$z=Z_i(t,j)$, $y=F_{i,t,l}(j)$, and round $y$ to $j'$ with error at
most $\Delta=O(\sqrt K)$ on a covered range, or keep $j'=j$ on the whole
range. Discard
disagreement in (4) and $|J_l(z)-l/2|>R$ at cost $o(1)$. Put
$P=3^{l/2}2^{-l}$ and let $\omega$ be the fraction discarded at $z$.
Writing $U$ for the positive or zero additive part of $T^l z$ gives
$$
           T^l z=3^{y-j}Pz+U,\qquad
           z'=Z_i(t+l,j')=\lfloor3^{j'-j}P(z+\omega)\rfloor .
$$
Conditional on the starting fraction and first $l$ base bits under the
ideal law, these are integral affine functions of the high quotient
with odd slopes $s_i3^{j-d_t+J_l(z)}$ and $s_i3^{l/2+j'-d_t}$.
Their ratio is $A=3^{y-j'}$. With $\psi$ the second lost fraction,
$$
 \frac{|T^l z-Az'|}{1+A}
       =\frac{|U-3^{y-j}P\omega+A\psi|}{1+A}\le U+1 .
$$
Here $3^{y-j}P<1$ on the retained range. The next $r$ high bits are
fresh. L13744(b1) bounds failure of
$$
       T^{l+r}z=T^r z',\qquad
       j+J_{l+r}(z)=l/2+j'+J_r(z')                              \tag{5}
$$
on the covered range by
$O((1+\Delta)/\sqrt r)+o(1)$ for rounding, and by
$O((1+\sqrt l)/\sqrt r)+o(1)$ for keeping $j$. Indeed on the ideal law
$\mathbb E\sqrt U=O(1)$ by summing the square roots of the suffix
products with ratio $(1+\sqrt3)/(2\sqrt2)<1$, and the actual centered
count has mean absolute size $O(\sqrt l)$ there.

For the transfer, fix the first $l$ base bits. On each $I$ interval
the low state, count and choice of $j'$ are determined. The second
floor changes at most once as $\omega$ ranges over $[0,1)$ because
$3^{j'-j}P<1$. Changing the remaining high quotient by $2^r$ preserves
the tested parities and preserves endpoint equality whenever the
adjusted counts agree, since the final slopes then agree. We can use
arbitrarily large positive representatives of the given base bits in
the ideal calculation. Only $2^{o(K)}$ fractional intervals per word
are needed for the event. All moment bounds were taken before this
transfer. This avoids conditioning on an unknown coordinate fraction
or on the route that chose a grid input.

## 3. Composition and the projection

Divide a macroscopic interval $[t,t+L]$ with $L<\delta K/64$,
$L\asymp K$, into $n$ nearly equal even cells, with $n$ fixed first.
At finitely many deterministic inputs $|j|\le R/4$ the composition of
the cell maps agrees with the single map over $L$ except with
probability $o(1)$. To see this generate the whole ideal base word and
fraction as in §2 of L13794. Generate the subsequent real base
arguments by the touching-cell multipliers. At a boundary $u$ put
$j_u=j+J_u(Z_i(t,j))-u/2$. On the event
$|j_u|\le R/2$, $U_u\le K^4$, the true current state differs from
$$
    3^{j_u-d_{t+u}}
      \big(s_i\lfloor B_{t+u}x\rfloor+\lfloor B_{t+u}a_i\rfloor\big)
$$
by at most $K^4+1+3^{2R}(s_i+1)$. Compare both with the unrounded
linear evolution. The initial fractional error is multiplied by
$3^{J_u}2^{-u}\le1$ at each retained positive boundary, since
$u\asymp K$ and $J_u=u/2+O(R)$. At $u=0$ use the carry formula.
The good event at $u$ alone has probability $1-o(1)$ by the same
binomial and half moment bounds. Given the initial fraction and
first $u$ bits, both states have slope $s_i3^{j-d_t+J_u}$ on the
remaining high quotient. Their fixed displacement now has log
$o(K)$. Equal counts in the next cell follow except with probability
$o(1)$ by the shift bound. Union over boundaries, coordinates and
inputs, then induct and use (4) on $L$. No conditioning on later
boundaries is needed. The composition comparison itself uses only
the whole word and its cell words, obtainable by the finite partitions
of the touching-cell argument.

For a consecutive group of remaining cells at positive time, compare
two deterministic input exponents in the same coordinate on the
ideal product law of those base words. Composition reduces both to
the same whole shifted word. The two slopes have ratio
$3^{j_1-j_2}$ and zero primitive intercept because they multiply the
same lift of $w_i$. Thus the chance of unequal output exponents on
length $L'$ is $O((1+|j_1-j_2|)/\sqrt{L'})+o(1)$ by L13744(b1).
This gives L13794 (6), uniform for $|j_1|,|j_2|\le R/4$ at fixed subdivision.

Partition $[0,t_0]$ into $m$ macroscopic intervals of lengths between
$c'K$ and $\delta K/128$, with $c'>0,m$ fixed independently of small
$\epsilon$. On each interval take a fixed finite list of coordinate maps
evaluated at deterministic $O(\sqrt K)$ inputs. Allow any test of the
whole list with absolute value at most one.
Replace each test by its composed version $G$ on the $n$ cells.
Resample one common base word at cell $j$ on the abstract product law.
For each coordinate and input the expected absolute change just after
that cell is $O(\sqrt{K/n})$ by binomial increments. Both exponents
are within $R/4$ except with probability $o_n(1)$, tending to zero as
$K\to\infty$ at fixed $n$. Condition on these histories and use (6)
on the independent remaining cells. For $j<n$ the probability of a
changed final list is $O((n-j)^{-1/2})+o_n(1)$ by a finite union
bound. Charge one at $j=n$. Thus
$$
      \sum_{j=1}^n\mathbb E_{\rm prod}|G-G^{(j)}|^2
                         \le C\sqrt n+o_n(1)
$$
with $C$ independent of $n$.

In the orthogonal decomposition by subsets of independent cell words
this sum weights squared norms by twice the subset size. The projection
onto sizes $\le n^{3/4}$ has norm at most one and costs
$O(n^{-1/8})+o_n(1)$ in $L^2$. At fixed $n$ each term is bounded by
$2^n$, so the no-bin lemma transfers the squared error for one
macroscopic interval. Take $n$ large enough for any $2mn^{3/4}$
selected cells to fit the sparse budget with bin. Expanding the square
of a product of earlier projections gives expectation at most
$1+o_n(1)$ by that lemma and the product-law norm bound. Cauchy-Schwarz
therefore pays just the stated $L^2$ error at each replacement while
the later factors remain bounded by one. Expand the final product with
an arbitrary bounded bin test and use the sparse lemma termwise.
Projection preserves the product-law means. Sending $K$ to infinity
before $n$ proves the analogue of L13794 (7). The expectation
of the product of the interval tests and a bounded bin test
factors up to $o(1)$, with one common fair word per interval.
No factorization across coordinates was used.

## 4. Selection and terminal comparison

To an exponent vector at $t$ attach the value of any test bounded by
one on the vector of pairs
$$
        (t/2+j_i+J_{p-t}(Z_i(t,j_i)),T^{p-t}Z_i(t,j_i)).
$$
This label is defined for any continuation, with arbitrary values
assigned to unused count arguments. Use the same even delay
$r\asymp K$ for all comparisons with
$r<\min(\eta/3,\delta/128)K$. Then $p\ge t_*+r$ for large $K$.
Success of (5) for all coordinates preserves the test exactly. The
delay witnesses equality without advancing the grid.

Given $\zeta>0$ start at the all-zero vector. For each macroscopic
interval, given the preceding finite grid, first choose a bounded range
in units of $\sqrt K$ for all outputs so the union of tail failures is
at most $\zeta/m+o(1)$ by binomial tails. Next choose the mesh fine
enough that the union of (5) failures is at most $\zeta/m+o(1)$.
Use the nearest endpoint outside the range and charge a failure there.
Union over deterministic input grid points and coordinates. All choices
can be made independent of small $\epsilon$. Only then choose
$\epsilon$ small so keeping the last exponent across $[t_0,t_*]$
costs at most $\zeta+o(1)$ over the final finite list by the
$O(\sqrt\epsilon)+o(1)$ bound per coordinate and input. The initial
test and the selected terminal test agree except on $3\zeta+o(1)$.

For a fixed terminal vector each floor as a function of $v+\phi$
has slope
$$
          s_i3^{j_i}q3^{t_*/2}2^{-t_*}
                    =2^{-(1-\delta)K+o(K)} .
$$
The fraction of bins meeting a floor jump is
$O(2^{-(1-\delta)K+o(K)}H_0+H_0/2^K)=o(1)$ by counting crossed integers.
The starting points on a complete bin have comparable mass, so the
terminal test is a bin test up to negligible error. This bound is
independent of the size of the additive shift.

For any two classes of the same $q$, use the same grids. Each grid
itinerary has one indicator per interval evaluated at deterministic
inputs. By (7) the expected selected label is the sum over itineraries
of products of the individual uniform-word transition probabilities
times the associated terminal mean, up to $o(1)$. The products sum
to one and are identical for the two classes. To compare terminal
means, pair the same integers $v$ except at boundedly many ends.
Changing $\phi$ by less than one can cross a given floor jump for at
most one such $v$, so the fraction affected in any coordinate is
$O(2^{-(1-\delta)K+o(K)}+2^{-K})=o(1)$. This proves the test bound
$12\zeta+o(1)$ between classes. Send $\zeta$ to zero, average the
second class with its true weights, and let $c$ decrease to zero.
Uniformity in the joint test gives total variation.

If $e_i=v_2(s_i)>0$, the first $e_i$ parities of $Y_i$ are
constant over all $x$. Their count $u_i$ is fixed and
$T^{e_i}Y_i$ is integral affine with odd slope
$3^{u_i}s_i/2^{e_i}=2^{o(N)}$. Use $e_i=u_i=0$ on the other
coordinates. Apply the upper estimate with half the margin
to the transformed list at the earliest remaining date
$p-\max_i e_i$, then continue and restore the fixed counts.

## 5. Concentration and small supports

We next give the estimates for the other side of the threshold
and for first entries. They will also handle retained bits.
For one argument $Y=sx+a$ write
$$
            T^hY=3^{J_h(Y)}2^{-h}Y+U_h .
$$
In this paragraph suppose $\log q=o(N)$, including $q=1$.
For $h\asymp N$ and $\nu h\le(1-\delta')N$ with fixed
$\delta'>0$, in either experiment
$$
     J_h(Y)=h/2+o_{\Pr}(N),\qquad \log(1+U_h)=o_{\Pr}(N).       \tag{8}
$$
First take odd $s$. Divide into a fixed number of blocks of
lengths $L\asymp N$ below $\delta'N/2$. For a uniform low word
of length $L$, the count is binomial and the expected offset
is $L/4$ by the fair affine recursion. For each fixed
$\epsilon'>0$ either a count error above $\epsilon'N$ or an
offset above $2^{\epsilon'N}$ has exponentially small
probability. The first block has exponentially close to
uniform bits by the odd stride.

Induct at each positive boundary $t$. By the preceding
estimates, outside probability $o(1)$ the true input to
the next block belongs to the list
$$
  \lfloor\lambda Y\rfloor+v,\quad
  \lambda=3^j2^{-t},\quad |j-t/2|\le o(N),\quad
  0\le v\le 2^{o(N)}
$$
for deterministic bounds from the induction hypothesis.
Here $v$ is integral. For each fixed entry the distance of
its low $L$ bits from uniform is at most
$$
       O\big(qs\lambda+2^L/(Xs\lambda)\big)=2^{-\Omega(N)} .
$$
Indeed the real progression has spacing at most $qs\lambda$
and span comparable to $Xs\lambda$. Discard at most two
partial periods of length $2^L$, then count in each unit
interval with error at most one. Use
$\lambda=2^{-\nu t+o(N)}$ and $t\asymp N$. Test all low
words using positive lifts. Take the union over $2^{o(N)}$
entries before selecting the true one. The new block
multiplier is below one with high probability, so both
estimates propagate. For even $s$ remove $v_2(s)=o(N)$
initial steps as in §4. Their offset is at most $2^{o(N)}$
and the remaining multiplier is below one with high
probability. This proves (8).

In unrestricted sampling each fixed terminal value and
retained count allow at most $2^{\nu h+o(N)}$ inputs on
the good event of (8), by the affine formula. Thus for any
set $V$ of endpoints, however placed,
$$
  \Pr(T^hY\in V)\le o(1)+|V|\,2^{-N+\nu h+o(N)} .              \tag{9}
$$
This also holds for $h=o(N)$, since a site has at most
$2^h$ preimages and $x\mapsto Y$ is injective.

Take $p\le(\log q)/\nu-\eta N$. The restricted support
has size at most $X/q+1$. Apply (9) at $p$ on the
unrestricted side to get distance $1-o(1)$ even for one
endpoint. Here and below one can pass to subsequences
where the time divided by $N$ has a limit to distinguish
the two time ranges in (9).

## 6. Low bits

Take $\ell+\log q\le\beta N$. The marginal of
$b_0=x\bmod2^\ell$ costs $O(2^\ell q/X)$ in either
experiment to replace by uniform bits. Given $b_0$ write
$x=x_0+2^\ell v$ from the first such integer $x_0$ in the
unrestricted interval. Then $0\le v<M$, $M=X2^{-\ell}+O(1)$,
and the restriction selects one class of $v$ modulo $q$.

Put $g_i=J_\ell(Y_i)$, fixed by $b_0$, and $u=\min_i g_i$.
For uniform bits all counts are $\ell/2+o(N)$ simultaneously
outside probability $o(1)$. Indeed the first
$\min(\ell,v_2(s_i))=o(N)$ parities are fixed and the others
are fair by odd slope after removing the initial steps.
At date $\ell$ the arguments are exactly
$$
             T^\ell(s_i x_0+a_i)+s_i3^{g_i-u}z,\qquad z=3^u v .
$$
On $[0,3^u M)$ the two samples are full classes modulo
$3^u$ and $3^u q$. The arguments are positive throughout.
The new log length $N'=\log M+u\log 3$ is comparable to $N$.
We have $N'-\log(3^uq)\ge(1-\beta)N+o(1)$, and above the
new threshold
$$
           p-\ell\ge\log(3^u q)/\nu+\eta N-o(N).
$$
Apply §4 to both classes against the whole interval, adding
three to the primes and adjusting the fixed margins. All
new slopes have log size $o(N')$. Restore the known counts
and average over the bits.

For the lower estimate the distance is at most the input
distance $1-1/q+O(1/X)$. Use one argument $Y=sx+a$ and
pass to subsequences on which $(\log q)/N$ converges.
If $\log q\ge cN$ with $c>0$, continue the observed endpoint
to date
$$
        h=\lfloor(\ell+\log q)/\nu-\lambda N\rfloor,\qquad
        0<\lambda<\min(\eta,c/\nu).
$$
Apply the preceding reduction with $u=J_\ell(Y)$.
The date $h-\ell$ lies between the two thresholds for
$3^u$ and $3^u q$ with linear margins. By §§4 and 5 the
first endpoint law is close to the full one and the second
is asymptotically disjoint from it. Average the conditional
distances since the bits are observed. Continuation cannot
increase distance.

If $\log q=o(N)$ continue to $h=\lfloor\ell/\nu-\eta N/2\rfloor$.
The lower range ensures $h\ge p$ and $h\asymp N$.
Given the endpoint $z$ there, list candidates $(Y,j)$ with
$Y\equiv sb_0+a\bmod 2^\ell$, $|j-h/2|\le\epsilon'N$ and
$0\le z-3^j2^{-h}Y\le2^{\epsilon'N}$. The true pair is on
the list with high probability by (8). Two candidates of
counts $j,j+d$, $d\ge0$, satisfy
$$
  |Y-3^dY'|\le H_1=2^{\nu h+(1+\log 3)\epsilon'N}.
$$
Take $(1+2\log 3)\epsilon'<\nu\eta/2$. For $d=0$ the
congruence forces equality. Otherwise $(1-3^d)(sb_0+a)$
must be within $H_1$ of zero modulo $2^\ell$. For uniform
$b_0$ this costs at most $(2H_1+3^d s+1)/2^\ell$ by counting
multiples of the greatest common divisor in the translated
interval. Sum over $1\le d\le2\epsilon'N$ to get $o(1)$.
Thus the endpoint and bits recover $x$ outside vanishing
probability in both experiments. Testing the recovered
residue proves the lower bound.

## 7. First entries

This argument works with $\ell=0$ as well. Choose
$$
       h=\lceil(\ell+\log q)/\nu+\sigma N\rceil,\qquad
       0<\sigma<\min(\eta,(1-\beta-\xi)/\nu).
$$
For any prescribed set $V$ of at most $X^\xi$ sites, a visit
by $h$ puts $T^hY$ in $\bigcup_{j=0}^h T^jV$. Its unrestricted
probability is $o(1)$ by (9). The upper comparison already
proved at $h$ transfers this bound to the prescribed class.
Take the union over all forms. Off these events, each pair
at $h$ determines the pair at $p$ and all first visits by
continuing the trajectory with time and count offsets. This
also treats absence, with no stopping deadline. Total
variation contracts under this operation.

To see sharpness for a low interval, take $X<x\le2X$,
$Y=x$ and a power $q\asymp X^\beta$ of one fixed odd prime.
For $1-\beta<\xi<1$ take $1-\xi<b_1<\beta$ and
$h=\lfloor b_1 N/\nu\rfloor$. By (8) unrestricted sampling
has $T^h x\le X^\xi$ with probability tending to one.
The set $V$ of finite first entries of the restricted sample
has size at most $X/q+1$. An unrestricted first entry in
that set by $h$ puts $T^hx$ in $\bigcup_{j=0}^h T^jV$,
of probability $o(1)$ by (9). Thus the finite entries in
$V$ together with the absence symbol have probability one
in the restricted sample and $o(1)$ in the unrestricted one.
