---
name: theory/g2_divergence/L11827_paired_tail_countermodels/_proof
title: Three paired-tail constructions
desc: Periodic count drift, a quadratic critical tape without cancellation, and a balanced affine schedule with unbounded but cancelling tails.
tags: []
sources: []
created: 2026-10-29T20:45:00Z
updated: 2026-10-29T20:45:00Z
---

# Three paired-tail constructions

This proves
[[theory/g2_divergence/L11827_paired_tail_countermodels/_index|L11827]].
All bits below prescribe affine branches; they are not asserted to be
the actual parity of an ordinary integer. For such a tape, write

$$
x_t=P_t(x_0+\kappa_t),\qquad
\kappa_t=\sum_{\substack{s<t\\w_s=1}}1/(3P_s).
$$

This follows by substituting the odd and even branches. When $P_t$
tends to infinity and $\kappa_t$ converges, the completed coordinate
has limit $x_0+\kappa_\infty$. Independently,
$L_{t+1}-L_t=1/P_t$ at an even letter and zero at an odd one,
so the scaled remaining even tail is
$H_t=P_t(\Lambda-L_t)$ whenever the limit is finite.

## Matching with no recurrent count difference

Repeat $u=110$ and $v=1110$. Their multipliers are $9/8$ and
$27/16$, and their normalized carry limits are respectively
$5$ and $19/11$. Choose positive starts
$n=27$ and $m=157/11<n$. Their completions are 32 and 16.
Both trajectories grow exponentially and have finite reciprocal
sums and bounded odd runs. But the count difference satisfies
$k_{t+12}=k_t+1$, so every fixed value occurs only finitely often.
In particular its zero clocks are $0,1,2,4,5,8$.

## Matching and recurrence without signed cancellation

Set $K=16$ and let $A_t$ be the least nonnegative integer $a$ with

$$
K^2 3^a\ge2^t(t+K)^2.
$$

The successive threshold ratio is
$2((t+K+1)/(t+K))^2<3$. Thus $A_{t+1}-A_t$ is either zero or
one and defines a tape. Minimality gives

$$
(1+t/K)^2\le P_t=3^{A_t}/2^t<3(1+t/K)^2. \tag{1}
$$

Two consecutive zeros would divide $P_t$ by four while its lower
bound grows, contradicting (1). Six consecutive ones would multiply
it by $(3/2)^6$, exceeding
$3((K+6)/K)^2$ times the initial lower bound, also contradicting
(1). In particular every six positions contain an even letter.

The normalized carry limit satisfies

$$
0\le\kappa\le(1/3)\sum_{s\ge0}(1+s/K)^{-2}
\le(K+1)/3.
$$

Use this same tape for positive real starts $n=20$ and
$m=(20-\kappa)/2>0$. They have equal count functions, completions
$20+\kappa$ and $(20+\kappa)/2$, quadratic growth, and finite
reciprocal sums. Their scaled even tails are equal, since the
tapes are equal, and
$b_t=-H_t/2$.

For $s\in[t,2t)$, (1) gives $P_t/P_s\ge1/12$.
Every six positions contain an even letter, hence

$$
H_t\ge\lfloor t/6\rfloor/12\longrightarrow\infty.
$$

Thus $b_t$ tends to minus infinity. Exact completion matching,
recurrent counts, bounded formal depth and summability do not
give a bounded paired scaled tail at formal scope.

## Cancellation with unbounded individual tails

Use two paired blocks:

$$
A=(110,\ 110),\qquad
C=(11000101101101110,\ 11111110011000010).
$$

They have lengths 3 and 17, with multipliers
$p_A=9/8$ and $p_C=3^{10}/2^{17}<1$. The input and output carries
of $C$ are 552197 and 96041. Both pairs satisfy the polynomial
identity

$$
2C_v=C_u+5(3^{O_u}-2^L),
$$

so each preserves $x-2y=5$ and has equal total odd counts.
Their input runs have length at most three and output runs at most
seven, including block seams.

Let $G_j=(1+j/32)^2$ and let $P_j$ denote the common multiplier at
block boundary $t_j$. Start at $P_0=1$. At block $j$, choose $A$
if $P_j<G_{j+1}$ and choose $C$ otherwise. Induction gives

$$
p_CG_j\le P_j\le p_AG_j. \tag{2}
$$

For the $A$ case use $G_{j+1}/G_j<9/8$ to prove the lower bound,
and the selection rule for the upper bound. For the $C$ case use
the selection rule for the lower bound, and
$p_CG_j\le G_{j+1}$ for the upper bound.

The finitely many internal multipliers of the two blocks are bounded
above and below by positive constants. Their lengths lie between
3 and 17. Thus the all-clock multipliers are comparable to $(1+t)^2$,
so normalized carries and reciprocal sums converge for positive
formal starts. Start at any $n>5$, $m=(n-5)/2$. At every boundary,
$x_{t_j}-2y_{t_j}=5$, the counts agree, and $b_{t_j}=-2$.
Since $P_j\to\infty$, the completions match by a factor of one half.

The total scaled even deposit inside either word of $A$ is $4/9$;
for the two words of $C$ it is respectively
$624220/59049$ and $168064/59049$. Hence every block on either
tape contributes at least $4/9$ before rescaling to the starting
boundary. For $j\le k<2j$, (2) gives
$P_j/P_k\ge p_C/(4p_A)$. It follows that both individual tails obey

$$
H^u_{t_j},H^v_{t_j}\ge(p_C/(9p_A))j\longrightarrow\infty.
$$

The finite telescoping identity at boundaries gives

$$
\tfrac12 H^u(t_j,t_N)-H^v(t_j,t_N)
 -2P_j/P_N=-2.
$$

For fixed $j$, the terminal term tends to zero as $N\to\infty$,
and the infinite signed half-difference is exactly $-2$.
For $N=2j$, however, its magnitude is at least
$p_C/(2p_A)>0$ by (2). This disproves a uniform moving-start
truncation inference from pointwise terminal convergence.

The starts $27,11$ are useful exact finite real test values, but the
prescribed tapes cease to match their actual parities. No ordinary
infinite realization, paid divergent ordinary output, or coverage
of arbitrary H2 sources is asserted by any of these constructions.
