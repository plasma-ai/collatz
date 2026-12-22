---
name: theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_proof
desc: |
  Count nearby corrections in a fixed range of starts.
  Compare two visits while keeping both dates and odd counts
  to exclude a common mass after dilation. Separate the
  summands at each depth of the inverse tree.
tags: []
sources: []
created: 2026-12-22T07:25:17Z
updated: 2026-12-22T07:30:02Z
---

# theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_proof

***

For [[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_index|L14174]]
we prove a separation statement that also distinguishes branches.
For $y_1,y_2\in U_3$ and real $\alpha>0$ we will show
$$
 S_\alpha\mu_{y_1}\perp\mu_{y_2}
 \quad\text{if}\quad
 P(y_1)\cap P(y_2)=\varnothing
 \quad\text{or}\quad y_1=y_2,\ \alpha\ne1 .
$$
The labels beginning with `decode_` below refer to
`paper/parts/p02_two_starts/decoding_first_visits.tex`.

## Visits and comparisons

Use the notation of the statement. Write $\theta=\log_2 3$,
$\gamma=1-\theta/2$ and $\lambda_y=\mu_y/d(y)$. At one
target abbreviate $t=t_y(x)$, $j(x)=J_t(x)$, $D(x)=D_x^{(y)}$.
At two targets give these functions subscripts $1,2$.
Products of the individual step ratios give
$$
 D(x)=\prod_{\substack{i<t\\T^ix\ {\rm odd}}}
 \left(1+\frac1{3T^ix}\right)^{-1},\qquad
 t-\theta j(x)=\log_2(x/y)-\log_2 D(x).
 \tag{1}
$$
The empty product is one. Every segment ending at a first visit
has distinct sites, since a repetition would give an earlier
visit. By `lemma_reciprocal_bound_distinct_sites` in
`paper/parts/front_matter/conventions_and_engines.tex`, the sum
of reciprocals of sites above $M\ge1$ on any distinct segment
is $O(M^{-\beta})$ for some absolute $\beta>0$. Adding the
possible site one gives $D(x)\in[D_*,1]$ for an absolute $D_*>0$.

By [[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
the empirical measures in the statement converge weakly with
positive limiting mass. Put $v=\log_2(X/y)$ and
$b_v=\theta\sqrt{v/\gamma}/(2\gamma)$. For uniform starts
through $X$, the date estimate there gives
$$
 \Pr(t_y(x)=H)\le
 \frac{C_y}{b_v}\exp\left(-\frac{(H-v/\gamma)^2}{2b_v^2}\right)
    +|r_X(H)|,\qquad \sum_{H\ge0}|r_X(H)|=o(1),
$$
since the periodic factor is bounded.
In particular on $[2^b,2^{b+1})$ the probability of a visit
outside $t=b/\gamma+O_\epsilon(\sqrt b)$ is below $\epsilon$
for large $b$. Sum the Gaussian tails through the upper
endpoint and allow a factor $2+o(1)$ for the interval.
This also holds for the floor of a uniform real point there.
By (1), outside the same exception a visitor has
$$
                   j(x)=b/(2\gamma)+O_\epsilon(\sqrt b).
 \tag{2}
$$
Here and below the targets stay fixed. This obtains the count
estimate used in `decode_comparison` and `decode_representative`
directly from shortcut dates.

For $m$ uniform low bits the $m$ parities are independent fair
bits. Indeed adding $2^m v$ fixes those parities and increases
$T^m x$ by $3^{J_m(x)}v$, by induction on the steps. The two
lifts to the next bit thus have opposite next parities. An odd
slope permutes the residues. This is `lemma_parity_bijection`
in the same file.

Use the upper bound of
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
for $a$ with $m\ge1$ uniform low bits and $b=3^g a+I$, with
$g\ge0$ integral and $I\in\mathbb Z$. Except on probability
$$
 \ll\frac{1+g+\sqrt{\ln(2+|I|/(1+3^g))}}{\sqrt m}
 \tag{3}
$$
we have $T^m a=T^m b$ and $J_m(a)=g+J_m(b)$. For identical
inputs with zero gap this always holds. We can use any positive
lifts since the two increments at step $m$ agree when the
adjusted counts agree. On a long integer interval of length $L$
one may add $O(2^m/L)$ to the error. When all compared sites
are still above their targets, agreement at the same target
preserves the remaining visit or miss and the remaining date.

## Testing the true correction

Let $Y=2^B$ for a positive integer $B$ and $m=B/(2\gamma)$.
For one target define the test `decode_test` by
$$
 A_{y,B}(u)=\frac1{\sqrt B}
  \sum_{\substack{Y\le z\le4Y,\ z\in P(y)\\
                   t_y(z)\le 2B/\gamma,\ |D(z)-u|\le10/Y}}
    \left(1+\frac{|j(z)-m|}{\sqrt B}\right)^{-2}.
 \tag{4}
$$
For a fixed count, (1) allows boundedly many dates. For each
date and count, $z=y2^{t_y(z)}3^{-j(z)}D(z)$ with multiplier
$O_y(Y)$, so only boundedly many integers match. The test is
uniformly bounded and the part with $|j(z)-m|>K\sqrt B$ is
$O_y(1/K)$ for $K\ge1$.

**A representative.** For each $\epsilon>0$ and all large $B$
couple $u$ of law $\lambda_y$ with an integer $x$ or discard.
We claim that discard costs less than $\epsilon$ and that
on retention, for some $C=C(\epsilon,y)$,
$$
 x\in P(y),\quad Y<x\le CY,\quad |j(x)-m|\le C\sqrt B,
 \quad |D(x)-u|\le 8/Y,\quad \Pr(x=v)\ll_y 1/Y .
 \tag{5}
$$
The last bound is unconditional for each integer $v$.

For this use `strict_bands_rows` and `strict_uniform_upper` in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
For every integer $v\ge1$ and real $X>0$, at most $O(X/v)$
starts $w\le X$ reach $v$ at a time $i\ge0$ with
$T^{i-b}w>2^{b/16}v$ for $1\le b\le i$.
Take $w$ uniform among visitors to $y$ through $X$ and fix
$Y>y$. Discard $w\le Y$, of vanishing probability as $X\to\infty$.
Before the first entry into $[1,Y]$ choose the earliest minimum
of $2^{i/16}T^iw$ and put $x=T^iw$. It meets these strict
inequalities, so each choice $x=v$ costs $O_y(1/v)$ by positivity
of $d(y)$. By (1) the product before $x$ changes the correction
by at most
$$
 \sum_{b=1}^i\frac1{3T^{i-b}w}
 \le\frac1{3x(2^{1/16}-1)}<\frac8Y .
$$

For $x\in I_h=(2^hY,2^{h+1}Y]$ with $h\ge0$ integral, the
next $h$ steps stay above $Y$ since no step decreases the
site by more than half. Hence the minimum gives
$T^hx\ge 2^{-h/16}x$, so
$J_h(x)\log_2(3+1/Y)\ge15h/16$. For large $Y$ this requires
$J_h(x)\ge 11h/20$. The interval contains complete blocks
modulo $2^h$, giving an exponentially small fraction by the
binomial tail. Multiplying by the per-site bound gives a
summable tail in $h$. Keep finitely many intervals, then
use (2) on each with the same per-site bound. We can keep
the combined loss strictly below $\epsilon$. Pass to a
subsequential joint limit of $D(w)$ and this finite list of
sites or discard. The correction constraint is closed on
each site and the first marginal tends to $\lambda_y$.
This proves (5), the assertion of `decode_representative`.

**Many matches.** We now show `decode_good`. For every $\epsilon>0$
there is a $\rho>0$ with
$$
 \lambda_y\{u:A_{y,B}(u)<\rho\}<\epsilon
 \qquad\text{for all large }B.
 \tag{6}
$$
Take (5) at error $\epsilon/2$. For $x\in I_h$ retained,
try the integers $1\le l\le a\sqrt B$ with $0<a\le1$, setting
$$
 s=\lfloor\theta l\rfloor+h,\qquad q=3^l2^{-s}x,\qquad
 z=\lfloor q\rfloor .
$$
Then $Y<q<4Y$. Count failures on the whole interval $I_h$.
Given $x=2^s v+r$ with residue $0\le r<2^s$ fixed, $T^sx$
and $z$ are affine in $v$ with slopes $3^{J_s(r)},3^l$.
The intercepts are $T^sr$ and $\lfloor3^l2^{-s}r\rfloor$,
using $T(0)=0$ for the residue zero. Their logarithmic sizes
are $O_C(1+l)$ since $T^sr\le2^s r$. The smaller slope is odd
and $v$ runs through $2^{B-\lfloor\theta l\rfloor}$ consecutive
integers. Express the larger-slope site as a power of three
times the other plus an integer and apply (3) for $b=\lfloor B/4\rfloor$
steps. Both the exponent and the logarithmic size of the shift
are $O_C(1+l)$. Except on a fraction $O_C((1+l)/\sqrt B)$,
$$
 T^{s+b}x=T^bz,\qquad J_{s+b}(x)=l+J_b(z).
$$
Halving at each step would still leave both paths above $y$.
Thus a successful retained $x$ gives
$$
 t_y(z)=t_y(x)-s,\qquad j(z)=j(x)-l,\qquad
 D(z)=D(x)\,z/q .
$$
It follows that $|D(z)-u|\le9/Y$. By (1) the count window
$|j(z)-m|\le(C+1)\sqrt B$ gives date $B/\gamma+O_{C,y}(\sqrt B)$,
within the cutoff. Distinct successes have different counts.
By (5) the expected fraction of failures, set to zero on
discard, is $O_{C,y}(a+B^{-1/2})$. Choose $a$ small and then
$B$ large. Except on further mass below $\epsilon/2$ at least
half the trials succeed. Each contributes at least
$(C+2)^{-2}/\sqrt B$, proving (6).

## Comparing two visits

Let $y_1,y_2$ be equal or have disjoint visitor sets.
Take $c_1,c_2$ relatively prime positive integers both prime
to six, or $c_1=1$ and $c_2$ positive irrational. For $U$
uniform on $[1,2)$, $w$ real and $d_1,d_2$ integral, put
$$
 X_i=\lfloor c_i2^w3^{d_i}U\rfloor,\qquad
 G=d_1+j_1(X_1)-d_2-j_2(X_2),\qquad
 L=t_1(X_1)-t_2(X_2).
$$
Record $(G,L)$ on two visits and a single extra symbol otherwise.
Let $\mathcal R(w,d)$ be the law of the record. Alignment means
$c_1=c_2$, $y_1=y_2$ and $G=L=0$.
For each fixed $C>0$ we will prove `decode_comparison`.
Along integers $B\to\infty$, uniformly for
$|w-B|+\max_i|d_i|\le C\sqrt B$,
$$
 \sup_{h\in\mathbb Z}
 \Pr(\text{two visits},\ G=h,\ \text{no alignment})=o(1).
 \tag{7}
$$
For integral coefficients we use all heights. For an irrational
coefficient we select a sequence. The probability includes the
cost of obtaining both visits.

### Counts in a short interval

Use an even length $n\to\infty$, $w\ge95n$, $|d_i|\le n^{0.60}$.
For irrational $c_2$ choose reduced approximations
$|c_2-a/q|<q^{-2}$ with $q\to\infty$ and use
$n=2\lfloor(\log_2 q)/100\rfloor$. Such fractions follow by
putting the fractional parts of $0,c_2,\ldots,Qc_2$ in $Q$
equal intervals and subtracting two in one interval. The
reduced denominators are unbounded by irrationality. Thus
$50n\le\log_2 q<50n+100$ on these lengths.

Write $p=\min_i d_i$, $b_i=d_i-p$, $s_i=c_i3^{b_i}$,
$t=2^w3^pU$, $N=2^n$ and $C_i=J_n(\lfloor s_it\rfloor)$.
Define $H_i$ in the integral case by $H_i=J_n(s_iW)$ for
**one** uniform $W$ modulo $N$. In the irrational case take
**independent** fair binomials $H_i$ of length $n$.
Round counts within $n^{0.51}$ of $n/2$ to the nearest multiple
of $\lceil n^{0.49}\rceil$, ties upward. Send all other counts
to $n/2$. Call the map $R$. Each output has boundedly many
intervals of preimages and there are $O(n^{0.02})$ outputs.
Divide the range of $t$ into bins of length
$$
 L_0=2^{\gamma n+2n^{0.8}},\qquad
 M=2^{\gamma n+1.5n^{0.8}},
$$
shortening the last bin if necessary. We use $M$ for averaging.
We claim that in total variation, jointly with the bin,
$(R(C_i))_{i=1,2}$ can be replaced at cost $o(1)$ by
$(R(H_i))_{i=1,2}$ independent of the bin. This is `decode_bins`.

**Fourier input.** In `paper/parts/p02_two_starts/shifts_and_residues.tex`,
`prop_low_frequency_mass` gives the following for two rows.
Let $F(v)$ be any function of the pair of counts
$J_n(3^{e_i}v+I_i)$ with $|F|\le1$. For integer exponents
$0\le e_i\le n^{0.65}$ and arbitrary integers $I_i$,
the normalized Fourier coefficients on $\mathbb Z/N\mathbb Z$
satisfy
$$
 \sum_{0<|k|/N\le 2^{-\gamma n-n^{0.8}}}
           |\widehat F(k)|^2\ll n^{-8}.
 \tag{8}
$$
Use least absolute representatives. A single row follows by
repeating it. Fixed positive odd factors $c_i$ in the slopes
are allowed by the same proof. In its mixed differences the
translation at position $2j$ after a prefix count $h$ moves
row $i$ by
$$
 c_i3^{h-j+e_i}\sum_{a=0}^l \epsilon_a(4/3)^a,
       \qquad \epsilon_a\in\{0,1\}.
$$
The factor $c_i$ leaves the denominator bound unchanged and
adds $O(1)$ to the numerator's logarithmic bound. The unread
slope stays odd and later translations still add equal amounts
after agreement. Hence the conditional comparisons and cancellation
in `shifts_and_residues_mixed` give (8) with these factors.
The comparisons there extend $T$ by its two parity branches
to the $2$-adic integers. At gap zero they allow a shift
$I=u/3^v$, $u,v$ integers with $v\ge0$. The upper bound is (3) with an extra
$O(\sqrt{v/m})$, by `eng_pair_lemma` in
`paper/parts/p07_machinery/two_paths_common_bits.tex`.

The arithmetic input in (8) occurs in `lem_occupied_cells`.
Use the [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Subspace Theorem (1.1)]]
in the form `eng_subspace_theorem` in
`paper/parts/p07_machinery/separation_lemmas.tex`. For fixed
$k\ge2$ and $k$ independent rational linear forms at each
$v\in\{\infty,2,3\}$, nonzero integer vectors $a$ with
$$
 \prod_{v\in\{\infty,2,3\}}\prod_{i=1}^k |L_{i,v}(a)|_v
             \le\|a\|_\infty^{-1/8}
$$
lie in finitely many proper rational subspaces. For primitive
vectors all finite norms are one in (1.1). Removing a common
factor $g>0$ divides the product by $(g|g|_2|g|_3)^k\ge1$.
The occupied-cell proof uses coordinate forms except for
replacing the last at infinity by the sum. If the nonzero
digits occupy too few cells, the grouped sums have this small
product but pairwise separating valuations at two. A fixed
nonzero rational relation is then impossible, since one term
has strictly least valuation. Dimension one uses the elementary
bound $|a|\,|a|_2|a|_3\ge1$ for nonzero integers.

**Integral slopes.** For each rounded pair test its indicator
against any weight $A(t)$ constant in each bin with $|A|\le1$.
Condition on $\phi=\{t\}$. The integer inputs to the counts are
$s_i\lfloor t\rfloor+\lfloor s_i\phi\rfloor$, with
$b_i\le2n^{0.60}\le n^{0.65}$ eventually.
Average the indicator over the first $\lfloor M\rfloor$
nonnegative integer translates at cost $O(M/L_0)$ in the
weighted mean, from bin boundaries. By (8) and Parseval the
averaged function differs from its period mean by $O(n^{-4})$
in normalized $L^2$. Indeed outside (8) the nonconstant modes
have multiplier $O(2^{-n^{0.8}/2})$ by the geometric sum.
There are exponentially many full periods and conditioning
changes the bin probabilities by $O(1/L_0)$ in total variation.
These errors sum to $o(1)$ over $O(n^{0.04})$ pairs. For the
whole period law, removing both intercepts costs
$O(n^{-0.20})$ by (3) with gap zero and logarithmic shift
sizes $O(n^{0.60})$. The resulting law uses the common $W$.

**Irrational ratio.** For one rounded pair let $F_i(x)$ test
its row condition on $J_n(\lfloor x\rfloor)$, with period $N$.
Let $\mu$ be the product of their two period means. We bound
$$
 \mathbb E_t A(t)(F_1(s_1t)F_2(s_2t)-\mu).
$$
Average the same expression with $s_2$ in the test replaced by
$3^j s_2$ for $0\le j<J=\lfloor n^{1/4}\rfloor$. At fixed
fractional part $\phi$ of $s_2t$, the old and new integer
arguments are $x,3^jx+\lfloor3^j\phi\rfloor$. The first $n$
bits of $x$ are uniform up to exponentially small error.
By (3) the old count equals the new plus $j$ except on
probability $O((1+j)/\sqrt n)$. A crossing of a rounding
boundary for this output costs the same order by the
$O(n^{-1/2})$ maximum binomial mass. Thus averaging costs
$O(n^{-1/4})$ without changing the bins.

Average each centered product at $t+v$, $0\le v\le M$ uniform,
at cost $O(M/L_0)$. Cauchy-Schwarz bounds the absolute weighted
mean by the square root of the average second moment over $j$.
For this moment replace the initial positions
$(s_1t,3^js_2t)\bmod N$ by independent uniform circle points.
Indeed at two fixed translations the test in each coordinate
is a product of at most two translates of $F_i$ and has
variation $O(N)$. Write $t=N(l+\phi)$, $l$ integral,
$0\le\phi<1$. Taking full blocks of $q$ consecutive $l$ costs
$O(Nq\,2^{-w+O(n^{0.60})})$. At fixed $\phi$ the first point
is constant. In units of a circumference replace $c_2$ by
$a/q$ in the second increment $3^{b_2+j}c_2$, keeping the
first point of this progression fixed. The grid has mesh
$\gcd(q,3^{b_2+j})/q$ and each point moves by at most
$3^{b_2+j}/q$. Its error on arcs is $O(3^{b_2+j}/q)$, so
the test costs $O(N3^{b_2+j}/q)$. Both errors are exponentially
small by the choice of $n$. Integrating in $\phi$ makes the
first point uniform since $s_1$ is integral.

On these circles Parseval bounds the second moment by
$$
 \sum_{(k_1,k_2)\ne(0,0)}
 |\widehat F_1(k_1)|^2|\widehat F_2(k_2)|^2
 \min\left(1,\frac{1}{M^2|s_1\xi_1+3^js_2\xi_2|^2}\right),
 \qquad \xi_i=k_i/N,\quad k_i\in\mathbb Z .
$$
The continuous coefficients are the discrete ones multiplied
by $\int_0^1\exp(-2\pi\mathrm i\xi_i v)\,dv$. Thus terms with
$0<|\xi_i|\le2^{-\gamma n-n^{0.8}}$ in either row cost
$O(n^{-8})$ by (8). For two remaining nonzero frequencies
at most one $j$ makes the ratio of their scaled magnitudes
lie between $3/4$ and $4/3$. Otherwise the absolute sum is
at least a quarter of the larger magnitude, also when one
frequency vanishes. Since $s_i\ge\min(1,c_2)$, the average
multiplier is $O(J^{-1}+2^{-n^{0.8}})$. The Fourier weights
are independent of $j$ and sum to at most one. The resulting
$O(n^{-1/8})$ per pair still sums to $o(1)$. This proves the
joint replacement with the independent binomials.

### Restart with both differences

We derive `decode_restart` under the same hypotheses. In total
variation, uniformly in the parameters,
$$
 \mathcal R(w,d)=
 \mathbb E_H\mathcal R\bigl(w-\gamma n,(d_i+H_i-n/2)_i\bigr)
                  +o(1).
 \tag{9}
$$
The new law uses one fresh uniform real point independent of $H$.

First take $r_i=R(C_i)$ and $V_i=\lfloor3^{r_i}2^{-n}s_it\rfloor$.
With $m_0=\lfloor w/4\rfloor$, the comparison `decode_dates` is
$$
 T^{n+m_0}X_i=T^{m_0}V_i,\qquad
 J_{n+m_0}(X_i)=r_i+J_{m_0}(V_i).
 \tag{10}
$$
For any $r_i\in[0,n]$ integral determined by the first $n$
parities the failure probability is
$O((1+\mathbb E|C_i-r_i|)/\sqrt w)$. To see this, use the
argument of `lem_one_path_comparisons` (a) in
`paper/parts/p02_two_starts/shifts_and_residues.tex`.
Condition on the fractional part of $s_it$ and the first $n$
low bits. Before fixing the bits, the first $n+m_0$ are
uniform up to exponentially small error. In the unread quotient
$T^nX_i$ and $V_i$ have slopes $3^{C_i},3^{r_i}$. For
$g=|C_i-r_i|$, cancellation of the real argument bounds the
normalized intercept in (3) by $1+U_n+3^{C_i}2^{-n}$, where
$U_n=T^n X_i-3^{C_i}2^{-n}X_i$. For fair bits
$\mathbb E 3^{C_i}=2^n$ and $\mathbb E\sqrt{U_n}=O(1)$.
Indeed $U_0=0$ and $2U_{l+1}=3^e U_l+e$ for the next parity
$e$, giving contraction factor $(1+\sqrt3)/(2\sqrt2)<1$
for the square root in expectation, up to an additive one.
This controls the logarithmic term of (3). The smaller slope
is odd, proving the bound for (10), also for odd block lengths.
For our rounding, binomial tails and the mesh give
$\mathbb E|C_i-r_i|=O(n^{0.49})$, hence error $O(n^{-0.01})$.
The minimum logarithmic height exceeds
$w-n-m_0-O(n^{0.60})$ by the halving bound. Thus on success
going from $V_i$ to $X_i$ preserves visits and misses, adds
$n$ to the visit date and $r_i$ to its count.

Resample $t$ uniformly within its bin, using the same new point
for both rows. Drop the short last bin at exponentially small
cost. For fixed possible $r_i$, the real argument of $V_i$
ranges over an interval of length $L_1$ in a bin and $L_2$
in total, with $\log_2 L_1=2n^{0.8}+O(n^{0.60})$ and
$L_2>2^{w/2}$. Any given pair of old and new floors costs
$O(1/(L_1L_2))$ by the two draws. For each of $O(L_1)$
possible differences, (3) with gap zero at $m_0$ bounds
the number of failures over the whole range by
$O(L_2 n^{-0.1})$, since the logarithmic shift size is
$O(n^{0.8})$. Sum over $O(n^{0.02})$ choices before allowing
the actual $r_i$ in each row. This costs $o(1)$.

Only the bin and rounded counts govern the new sampling.
Replace the latter by $R(H_i)$ independently of the bin as
proved above. The new point now has the full uniform law.
Given $H$, undo the rounding. For $g=|H_i-R(H_i)|$ the larger
floor is $3^g$ times the smaller plus an integer in $[0,3^g)$
fixed by the smaller fractional part. Apply (3) again at $m_0$.
The error is $O((1+g)/\sqrt w)$, hence $O(n^{-0.01})$ on
average. Even at the extreme exponents there is no early visit.
The adjusted counts agree, and
$$
 3^{H_i}2^{-n}2^w3^{d_i}
        =2^{w-\gamma n}3^{d_i+H_i-n/2}.
$$
The subtractions $n/2$ in the adjusted counts and $n$ in the
dates are common, proving (9).

### Many blocks

Fix the number $m$ of blocks. For integral coefficients take
the greatest even $n\le B/(100+m\gamma)$. For irrational $c_2$
use the lengths from the approximations and put
$B=\lceil(100+m\gamma)n\rceil$. Iterate (9) with fresh randomness
at each step. The height stays above $95n$ for large $n$.
In each row each increment has the centered binomial law
independently of the past. The initial exponents are
$O_{m,C}(\sqrt n)$, so stopping on leaving $[-n^{0.60},n^{0.60}]$
costs $o(1)$. The errors of the fixed number of replacements
sum to $o(1)$.

Write $d_i^*$ for the final exponents. Conditional on them the
two terminal inputs use the same fresh $U$, each at height
$$
 v_i=w-m\gamma n+\log_2 c_i+\theta d_i^*=100n+o(n).
$$
By (2), except on probability at most $2\eta$ the two visits,
if present, give
$$
 G=d_1^*-d_2^*+\frac{v_1-v_2}{2\gamma}+O_\eta(\sqrt n)
   =\frac{d_1^*-d_2^*}{\gamma}+O_\eta(\sqrt n).
$$
The constants are independent of $m$ since eventually
$90n\le v_i\le110n$. For irrational $c_2$ the exponent
difference, ignoring the negligible stopping error, is a
translate of a fair binomial of length $2mn$. A prescribed
$G$ restricts it to an interval of length $O_\eta(\sqrt n)$.
The maximum atom gives upper limit $2\eta+O_\eta(m^{-1/2})$.

For integral coefficients use `tracks_coalescing_rows` and
`tracks_coalescing_rows_supplements` in
`paper/parts/p02_two_starts/several_tracks.tex`. In the
one-word case used here, start with $d_i/\sqrt n$ converging
and let $W_*$ be a uniform $n$-bit word. Form rows
$c_i3^{\lceil n^{2/3}\rceil+d_i}W_*$ modulo $2^n$.
Adding each row's centered count to $d_i$ and dividing by
$\sqrt n$ gives in the limit two Brownian positions after
one unit of time, each of variance rate $1/4$, from the
limiting initial positions. They move independently, except
that for a ratio $c_1/c_2\in3^{\mathbb Z}$ they coalesce
at first contact, including contact at time zero. This is the
proposition at scale $n$, with its time $\gamma$ and its
positions divided by $2\sqrt\gamma$. The limit composes over
any fixed number of independent fresh words. It applies here
since $W=3^{\lceil n^{2/3}\rceil+p}W_*\bmod 2^n$ is uniform
given the current exponents, and $p=\min_i d_i$ at that stage.

Pass to a subsequence with both initial scaled exponents
convergent. For $c_1\ne c_2$ the ratio cannot be a power
of three. The limiting scaled difference is a translated
normal of variance $m/2$. For $c_1=c_2$ its part off zero
is dominated by this normal, since only paths avoiding contact
contribute there. Hence the preceding upper limit still holds,
in the equal case first restricting to
$|d_1^*-d_2^*|\ge a\sqrt n$ for fixed $a>0$. Indeed the
scaled intervals have bounded length depending on $\eta$.
Take a further subsequence with convergent centers in the
extended real line and use the closed interval bound, or
tightness for centers tending to infinity.

On the complementary event for equal coefficients, conditional
on the exponents, the terminal floors differ by a factor $3^g$
and a shift in $[0,3^g)$, with $g<a\sqrt n$. As in undoing
the rounding, (3) now at $n$ steps costs $O(a)+o(1)$.
On success the paths meet before any visit with equal adjusted
counts. Two disjoint branches cannot both be visited. At
equal targets both differences vanish. This removes the
possible atom for the event in (7).

Let $a$ and $\eta$ be small and then $m$ large. The subsequence
argument works for every sequence of parameters and prescribed
counts, hence gives uniformity. For integral coefficients all
large $B$ work at each tolerance. For irrational $c_2$ choose
successively increasing available heights as the tolerance
decreases to zero. This proves (7).

## Separating the measures

Take $u$ of law $\lambda_{y_1}$ and test $\alpha u$ in (4)
at $y_2$. Retain $x$ in (5) with error $\epsilon$. Return to
$m=B/(2\gamma)$ and restrict the test to $|j_2(z)-m|\le K\sqrt B$.
For rational $\alpha y_2/y_1$ factor it as
$(c_2/c_1)2^h3^\ell$ with $h,\ell\in\mathbb Z$ and $c_1,c_2$
relatively prime positive integers prime to six. Otherwise
put $c_1=1$, $c_2=\alpha y_2/y_1$, $h=\ell=0$.
Each match has $D_2(z)=\alpha D_1(x)+O(1/Y)$. Put
$p=j_1(x)-j_2(z)$ and $s=t_1(x)-t_2(z)$. Since
$z/D_2(z)\ll Y$, we obtain the bounded-error case of `decode_ratio`.
Our $p,s$ here omit the shifts $\ell,-h$ in the paper. Thus
$$
 z=\xi x+O(1),\qquad \xi=(c_2/c_1)2^{h-s}3^{\ell+p}.
$$
Here $\xi\asymp1$ and the count windows give $p=O(\sqrt B)$.
Taking logarithms of $\xi$ now gives $s=\theta p+O(1)$.
There are only $O(\sqrt B)$ pairs $(p,s)$.

Fix such a pair. Cover the possible $x$ by boundedly many
intervals $[2^{B+k},2^{B+k+1})$ with bounded integral $k$.
Draw $x=\lfloor2^{B+k}U\rfloor$ on one interval. Every eligible
$z$ lies within a bounded integer shift of
$\lfloor\xi 2^{B+k}U\rfloor$ for every $U$ giving this $x$.
For each fixed shift, (3) at $\lfloor B/4\rfloor$ steps with
gap zero on the second marginal preserves the visit, date
and count except on probability $o(1)$. All compared sites
stay above the target through that time.

The unshifted arguments are $c_i2^{w_0+u_i}3^{d_i}U$ with
$$
 w_0=B+k-\log_2 c_1,\qquad (u_1,u_2)=(0,h-s),
 \qquad (d_1,d_2)=(0,\ell+p).
$$
Put $a_i=u_i-\min(u_1,u_2)$ and $r_i=\lfloor a_i/2\rfloor$.
Apply the one-row proof of (10) at log height $B+O(1)$ with
$a_i$ initial steps and deterministic $r_i$.
The heights are $B+O(\sqrt B)$ and $a_i=O(\sqrt B)$, so
the error is $O((1+\sqrt{a_i})/\sqrt B)=o(1)$ by the
binomial variance. At length zero no comparison is needed.
The new common height is $w=w_0+\min(u_1,u_2)$ and the
exponents are $d_i+r_i$. The counts have fallen by $r_i$
and the dates by $a_i$, leaving required differences
$$
 G=p+d_1-d_2=-\ell,\qquad L=s-a_1+a_2=h.
$$
At equal targets alignment would require $c_1=c_2$ and
$h=\ell=0$, hence $\alpha=1$. Keeping $L$ excludes even a
nontrivial power of two. At disjoint branches alignment is
impossible by definition.

All parameters are in (7) for one fixed $C$. Thus along its
heights the probability is $o(1)$ uniformly in $(p,s)$.
Each $x$ has mass $2^{-B-k}$ on its interval, so summing
over the bounded shifts and intervals gives $o(Y)$ eligible
pairs $(x,z)$ for each $(p,s)$. By (5) and the normalization
in (4), the expectation of the truncated test on retention
is $o(Y\sqrt B)/(Y\sqrt B)=o(1)$.

If a measure is dominated by both $S_\alpha\lambda_{y_1}$
and $\lambda_{y_2}$, choose $\rho$ by (6) at $y_2$ for
error $\epsilon$. Choose $K$ so the tail of (4) is below
$\rho/2$ and then take the heights just obtained. The common
mass below threshold $\rho$ is less than $\epsilon$ by (6).
Above or at threshold it is at most $\epsilon+o(1)$ by
discard and Markov's inequality. Thus the common measure
vanishes. Taking the minimum of the densities relative to
the sum proves mutual singularity. Positive normalization
does not affect this conclusion. This proves the mutual singularity
assertion of `decode_separation` and part (1). The paper goes on
to show that each measure gives zero mass even to the closed
support of the other.

### A single Borel test

We prove the existence of a Borel test as in `decode_carrier`.
There is a Borel set $E_y\subseteq[D_*,1]$ of full
$\lambda_y$-measure with $(S_r\lambda_y)(E_y)=0$ for every
$r>0$ other than one. For $u\sim\lambda_y$ on retention in
(5), any interval of length $c/Y$ costs $O_{c,\epsilon,y}(\sqrt B/Y)$.
Indeed after enlarging by $8/Y$ on each side there are
$O(\sqrt B)$ counts, boundedly many dates per count and
boundedly many representatives per date and count by (1).

Let $r_B\to r>0$, $r\ne1$. By the separation just proved
and inner regularity take a compact $\lambda_y$-null set $K$
with $\Pr(ru\in K)>1-\epsilon$. On this event all terms
of $A_{y,B}(r_Bu)$ come from $D(z)$ within
$|r_B-r|+10/Y$ of $K$. There are $o(Y)$ such $z$ in
$[Y,4Y]$. Indeed the empirical sum there divided by $Y$
tends weakly to $3\mu_y$ by subtraction. Bound first on
a fixed closed neighborhood and then shrink it. By the
interval bound, including the normalization in (4), each
term costs $O_{\epsilon,r,y}(1/Y)$ in expectation on
retention. Thus $A_{y,B}(r_Bu)\to0$ in probability since
$\epsilon$ is arbitrary. By compactness this is uniform on
compact sets of positive ratios excluding one.

For integers $j\ge2$ choose $\rho_j$ by (6) at error $2^{-j}$.
Take increasing $B_j$ so $E_j=\{u:A_{y,B_j}(u)\ge\rho_j\}$
has $\lambda_y$-mass at least $1-2^{-j}$ and $S_r\lambda_y$-mass
at most $2^{-j}$ for $1/j\le r\le j$, $|r-1|\ge1/j$.
Summability gives the assertion for
$E_y=[D_*,1]\cap\liminf_j E_j$.

## The inverse path

Take $k\ge1$, with $k$ at least the period if $y$ is cyclic.
The row $B_k(y)=\{v\in U_3:t_y(v)=k\}$ is finite since a site
has at most two parents. Every $v$ in the row is nonperiodic.
Otherwise $y$ would lie on its cycle and the first visit would
take less than one period. For every $w\in P(v)$,
$$
 t_y(w)=t_v(w)+k,\qquad D_w^{(y)}=D_w^{(v)}D_v^{(y)} .
$$
An earlier visit to $y$ before reaching $v$ would put $v$ on
a cycle through $y$. After reaching $v$ the first visit takes
exactly $k$ steps. The product follows by (1). In particular
the sets $P(v)$ in a row are disjoint, since the site $k$
steps before the first visit is unique.

Visitors with fewer than $k$ steps form a finite set. Those
whose site $k$ steps before arrival is divisible by three lie
on finitely many doubling chains. Indeed a multiple of three
has only the even parent, again divisible by three. These
chains have density zero. Applying the weak limits to each
remaining branch gives `decode_row`,
$$
 \mu_y=\sum_{v\in B_k(y)} S_{D_v^{(y)}}\mu_v,\qquad
 d(y)=\sum_{v\in B_k(y)}d(v).
 \tag{11}
$$

At the first allowed depth choose $v$ with probabilities
$d(v)/d(y)$. Its forward iterates specify all earlier
coordinates of the inverse path. They remain in $U_3$ since
$T$ preserves $U_3$. Continue at each nonperiodic $v$ by
choosing $u\in U_3$ with $Tu=v$ with probabilities $d(u)/d(v)$.
These sum to one by (11) at depth one for $v$. Every such $u$
is nonperiodic and first reaches $y$ one step later than $v$
by the date identity. Thus every prefix is a reversed first
visit and has distinct sites. The probabilities telescope
to the stated marginals. They also give the limits for uniform
visitors through $X$ by the same partition.

For uniqueness take two candidate laws and any finite prefix
length. Take a depth $k$ beyond this length and both thresholds.
Every inverse path has $x_k\in B_k(y)$ by distinctness, and
$x_k$ determines the whole prefix by forward iteration. Thus
the two laws agree on every cylinder and hence on the product
Borel sets. This uses only the eventual marginals.

The corrections on a path converge to
$$
 D=\prod_{\substack{i\ge1\\x_i\ {\rm odd}}}
     \left(1+\frac1{3x_i}\right)^{-1}\in[D_*,1].
$$
The approximation by finite products is uniform even on finite
reversed first visits of sufficient length. For $M\ge y$, beyond
depth $\max\{t_y(v):v\in P(y),\ v\le M\}$ every site exceeds
$M$. The reciprocal bound gives an $O(M^{-\beta})$ tail for
the logarithm. Finite products depend on a finite prefix.
Thus for continuous tests on $[D_*,1]$ we can first pass to
the prefix limit and then let the product length grow, also
with any fixed prefix prescribed. By weak convergence at $y$
and on each branch in (11) this gives law $\lambda_y$ for $D$
and, for each Borel set $E$,
$$
 \Pr(x_k=v,\ D\in E)=
        \frac{(S_{D_v^{(y)}}\mu_v)(E)}{d(y)}
                   \qquad(v\in B_k(y)).
$$

The summands of (11) are pairwise mutually singular by
separation on disjoint branches, after dividing both scales
by one of them. For each pair choose complementary Borel sets
of full measure for the respective terms. Intersect the sets
for each term to obtain disjoint tests recovering $x_k$ from
$D$ almost surely. Apply these tests at all allowed depths,
use $T$ for the earlier coordinates and give inconsistent
answers a fixed inverse path. The tests and consistency
conditions are countable, so this gives a Borel function
recovering the whole path on a single event of probability one.

Finally fix $P>0$ and write $z=[-\log_2 D]_P$. The candidates
$2^{-z+lP}$, $l\in\mathbb Z$, are precisely $2^{lP}D$ as a set.
Almost surely $D\in E_y$ and for each nonzero integer $l$,
$\Pr(2^{lP}D\in E_y)=0$. A countable union of null sets is null.
Selecting the unique candidate in $E_y$ and using a fixed
default otherwise is Borel. Composing with the path function
proves (2) for this $P$.
