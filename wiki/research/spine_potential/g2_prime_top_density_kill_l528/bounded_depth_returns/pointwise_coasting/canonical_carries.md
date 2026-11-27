---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/canonical_carries
title: "Canonical carry normalization and the noncanonical incidence gap"
desc: "Exact normalized rows retain their initial affine label, sparse canonical returns force completion matching, and the two original prefix identities locate the unresolved noncanonical return law."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:42:26Z
---

# Canonical carry normalization and the noncanonical incidence gap

***

The following deductions have author standing. They audit the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/_index|original-source transport sketch]]
and distinguish its exact and nonexact suppliers. Fix actual ordinary
orbits $x_t=T^t(n)$ and $y_s=T^s(m)$ unless a formal control is explicitly
specified. No claim below supplies an ordinary divergent H2 output.

## What a nonexact edge pins

In the shifted ternary coordinate $X=x+1$, the input branch is
$X'=\mu X+\varepsilon$, with $\mu=3^e/2$ and
$\varepsilon=(1-e)/2$. Write an actual output word of length $k$ and
odd count $q$ as $Y'=\lambda Y+E_w$, where $\lambda=3^q/2^k$.
If $Y=aX+\beta$ and $Y'=a'X'+\beta'$, direct subtraction gives

$$
(R-1)a'\mu X=a'\varepsilon+\beta'-\lambda\beta-E_w,
\qquad R=\frac{\lambda a}{a'\mu}. \tag{1}
$$

When $R\ne1$, the coefficients and output word pin one rational value
of $X$. This is a necessary incidence equation, not a construction of
an actual output occurrence. The same algebra holds for signed three
and positive five in their native coordinates.

If a full finite positive palette transports a word-complete divergent
H2 minimum into a paid source, that output is divergent by ordinary
determinism and cannot merge with the minimum. If only finitely many
edges were nonexact, the exact-edge valuation formula would bound the
remaining advances, and
[[theory/g2_divergence/L4520_finite_affine_transport_rigidity/_index|L4520's rigidity]]
would force merger. Such a full bridge must therefore have infinitely
many nonexact edges obeying (1). Infinitely many pinned incidences alone
do not give full input coverage, compatible clocks, or full output H2.

This observation does not invalidate coasting exclusion: a paid supplier,
[[theory/g2_divergence/L4538_bounded_mean_transport_coasting/_index|L4538's bounded-mean-clock alternative]],
and a genuine ordinary coasting exclusion would still yield a contradiction.
Neither the exclusion nor the supplier is proved here, and no strictly
weaker-than-L528 classification of either is asserted.

## Normalization retains the initial affine identity

Fix odd $n>1$, $m=(n-1)/2$, and prescribe the initial *affine map*
$\phi_0(z)=(z-1)/2$. For an odd branch $(qz+c)/2$, normalize the
exact transport to

$$
y_s=A_sx_{s+1}+B_s,\qquad
A_0=1/q,\quad B_0=-(q+c)/(2q). \tag{2}
$$

For $e=x_{s+1}\bmod2$ the unique coefficient successor is

$$
\begin{aligned}
\delta&=(e+B_s)\bmod2,\\
A_{s+1}&=q^{\delta-e}A_s,\\
B_{s+1}&=(q^\delta B_s+c\delta-cA_{s+1}e)/2.
\end{aligned} \tag{3}
$$

Here parity is taken in $\mathbb Z_2$. The slopes are powers of $q$,
hence odd units, so $\delta$ is exactly the actual output parity.
Induction shows that $B_s$ has odd denominator dividing the denominator
of $A_s$: the $e=0,\delta=1$ case multiplies both by $q$, the
$e=1,\delta=0$ case introduces at most one further factor $q$, and
division by two cancels by the parity relation. The other cases keep
the denominator bound.

For an everywhere-exact finite palette beginning at clocks $(0,0)$
with this prescribed $\phi_0$, valuation of the slope identity gives

$$
k_t=1+v_2(a_t)-v_2(a_{t+1}),\qquad
s_t=t-1-v_2(a_t). \tag{4}
$$

Choose a fixed nonnegative $L$ with $L+v_2(a_t)\ge0$ for every palette
slope. Remove $L$ input letters and advance the output by
$L+v_2(a_t)$ actual letters. The new clocks are $(t+L,t+L-1)$.
Only finitely many new affine maps are possible. Composing the exact
identities from the original $\phi_0$ identifies them with the unique
row (2)--(3). Thus every such exact finite palette normalizes to a tail
of that row. Conversely, a finite eventual range of the row, together
with its finite prefix and the initial half-source map, gives a full
exact finite palette; the first input step has output advance zero.

**Scope of the conclusion.** Fixing only $m$ does not prescribe
$\phi_0$: other affine lines through $(n,m)$ have other initial labels.
The proposition does not exclude them. For any exact finite palette,
its own initial label gives a bounded clock lag by (4), with the
corresponding additive constant. The ternary valuation of its slope
identity also bounds synchronous odd-count discrepancy. Boundedness
of the particular intercept row (2) is not necessary without the
prescribed initial affine map.

## Formal and ordinary boundary controls

At a fixed finite word length, every coefficient prefix is finite.
Enlarging its palette until it covers that prefix cannot establish one
finite palette covering all future lengths. On the formal periodic
word $(110)^\infty$, the source is $-5$ and its half-source is $-3$,
which reaches the fixed point $-1$. At indices $s=6,9,12$, the
normalized pairs are $(1/3,4/3)$, $(1,6)$, $(3,20)$, and continue
with unbounded slopes. This refutes one finite prescribed half-source
palette covering every run-at-most-two tape. It is a negative ordinary
control, not a positive divergent orbit. Finite coverage ratios, even
after removing forced mergers, supply no asymptotic coverage law here.

The positive finite control is $n=8^N-5$, $m=(n-1)/2$, $N\ge3$,
and $B=3N$. The input follows $(110)^N$ and

$$
x_B=9^N-5,\quad y_{B-1}=3^{3N-3}-1,\quad
A_{B-1}=3^{N-3},\quad B_{B-1}=5\cdot3^{N-3}-1. \tag{5}
$$

The output begins with 100 and then has odd steps through time $B-2$;
after three steps $y_3+1=3\cdot2^{B-4}$, proving (5).
Both binary tails are zero at these clocks. At input times $3r<B$,
the odd part is $2^{3(N-r)-2}9^r-1$, increasing with $r$; the next
two phases multiply that odd part by 3 and 9. The boundary also has
larger order. Thus no smaller input order occurs through $B$.
The unbounded coefficients across $N$ refute a uniform boundary bound,
not a finite bound allowed to depend on one fixed original source.

There is a separate integrality test for a prescribed formal branch.
Once a rational state has negative $v_2$, every odd-multiplier branch
and subsequent division by two lowers $v_2$ by exactly one. For any
fixed finite rational palette, eventually $v_2(az)$ lies below both
zero and $v_2(b)$ for every pair, so $az+b$ cannot be an integer.
For the formal real branch from 3 following the initial 110 repetition
of [[theory/g2_divergence/L4541_formal_polynomial_h2_tape/_index|L4541]],
the first noninteger is at time 4. The palette $P_{735}$ defined in
[ordinary hits](ordinary_hits.md) has no integral evaluation after
time 7. Signed ternary and positive quinary versions first fail
integrality at time 2 and have no integer evaluations after time 5
for the corresponding denominator-$4q$ palette.
This prevents that formal branch from furnishing ordinary output hits;
it does not exclude ordinary coasting. Changing positive finite lifts
avoid the mismatch only over their changing horizons.

## Sparse canonical recurrence already requires completion matching

Fix one proper prefix $m_j=(n-r_j)/2^j$ and its prescribed original map.
At any nonnegative input and output cuts $t,s$, put $P_x(t)=3^{O_x(t)}/2^t$,
$P_y(s)=3^{O_y(s)}/2^s$, and $H_x=(x+1)/P_x$, $H_y=(y+1)/P_y$.
The canonical row has

$$
A_j(t)=2^{-j}\frac{P_y(s)}{P_x(t)},\quad
\beta_j(t)=B_j(t)+1-A_j(t),\qquad
H_y(s)=2^{-j}H_x(t)+\frac{\beta_j(t)}{P_y(s)}. \tag{6}
$$

Suppose this row visits one fixed finite positive coefficient set at
unbounded input times of a divergent input. Positivity and finiteness
force the actual output values to infinity along those visits; ordinary
determinism proves output divergence. The finite completion implication
used in [[theory/g2_divergence/L9334_completion_quantized_clock/_index|L9334]]
gives $P_x,P_y\to\infty$ and $H_x\to K_n$, $H_y\to K_{m_j}$.
Taking (6) along the visits proves the necessary equality

$$
K_{m_j}=2^{-j}K_n. \tag{7}
$$

This is necessary for sparse canonical visits, not just full coverage.
A finite bank of canonical rows only permits extraction of one $j$
and does not remove (7). If the output is eventually periodic, its
cycle multiplier is less than one: its positive affine constant in
$y=\lambda y+b$ forces $\lambda<1$. Thus $P_y\to0$ and the
canonical slopes tend to zero, precluding finite positive slope returns.
If the output diverges but (7) fails, then
$\beta_j/P_y$ tends to a nonzero constant, so the intercept escapes.
If (7) holds, it yields only $\beta_j=o(P_y)$, not bounded recurrence
or output depth control. Also finite $K_{m_j}$ already entails
divergence, since an eventually periodic positive orbit has $H_y\to\infty$.

Changing the initial affine label changes the multiplier in (7).
Genuinely nonexact pointwise hits are not canonical returns and need
not satisfy that equality. A bounded canonical-carry argument would
already be proving an exact completion coincidence for a second
divergent orbit; the original zero source bits have not supplied it.

At a canonical hit with slope $a$, valuations give
$s=t-j-v_2(a)$ and $O_y(s)-O_x(t)=v_3(a)$; a slope having another
prime factor cannot be canonical. A fixed finite palette therefore gives
bounded clock lag on this branch, even when its returns are sparse.
It does not bound the excursions between those returns.

The finite-completion implication can also be seen directly. At each
even step $H_x(t+1)/H_x(t)=1+1/(x_t+1)$, while odd steps leave $H_x$
unchanged. Reciprocal summability bounds this positive product and gives
a finite positive completion. Using reciprocal summability for a
hypothetical divergent orbit retains the premise standing consumed by
L9334; it is not an ordinary lower exponential rate.

The [explicit return blocks](exact_returns.md) show why recurrence in a
finite coefficient set alone gives no periodicity theorem. They support
a positive formal polynomial controller and disjoint rational cycles,
with their different completion and integrality qualifications stated.
The corresponding merger question for positive ordinary sources with
positive finite completion remains open.

## Two original-source identities for a noncanonical hit

For $m_j=(n-r_j)/2^j$, retain the actual prefix equations

$$
2^t x_t=3^O n+C_x,\qquad
2^s y_s=3^Q m_j+C_y.
$$

The pointwise hit $y_s=ax_t+b$ is equivalent to

$$
\begin{aligned}
[2^t3^Q-a2^{s+j}3^O]n
={}&2^t3^Q r_j-2^{t+j}C_y\\
&+a2^{s+j}C_x+b2^{s+j+t}.
\end{aligned} \tag{8}
$$

This follows by substitution and clearing powers of two. Denominators
of $a,b$ can be cleared once for a fixed finite palette. The canonical
coefficient is $a=2^{t-s-j}3^{Q-O}$, precisely the value making the
coefficient of $n$ vanish. A noncanonical choice pins $n$ instead.
The finite remainders $r_j$ come from the same fixed ordinary source.
The prefix carries and both actual parity clocks remain unbounded;
finitely many remainders do not give a finite recurrence by themselves.

**Exact open link.** Force cofinally many actual solutions of (8)
across the fixed paid bank, with one finite palette and one fixed
full-depth bound. The [ordinary tests](ordinary_hits.md) provide a
noncanonical long-reset instance and a complete 45-bit no-hit window
for the original-bit carry palette. They do not supply a return
estimate. This is a construction problem in the same frame, with
unrestricted H2 coverage still required.

Pinning the original $n$ after specifying both words does not make those
words independent. They are generated by $n$ and its fixed prefix.
Likewise an exponential lower growth rate gives a cumulative bound
$N(V)=O(\log V)$, not a smooth local density $O(1/V)$ or a joint
incidence bound. For comparison, the deterministic disjoint sequences
$x_t=2^t$, $y_t=2^t+1$ have summable reciprocals and a hit in the
one-pair palette $\{(1,1)\}$ at every time. They are not Collatz
orbits; they expose the missing joint-arithmetic premise in a statistical
inference. If a random output set actually satisfies marginal target
probabilities at most $C/x_t$, a union bound gives
$\Pr(\text{some hit after }T)\le C|M||P|\sum_{t\ge T}1/x_t$.
No such domination has been proved for a fixed Collatz pair. Rounded
agreement of finite completion truncations also cannot replace an exact
completion equality without a certified infinite-tail estimate.

## Exactness between sparse events retains both clock gaps

Consider two actual events on the same pair with input advance $r>0$
and output advance $k\ge0$. Suppose every slope numerator and
denominator in their finite palette is at most $H$, and every offset
has absolute value at most $B_0$. Set $L=\max(r,k)$ and
$C=H^2(H+2B_0+1)$. A nonexact edge satisfies

$$
x_t\le C3^L. \tag{9}
$$

Indeed, write the actual word maps as $\lambda x+E_r$ and
$\mu y+E_k$. A length-$\ell$ positive ternary word has
$0\le E_\ell\le(3/2)^\ell-1$. The edge equation is

$$
(\mu a-a'\lambda)x_t=a'E_r+b'-\mu b-E_k.
$$

A nonzero slope coefficient has absolute value at least
$1/(H^2\,2^L)$; the right side has absolute value at most
$(H+2B_0+1)(3/2)^L$. This proves (9). If the slopes agree, the
actual event forces agreement of the constants too, making the edge exact.

In particular, event gaps $\max(r,k)=o(\log x_t)$ are eventually
exact. Along the resulting exact tail the label
$\sigma=aP_x(t)/P_y(s)$ is one positive rational $\alpha$; finite
positive completions then give $K_m=\alpha K_n$. The label need not
be the original $2^{-j}$. Without a clock budget, (9) allows infinitely
many long nonexact gaps and is not an obstruction to the sparse supplier.
The same absolute-value proof works for the two cousins, replacing
$3^L$ by the corresponding odd multiplier to power $L$.

The [fixed reset into a merger cylinder](merger_hits.md) gives an actual
nonoriginal label and legal exact continuation. It also gives the
alternative open supplier of one paid merger-cylinder hit. Neither
supplier follows from (8), (9), source-bit termination, or an independence
model.
