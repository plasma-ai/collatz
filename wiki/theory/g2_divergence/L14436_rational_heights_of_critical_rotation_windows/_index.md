---
name: theory/g2_divergence/L14436_rational_heights_of_critical_rotation_windows
desc: |
  Convergents determine the least signed rational height
  of critical rotation words up to a polynomial factor.
  The phase mass below a height cutoff oscillates. Both
  behaviors transfer at growing widths to a fixed distinct
  positive orbit with sublinear upward variation. The widths
  depend on the losses from clipping the running parity sum.
tags: []
sources: []
id: L14436
statement: |
  Put alpha=log_3 2 and otherwise use binary logs. For any binary
  word W let H(W) minimize max(|P|,R) over integer P and positive
  odd R such that P/R has departure parities W under T(x)=x/2 for
  even numerator and (3x+1)/2 for odd numerator. For integer m>=1
  let W=W_m(u) have bits floor(u+(t+1)alpha)-floor(u+t alpha) at
  0<=t<m, with 0<=u<1.
  Let j(W) minimize i+d over completions by i>=0 initial letters
  and a repeated block of length d>=1. For each W_m(u),
  2^min(j-2,floor((m-1)/2))/(2m+6)<=H(W)<=(2j+6)2^j.
  For consecutive continued fraction denominators q_prev,q,Q of alpha
  with q sufficiently large and 2q+q_prev-2<=m<=2Q+q-2, put
  J=max(q,m-Q-q+2). Then min_u j(W)=J and
  min_u log H(W)=J+O(log m) uniformly.
  With uniform u put C_m=Pr(H(W)<=2^(m/4)), delta_b=dist(b alpha,Z).
  Let F_q(M) be the probability for consecutive q,Q as above
  that u+t alpha modulo one for 0<=t<M avoids a given half-open
  arc of length delta_q. It is
  1-M delta_q for 1<=M<=Q, (q+Q-M)delta_Q for Q<=M<=q+Q,
  and zero thereafter. For any integers q<=h<Q and m>=3h,
  Pr(j(W)<=h)=F_q(m-h+1). For all sufficiently large q,
  C_(2Q+q-2)=0. As m runs over lengths and q over denominators,
  limsup_m C_m=limsup_q F_q(3q)>=8/113.
  For any binary word w of length N>=1 start at zero and successively
  add w_i-alpha, clipping to [0,1] after each addition. Write P_N
  and L_N for the sums of upper and lower excesses removed, both
  nonnegative, and V=P_N+L_N. For any convergent denominator b<=N
  and 1<=m<=b the law at a uniform start among N-m+1 complete
  m-bit windows differs from the law of W_m(u) for uniform phase
  by O((m+1)(1/b+bV/N)+b/N) in total variation, uniformly.
  For the first N departure bits on one fixed positive integer
  orbit of distinct states, along any N tending to infinity with
  P_N=o(N), take b the largest convergent denominator at most
  sqrt(N/(1+V)). Then b tends to infinity and the error is o(1)
  uniformly for 1<=m<=floor(sqrt(b)). On these same horizons
  there are two choices of m tending to infinity in this range
  such that the fraction of complete windows with H<=2^(m/4)
  tends to zero for one and is at least 8/113-o(1) for the other.
  [map: shortcut T on signed rationals of odd denominator]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T03:08:44Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14436_rational_heights_of_critical_rotation_windows

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14436_rational_heights_of_critical_rotation_windows/_proof|_proof]]: A split in a rotation interval forces two different numerators
in one binary class. Avoiding the shorter part gives a periodic
suffix. Deleting points from a convergent partition computes the
measure of avoidance. Comparing each clipped block with a
translated grid controls the full law at growing widths.

***

**The frequency of small rational followers oscillates with the
window length. On a distinct positive orbit with sublinear upward
variation both behaviors occur at growing lengths.**

## Statement

Put $\alpha=\log_3 2$. Other logarithms are binary. For $0\le u<1$
and integer $m\ge1$ let $W=W_m(u)$ be the word with bits
$$
 w_t=\lfloor u+(t+1)\alpha\rfloor-\lfloor u+t\alpha\rfloor
 \qquad(0\le t<m).
$$
For any binary word $V$, a signed rational $P/R$ with positive
odd denominator follows $V$ if its first $|V|$ departure parities
are $V$. The shortcut step takes
$x$ to $x/2$ for an even numerator and to $(3x+1)/2$ for an odd
numerator. Minimize $\max(|P|,R)$ over followers to define $H(V)$.
Let $j(W)$ be the least $i+d$ for which $W$ starts an infinite
word $UBBB\cdots$ with $|U|=i\ge0$ and $|B|=d\ge1$.

For each rotation word $W_m(u)$, writing $j=j(W)$,
$$
 \frac{2^{\min(j-2,\lfloor(m-1)/2\rfloor)}}{2m+6}
 \le H(W)\le (2j+6)2^j.                                      \tag{1}
$$
For consecutive continued fraction denominators $q_-,q,Q$ of
$\alpha$ with $q$ sufficiently large, take
$$
 2q+q_- -2\le m\le 2Q+q-2,\qquad J=\max\{q,m-Q-q+2\}.
$$
These intervals cover all sufficiently large lengths and agree
on $J$ at shared endpoints. Uniformly on each interval,
$$
 \min_u j(W_m(u))=J,\qquad
 \min_u\log H(W_m(u))=J+O(\log m).                            \tag{2}
$$

Now take $u$ uniform on $[0,1)$. Write $\delta_b=\|b\alpha\|$
for distance to the nearest integer. Let $F_q(M)$ be the probability
that the first $M$ phases $\{u+t\alpha\}$, starting at $t=0$, miss
a given half-open arc of length $\delta_q$. For consecutive $q,Q$
as above,
$$
 F_q(M)=
 \begin{cases}
 1-M\delta_q & 1\le M\le Q,\\
 (q+Q-M)\delta_Q & Q\le M\le q+Q,\\
 0 & M\ge q+Q .
 \end{cases}                                                \tag{3}
$$
For any integers $q\le h<Q$ and $m\ge3h$,
$\Pr(j(W_m(u))\le h)=F_q(m-h+1)$. Put
$C_m=\Pr(H(W_m(u))\le2^{m/4})$. Then
$$
 C_{2Q+q-2}=0\ \text{for all sufficiently large }q,\qquad
 \limsup_{m\to\infty} C_m
 =\limsup_{q\to\infty} F_q(3q)\ge\frac{8}{113},               \tag{4}
$$
where $q$ runs through convergent denominators.

### Transfer to a single word

Let $w$ be any binary word of length $N\ge1$. Start with $s_0=0$.
For $0\le i<N$ put
$$
 v_i=s_i+w_i-\alpha,\qquad
 p_i=(v_i-1)_+,\qquad l_i=(-v_i)_+,\qquad
 s_{i+1}=v_i-p_i+l_i .
$$
Write $P_N=\sum_{i<N}p_i$, $L_N=\sum_{i<N}l_i$ and $V=P_N+L_N$.
Let $\mu_{N,m}$ be the law of the $m$ bits starting at a uniformly
chosen index in $0,\ldots,N-m$. Let $\nu_m$ be the law of $W_m(u)$
for uniform $u$. For every convergent denominator $b\le N$ and
$1\le m\le b$, uniformly in the word and all these parameters,
$$
 \sup_{A\subseteq\{0,1\}^m}|\mu_{N,m}(A)-\nu_m(A)|
 \ll (m+1)\left(\frac1b+\frac{bV}{N}\right)+\frac bN .        \tag{5}
$$

On one fixed positive integer orbit $x_i=T^i x_0$ of distinct
states take $w_i=x_i\bmod2$. Along any sequence of horizons
$N\to\infty$ with $P_N=o(N)$ choose $b$ to be the largest convergent
denominator at most $\sqrt{N/(1+V)}$. Then $b\to\infty$ and the
error in (5) tends to zero uniformly for $1\le m\le\lfloor\sqrt b\rfloor$.
Write
$$
 C_{N,m}=\mu_{N,m}\{V'\in\{0,1\}^m:H(V')\le2^{m/4}\}.
$$
There are two choices $m_0(N),m_1(N)$ tending to infinity within
this range on the same horizons, with
$$
 C_{N,m_0(N)}\longrightarrow0,\qquad
 C_{N,m_1(N)}\ge8/113-o(1).                                  \tag{6}
$$

## What it says

The phase measure weights words by the lengths of their intervals
of intercepts. At some lengths every phase requires more than
$m/4$ bits of log height. At other lengths a positive fraction of
the circle admits followers of at most that height, even with no
preperiod. The [[theory/g2_divergence/L14436_rational_heights_of_critical_rotation_windows/_proof|proof]]
also gives the rational start explicitly when $j\le m/3$ and $m$
is large.

The width in (5) is common to all starts in a given sample. The
event can change with the width. In (6) both choices use the same
prefix of the integer trajectory.

## What it does not give

A follower can be negative or nonintegral. The transfer requires
no particular rate of sublinear variation, but its available widths
depend on the total loss. It does not apply automatically at the
individual widths $\lfloor\log x_i\rfloor$. No existence or
exclusion of a distinct infinite integer orbit follows.

## What was on file and what is new

[[theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/_index|L583]]
uses periodic agreement to exclude small positive integer
followers of a specific mechanical word. [[theory/models_computation/unit_return_trace/L8151_mechanical_word_denominator/_index|L8151]]
bounds cancellation in the denominator for mechanical words of
halving counts. [[theory/g1_tower/L13560_word_follower_elementary_floors/_index|L13560(c)]]
compares two rational followers by their determinant. Here two
repeated factors of one follower share a denominator. This gives
a bound on one height and leads to (2) and (4).

[[theory/g2_divergence/L14074_upward_variation_from_individual_states/_index|L14074]]
gives fixed-precision frequencies on an orbit with sublinear
variation. [[theory/g2_divergence/L14349_rotation_offsets_from_crossings/_index|L14349]]
describes limiting phases, gaps and fixed residues on corresponding
sequences of odd returns.
Here (5) controls the full law at growing shortcut widths using
only the losses and a convergent denominator.

[[theory/g2_divergence/div/L14034_rational_heights_of_parity_prefixes/_index|L14034]]
estimates heights at moving precisions relative to the current
bit length under a hypothesis on gains and the finite-place
rational Subspace Theorem.
[[theory/g2_divergence/div/L14342_frequency_of_large_rational_heights/_index|L14342]]
counts large heights at the local bit length and
[[theory/g2_divergence/div/L14343_odd_pairs_with_large_rational_heights/_index|L14343]]
treats neighborhoods of adjacent odd departures. That card and
[[theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment/_index|L14151]]
use the finite-place rational Subspace Theorem. The latter bounds
starting height in terms of factor complexity.
The phase law (4) does not impose an integer orbit hypothesis.

**The search behind "new".** On 2026-12-23 the search covered
the ledger, theory and research pages and library cards. Terms
included “rational follower”, “rotation factor”, “mechanical word”,
“phase mass”, “clipped buffer”, “sublinear upward variation”
and “signed rational height”. There was no outside literature
search.

## Standing

Proved, tier 0. The height and phase estimates come from working
arguments on periodic completions and phase measure. Separate
Astra readers checked the rotation cuts and endpoint estimates.
The argument for growing widths was checked separately from this
writeup. No independence from the original writers is assumed.
The card's author derived all the estimates, including the
determinant argument and the transfer to one orbit. No verification
record is filed.

**Dependency roles.** The proof is self-contained. It derives the
loss bound for distinct states directly, as in L14074. The other
cards were read for comparison only.

## How to verify

Keep the initial denominator at all dates. Check the two sides
of the cut at $-h\alpha$ using half-open intervals, including a
gap of exactly the same length as an interval. In (3) check which
gaps merge when the final samples are removed. For (4) choose
the convergent pair again after rounding the height cutoff. For
(5) count the exceptional prefix indices in each block, including
its right endpoint, before summing the losses. In (6) both choices
of width must fit below the same cutoff.

## Roadmap

The height, phase and transfer estimates are complete. To use
(6) against a lower bound on heights at the local bit length
one would need control at that scale on the same dates.
