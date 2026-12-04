---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/reported_determinants_ramps_free_tapes
title: Reports on the chain determinant, least starts of ramps and free tapes
desc: |
  Reports, not derived here. The chain determinant on windows
  whose hops increase: an inequality of sizes, a ceiling near
  d^(3/2) bits, a windowed form of the valuation of L3162 and
  L3165, and windows on which it is zero for every start. On ramps,
  a least start that persists is a shortest lattice vector, and a
  row of the arithmetic ramp loses after one changed bit. On block
  words with two free tapes, rows with two contacts share a factor.
tags: []
sources: []
created: 2026-12-04T03:04:27Z
updated: 2026-12-04T03:04:27Z
---

# Reports on the chain determinant, least starts of ramps and free tapes

[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/_index|..]]

***

**This page holds reports that are not derived here: on the chain
determinant of windows whose hops increase, on the least starts of
ramps, and on block words with two free tapes.**
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/certificate_barriers|The page on barriers for certificates has the theorems and the propositions that these reports stand beside, the setting of the ramps and the notation]].
Propositions named by number on this page are those of that page.

**Standing.** The section on the chain determinant restates two
working notes written with the model of this page's author, who is
the author of the page on barriers. The section on ramps restates
working notes of the outside work behind Theorems 1 and 2 of that
page. The section on free tapes restates one more work with the same
outside model. The standing paragraph of that page names both
models. None of the arguments was derived for this page. Each report
says what stands behind it. No program in the repository checks
them. They have no tier, and they add nothing to the tier of any
claim.

## The chain determinant on windows whose hops increase

The letters of this section are those of the proof page of L13493.

*Report, not derived here.* The inequality, the ceiling and the lemma
of this section were written in one working note and derived a second
time by hand in another, both by sessions of the model that wrote
this page. Each note also tested them on exact integers with a
program of its own. No reader outside those notes has read the
arguments. The margins and the counts of windows are computed; the
programs are not in the repository and the figures were not rerun.

**The setting.** An *anchor* of the orbit of a positive integer is a
time at which a maximal run of odd values begins. Its *depth* $d$ is
the length of the run, and its *bank* is the odd number
$m=(x+1)/2^d$, with $x$ the value there. A *window of $k$ hops* is a
choice of anchors $c_0<\cdots<c_k$ of one orbit, consecutive or not.
Hop $i$ has a length $K_i$, a number $D_i$ of odd steps and a
positive odd toll $A_i$ with

$$
2^{K_i}m_{i+1}=3^{D_i}m_i+A_i ,
$$

[[theory/g1_tower/L13493_increasing_hop_window_count/_index|as sections 1 and 2 of the proof page of L13493 (tier 1) define these numbers and prove this identity]].
Put $\beta_j=\sum_{i<j}K_i$, $\tau_j=\sum_{i<j}D_i$ and

$$
u_j=2^{\beta_j}3^{-\tau_j}m_j,\qquad\text{so that}\qquad
u_j-u_{j-1}=2^{\beta_{j-1}}3^{-\tau_j}A_{j-1}.
$$

Take windows $W_0,\dots,W_k$ of $k$ hops, on one orbit or on several,
and write $K^r_i$, $m^r_j$, $u^r_j$ and so on for the data of $W_r$.
The *chain determinant* is $\Delta=\det(u^r_j)_{0\le r,j\le k}$.

**On file.**
[[theory/models_computation/growing_burst_arithmetic/L8176_affine_hankel_source_rows/_index|L8176 (tier 0) has this determinant for the windows that slide along one chain of anchors, and shows that it has degree at most one in the start]].
[[theory/g1_tower/L3162_convex_tail_normalization/_index|L3162 (tier 0) gives its exact valuation at the 2-adic bank of a whole tape, when the sampled clocks are strictly convex]],
and
[[theory/g1_tower/L3165_weighted_convex_clock/_index|L3165 (tier 0) does the same for determinants weighted by a strictly convex clock]].
[[theory/g1_tower/L3166_binary_h1_content_norm/_index|L3166 (tier 0) computes the margin of such determinants on a tape with gaps of one even step: the logarithm of an odd content minus a multiple of the cube of the order]].
Section 9 of the proof page of L13493 proves that $\Delta\ne0$ when
every hop increases strictly from each window to the next. What is
reported here is the inequality of sizes that goes with that, its
ceiling, a form of the valuation that needs no convexity, and windows
on which $\Delta$ is 0 for every start.

**The inequality of sizes.** Suppose that $K^r_i<K^{r+1}_i$ for all
$r<k$ and $i<k$. Then

$$
\sum_{r=0}^k\beta^r_{k-r}-\alpha\max_\pi\sum_r\tau^r_{\pi(r)}
\ \le\ \log_2(k+1)!+\max_\pi\sum_r\lambda^r_{\pi(r)} , \tag{1}
$$

where $\alpha=\log_23$, $\pi$ runs over the permutations of
$\{0,\dots,k\}$, $\lambda^r_0=\log_2m^r_0$ and
$\lambda^r_j=\beta^r_{j-1}-\alpha\tau^r_j+\log_2A^r_{j-1}$ for
$j\ge1$.

*Argument.* Subtract each column of $(u^r_j)$ from the next. The
determinant does not change, and the entries become $m^r_0$ in the
column 0 and $2^{\beta^r_{j-1}}3^{-\tau^r_j}A^r_{j-1}$ in the column
$j\ge1$. They are positive numbers with the logarithms $\lambda^r_j$.
So $\log_2|\Delta|\le\log_2(k+1)!+\max_\pi\sum_r\lambda^r_{\pi(r)}$.
The banks are odd, so the term of $\pi$ in $\Delta$ has the 2-adic
valuation $\sum_r\beta^r_{\pi(r)}$. For $r<r'$ and $j<j'$,

$$
(\beta^{r'}_{j'}-\beta^{r'}_j)-(\beta^r_{j'}-\beta^r_j)
=\sum_{i=j}^{j'-1}(K^{r'}_i-K^r_i)>0 .
$$

So exchanging the values of $\pi$ at two rows that it leaves in order
lowers the sum strictly. The only permutation with no such pair is
$\pi(r)=k-r$. It is the one minimizer, so
$v_2(\Delta)=\sum_r\beta^r_{k-r}$ and $\Delta\ne0$; this step is
section 9 of the proof page of L13493. Every term of $\Delta$ has a
3-adic valuation of at least $-\max_\pi\sum_r\tau^r_{\pi(r)}$, and
$\Delta$ is a nonzero rational number whose denominator is a power
of 3. So $\log_2|\Delta|\ge v_2(\Delta)+\alpha\,v_3(\Delta)$. The two
bounds for $\log_2|\Delta|$ give (1).

**On consecutive anchors.** There a hop is $G$ even steps and then a
run: $K=G+d'$ with $d'$ the depth of the next anchor, $D$ is the
depth of the anchor it leaves, and the toll is $2^G-1$. Then
$\beta_j-\alpha\tau_j-\lambda_j=K_{j-1}-\log_2A_{j-1}>d_j$, and (1)
gives

$$
\sum_{r<k}d^r_{k-r}<\log_2m^k_0+\log_2(k+1)!+\alpha J_3+J_\infty ,
$$

where $d^r_{k-r}$ is the depth of the anchor $k-r$ of $W_r$, and
$J_3\ge0$ and $J_\infty\ge0$ are the amounts by which
$\max_\pi\sum_r\tau^r_{\pi(r)}$ and $\max_\pi\sum_r\lambda^r_{\pi(r)}$
exceed their values at $\pi(r)=k-r$. One depth from each window is
paid by one bank.

**The ceiling.** In (1) bound both maxima from below by their values
at the identity permutation. With
$S=\sum_r(\beta^r_r-\beta^r_{k-r})$ this gives

$$
\text{left}-\text{right}\ \le\ \sum_{r=1}^k\bigl(K^r_{r-1}-\log_2A^r_{r-1}\bigr)-S-\log_2(k+1)!-\log_2m^0_0 .
$$

Pair $r$ with $k-r$. For $2r>k$,

$$
(\beta^r_r-\beta^r_{k-r})+(\beta^{k-r}_{k-r}-\beta^{k-r}_r)=\sum_{i=k-r}^{r-1}(K^r_i-K^{k-r}_i)\ge(2r-k)^2 ,
$$

because the lengths of the hops are integers that increase from each
window to the next. So $S\ge k^2+(k-2)^2+\cdots=k(k+1)(k+2)/6$. On
consecutive anchors each bracket is at most a depth plus 1, and
$\log_2(k+1)!\ge k$. So if no depth exceeds $d$,

$$
\text{left}-\text{right}\le kd-\tfrac16k(k+1)(k+2)-\log_2m^0_0 .
$$

So (1) holds, whatever the windows, as soon as
$\log_2m^0_0\ge kd-k(k+1)(k+2)/6$. An argument that contradicts (1)
therefore never shows more than
$\max_k(kd-k^3/6)=\tfrac{2\sqrt2}3\,d^{3/2}$ bits for a bank, which
is $0.9428...\,d^{3/2}$. This is a barrier for every certificate of
this kind on consecutive anchors, at any choice of windows: it shows
at most $d^{3/2}$ bits, where $d$ is the largest depth.

**Margins on towers, computed and not rerun.** The notes state a
theorem as a target and do not prove it. For $0<\theta\le1$ and bits
$b_j$ take the tower with the depths $d_j=\lfloor j^\theta\rfloor+6$
and the gaps $g_j=\lfloor\alpha d_j\rfloor-2-d_j+b_j$. Let $M_d$ be
the number of blocks of depth $d$; call those blocks the *plateau*
of depth $d$. As window $r$ take the $k$ consecutive hops that begin
at the first block whose depths are at least 2 above those of window
$r-1$ at every hop. Then every hop grows by at least 2 from each
window to the next, whatever the bits, and (1) applies. By estimates
made by hand, (1) then reads about
$kd\le\log_2m+\log_2(k+1)!+0.53\,k^3+k^2$, while the bank that enters
block $j$ has fewer than $3j$ bits more than the start, with $j$
about $d^{1/\theta}$. So the bound expected for the start is about
$0.53\,d^{3/2}-3d^{1/\theta}$ bits, which grows with the depth
exactly when $\theta>2/3$. The table has the best *margin* over $k$,
in bits, computed in floating point. It is the left side of (1) minus
its right side, with each bank $m^r_0$ replaced by the upper bound
that the tower gives for it when the start $n$ is counted for 0
bits. One bank enters each sum on the right. So by the source's
account a positive margin $\mu$ shows $\log_2(n+2)\ge\mu$.

| $\theta$ | depth | $M_d$ | all $b=0$ | all $b=1$ | random | runs of length $M_d$ |
|---:|---:|---:|---:|---:|---:|---:|
| 0.90 | 800 | 2 | 7,611 | 9,379 | 8,512 | 8,489 |
| 0.80 | 200 | 4 | $-498$ | 326 | $-92$ | $-91$ |
| 0.80 | 800 | 7 | 828 | 5,323 | 3,094 | 3,053 |
| 0.80 | 3200 | 9 | 35,172 | 60,039 | 47,481 | 47,597 |
| 0.75 | 3200 | 20 | $-24{,}753$ | 24,072 | $-577$ | $-354$ |
| 0.75 | 12,800 | 31 | 9,309 | | 161,811 | 161,691 |
| 0.75 | 25,600 | 40 | 268,959 | | 650,650 | 650,778 |
| 0.70 | 3200 | 45 | $-166{,}306$ | $-60{,}761$ | $-113{,}292$ | $-113{,}500$ |
| 0.66 | 3200 | 96 | $-433{,}437$ | $-221{,}576$ | $-327{,}494$ | $-327{,}613$ |

The second note computed eight of these cells again with other code
and found the same numbers. The margins are positive from the depth
800 at $\theta=0.8$ and from 12,800 at $\theta=0.75$, and negative at
$\theta=0.7$ and $0.66$ at every depth computed. The notes say that
for $2/3<\theta<3/4$ the depth at which the margin would turn
positive is beyond any computation.

**The valuation without convexity.** This is the windowed form of the
evaluation in L3162 and L3165. Those claims evaluate the determinant
at the 2-adic bank of a whole tape. There the entry $u_t$ becomes the
series $-\sum_{l\ge t}A_l2^{\beta_l}3^{-\tau_{l+1}}$, and the exact
valuation comes from one least term, under strict convexity of the
sampled clocks. The lemma below reads only $L$ hops beyond each
anchor of a finite window, and it needs no convexity. In exchange it
has a condition that has to be checked on the word.

Take anchors $0,\dots,2k+L$ of the orbit of a positive integer,
consecutive or not, with $L\ge1$, and let
$\Delta=\det(u_{r+j})_{0\le r,j\le k}$, the chain determinant of the
windows that slide along them. For $0\le t\le2k$ put

$$
\hat m_t=-\sum_{i=0}^{L-1}A_{t+i}\,2^{\beta_{t+i}-\beta_t}\,3^{-(\tau_{t+i+1}-\tau_t)} .
$$

It is a rational number with a power of 3 as denominator. It depends
only on the lengths, the odd counts and the tolls of the hops
$t,\dots,t+L-1$, and $2^{\beta_t}3^{-\tau_t}\hat m_t$ is the sum of
the first $L$ terms of the series above. Let $W$ be the determinant
of the numbers $2^{\beta_{r+j}}3^{-\tau_{r+j}}\hat m_{r+j}$, and put

$$
\mu=\min_\pi\sum_r\beta_{r+\pi(r)},\qquad P=\min_{0\le t\le2k}(\beta_{t+L}-\beta_t).
$$

**The windowed lemma.** $m_t\equiv\hat m_t$ modulo
$2^{\beta_{t+L}-\beta_t}$ for $0\le t\le2k$, and
$v_2(\Delta-W)\ge\mu+P$. So $v_2(\Delta)\ge\min(v_2(W),\mu+P)$. If
$v_2(W)<\mu+P$, then $\Delta\ne0$ and $v_2(\Delta)=v_2(W)$, however
many permutations attain $\mu$.

*Argument.* The identity of a hop gives
$m_t=-A_t3^{-D_t}+2^{K_t}3^{-D_t}m_{t+1}$. Applying it $L$ times,

$$
m_t=\hat m_t+2^{\beta_{t+L}-\beta_t}3^{-(\tau_{t+L}-\tau_t)}m_{t+L},
$$

which is the congruence, among rational numbers with odd denominator.
The term of a permutation $\pi$ in $\Delta$ is a sign times
$2^{\sum_r\beta_{r+\pi(r)}}$, times a power of 3, times the product
of the banks $m_{r+\pi(r)}$. Replacing every bank by its $\hat m$
changes that product by a multiple of $2^P$, and
$\sum_r\beta_{r+\pi(r)}\ge\mu$. So every term changes by a multiple
of $2^{\mu+P}$. ∎

*Computed, not rerun.* The first note tested the lemma on 6,750
windows of 150 orbits with $k$ from 2 to 6. $\Delta\ne0$ on 6,726 of
them, $v_2(\Delta)=\mu$ on 5,279, and the word decided the valuation
with $L\le2$ on 6,606. The second note tested it on 2,880 windows
with $k$ from 1 to 4 and $L$ from 1 to 3. Neither found a failure.

**Windows on which the determinant is 0 for every start.** On
consecutive anchors put $\delta_t=u_{t+1}-u_t$, a number that the
word fixes. Subtracting columns as above,

$$
\Delta=m_0\det\bigl[\,1\mid\delta_{r+j-1}\,\bigr]+\det\Bigl[\,\textstyle\sum_{l<r}\delta_l\Bigm|\delta_{r+j-1}\,\Bigr],
$$

where the column 0 is shown first and the columns $j=1,\dots,k$
follow. So $\Delta$ has degree at most one in the bank $m_0$, with
coefficients read from the word. Call a window *void* when both
coefficients are 0: then $\Delta=0$ whatever the start. If the depths
and the gaps are constant along the window, the $\delta_t$ are a
geometric progression, the columns $j\ge1$ are proportional, and the
window is void for every $k\ge2$. The notes find the same across
several plateaus when the bits are constant on each: most windows of
positive margin are then void. The counts below are computed and
were not rerun. They are at $\theta=0.7$ and depth 800, with the
determinants reduced modulo two primes of 61 bits.

| bits | windows of positive margin | decided by the lemma with $L=1$ | void |
|---|---:|---:|---:|
| all $b=0$ | 6 | 6 | 0 |
| alternating | 12 | 11 | 1 |
| all $b=1$ | 18 | 7 | 11 |
| constant on each plateau, alternating between plateaus | 12 | 7 | 5 |
| one value on the first half of each plateau, the other on the second | 12 | 12 | 0 |
| constant on two plateaus, then the other value on two | 12 | 7 | 5 |

In every row the last two columns add up to the first. At
$\theta=0.6$ and depth 800, with $b=0$ throughout, five of the six
orders tried with a positive margin are void. The one that is not is
at about three times $M_d$, and the lemma decides it with $L=1$.

So a statement that every window of positive margin has
$\Delta\ne0$ is false, and so is any statement that supplies windows
by their margin alone. A proof that uses this determinant for
$\theta\le2/3$ has to say which windows are not void. The notes
leave that open.

## Least starts on ramps, as reports

The ramp has the runs $d_j=4j+5+b_j$ of the setting of the page on
barriers, with any bits, each followed by one even step.
[[theory/g1_tower/L13544_uniform_ramp_suffix_floor/_index|L13544 (tier 0) shows that for $s\ge1600$ a positive integer that writes the $2n$ runs from run $s$ on, $n=\lfloor\sqrt s/20\rfloor$, has more than $s^{3/2}/40$ bits, whatever the bits, and its card records as open the statement that for some $L$ the least start of the first $Ls$ runs exceeds the least start of the first $s$ runs, for every tape and all large $s$]].
If that statement holds, no positive integer follows any of these
ramps: the least starts of the prefixes of a word that an integer
follows are bounded, so they are constant from some prefix on. The
two reports of this section are a criterion for the statement and a
limit of two ways toward it. The letters $w$, $x$, $\rho$, $v$,
$\zeta$, $\Phi$, $P$ and $Q$ of the second report are its own.

**A least start that persists is the shortest vector of every later
lattice.**

*Report, not derived here.* No second reader has read this argument.
It is restated in full.

*Statement.* Let $u$ be the least positive integer that follows the
first $E$ letters of a word, and suppose that $u$ also follows its
first $F$ letters. For $E\le e\le F$ let

$$
\Lambda_e=\{(a,c)\in\mathbb Z^2:\ 2^e\mid a+c\,(u+1)\} ,
$$

the lattice of the forms $a+c\,(X+1)$ that are divisible by $2^e$ at
every integer that follows the first $e$ letters. Then for
$2E+2\le e\le F$ the vector $(-(u+1),1)$ and its negative are the
only shortest nonzero vectors of $\Lambda_e$, in the Euclidean norm.

*Argument.* $u<2^E$, so $(u+1)^2+1<2^{2E+2}\le2^e$. The vector
$v_0=(-(u+1),1)$ lies in $\Lambda_e$. The lattice has determinant
$2^e$, so a vector $w$ of $\Lambda_e$ that is not on the line of
$v_0$ has $\|v_0\|\,\|w\|\ge2^e>\|v_0\|^2$. On the line of $v_0$ the
vectors of the lattice are its integer multiples, because its second
coordinate is 1.

*What it is for.* It is a criterion only. To show that $u$ does not
persist up to $F$ letters it is enough to show that the shortest
vector of $\Lambda_e$ changes once for $2E+2\le e\le F$. When the
shortest vector of $\Lambda_e$ is not $\pm v_0$ and its form has no
root at a positive follower, it gives a bound of about $e/2$ bits for
every positive follower, as in clause (a) of the report beside
Proposition 8,
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/reported_row_limits|which is on the page of reports on the rows of a word, with the sum of the absolute values of the two coefficients in the place of the Euclidean norm]].

**A row taken from the arithmetic ramp loses after one changed bit,
and the floor of L13544 does not repeat itself.**

*Report, not derived here.* No second reader judged these arguments
as a write-up. The second reader of the text behind L13544 computed
again the valuation and the bound for the common divisor of the first
statement and found them correct, and states the second statement as
an example. Both are restated in full, with the Gaussian identities
taken from the proof page of L10444.

*The row.* Fix a run $s\ge0$. Write $w_i=b_{s+i}$ for the bits from
there on and $B_h=\sum_{i<h}w_i$. Put $x=2/3$, $\rho=x^4$, $v=4s+5$
and $\zeta=2x^v$, so that $v_2(\zeta)=v+1$. Let a rational number $y$
with odd denominator write the runs $s,s+1,\dots$ from their first
step. The resets of the runs give

$$
2y+1+\Phi(\zeta)\equiv0,\qquad\Phi(X)=\sum_{h\ge0}x^{B_h}\rho^{\binom h2}X^h ,
$$

modulo 2 to the power of the number of letters written.
[[theory/g1_tower/L10444_arithmetic_ramp_source_height/_index|L10444 (tier 0) treats the arithmetic ramp, where every $B_h$ is 0, with the pair of polynomials below, and proves a quadratic bound for its starts]].
For $m\ge n\ge1$ the pair is

$$
Q=\sum_{j=0}^n(-1)^j\rho^{mj}{n\brack j}_\rho\,X^j,\qquad
P=\bigl[Q\,\Phi\bigr]_{\deg\le m} .
$$

When all the bits are 0 the coefficients of $X^k$ in $Q\Phi$ vanish
for $m<k\le m+n$; this is display (3) of the proof page of L10444.
The pair gives the form $Q(\zeta)(2y+1)+P(\zeta)$ in the start.

*First statement.* Let the first $m$ bits be 0 and the next one 1,
that is $w_0=\cdots=w_{m-1}=0$ and $w_m=1$, with $m\ge6$,
$1\le n\le m$ and any bits after. Then $P$ and $Q$ are those of the
arithmetic ramp. At every rational $y$ with odd denominator that
writes the first $m+n+1$ runs the form has the exact valuation

$$
V_0=(v+1)(m+1)+4\tbinom{m+1}2 .
$$

Divide the form by 2 and by the common factor of its two integer
coefficients. Its margin, the valuation minus the logarithm of the
larger coefficient, is then negative:

$$
\text{margin}<v+1-\tfrac12vm-m^2+6m-6n<0 .
$$

So the row that gives the bound on the arithmetic ramp loses, at
every order $m\ge6$, on every tape that leaves the arithmetic ramp at
that point. The form is still not 0 there.

*Argument.* $P$ uses the coefficients of $\Phi$ up to the degree
$m$, where every $B_h$ is 0. So $P$ and $Q$ are the arithmetic pair.
The coefficient of $X^{m+1}$ in $Q\Phi$ differs from its arithmetic
value, which is 0, by the term of $j=0$. So it is
$(x^{B_{m+1}}-1)\rho^{\binom{m+1}2}=-\tfrac13\rho^{\binom{m+1}2}$, and
at $\zeta$ its term has the valuation $V_0$. Every later term of
$(Q\Phi-P)(\zeta)$ has a larger valuation. Indeed the term of $j$ in
the degree $k=i+j$ has the valuation
$4mj+B_i+2i(i-1)+(v+1)(i+j)$, the Gaussian coefficient being a
2-adic unit. For $k\ge m+2$ this exceeds $V_0$ when $i\ge m+1$, and
also when $i=m+1-e$ with $1\le e<j$, where the difference is at
least $4m-2e+2e^2$. So $v_2\bigl((Q\Phi-P)(\zeta)\bigr)=V_0$. The
first $m+n+1$ runs have more than $V_0$ letters. So by the congruence
$Q(\zeta)(2y+1)+P(\zeta)=Q(\zeta)\bigl(2y+1+\Phi(\zeta)\bigr)-(Q\Phi-P)(\zeta)$
has the valuation $V_0$.

By display (5) of that proof page, with
$D=vm+4\bigl[mn+\tbinom{m-n}2\bigr]$ the numbers $3^DP(\zeta)$ and
$3^DQ(\zeta)$ are integers. They are odd, and the source shows that
the first is prime to 3. The form divided by 2 is
$3^DQ(\zeta)\,(y+1)+3^D\bigl(P(\zeta)-Q(\zeta)\bigr)/2$, with integer
coefficients. Let $g$ be their greatest common divisor; it is prime
to 6. The pairs of the arithmetic ramp at the orders $(m,n)$ and
$(m,n-1)$ have the cross determinant

$$
P_nQ_{n-1}-P_{n-1}Q_n=\rho^{\binom{m+n}2}\prod_{j=1}^{n-1}(1-\rho^{-j})\;X^{m+n},
$$

so $g$ divides $\prod_{j=1}^{n-1}(3^{4j}-2^{4j})<3^{4\binom n2}$. In
the real numbers $Q(\zeta)>1/2$, because the terms after the first
add up to less than $1/2$ in absolute value. So the larger
coefficient is at least $3^D/(2g)$. With
$mn+\binom{m-n}2-\binom n2=\binom m2+n$,

$$
\text{margin}\le V_0-\alpha\bigl[vm+4\tbinom m2+4n\bigr],\qquad\alpha=\log_23 .
$$

Since $\alpha>3/2$ this is below $v+1-\tfrac12vm-m^2+6m-6n$, which is
negative for $m\ge6$. The second reader adds figures, which were not
rerun: at $s=6$ and $(m,n)=(8i,5i)$ the margin, rounded down, is
$-225$, $-789$, $-1662$, $-2831$, $-4319$ and $-6113$ for
$i=1,\dots,6$.

*Second statement.* Clause (c) of L13544 is about a rational number
$y$ with odd denominator whose word begins with the segment at $s$,
the $2n$ runs from run $s$ on. For every $E$ that is at least the
length of the segment plus $sn$, it gives integers $a,c$ with
$v_2(a+c\,(y+1))=E$ exactly and
$E-\log_2\max(|a|,|c|)>sn-\log_2(2\sqrt{2/3})$. One could hope to use
these rows of later orders to raise the floor $s^{3/2}/40$ of
clause (b). That cannot be done from the conclusion of (c) alone.
Let $y_s$ be the least positive integer that writes the segment at
$s$ of the arithmetic ramp, with all bits 0. The segment has at most
$8sn+8n^2+10n$ letters, so $y_s$ has at most that many bits, of the
order of $s^{3/2}$. Clause (c) holds for $y_s$ at every later order,
on its own orbit, whatever letters that orbit writes. So rows of
every later order, with the margin of (c), exist for a start of only
about $s^{3/2}$ bits. And $y_s$ does not write $s$ runs of the
arithmetic ramp, for large $s$. If it did, L10444 with the depths
$4s+5+4i$ for $0\le i<s$ would give
$\log_2(y_s+1)>\tfrac45\lfloor(s-2)/13\rfloor^2$, which is of the
order of $s^2$. So what is missing is not a row of high order. It is
that the later letters of the start are those of the given word.

## Block words with two free tapes, as a report

The letters of this section are its own.

**The words and the statement (FT).** For $d\ge4$ and two tapes of
bits $\epsilon_0\cdots\epsilon_{M-1}$ and $b_0\cdots b_{M-1}$, the
*block word* has the blocks $1^{d+\epsilon_i}0^{1+b_i}$ for
$0\le i<M$: block $i$ is $d+\epsilon_i$ odd letters and then
$1+b_i$ even letters. (FT) is the statement that there are $d_0$ and
$c>0$ such that for every $d\ge d_0$, every $M\ge1$ and every pair of
tapes, every positive integer that follows the block word has more
than $c\,dM$ bits.
[[theory/g1_tower/L13551_two_band_plateau_floor/_index|L13551 (tier 0) proves the bound $2^{dM/25}$ for every pair of tapes when $d\ge600$ and $64\le M\le d/100$, and for longer words when the sums of both tapes stay in bands that are narrow against $d$; by its card it gives nothing for wider bands]].
[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535 (tier 0) states the linear floor (LF) for the even steps of every orbit in equivalent forms]];
(LF), which the corpus does not prove, would give (FT), because a
block word has at most $2M$ even letters among at least $(d+1)M$.

*Report, not derived here.* Clause (a) below and its consequence for
integers were judged correct as written by a second reader, another
session of the outside model that wrote them, with programs of its
own. That reader also derived again both directions of the
equivalence (c). Clause (b) comes from the working notes of the same
work. No second reader judged it as a proof; an earlier reader of the
notes reports that the bound of four in it is attained. The table of
(d) is computed; the programs are not in the repository and the
figures were not rerun.

**The coordinate of a boundary.** Let $y_i$ be the value of a
follower at the start of block $i$, and $y_M$ its value after the
last block. Put $b_{-1}=0$, $q=2^{d+1}/3^d$ and

$$
X_i=\frac{2^{1+b_{i-1}}(y_i+1)}{3^{b_{i-1}}},\qquad
\ell_i=\frac{3^{\epsilon_i+b_{i-1}-b_i}}{2^{\epsilon_i+b_{i-1}}} .
$$

In the coordinate $y+1$ an odd step multiplies by $3/2$, and $g$ even
steps send $z$ to $(z+2^g-1)/2^g$. So a block gives
$2^{1+b_i}(y_{i+1}+1)=(3/2)^{d+\epsilon_i}(y_i+1)+3^{b_i}$, because
$2^{1+b}-1=3^b$ for $b=0,1$, and therefore

$$
X_{i+1}=1+\frac{\ell_i}{q}\,X_i .
$$

For an integer follower every $X_i$ is a positive integer: after a
block with two even letters, 3 divides $y_{i+1}+1$.

**(a) Rows with both contacts share a factor.** Let both tapes be
$0^k1^m$ with $k,m\ge1$, and cut the word between the two runs, at
the boundary $k$. Before the cut every $\ell_i$ is 1. At the cut
$\ell_k=1/2$, and after it $\ell_i=3/4$. Unfolding the recurrence to
the left and to the right of the cut gives

$$
X_k=F_\infty(q)+q^{-k}X_0=F_0(q)+2\,(4/3)^{m-1}q^m\,X_{k+m},
$$

$$
F_\infty(U)=\sum_{j=0}^{k-1}U^{-j},\qquad
F_0(U)=-\sum_{j=1}^m2\,(4/3)^{j-1}U^j .
$$

So $X_k$ is close to $F_0(q)$ at the prime 2 and close to
$F_\infty(q)$ at the prime 3. A *row* of bidegree $(n,s)$, with
$s\ge1$, is a polynomial $R(U,Z)$ with rational coefficients, of
degree at most $n$ in $U$ and at most $s$ in $Z$, with the two
*contacts*

$$
R(U,F_0(U))=O(U^m)\ \text{ at }U=0,\qquad
R(U,F_\infty(U))=O(U^{n-k})\ \text{ at }U=\infty .
$$

For a row $A(U)Z+B(U)$ with integer coefficients, the two contacts
make the integer $3^{dn}(A(q)X_k+B(q))$ divisible by a high power
of 2 and by a high power of 3 at once. That is what a certificate at
the cut uses. Put

$$
H(U,Z)=(1-U)\,Z+U .
$$

*Statement.* If $n+s\le k$, the rows of bidegree $(n,s)$ are exactly
the products $R=H\,S$ with $S$ of degree at most $n-1$ in $U$ and at
most $s-1$ in $Z$ and $S(U,F_0(U))=O(U^{m-1})$. In particular, for
$n<k$ the rows of degree 1 in $Z$ are

$$
A(U)\,Z+B(U)=U^{m-1}D(U)\,\bigl((1-U)\,Z+U\bigr),\qquad\deg D\le n-m,
$$

and there is none but 0 when $n<m$. So at $U=q$ all these rows are
proportional, every determinant $A_1B_2-A_2B_1$ of two of them is 0
as a polynomial, and every row of the range vanishes at
$Z=q/(q-1)$, a negative number.

*Argument.* Put $G=U/(U-1)$, so that $H=(1-U)(Z-G)$. One has
$F_\infty=G-U^{-k}G$, and $G$ and $F_\infty$ are bounded at
$U=\infty$. So $G^j-F_\infty^j=O(U^{-k})$ for every $j\ge1$, and for
a row $R(U,G)-R(U,F_\infty)=O(U^{n-k})$. With the contact at
infinity, $R(U,G(U))=O(U^{n-k})$. So the polynomial
$(U-1)^sR(U,G(U))$ has degree at most $n-k+s\le0$: it is a constant.
At $U=0$ its value is $(-1)^sR(0,0)$, which is 0 by the contact at 0,
because $F_0(0)=0$ and $m\ge1$. So $R(U,G(U))=0$, and $Z-G$ divides
$R$ over the field of rational functions of $U$. The coefficients
$1-U$ and $U$ of $H$ are coprime, so by Gauss's lemma $H$ divides $R$
in $\mathbb Q[U,Z]$.

Substitution gives $H(U,F_\infty)=U^{1-k}$ and
$H(U,F_0)=-U+O(U^2)$. So for $R=HS$ the contact at 0 holds exactly
when $S(U,F_0)=O(U^{m-1})$, and the contact at infinity follows from
$\deg_US\le n-1$, since $F_\infty$ is bounded there. For $s=1$, $S$
is a polynomial in $U$ alone and the condition is $U^{m-1}\mid S$.

*What it closes.*
[[theory/g1_tower/L772_iterated_evaluation_root_repair/_index|The root descent of L772 (tier 0) starts from two rows whose determinant is not zero]].
On these words, for every $n<k$, no two rows of degree 1 have one.
So a proof of (FT) that needs two independent rows of degree 1, or
two coprime rows of higher degree, at every cut fails here before
any estimate of heights. The range $n+s\le k$ holds every bidegree
that a comparison of sizes allows when $m\ge2$: with $a=3^d$ and
$Q_S=2^{(d+3)m}\ge a$, the inequality $a^nQ_S^s<Q_Sa^k$ forces
$n+s\le k$. The range is sharp for $s=1$. For $n=k\ge m$ the row

$$
Z+H(U,Z)\Bigl(U^{k-1}-2\sum_{j=0}^{m-2}(2U/3)^j\Bigr)
$$

has both contacts and the value $G$ at $Z=G$, so it is not a multiple
of $H$.

*The factor itself bounds the followers of these words.* On the
constant past the factor is a known form. With $a=3^d$, $Q=2^{d+1}$
and $c=a-2^d$, a block $1^d0$ gives $Qy'=ay+c$, and
$J(y)=(a-Q)\,y+c$ satisfies $QJ(y')=aJ(y)$; also
$a\,H(q,2(y+1))=2J(y)$. After the $k$ blocks of the past,
$Q^kJ(y_k)=a^kJ(y_0)$. For a positive integer $y_0$ both values of
$J$ are positive integers, so $a^k$ divides $J(y_k)$. If
$y_k<2^{(d+3)m}$ then $J(y_k)<a\,2^{(d+3)m}$. So

$$
3^{d(k-1)}\ge2^{(d+3)m}\quad\Longrightarrow\quad y_k\ge2^{(d+3)m} .
$$

The suffix has $(d+3)m$ letters, so the value at the cut is then not
the least follower of the suffix. For $k\ge\theta m$ with a fixed
$\theta>3/2$ and large $m$ the hypothesis holds. So these words are a
barrier for a method and no counterexample to (FT). The step that
$a^k$ divides $J(y_k)$ uses that the start is an integer, and the
bound for $J(y_k)$ uses that the values are positive.

**(b) Pasts are narrow.** For a positive integer $r$ and $k\ge1$, at
most four positive integers reach $r$ after exactly $k$ blocks, with
any tapes. And every sequence of $R$ blocks on positive integers that
ends at $r$ has $R<\log_2r/(\delta d-2)$, with $\delta=\log_2(3/2)$.

*Argument.* Read the blocks backward from $y_k=r$. The last block
gives $2^{1+b_{k-1}}(r+1)\equiv3^{b_{k-1}}$ modulo $3^d$. So the class
of $r$ modulo 3 fixes $b_{k-1}$, or allows no block, and $X_k$ is
known. For $1\le i<k$ write $y_i+1=2^{d+\epsilon_i}w_i$ with $w_i$
odd. The block before $i$ shows that $3^{b_{i-1}}$ is the exact power
of 3 in $w_i$. With $\mu_i=\epsilon_i+b_{i-1}$ and
$u_i=w_i/3^{b_{i-1}}$, an integer prime to 6,

$$
X_i=2^{d+1+\mu_i}u_i,\qquad X_{i+1}-1=3^{\,d+\mu_i-b_i}u_i .
$$

So $X_{i+1}$ fixes $u_i$: remove the power of 3 from $X_{i+1}-1$.
And $X_i\equiv1$ modulo $3^{d-1}$, by the recurrence. Since 1, 2
and 4 are distinct modulo 9 and $d\ge3$, at most one $\mu_i$ among
0, 1, 2 fits. So $X_i$ is fixed, and then
$b_i=d+\mu_i-v_3(X_{i+1}-1)$. This fixes $X_1,\dots,X_k$. Only the two
bits of the first block are free, and they fix the rest: at most four
starts. For the length, one block backward gives
$y+1=(2/3)^{d+\epsilon}(2^{1+b}y'+1)$, so $y<4\,(2/3)^d\,y'$. Each
block backward divides by more than $2^{\delta d-2}$, and $d\ge4$
makes this more than 1.

**(c) What (FT) is equivalent to.** Let $r_S$ be the least positive
follower of a block word $S$ of $m$ blocks, and $R_d(r)$ the largest
number of blocks of a sequence of blocks on positive integers that
ends at $r$.

*Statement.* (FT) holds if and only if there are $\eta>0$, $C$ and
$d_0$ with

$$
R_d(r_S)\le(1/\delta-\eta)\,m+C
$$

for every $d\ge d_0$ and every block word $S$ of $m$ blocks. The
bound of (b) with $r_S<2^{(d+3)m}$ gives only the coefficient
$(d+3)/(\delta d-2)$, which is above $1/\delta$.

*Argument.* Suppose the bound. Fix $\lambda$ with
$1/\delta-\eta<\lambda<1/\delta$ and then $c>0$ with
$c\,(1+\lambda)+\delta\lambda<1$. Let a positive integer $y_0$ of at
most $c\,dM$ bits follow a block word of $M$ blocks. Cut it after
$k$ blocks, with $m=M-k=\lceil M/(1+\lambda)\rceil$. A block
multiplies $y+1$ by at most $(3/2)^{d+1}$, so
$\log_2(y_k+1)\le\delta(d+1)k+c\,dM$, which is below $(d+1)m$ by the
choice of $c$. The suffix has at least $(d+1)m$ letters, and the
integers that follow it are one class modulo 2 to that power. So
$y_k=r_S$. Its past of $k$ blocks gives $R_d(r_S)\ge k$, and
$k\ge\lambda m-(1+\lambda)$ contradicts the bound for large $m$. For
the bounded values of $M$ that are left, lower $c$: the first run
alone gives $y_0\ge2^d-1$. Conversely suppose (FT) with a constant
$c$, and let $r_S$ have a past of $k$ blocks, from a positive integer
$y_0$. Then $y_0$ follows $k+m$ blocks, so
$\log_2y_0>c\,d(k+m)-1$, and (b) gives
$\log_2y_0<(d+3)m-(\delta d-2)k$. Hence

$$
k<\frac{(1+3/d-c)\,m+1/d}{\delta+c-2/d},
$$

and for large $d$ the coefficient of $m$ is below a fixed number that
is less than $1/\delta$.

*What is known about these pasts.* The statement "a least follower of
a suffix has no past" is false. At $d=8$ and $m=7$ the source gives a
least follower with one block of past. The source and its two readers
report, at $d=8$, least followers with two blocks of past for $m=13$
and $m=14$, and one with three blocks for $m=17$. A past can be long
against a constant suffix: at $d=9$, for the suffix of $m$ blocks
$1^90$ with $m$ a suitable multiple of 506, the least follower has a
past of $k$ blocks $1^900$ with $k$ of the order of $(\log_3m)/9$. In
all these examples $k/m$ is far below $1/\delta$.

**(d) Least followers, computed and not rerun.** The source computed
the least positive follower over all pairs of tapes for
$8\le d\le20$ and $1\le M\le22$, by a search that joins the two
halves of the word. Its bit length, for some of these:

| $M$ | $d=8$ | 10 | 12 | 14 | 16 | 18 | 20 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 8 | 10 | 12 | 14 | 16 | 18 | 20 |
| 4 | 30 | 41 | 45 | 58 | 64 | 73 | 77 |
| 8 | 65 | 80 | 97 | 114 | 127 | 142 | 153 |
| 12 | 95 | 119 | 141 | 169 | 191 | 215 | 239 |
| 16 | 127 | 158 | 191 | 222 | 253 | 286 | 320 |
| 20 | 152 | 198 | 236 | 277 | 314 | 357 | 397 |
| 22 | 173 | 215 | 262 | 306 | 351 | 396 | 439 |

The integers that follow some block word of $M$ blocks have the
proportion $2^{-(d+1)M}(3/2)^{2M-1}$. Let $\Pi=(d+1)M-(2M-1)\,\delta$
be the logarithm of its reciprocal. The bit length minus $\Pi$ runs
from about $-7.04$ to about $3.46$ over the 286 pairs $(d,M)$, and
from about $-1.85$ to about $3.16$ at $M=22$. An earlier reader of
the notes reports that at $M=24$ all 13 least followers are within
three bits of $\Pi$, the one at $d=8$ having 189 bits. The proportion
is a measure of a set. It is not a lower bound for an integer.

*Also in the source, and not restated.* A test of signs for a
rational factor of low degree on any past, and a past of four blocks
on which the common root of the rows of degree 1 is positive and is
not an integer.
