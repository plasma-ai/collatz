---
name: theory/models_computation/tao_power_rate/L14528_least_source_exit_corrections/_proof
desc: |
  Sum the losses on disjoint paths, keeping their last steps
  separate. Count the least sources by inverse words. For fixed
  protection use the walk maximum on surviving words.
tags: []
sources: []
created: 2026-12-24T03:51:10Z
updated: 2026-12-24T03:51:10Z
---

# theory/models_computation/tao_power_rate/L14528_least_source_exit_corrections/_proof

***

For [[theory/models_computation/tao_power_rate/L14528_least_source_exit_corrections/_index|L14528]]
we prove (1), (3) and the growing deadline assertion first.
Only the fixed deadline estimate uses L14450 and L14061.

## 1. Disjoint paths

Write $f(z)=3z/(3z+1)$ for odd $z$ and $f(z)=1$ otherwise.
On the path from $m_G$ stop before departing from $y$.
The product of $f$ is $1-\ell_G$ by telescoping. Charge each
departure at $z$ the amount
$$
 (1-f(z))\prod_{\text{later departures }u} f(u)\le 1/(3z).
$$
These charges sum to $\ell_G$. Every site before exit belongs
to $G$, hence is at least $m_G$. In particular $m_G$ is odd.
Repetition before exit is impossible. Paths of different groups
are disjoint including their exit labels, since a meeting before
exit determines the same exit.

Let $r$ be the remaining number of steps including the departure
at $z$. For all $M\ge1$ and integers $j\ge0$, the sum of charges
with $z>M$ and $r>j$ is
$$
 \ll M^{-\delta}+\rho^j,\qquad
 \rho=\frac{1+\sqrt3}{2\sqrt2}<1,\quad
 \delta=1-\max\{(3/5)\log_2 3,H_2(3/5)\}>0.                    (4)
$$
Indeed use the image argument of
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
on each octave $[Z,2Z)$, $Z=2^b$. For a word of length $l$
with $i$ ones, let $W_l=3^i2^{-l}$. Its affine offset is at most
$(3/2)^i-1$, by putting the odd steps last. At $r\ge b$ all
$T^b z$ are distinct. Those with $i\le3b/5$ have
$T^b z\le3^{1+3b/5}$. The rest number at most $2^{bH_2(3/5)}$
by the binomial tail and the parity bijection. Indeed each
length $b$ word specifies one residue modulo $2^b$, since
adding $2^l$ preserves the first $l$ bits and changes the
next bit by an odd amount. Sum the counts against $1/Z$ for
$Z>M/2$.

At $j<r<b$, the offset bound gives $B<T^r z\le3Z W_r$.
On the whole octave the first $r$ bits are fair, with
$\mathbb E\sqrt{W_r}=\rho^r$. Thus the fraction is at most
$\rho^r\sqrt{3Z/B}$. Sum first over $r>j$ and then over dyadic
$Z\le B$ to finish (4). All constants here can be bounded
by geometric sums.

The full orbits of the escaping minima are also simple and
pairwise disjoint. The $r\ge b$ argument applies without a
terminal date. Their combined reciprocal sum at sites above
$M$ is $O(M^{-\delta})$. This proves positivity of the products
and convergence of $L$, with the same tail bound for $m_E>M$.
Each $m_E$ is odd and has later odd departures, so its loss
strictly exceeds $1/(3m_E+1)$.

For fixed $M$ and all sufficiently large $B$, groups meeting
$[1,M]$ correspond exactly to escaping components with $m_E\le M$,
with $m_G=m_E$. Indeed the finitely many relevant meetings
fit below $B$ eventually, as do all futures of the finitely
many eventually periodic starts. Every nonrepeating orbit
tends to infinity. The exit times of the fixed escaping minima
tend to infinity, so their losses tend to $1-q_E$.

## 2. The boundary constant

Read inverse words from $y$ with bits $b_i$ giving parities of
successive predecessors, starting at $i=1$. Put
$$
 J_i=\sum_{l=1}^i b_l,\quad w_i=3^{J_i}2^{-i},\quad
 Y_i=\frac13\sum_{l=1}^i b_l w_l.
$$
The predecessor at depth $i$ is $(y-Y_i)/w_i$. An odd inverse
adds $w_{i-1}/2=w_i/3$ to the offset. Integrality requires
$y\equiv Y_i\bmod 3^{J_i}$ with dyadic fractions interpreted
modulo powers of three. This last congruence implies the earlier
ones since $Y_{i+1}-Y_i$ is a multiple of $3^{J_i}$ in this
arithmetic. The even inverse doubles and the odd inverse
$(2u-1)/3$ is odd when integral. For a winning word of length
$i$ giving $m_G$, the last $j$ charges sum exactly to
$Y_{\min(i,j)}/y$ by telescoping that suffix. This is at most
$(3/2)^j/B$ since $Y_l\le(3/2)^l-1$.

Let $1<a<3/2$. Take independent uniform ternary digits giving
$v\in\mathbb Z_3$ of law $\nu$. Keep nonempty words satisfying
at every prefix
$$
           v\equiv Y_i\pmod{3^{J_i}},\qquad w_i\ge a.            (5)
$$
At depth $h$ the expected count is at most
$\sum_{w_h\ge a}3^{-J_h}\le\Pr_{\rm fair}(W_h\ge a)\le\rho^h$,
since $3^{-J_h}\le2^{-h}$ there. The tree is finite almost surely.
Choose the word of largest terminal $w_i$, then largest $Y_i$.
Distinct words of equal multiplier have equal length and cannot
give identical affine maps: one integral inverse would have two
parity words. Indeed the terminal congruence allows arbitrarily
large such labels. Use $Y_*=Y_i$ on the selected word and zero
when empty. Define
$$
             C=\int_1^{3/2}\int Y_*\,d\nu(v)\,\frac{da}{a}.       (6)
$$
For $v=2\bmod3$ the odd first inverse is allowed, and all
admitted words start with this step. Its offset is $1/2$,
giving $C\ge\ln(3/2)/6$.

At any fixed cap $h$, keep only trees **not reaching** depth
$h$. For actual labels put $a=y/B$, where $B<y\le(3B+1)/2$.
At bounded depth predecessors are positive for large $B$, and
the exact real test is $a\le w_i+Y_i/B$. Thus apart from
boundedly many labels the tests agree with (5) through depth
$h$. The tie rule then gives the actual minimum for large $B$.
Summing $Y_*/y$ by residues modulo $3^h$ gives the integral
restricted to these trees by Riemann summation. The same holds
with just the last $j$ charges or just the earlier ones.

In the integral the charges earlier than the last $j$ cost
$O(\rho^j)$. Indeed on each fixed cap every selected site tends
uniformly to infinity as $B$ grows. Apply (4), take $B\to\infty$
and then $M\to\infty$, and increase the cap by monotone convergence.
In particular $C$ is finite. Discarding trees reaching depth $h$
in (6) costs
$$
                  O\big((3/2)^j\rho^h+\rho^j\big).               (7)
$$
The first term bounds the last $j$ charges on these trees.
Taking $j=\lfloor h/20\rfloor$ gives exponential decay since
$(3/2)^{1/20}\rho<1$. For an explicit bound on the second term
the short part of (4) costs at most
$\sqrt3\,\rho^{j+1}/((1-\rho)(1-2^{-1/2}))$ after dropping
$1/3$ from the charge bound. Each capped integral is a finite
sum of rational multiples of logarithms of rational numbers.
This proves computability.

For fixed $j$ the last $j$ charges of the actual groups reaching
depth $h$ cost $O((3/2)^j\rho^h)$ in the upper limit, by the
same bounded tests counting labels reaching that depth. Taking
$h\to\infty$ gives the last $j$ integral. The finitely many
groups with $m_G\le M$ have vanishing last $j$ charges. Their
earlier charges tend in total to the corresponding partial sum
of $L$. Bound all other earlier charges by (4) since $z\ge m_G$.
Now increase $M,j$ to prove (1). Dropping all long paths before
separating the charges could lose $L$.

For a growing deadline every fixed escaping minimum survives,
giving the lower bound $L$. For any fixed $k$ the selected
minima eventually have no descent through $k$. For each length
$k$ word all nonempty prefix multipliers differ from one.
Consequently the upper limiting fraction among all starts
through $B$ with no descent through $k$ is at most
$\Pr_{\rm fair}(W_k\ge1)\le\rho^k$ by the affine formula.
The last $j$ charges therefore cost at most $(3/2)^j\rho^k$
in the upper limit. Increase $k$ first, then $j,M$ using (4)
as before. This proves both bounds for every selection stated.

## 3. A growing tree cap

For (3) put $h=\lfloor(\log_2 B)/100\rfloor$ and
$j=\lfloor h/20\rfloor$. No group with $m_G\le B^\gamma$ can
exit within $h$ steps of its minimum for large $B$, since
$T^i x+1\le(3/2)^i(x+1)$. Set these groups aside with their
whole loss. Among the others all charges earlier than the last
$j$ cost $O(B^{-\gamma\delta}+\rho^j)$ by (4).

Through depth $h$ all formal predecessors are positive.
Replacing $a\le w_i+Y_i/B$ by $a\le w_i$ changes at most
$O(3^h)$ labels: at depth $i$ sum $1+(3/2)^i$ over $2^i$
words. Include rounding at the upper endpoint in this bound.
Distinct multipliers differ by at least $2^{-h}$. Comparing
two predecessors by cross multiplication, the leading difference
has magnitude at least $B2^{-h}$ and the offset terms total
at most $2(3/2)^{2h}$. Thus the rule in §2 still orders all
candidates correctly for large $B$.

Partition the real range at all $w_i$ through depth $h$ and
take residues modulo $3^h$. There are $O(6^h)$ resulting
pieces, on each of which the tree through that depth is fixed.
Counting progression points gives $O(B\rho^h+6^h)$ labels
reaching depth $h$, including the exceptional labels above.
Their last $j$ charges outside the set-aside groups cost
$O((3/2)^j(\rho^h+6^h/B))$. For trees below depth $h$, sum
the last $j$ charges on each piece. The error compared with
its integral is $O((3/2)^j/B)$ by monotonicity of $1/y$ and
the unit counting discrepancy on a progression. The exceptional
labels cost the same per label. The total discrepancy is
$O(9^h/B)$. By (7) and the earlier-charge bound in the integral,
the truncated integral differs from $C$ by
$O((3/2)^j\rho^h+\rho^j)$. All errors are power small in $B$,
proving (3).

If $S_B\le C+O(B^{-a})$, apply (3) with $\gamma=1/4$.
For $m_G\le B^\gamma$ we have
$1/(3m_G+1)\le\ell_G\ll B^{-\min(a,c_\gamma)}$ by the first
odd departure. Thus every exiting minimum is $\gg B^\beta$
for $\beta=\min(\gamma,a,c_\gamma)>0$. Choosing
$B=\lceil K x^{1/\beta}\rceil$ with a sufficiently large fixed
$K$ precludes exit from $x$. Conversely if all peaks are
$O(x^A)$ choose $\gamma<1/A$ in (3). There are then no
set-aside groups for large $B$, proving the converse.

## 4. A fixed deadline for the reference path

Use the comparison of
[[theory/g2_divergence/L14450_unrestricted_first_contact_records/_index|L14450 (1), (2)]]
with no prescribed digits. Under $\mathbb P$ take independent
fair forward bits and independently a single uniform ternary
integer for all visitor tests. Write $H$ for the comparison
contact date. The record includes the shortest incoming length
at the first date and is finite almost surely.

For fixed $k$, first restrict the incoming length to $s\le l$.
All tests are eventually periodic in the start. Indeed on each
reference prefix with map $g x+c$, an incoming word with map
$G z+d$ must have $z=(g x+c-d)/G$ integral. This trit test
suffices for the inverse parities by §2. Positivity holds for
large $x$. The inequality $z<x$ then requires $G>g$ or
$G=g,\ d>c$. Thus on any fixed proportional interval of starts,
these finite tests together with any fixed forward bits have
the comparison law in the limit by the Chinese remainder theorem.
Removing the visitor cutoff changes the decision only for a
first date through $k$ whose shortest incoming length exceeds $l$.
The upper limiting fraction tends to zero with $l$, by covering
the interval by a bounded number of whole octaves and applying
L14450 (2). This error remains negligible on restriction to a
fixed progression of positive relative size. The model error
also vanishes by finiteness of its record.

At fixed tree cap, in each piece of §3 the winner runs along
a fixed progression in a proportional interval as $y$ varies,
since it is $(y-Y_i)/w_i$. Hence the sums restricted by
$H(m_G)>k$ still have limits at this cap, by the periodic
count and cutoff removal just proved. These limits increase
with the cap, are bounded by $C$ and define $C_k$. The last
$j$ estimate for discarded trees and (4) hold unchanged.
Every fixed escaping minimum passes the test, so the restricted
sum tends to $L+C_k$ by the order of limits in §2.

We can sum $C_k$ by exact winning duration $t$: at a fixed cap
there are finitely many durations and their limiting contributions
increase with the cap. For fixed $t$ we may count all winners
of that duration, since discarded labels cost $O_t(\rho^h)$ in
the upper limit by the last $t$ bound.

For forward bits $b'_i$ indexed from zero put
$$
 Z_i=\log_2 W_i,\quad W_0=1,\quad
 M_t=\max_{0\le i\le t}W_i,\quad
 R_t=\frac13\sum_{i<t} b'_i 2^{-Z_i},\quad
 \Delta_t=\ln M_t-\ln M_{t-1}.
$$
Then $T^t x=W_t(x+R_t)$ on the word. At fixed $t$, first exit
uses $1/W_t<x/B\le1/M_{t-1}$ up to bounded endpoint errors.
The interval is empty for a nonrecord. Summing $R_t/(x+R_t)$
on it gives the factor $R_t\Delta_t$ times the limiting
frequency of the test and word, by integration of $1/x$.

If $t\le k$ and $H(x)>k$, the start is necessarily the least
in its group since any smaller member visits the same exit.
For $t>k$ every winning start has no earlier descent. In the
fixed word limit this requires $A_t=\{\min_{i\le t} Z_i\ge0\}$,
including the exit step. Hence
$$
 0\le C_k-\mathbb E\!\left[\mathbf1_{\{H>k\}}
                  \sum_{t=1}^k R_t\Delta_t\right]
 \le\sum_{t>k}\mathbb E[\mathbf1_{A_t} R_t\Delta_t].              (8)
$$
The bounds use fixed durations before summation. They do not
estimate the long path of a fixed escaping minimum.

## 5. The order of the protected term

Set $p_t=2^{-\eta t}t^{-3/2}$ for $t\ge1$. We first need
$\mathbb P(H>k)\gg p_k$. For $X=2^k k^{512}$,
[[theory/g2_divergence/L14061_residue_coverage_in_height_intervals/_proof|L14061, proof (3) and the end of “From a retained mark to a member of the smaller sample”]]
gives $\gg Xp_k$ starts through $X$ with $H(x)>k$ for all
large $k$. Round up to the least dyadic $Y\ge X$, dropping at
most the endpoint. Weight L14450 (2) on complete octaves below
$Y$ by their populations and allow $O(1/Y)$ for the start one.
The discrepancy from the model is
$$
 \ll Y^{-\eta}/\sqrt{\log_2 Y}
 \ll p_k k^{1-512\eta}=o(p_k).
$$
Indeed $\alpha>3/5$ and $1-H_2(3/5)>1/512$.
Since $Y<2X$ this proves the required lower bound.

Write $F_t=\max_{i\le t}Z_i$. We show
$$
 \mathbb E[\mathbf1_{A_t}(1+R_t^2)]\ll p_t,\qquad
 \mathbb E[\mathbf1_{A_t} F_t^2]\ll t p_t.                        (9)
$$
Under bit bias $\alpha$ the walk is centered, with steps of
magnitude at most one. At endpoint $s$ convert its probabilities
to fair ones by $2^{-\eta t-\chi s}$, where
$\chi=\alpha\log_2(\alpha/(1-\alpha))>0$. By
[[theory/g2_divergence/L14061_residue_coverage_in_height_intervals/_proof|L14061, proof (2a)]]
the centered probability of going from $u\ge0$ to a specified
$v\ge0$ in $l$ steps without becoming negative is
$O((1+u)(1+v)(1+l)^{-3/2})$, also for the negated increments.
Cut the expansion of $R_t^2$ at its two dates in order, bounding
each bit by one. Sum the three transition bounds against
$2^{-u-v-\chi s}$ at the two intermediate heights and endpoint.
All polynomial factors are absorbed since possible heights at
fixed dates have spacing $\log_2 3$. The three duration weights
convolve to $O((1+t)^{-3/2})$ by bounding the largest duration's
weight and summing the other two. This includes zero durations.
One transition gives the same bound for survival alone.

For $b=K\sqrt t$, $K\ge4$, fix an endpoint $s\le b/4$.
A crossing of $b$ occurs either in the first half or in the
first half read backwards from $s$ (allow the middle date
in either half). In reverse use the negated increments in
reverse order, preserving path probabilities. Starting at
$u=0$ or $s$, the chance of hitting $[b/2,\infty)$ before
going negative and by time $t$ is at most $2(1+u)/b$ by
stopping the centered walk, with overshoot at most one.
From that hit, gaining another $b/2-1\ge b/4$ within $t$
steps costs $O(\exp(-cK^2))$: for a centered increment
$X'$ in $[-1,1]$, convexity gives
$\mathbb E e^{\lambda X'}\le\cosh\lambda\le e^{\lambda^2/2}$,
so stop the exponential supermartingale at that gain with
$\lambda=b/(4t)$. At the first crossing of $b$ apply (2a)
to the remaining at least $\lfloor t/2\rfloor$ steps from
height at most $b+1$. The centered probability at $s$ of
survival with the crossing is thus
$O((1+s)^2(1+t)^{-3/2}e^{-cK^2})$. For $s>b/4$ use (2a)
alone. After the conversion and sum over $s$ the tail is
$O(p_t e^{-c'K})$. Integrating in $K$ proves (9).

Since $\Delta_t\le\ln(3/2)$, the last sum of (8) is $O(p_k)$
by (9). The empty visitor word forces $\{H>k\}\subset A_k$.
Use $R_t\le R_k$ for $t\le k$, $\sum_{t=1}^k\Delta_t=(\ln2)F_k$
and Cauchy-Schwarz in (9) for the upper bound $O(\sqrt k\,p_k)$.
For a lower bound, two uses of (2a) at the midpoint give
$$
 \mathbb P(A_k,\ Z_{\lfloor k/2\rfloor}\le\epsilon\sqrt k)
       \ll p_k(\epsilon+k^{-1/2})^3.
$$
Indeed the midpoint sum of $(1+u)^2$ is $O((1+\epsilon\sqrt k)^3)$
and the terminal sum of $(1+s)2^{-\chi s}$ is bounded.
Choose $\epsilon>0$ sufficiently small. On probability $\gg p_k$
we have $H>k$ and $F_k\ge\epsilon\sqrt k$. The first bit is one,
so every $R_t$ for $t\ge1$ is at least $1/3$. This gives the
matching order in (8) for large $k$. Smaller $k$ follow by
monotonicity of $C_k$ and finiteness of $C$, proving (2).
