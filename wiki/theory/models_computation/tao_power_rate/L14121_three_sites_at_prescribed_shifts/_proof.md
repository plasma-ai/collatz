---
name: theory/models_computation/tao_power_rate/L14121_three_sites_at_prescribed_shifts/_proof
desc: |
  Use a projected pair of counts when the other
  two scales are close and a cube estimate at first entry.
tags: []
sources: []
created: 2026-12-19T14:52:13Z
updated: 2026-12-19T14:52:13Z
---

# theory/models_computation/tao_power_rate/L14121_three_sites_at_prescribed_shifts/_proof

[[theory/models_computation/tao_power_rate/L14121_three_sites_at_prescribed_shifts/_index|..]]

***

## 1. Inputs and comparisons on common bits

Use (S) and (U) of the card as hypotheses. We give
the restart argument of *Collatz components at prescribed
additive shifts* (Spacing, §§2 to 6) with three rows.
The needed changes are a vector frequency estimate, a
comparison using just two of the count variables when the
third can stay close to one of them, and a real cube bound
in place of the two-factor Fourier estimate. All logarithms
below are to base two unless indicated otherwise.

Write $\theta=\log_2 3$, $\gamma=1-\theta/2$ and $J_n$
for the number of odd departures in $n$ shortcut steps.
On rationals of odd denominator use parity modulo two and
the same branches. After $l$ steps
$$
 T^l y=3^{J_l(y)}2^{-l}y+U_l,\qquad
 0\le U_l<3^{J_l(y)},\qquad 2^l U_l\in\mathbb Z .
$$
Indeed $U_0=0$, and a parity $e$ sends $U$ to
$(3^e U+e)/2$. Each next parity is the next low bit
or its complement, given earlier bits, by the odd
slope on the unread quotient. This holds also after
an affine change with odd slope and fixed addition
of odd denominator. Counts use only the low bits.
Always lift the common input first.

**Two comparisons.** On $l$ uniform bits compare $Y$ with
$3^dY+B$, for integers $d\ge0$ and $B$. A meeting requires
equality of states and $J_l(Y)=d+J_l(3^dY+B)$. Equal
adjusted counts give equal slopes on the common unread
quotient, so the event does not depend on the lift.
The failure probability is
$$
       \ll (1+d+\sqrt{\log(2+|B|)})/\sqrt l .
$$
For $B=0$ apply L13744(b1) to the initial pair $(d,0)$.
Then compare $3^dY$ and $3^dY+B$ by the additive part of
the same result. Multiplication by $3^d$ permutes the low
bits. Transitivity of both equalities gives the bound.

For a shift $a/3^b$ with $a$ integral and $b$ a nonnegative
integer, the cost of failure to agree in state and count is
$$
                   \ll\sqrt{(1+b+\log(2+|a|))/l}.
$$
Stop at $\sigma$ when either count reaches $b$ or time $l$
is reached. Their difference is a martingale of step size
at most one. Its absolute value $d$ at the stop satisfies
$\mathbb E d^2\le\mathbb E\sigma\le2b$, the second inequality
by the fair increments of either count. Charge
$\sigma>l/2$ by $4b/l$. Otherwise the counts in decreasing
order are $b,b-d$. The first state minus $3^d$ times the
second is fixed by the read bits. It is integral, having
both dyadic and odd denominator by the affine formula,
and has size at most $|a|+3^b$. Apply the first comparison
on the remaining bits, with the second state as base, and
average. The adjusted counts then give equal full counts.
Use the trivial bound if $b\ge l$.

**Rounding on the real interval.** For a component indicator
$f$ let $y$ be uniform on an interval of length and location
comparable to $2^v$, $v=w+O(w^{.62})$. For $0\le n\le .2w$
put $H=J_n(\lfloor y\rfloor)$. For any integer $q\in[0,n]$
chosen from this word,
$$
 \mathbb E|f(\lfloor y\rfloor)-f(\lfloor3^q 2^{-n}y\rfloor)|
                   \ll (1+\mathbb E|H-q|)/\sqrt w .             \tag{R}
$$
Condition on the fraction and the first $n$ low bits.
The integers $T^n\lfloor y\rfloor$ and
$\lfloor3^q 2^{-n}y\rfloor$ are affine on the unread
quotient with slopes $3^H,3^q$. Subtract $3^{|H-q|}$
times the smaller-slope row from the other. The resulting
integer has magnitude at most
$2\cdot3^{|H-q|}(1+U_n+3^H2^{-n})$. Apply the first
comparison on $\lfloor w/4\rfloor$ further bits and use
invariance of $f$. The low bits used are fair up to
$O(2^{n+w/4-v})$ in variation by counting residues. For
fair words $\mathbb E3^H=2^n$, and $\mathbb E\sqrt{U_n}$
is bounded by the recursion since
$(1+\sqrt3)/(2\sqrt2)<1$. These bound the expected square
root of the log cost after allowing $O(1+|H-q|)$.
Replacing the fair mean of $|H-q|$ by the actual one costs
at most $O(n2^{n-v})$.

For $z$ uniform on a fixed compact positive interval and
$l$ integral, with $u=\min(v,v+\theta l)$ large, also
$$
 \mathbb E|f(\lfloor2^v3^l z\rfloor)-f(\lfloor2^v z\rfloor)|
                      \ll(1+|l|)/\sqrt u .                    \tag{M}
$$
Condition on the fraction of the smaller argument. The larger
floor has multiplier $3^{|l|}$ and intercept in $[0,3^{|l|})$.
Use the first comparison on $\lfloor u/2\rfloor$ low bits.
Both estimates are uniform over translates of a fixed interval
in a compact positive range.

## 2. Restart on a common interval

For fixed components $C_i$ put
$F^i_v(u)=\mathbf1_{C_i}(\lfloor2^v u\rfloor)-\mu(C_i)$,
taking the centered function to be zero at floor zero. For
$r=2,3$ use
$$
 R_r(w,g,c)=\int_I\prod_{i<r}F^i_{w+\theta g_i}(z+c_i)\,dz,
 \qquad g_i\in\mathbb Z,\quad g_0=0.                         \tag{2}
$$
All estimates are uniform when the $I+c_i$ lie in a fixed
compact subinterval of $(0,\infty)$. Components and shifts
may repeat.

We extend Proposition 4.1 of *Collatz components at prescribed
additive shifts* (Spacing). Put $v_i=w+\theta g_i$, choose $l$
minimizing $v_l$ and set $d_i=g_i-g_l$. Draw a uniform
$\xi\in[0,1)$ and independently a uniform $Y$ modulo $2^n$.
Use the counts
$$
 H_i=J_n(3^{d_i}Y+\lfloor3^{d_i}\xi+2^{v_i}(c_i-c_l)\rfloor).
$$
Take a common lift of $Y$ making all inputs positive. The
counts use only the low $n$ bits. For even
$.02w\le n\le .2w$ and $\max_i|g_i|\le w^{.62}$ we have
$$
 R_r(w,g,c)=\mathbb E R_r(w+\theta H_0-n,(g_i+H_i-H_0)_i,c)
                   +O(w^{-.009}).                          \tag{3}
$$
The common real point on the right is independent of the
count vector.

### Low frequencies of the vector

At fixed $\xi$ we extend Spacing Proposition 3.1 to
$G(Y)=\psi((J_n(3^{d_i}Y+B_i))_{i<r})$, $|\psi|\le1$,
with arbitrary integer $B_i$ and $0\le d_i\le n^{.65}$.
Indeed $d_i\le2w^{.62}\le n^{.65}$ eventually. Put $A=n^{.8}$
and $\widehat G(k)=\mathbb E[G(Y)e^{-2\pi\mathrm i kY/2^n}]$.
For every fixed $D>0$ we claim
$$
 \sum_{0<|k|/2^n\le 2^{-\gamma n-A}}|\widehat G(k)|^2
                   \ll_D n^{-D}.
$$

We give the frequency argument of *Collatz components at
prescribed additive shifts*, §3. It uses the grouping method
of *Binary digit changes under tripling and odd counts for
the Collatz map*, §8.

Take $-2^{n-1}\le k<2^{n-1}$ and use
$\chi_k(y)=\exp(2\pi\mathrm i ky/2^n)$, reducing odd
denominators by inversion. For each frequency in the sum
define
$$
 \chi_k((4/3)^p)=\exp(2\pi\mathrm i q_p),\qquad
 -1/2\le q_p<1/2,\qquad e_p=4q_p-3q_{p+1}.
$$
Since $4(4/3)^p=3(4/3)^{p+1}$, the $e_p$ are integers,
necessarily of absolute value at most three. Since $q_0\ne0$
and $q_p=0$ for $2p\ge n$, there is a first $h$ with
$e_h\ne0$. The denominator of $q_h$ divides $2^{n-2h}$.
Using $\log_2(4/3)=2\gamma$ gives
$$
 2^{-(n-2h)}\le |q_h|=(4/3)^h|q_0|\le 2^{-A}.
$$
Thus $n-2h\ge A$. For integers $1\le L\le A/10$ telescoping
gives
$$
 \left|\sum_{u=0}^{L-1}4^u3^{L-1-u}e_{h+L-1-u}\right|
       =|4^Lq_h-3^Lq_{h+L}|\le 2\cdot3^L .
$$

Fix an integer $P\ge10^5$. Partition the positions from
$h+\lceil L/10000\rceil$ through $h+L-1$ into consecutive
cells of width $W=\lceil L/P\rceil$, truncating the last.
For all large $L$ depending only on $P$, at least $1/12000$
of the cells contain a nonzero digit.

To prove this, group the nonzero summands in increasing $u$,
breaking at gaps greater than $L/P$. There are $s\le P+1$
groups. If group $i$ runs from $a_i$ to $b_i$ with span
$w_i=b_i-a_i$, its contribution is
$$
 X_i=4^{a_i}3^{L-1-b_i}D_i,\qquad
 0<|D_i|\le12\cdot4^{w_i},\qquad v_2(D_i)\le1 .
$$
Indeed the first digit times $3^{w_i}$ survives modulo four,
and the size bound follows by summing a geometric series.
In particular $b_s=L-1$ and $|X_s|\ge4^{L-1-w_s}$.

Suppose $\sum_iw_i\le L/1000$ along a sequence $L\to\infty$,
passing to a subsequence with $s$ fixed. For $s\ge2$ use the
rational Subspace Theorem with $s$ fixed linearly independent
rational forms $F_{v,i}$ at each $v\in\{\infty,2,3\}$.
The nonzero integer vectors satisfying
$$
 \prod_v\prod_{i=1}^s |F_{v,i}(X)|_v<\|X\|_\infty^{-1/8}
$$
lie in finitely many proper rational subspaces. Here
$|p|_p=p^{-1}$ and $\|X\|_\infty=\max_i|X_i|$.

For the coordinate forms the product is at most
$\prod_i|D_i|$. At infinity replace the last coordinate
by the sum of all coordinates. This preserves independence
and multiplies the product by at most
$8(3/4)^L4^{w_s}$ by the telescoping bound. Hence the new
product is at most
$$
 2^{-(2-\theta)L+2w_s+2\sum_iw_i+O_P(1)}
       <2^{-L/3}<\|X\|_\infty^{-1/8}
$$
for large $L$, using $\theta<8/5$ and
$\|X\|_\infty\le12\cdot4^L$. In dimension one the product
for a nonzero integer is at least one. Otherwise the theorem
gives a fixed nontrivial integral relation among the $X_i$
on a subsequence. Their two-adic valuations differ pairwise
by more than $2L/P-1$. Among the terms with nonzero fixed
coefficients there is eventually a unique least valuation,
which precludes cancellation.

Thus the gaps within groups have total length greater than
$L/1000$. Returning to digit order, trimming the initial
positions and dropping any crossing gap loses at most
$\lceil L/10000\rceil+L/P$. The remaining gaps have total
length at least $L/2000$. They are covered by the occupied
cells enlarged by $W$ on each side. Each covers length at
most $3W$, there are at most $P$ cells in all, and
$W\le2L/P$ for large $L$. This proves the fraction claimed.

Fix $h$ and take the powers $L_1<\cdots<L_m$ of $10^5$
in $[n^{.7},A/10]$. Thus $m=.1\log n/\log(10^5)+O(1)$.
Independently for each $j$ choose one cell $[p_j,t_j]$
uniformly among **all** cells at $L_j$. With independent
fair bits, independent also of the cells and $Y$, set
$$
 V_j=\sum_{p=p_j}^{t_j+1}\eta_{j,p}(4/3)^p .
$$
The distribution depends on $h$ but is common to its whole
frequency class. In an occupied cell some $e_p\ne0$ forces
$\max(|q_p|,|q_{p+1}|)\ge1/7$. Including the extra final
position makes the conditional character mean have modulus
$\prod_{p=p_j}^{t_j+1}|\cos(\pi q_p)|\le\cos(\pi/7)$ there.
Consequently
$$
 \mathbb E|\chi_k(V_j)-1|^2
 =2-2\operatorname{Re}\mathbb E\chi_k(V_j)
 \ge c_0,\qquad c_0=(1-\cos(\pi/7))/6000 .
$$
For $\Delta_vG(y)=G(y+v)-G(y)$ and
$\|G\|_2^2=\mathbb E_Y|G(Y)|^2$, Parseval and independence
give
$$
 \mathbb E\|\Delta_{V_1}\cdots\Delta_{V_m}G\|_2^2
 =\sum_k|\widehat G(k)|^2\prod_{j=1}^m
           \mathbb E|\chi_k(V_j)-1|^2 .
$$
Restricting the sum to the low frequencies with first digit
at $h$ bounds their mass by $c_0^{-m}$ times the left side.
The successive cuts $2p_j$ are at least $8L_j$ steps from
the next cut since $p_{j+1}\ge h+10L_j$, with
$n-2p_m\ge A-2L_m\ge8L_m$ at the last cut. Each $V_j$
vanishes modulo $2^{2p_j}$.

Fix the shifts and a branch of earlier additions. For a cell
$[p_j,t_j]$ compare each row before and after adding $V_j$
to the common input. At time $2p_j$ their parities so far
agree within each comparison. With prefix count $H$ in row
$i$, the displacement by Spacing (8) is
$$
 3^{H-p_j+d_i}\sum_{q=0}^{t_j+1-p_j}
             \eta_{j,p_j+q}(4/3)^q,
$$
where $\eta$ are the chosen shift bits. The intercept cancels.
On $|H-p_j|\le n^{.56}$ this is $a/3^b$ with $b\ge0$ and
$b+\log_2(2+|a|)\ll n^{.65}+L_j/P+1$ by clearing denominators.
Conditional on the common low $2p_j$ bits the base state
in each comparison is odd affine in the unread quotient.
The next cut $2p_{j+1}$, or $n$ at the end, is at least
$8L_j$ steps away. By the rational comparison in §1 the conditional
failure probability per row is
$O(\sqrt{(1+b+\log_2(2+|a|))/L_j})$. Since $L_j\ge n^{.7}$,
all rows together cost at most $rC/\sqrt P$ on good
prefixes for large $n$ at fixed $P$.

Success means equal states and counts within each comparison
at the next cut, using common rational lifts. Later shifts
vanish modulo two to the power of that cut, hence preserve
the equalities by equal slopes on the unread quotient.
Success therefore cancels the remaining difference. A nonzero
mixed difference needs a branch with failure in every cell.
For a fixed branch, prefix bounds are known at each start
and failures by the next cut, so backward conditioning gives
$(rC/\sqrt P)^m$ for all failures with good prefixes. The
chance of any bad prefix is $O(rm e^{-c n^{.12}})$ by fair
marginals. There are at most $2^m$ branches and the squared
mixed difference is at most $4^m$. Choosing $P$ large absorbs $c_0^{-m}8^m$
and any fixed polynomial loss, including the at most $n$
first digit positions.

### Removing the count dependence

In the coordinate $y=2^{v_l}(z+c_l)$ the actual floors have
the form in the count experiment with $Y=\lfloor y\rfloor$
and $\xi=\{y\}$. Apply (R) to each actual row.
Retain $|H_i-n/2|\le w^{.51}$ and round to the nearest
multiple $q_i$ of $\lceil w^{.49}\rceil$. Discarded mass is
$O(e^{-c w^{.02}})$ by counting low bits and the binomial
tail. Replacing each real argument by $3^{q_i}2^{-n}$ times
itself before flooring costs $O(w^{-.01})$ in total.

Use bins of length $2^{\gamma n+2A}$ in $y$, losing negligible
end fragments. For fixed $q_i$ the transformed argument
traverses length $L$ in each bin with
$\log_2 L=2A+\theta(q_i-n/2+d_i)\in[A,3A]$. Its full range
has length exceeding $2^{w/2}$. The bin comparison of
Spacing §4 gives mean absolute error
$O(\sqrt{(1+\log_2 L)/w})=O(w^{-.1})$ per fixed choice.
Indeed compare two independent points of the same bin.
After transformation each integer pair has mass at most
$1/(DL)$ up to a constant, with $D$ the transformed length
of the full range. For each of the $O(L)$ possible floor
differences drop the bin constraint. Apply L13744(b1) over
the full range with $\lfloor w/4\rfloor$ low bits, paying
$O(2^{w/4}/D)$ for the residue endpoints. This bounds the
mean difference from the bin mean by Jensen's inequality. Sum over the $O(w^{.02})$ choices in each
row separately by telescoping the bounded product.

Form the real bin means before conditioning on $\xi$. For
each count vector their product is a bounded bin weight.
At fixed $\xi$ subtract the period mean of its count event
and average over $\lfloor2^{\gamma n+1.5A}\rfloor$ consecutive
translations starting at zero. Bin boundaries cost $O(2^{-A/2})$.
Outside the low frequencies the averaging multiplier is
$O(2^{-A/2})$. Parseval and the vector estimate now give
every inverse power in mean square on a period, hence on
the full range since $2^n\ll 2^{v_l}$ with exponential slack.
Cauchy–Schwarz permits summation over $(n+1)^r$ vectors.
Rounding bin endpoints at fixed fraction costs
$O(2^{-\gamma n-2A})$ in each weight average, and the fraction
itself is uniform up to $O(2^{-v_l})$ in variation. Integrating
the period means gives the stated count experiment. Undo the
bin means as above and the rounding by (M) on
the fresh real point. This proves (3).

## 3. Separated scales and projected counts

For $r=2,3$ put
$$
 D_r(B)=\limsup_{w\to\infty}
 \sup_{\max_i|g_i|\le w^{.61},\ \min_{i\ne j}|g_i-g_j|\ge B\sqrt w,\ c}
                         |R_r(w,g,c)|.
$$
Then $D_r(B)\to0$ as $B\to\infty$, including two copies of
the same component at the same argument. We give the count
comparison also for a subset of the rows, as needed below.

Assume $\max_i|g_i|\le w^{.61}$ and
$|g_j-g_i|/\sqrt w\to\infty$ for each distinct pair in the
subset. As in Spacing §5, fix small $\delta>0$ and use a
fixed number of deterministic even lengths $n_b$ with
$$
 w_*=w-\gamma\sum_b n_b=\delta w+O_\delta(1).
$$
For example choose $s$ nearest to
$\log\delta/\log(1-.05\gamma)$, put $q=\delta^{1/s}$ and
round $(1-q)q^{b-1}w/\gamma$ to the nearest even integer
for $1\le b\le s$. The planned length fractions lie strictly
inside $(.02,.2)$ for small $\delta$. At each cut the height
and gaps deviate from plan by $O_{\Pr,\delta}(\sqrt w)$ by
the marginal binomial bounds. Thus the length and $.62$
conditions hold with probability tending to one, and the
normalized gaps within the subset still diverge in probability.
Stop exceptional histories at bounded cost times their
probability. The errors in (3) add to $o(1)$ at fixed $\delta$.

### Conditional characteristic functions

At a block of length $n$ condition on its past and fraction,
using $g_i$ for the current exponents. At date $u<n$ each
centered parity is $\alpha_{i,u}\varepsilon_u/2$, with
$\varepsilon_u$ a fresh fair sign and $\alpha_{i,u}$ a sign
known from the low $u$ common bits. For a selected pair put
$\sigma_u=\alpha_{i,u}\alpha_{j,u}$ and $d=g_j-g_i$.
Given those bits, for $u+h<n$ the current first state of
the pair is uniform modulo $2^{h+1}$ and the other is affine
in it with multiplier
$$
                3^{d+J_u^j-J_u^i},
$$
by odd inversion, where $J_u^i$ counts departures of odd
parity in this block. The exponent has magnitude at least
$|d|/2$ except with probability $O(n/d^2)$ by the marginal
variances. For $h\ge\epsilon n$ its magnitude is at most
$|d|+n$, less than half the order $2^{h-1}$ for large $n$.
Thus L14102 (1) bounds the conditional mean of $\sigma_{u+h}$
by $o(1)$ in absolute value off the exception, uniformly in
the intercept, since $|d|/\sqrt n\to\infty$. Multiplying by
the known $\sigma_u$ and charging short lags by
$O(\epsilon+1/n)$ in the second moment gives
$n^{-1}\sum_u\sigma_u\to0$ in second norm.

Test the selected centered counts divided by $\sqrt w$
against a fixed real vector $t$. The conditional factors
are $\cos(\sum_i t_i\alpha_{i,u}/(2\sqrt w))$. Their product
is $\exp(-n|t|^2/(8w))+o_{\Pr}(1)$ by the pair estimates.
Dividing the running characteristic exponential by the
running product gives a mean-one martingale of bounded
modulus since each factor is $1+O_t(1/w)$. This proves the
block approximation along every admissible separated
sequence. At random block starts its conditional error
therefore vanishes in probability and in mean. Iterating
shows that the selected total centered counts divided by
$\sqrt w$, denoted $Z_i$, converge jointly to independent
centered normals of variance $(1-\delta)/(4\gamma)$.

### Integrated tests

With the initial $g_i$ put $M_i=w_*+\theta g_i$. The final
heights are $M_i+\theta\lfloor Z_i\sqrt w\rfloor$ since
the lengths are even. On a fixed box in the selected
variables use a mesh of width $\eta$. (M)
bounds the integrated error per factor by
$O((\eta+w^{-1/2})/\sqrt\delta)$ since both heights exceed
$\delta w/2$. This applies also to absolute values of
integrals and to a second factor using the same count with
a deterministic integer offset $O_\delta(\sqrt w)$.
The finitely many cell probabilities converge. Refine the
mesh and remove the box at fixed $\delta$. This justifies
normal replacement in these integrated tests when they
depend only on the selected variables.

When all rows are separated the normal averages factor at
each $z$. Change the variance of the first to $1/(4\gamma)$
at cost $O_I(\delta)$ by the normal density formula. Since
$M_0/w\to\delta$, hypothesis (S) makes this
centered average tend to zero in second norm on the common
positive interval, first taking the limsup in $w$ and then
letting $\delta\downarrow0$. The other averages are bounded
by one. This proves the asserted limit for $D_r$ by taking
sequences with diverging minimum normalized gap.

## 4. One isolated row suffices

The stronger estimate needed at the stop is
$$
 \lim_{B\to\infty}\limsup_{w\to\infty}
 \sup_{\max|g_i|\le 3w^{.6},\ \operatorname{diam}(g)\ge B\sqrt w,\ c}
 |R_3(w,g,c)|=0.                                                 \tag{4}
$$
Take any sequence with diverging diameter divided by $\sqrt w$. Along a subsequence one extreme row $p$ has distance at least half the diameter from both remaining rows $j,k$. Run the deterministic blocks of §3. At fixed $\delta$, row $p$ stays separated with high probability, and all terminal gaps fit the $.61$ bound at terminal height. If the terminal gap of $j,k$ exceeds $B_1\sqrt{\delta w}$, the limsup of that contribution in absolute value is at most $D_3(B_1/2)$.

Otherwise round the **signed terminal count gap** $g_k-g_j+\sqrt w(Z_k-Z_j)$ to a mesh of $O(1+B_1/\epsilon)$ integers $d$ with spacing $\lceil\epsilon\sqrt{\delta w}\rceil$. This costs $O(\epsilon)+o(1)$ once. Take absolute integrals, discard the selecting event and sum over the mesh. Each term is bounded using only $(Z_p,Z_j)$, with integrand
$$
 \left|\int_I F^p_{M_p+\theta\lfloor Z_p\sqrt w\rfloor}(z+c_p)
 H_{Z_j,d}(z)\,dz\right|,\qquad
 H_{v,d}(z)=F^j_{M_j+\theta\lfloor v\sqrt w\rfloor}(z+c_j)
 F^k_{M_j+\theta(\lfloor v\sqrt w\rfloor+d)}(z+c_k).
$$
By §3 these **two** variables can be replaced by independent normals at fixed $\delta$. The mesh argument there is uniform in $d$ in the required range. It is important to discard selection first. Conditioning on which gap was selected could bias the normal law.

Fix $Z_j,d$ and write $P_Z(z)=F^p_{M_p+\theta\lfloor Z\sqrt w\rfloor}(z+c_p)$ for a fresh normal $Z$. Choose the sign of the inner integral separately for each $Z$. Cauchy–Schwarz in $z$, using $|H|\le1$, gives
$$
 \left(\mathbb E_Z\left|\int_I P_Z H\right|\right)^2
 \le |I|\,\mathbb E_{Z,Z'}\left|\int_I P_Z P_{Z'}\right|
$$
with independent copies $Z,Z'$. The right hand side has limsup at most
$$
 |I|D_2(L/2)+O_I(L\sqrt\delta)
$$
for fixed $L>1$ and small fixed $\delta$. Indeed the two integer count shifts differ by at most $L\sqrt{\delta w}$ with probability $O(L\sqrt\delta+w^{-1/2})$. Off that event apply the coincident-argument estimate of §3, truncating to fixed normal boxes before removing the tails. The height is asymptotic to $\delta w$ and the gap fits its $.61$ bound on each box. Thus every mesh term vanishes in the limit $w\to\infty$, $\delta\downarrow0$, $L\to\infty$. The number of terms was fixed independently of $\delta$. Finally let $\epsilon\downarrow0$ and $B_1\to\infty$. This proves (4).

## 5. First entry and two real shifts

Start (3) at $N=\log_2 X$, $g=0$, $c=(0,b,b')$ with
$b=h/X$, $b'=k/X$. Throughout, $a\le |b|,|b'|\le A$ and
the three translated intervals stay in a fixed compact subset
of $(0,\infty)$. We use the first crossing argument of Spacing §6
with the diameter estimate (4).

**First entry.** Fix $W$ large and take $N\ge2W$. Use even
lengths nearest $w/20$ until $w<1.02W$. Discard deviations
above $w^{.51}$ from half the block length in any row.
On retention $w_{\rm new}=(1-\gamma/20)w+O(w^{.51})$, so
entry is in $[1.008W,1.02W]$. Take one further even length
nearest $(w-W-W^{.75})/\gamma$, within the range of (3).
At every update stop if the new diameter exceeds
$w_{\rm new}^{.6}$. At first exit it is at most
$w^{.6}+2w^{.51}\le2w_{\rm new}^{.6}$. By (4) these disjoint
stops together cost $o_W(1)$. There are boundedly many
blocks per dyadic height range, so the binomial tails and
errors in (3) also sum to $o_W(1)$.

From $W+W^{.75}+O(W^{.51})$ use one fresh fair word common
to all rows until the reference height first reaches $W$
or below. Through $\lceil3W^{.75}/\gamma\rceil$ steps the
count deviations stay within $W^{.43}$ except with probability
$O(W^{-.11})$, and on this event of small deviations entry
occurs within that time. For each retained length $t$ and
count, apply (R) with this fixed count to every factor.
The actual count on the fresh real point has expected
absolute deviation $O(1+\sqrt t)$ from half time by the
low bits. Thus the cost is
$O((1+\sqrt t+W^{.43})/\sqrt W)=O(W^{-.07})$ per factor. Average over the word. The gaps $g_i$
are unchanged, with diameter at most $2(W+s)^{.6}$ at
the final height $W+s$, $-1<s\le0$.

Conditional on the past, the block length is fixed and row zero
has a fair word, whichever row has smallest scale. Extend stopped
branches by fresh fair bits. Before discards the concatenated
reference height is $N+\theta J_t-t$, with $J_t$ the number of
ones in $t$ independent fair bits.

Discard crossings of $W$ before the short continuation. A regular
block starting at $w\ge2W$ cannot cross even on all zeros. For
$1.02W\le w<2W$ the conditional mean height throughout the block
is at least $(1-\gamma/20)w-O(1)>1.008W$. In the extra block it
is at least $W+W^{.75}-O(1)$. In either case the centered height
is a martingale of final variance $O(W)$. Before testing the end
counts, the maximal inequality thus bounds crossing probabilities
by $O(W^{-1})$ and $O(W^{-.5})$, respectively. Geometric decrease
on retained updates allows only boundedly many such blocks, so
the total cost is $O(W^{-.5})$.

The remaining phase measure $\nu$, without renormalization, is
dominated by the fair first-entry law. Put $D=N-W$. Since a
downward step has size one, entry with $j$ ones forces
$$
 t_j=\lceil D+\theta j\rceil,\qquad s_j=D+\theta j-t_j\in(-1,0].
$$
Dropping the earlier constraints gives mass at most
$$
 2^{-t_j}\binom{t_j}j
 \ll t_j^{-1/2}\exp\big(-c(j-t_j/2)^2/t_j\big).
$$
Indeed one of two nearly equal halves must deviate by at least
half the total deviation. Use Hoeffding there and Stirling's
maximal atom bound on the other, independent half.
Since $j-t_j/2=\gamma j-D/2+O(1)$, for $j>10N$ the deviation
is $\gg j$ and $t_j\asymp j$, giving an exponentially small
tail. For $j\le10N$ we have $t_j\asymp N$, giving the bound
$C N^{-1/2}\exp(-c'(j-D/(2\gamma))^2/N)$.

Group these counts in blocks of $m=\lfloor\sqrt N\rfloor$,
extending the last block for nonnegative tests. The sum of the
block suprema of this Gaussian bound times $m$ is $O(1)$.
On each full block the mean of $\phi(s_j)$ tends uniformly in
the initial phase to $\int_{-1}^0\phi(s)\,ds$. Indeed irrationality
of $\theta$ gives this by geometric sums for trigonometric
polynomials. Continuous periodic upper and lower approximations
with arbitrarily small integral gap handle unequal endpoint values.
Thus at fixed $W$, for each fixed continuous $\phi\ge0$,
$$
       \limsup_{N\to\infty}\int\phi\,d\nu
          \ll\int_{-1}^0\phi(s)\,ds .
$$

For diameter above $B\sqrt W$ apply (4) again, taking $W$
large before $B$. Otherwise round both gaps to multiples of
$\lceil\epsilon\sqrt W\rceil$. The integrated modulus costs
$O(\epsilon+W^{-1/2})$ once. Drop the selectors and sum the
absolute values over $O((1+B/\epsilon)^2)$ choices. At fixed
$W,B,\epsilon$ pass to a subsequence with both shifts converging.
Each integrated test is continuous in $s,b,b'$ by bounded
convergence off finitely many floor boundaries in $z$, hence
converges uniformly in $s$. Applying the phase bound to this
finite sum reduces the proof to
$$
 A_W=\sup_{b,b',g}\int_{-1}^0
        |R_3(W+s,g,(0,b,b'))|\,ds=o(1),                       \tag{5}
$$
allowing arbitrary integer $g_1,g_2$ and $g_0=0$.

**Real shifts.** Put $r=2^s$, $x=rz$, $G=F^1_{W+\theta g_1}$
and $K=F^2_{W+\theta g_2}$. The integral in (5) is
$$
 \int_{1/2}^1\left|\int_{rI} F^0_W(x)G(x+br)K(x+b'r)\,dx\right|
                         \frac{dr}{r^2\ln2}.
$$
Extend by zero at nonpositive arguments and cut all factors
to $[-S,S]$ for fixed $S>1+\sup I+A$. Divide $[1/2,1]$ into
$O(1/\eta)$ intervals $E$ of length at most $\eta$. On each
freeze $rI$ at one value $U$. The two endpoints move by at
most $\eta\sup I$ each, so the total cost is $O_I(\eta)$.
Put $f=\mathbf1_U F^0_W$ and absorb the sign of the frozen
inner integral and the weight into $v(r)\ll\mathbf1_E(r)$.
Write
$$
 J_E=\iint f(x)G(x+br)K(x+b'r)v(r)\,dx\,dr,\qquad
 \Delta_q f(x)=f(x+q)\overline{f(x)}.
$$
Cauchy–Schwarz in $r$, expansion at $x,x+q$ and $u=x+br$
give, with $\lambda=b'/b$,
$$
 |J_E|^2\ll\frac{|E|}{|b|}
 \iint\Delta_q G(u)
 \int\Delta_q f(x)\Delta_q K((1-\lambda)x+\lambda u)\,dx\,du\,dq .
$$
Apply Cauchy–Schwarz in $(u,q)$ and expand the squared inner
modulus with increment $l$. Changing $u$ to
$(1-\lambda)x+\lambda u$ costs $1/|\lambda|$. The integral
of $\Delta_{(1-\lambda)l}\Delta_q K$ has modulus at most $2S$,
including at $\lambda=1$. Thus
$$
 |J_E|^4\ll_S\frac{|E|^2}{|bb'|}
 \int_{|q|,|l|\le2S}\left|\int\Delta_l\Delta_q f(x)\,dx\right|\,dq\,dl .
$$
One more Cauchy–Schwarz gives
$|J_E|\ll_S |E|^{1/2}|bb'|^{-1/4}\|f\|_{U^3(\mathbb R)}$,
where the eighth power of the norm is the integral over all $q,l$ of
the squared inner modulus. Both signs of each shift are
allowed, with no loss in $|b-b'|$.

**Integer cubes.** Apply (U) on each prefix, extending by zero.

Put $M=2^W$. Round $U$ to whole cells of length $1/M$.
The eighth power of the real norm changes by $O_S(1/M)$
by telescoping the eight factors. All increments in each
product are bounded and each changed vertex restricts the
base to length $O(1/M)$. Let $D$ be the discrete centered
indicator on the rounded interval, zero elsewhere. Take a
prime $100(S+1)M<P<200(S+1)M$. By subtracting two prefixes,
$\|D\|_{U^3(\mathbb Z/P)}=o(1)$ with probability normalization.
Indeed cubes on either prefix lift without wrap and the
integer sum is divided by $P^4$. Prefixes of length $o(M)$
are negligible by support alone.

Expand the real cube, splitting the scaled base and three
scaled increments into integer parts and fractions in $[0,1)$.
For fixed fractions $\xi_0,\xi_1,\xi_2,\xi_3$, vertex
$\omega\in\{0,1\}^3$ uses the translate of $D$ by
$\lfloor\xi_0+\sum_i\omega_i\xi_i\rfloor\in[0,3]$.
Lift the base and singleton vertices in their translated
supports in $[-3,SM+3]$, subtracting the carries from the
representatives in the support of $D$. Their differences
determine the increments. All remaining vertices then lie
inside $(-P/2,P/2)$, so no additional wrap is possible.
The scaled integer sum equals $(P/M)^4$ times the group
average. Gowers Cauchy–Schwarz bounds the latter in modulus
by $\|D\|_{U^3(\mathbb Z/P)}^8$. Integrating over the fractions
proves $\|f\|_{U^3(\mathbb R)}=o(1)$ for each frozen interval.
Summing over $E$ gives $A_W\ll_{I,a,A}\eta+\eta^{-1/2}o_{W\to\infty}(1)$
at fixed mesh. Sending $W$ to infinity before
$\eta\downarrow0$ proves (5).

**Conclusion.** Take $N\to\infty$, then $W\to\infty$ at
fixed $B,\epsilon$, then $\epsilon\downarrow0$ and $B\to\infty$.
This gives uniform centered triple cancellation. The integer
shifts are exact on every full input cell. The two end cells
and normalization cost $O_I(X^{-1})$. Center the first
indicator and expand the other two. The remaining terms use
only the first mean and the two pairs involving the first
site. For the centered pair with row zero and either translate
repeat the same first entry with two rows. The large gap
bound is $D_2$ of §3, and we mesh one gap. In (5) include
the unused factor as the constant one on all required
arguments, taking its shift equal to the other shift.
The cube argument used only boundedness of that factor.
This recovers Spacing Theorem 1.1 for the needed shifts.
A translated sampling interval with moving endpoints is
handled by a fixed mesh, since moving an endpoint by $\rho$
costs $O_I(\rho+X^{-1})$ in probability. The term with the
first indicator replaced by its density retains the actual joint law of the other pair.
A fixed finite set of components of mass at least $1-\rho$
loses at most $3\rho+o(1)$ under either law by the marginal
densities. This proves (1a) in total variation. If also
$|h-k|\ge aX$, a final pair comparison gives the full product.

## 6. Three samples from the observed residue class

Let $S=XI\cap\mathbb Z$ and $L=|S|$, with $I$, the component label $C$ and its density law $\mu$ as in (1a). Choose $x$ uniformly in $S$. For any integer $Q\ge1$ write
$$
 A=\{y\in S:y\equiv x\pmod Q\},\qquad
 M=|A|,\qquad \eta_Q=\frac1M\sum_{y\in A}\delta_{C(y)}.
$$
Thus $\eta_Q$ is the conditional law of $C(x)$ given $x\bmod Q$. If $L=dQ+r$ with $0\le r<Q$, then
$$
 \Pr(M=d)=\frac{d(Q-r)}L,\qquad
 \Pr(M=d+1)=\frac{(d+1)r}L.
$$
Omit terms of zero weight throughout. In particular $M=1$ when $Q\ge L$.

**Sample law.** Given the residue, draw $Y_1,Y_2,Y_3$ independently and uniformly from $A$. The first draw may be $x$ itself. Record $M$, the three labels $C(Y_i)$ and the partition of $\{1,2,3\}$ by equality of the sites $Y_i$. When $M\le3$, also record the entire list of labels in increasing order of site. Uniformly in $Q$, the law of this record differs by $o(1)$ in total variation from the following law as $X\to\infty$.

Draw $M$ with the displayed weights and fill its $M$ ordered positions with independent labels of law $\mu$. Independently given $M$, draw three positions uniformly with replacement and form the same record. Repeated positions copy a single label. Distinct positions can also have equal labels.

In particular, for $Q\ge L/3$ this gives the joint law of the size and the full ordered list up to $o(1)$ in total variation. Let $E$ be any fixed set of component labels, so the union of those components has density $p=\mu(E)$. The model for $(M,\eta_Q(E))$ in this range is $(M,B/M)$ with $B\mid M\sim{\rm Binomial}(M,p)$. The comparison averages over the observed residue with the weights induced by $x$. It gives no such assertion conditional on a prescribed residue.

**Centered moments.** For every $Q$, with uniform $o(1)$ errors and centering at the fixed density $p$,
$$
 \begin{aligned}
 \mathbb E(\eta_Q(E)-p)^2
   &=p(1-p)\min(1,Q/L)+o(1),\\
 \mathbb E(\eta_Q(E)-p)^3
   &=p(1-p)(1-2p)\,\mathbb E M^{-2}+o(1),\\
 \mathbb E M^{-2}
   &=\frac1L\left(\frac{Q-r}{d}+\frac r{d+1}\right),
 \end{aligned}
$$
where the first summand in parentheses is omitted for $d=0$.

**Proof.** We first record a uniform consequence of (1a). Let $n$ be uniform on a moving interval of at least $\epsilon X$ consecutive integers. Take one, two or three integer translates of $n$ with all sites in a fixed compact subinterval of $(0,\infty)$ after division by $X$, and all pairwise distances at least $\epsilon X$. Their labels have law within $o_\epsilon(1)$ in total variation of the product of the corresponding number of copies of $\mu$.

Indeed we may take the leftmost site as the base variable. Along any sequence pass to a subsequence on which its two normalized interval endpoints converge. Replacing the interval by the dilation of the limiting interval changes the uniform law by $o(1)$ in total variation, since only $o(X)$ integers change and the length is at least $\epsilon X$. All translates stay in a slightly larger compact positive interval after normalization. A single label has the required law by natural density and finite exhaustion of the countable component space. For a pair take $h=k$ in (1a), project to the first two coordinates and use the single-label result on the translated interval. For three labels apply (1a) and use the pair result on the last two. This subsequence argument gives the stated uniformity.

Write $S=\{s,\ldots,s+L-1\}$. The least representatives of the nonempty classes are $s+t$ with $0\le t<\min(Q,L)$. Those with $t<r$ have size $d+1$, and the rest have size $d$. Each class of size $m$ has probability $m/L$. This proves the weights and shows that, given the size, the least representative is uniform on a consecutive interval.

First suppose $Q/L\ge\rho>0$. The size is bounded by $1+1/\rho$. Conditional on a size $m$ and on the three sampled position indices, the sites whose labels are needed have the form $s+t+iQ$ for at most three distinct indices $0\le i<m$. For $m\le3$ use all $m$ indices. The position indices are independent of $t$ given $m$. Distinct sites have distance at least $\rho L$. If the representative interval has length at least $\epsilon L$, the preceding consequence of (1a) gives the product law on these distinct sites up to $o_{\epsilon,\rho}(1)$ in total variation, since $L\sim |I|X$. Copying repeated entries and forming the record cannot increase this error. The at most two sizes with shorter representative intervals have total weight at most $2(1+1/\rho)\epsilon$. Average over sizes and indices and let $\epsilon$ decrease to zero.

Now suppose $Q/L\to0$. We show that $\mathbb E d_{\rm TV}(\eta_Q,\mu)\to0$ using only the pair consequence. Fix a label $c$ and put $f(n)=1_{\{C(n)=c\}}-\mu(\{c\})$. For $n\in S$ let $m(n)$ be its class size. Averaging the product of two draws gives
$$
 \begin{aligned}
 \mathbb E\big(\eta_Q(\{c\})-\mu(\{c\})\big)^2
 &=\frac1L\sum_{n\in S}\frac{f(n)}{m(n)}
       \sum_{j\in\mathbb Z:\ n+jQ\in S}f(n+jQ)\\
 &=\frac Q{L^2}\sum_{|j|Q<L}
       \sum_{n\in S\cap(S-jQ)} f(n)f(n+jQ)+O(Q/L).
 \end{aligned}
$$
Indeed $|1-m(n)Q/L|\le Q/L$. For fixed $0<\epsilon<1/2$, the terms with $|j|Q<\epsilon L$ cost $O(\epsilon+Q/L)$ after normalization. Overlaps of length less than $\epsilon L$ cost $O(\epsilon)$ since there are at most $2L/Q+1$ shifts. Each remaining inner sum is $o_\epsilon(L)$ uniformly by the pair result. This proves convergence to zero by sending $\epsilon$ to zero. Hence each coordinate converges in mean absolute error. For a finite set $F$ of labels, $\mathbb E\eta_Q(F^c)=\Pr(C(x)\notin F)\to\mu(F^c)$. Exhaustion by finite $F$ gives the claimed mean total variation convergence.

Here $M\ge d\to\infty$, so the full list is never requested for large $X$. Given the residue, the three labels have law $\eta_Q^{\otimes3}$, at total variation distance at most $3d_{\rm TV}(\eta_Q,\mu)$ from $\mu^{\otimes3}$. Averaging keeps this comparison valid jointly with $M$. In either experiment the probability of a repeated position is at most $3/d$. Replacing the partition by three singletons thus costs $o(1)$ in both laws, and the model with distinct sampled positions has independent labels. This proves the sample law in the second regime. Every sequence of moduli has a subsequence in one of the two regimes, proving uniformity.

Finally the $k$th centered moment for $k=2,3$ is the expected product of the first $k$ scores $1_E(C(Y_i))-p$ by conditional independence. These products are bounded by one in absolute value. In the model any position sampled just once contributes an independent factor of mean zero. For $k=2,3$ only the choice of a single common position remains, of probability $M^{1-k}$ given $M$. The second and third centered moments of its membership indicator are $p(1-p)$ and $p(1-p)(1-2p)$. The size weights give $\mathbb E M^{-1}=\min(1,Q/L)$ and the displayed value of $\mathbb E M^{-2}$. This proves both formulas.
