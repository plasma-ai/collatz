---
name: theory/g2_divergence/L14043_relative_descent_on_translated_intervals/_proof
desc: |
  Cancel the interval origin in signed combinations, count starts
  at multiplier minima and translate sparse schedules into ordinary
  parity words.
tags: []
sources: []
created: 2026-12-17T09:40:37Z
updated: 2026-12-17T09:51:34Z
---

# theory/g2_divergence/L14043_relative_descent_on_translated_intervals/_proof

[[theory/g2_divergence/L14043_relative_descent_on_translated_intervals/_index|..]]

***

## Uncorrected images

All logarithms are binary. Put $a=0.90679804$. On the integers use
$T(y)=(3^e y+e)/2$ with $e=y\bmod 2$ in $\{0,1\}$. Write
$$
 y_0=x,\qquad y_{r+1}=T(y_r)+c_r,\qquad c_r\in\mathbb Z .
$$
For positive integers $K,m$ let $I(K,m)$ be the maximum number
of distinct $T^{Km}x$ over any $2^m$ consecutive integers.
Throughout this section $c_i=0$. We prove
$$
 \alpha:=\inf_K\limsup_{m\to\infty}
                 m^{-1}\log I(K,m)\le a.                         \tag{E}
$$
Thus for every $s>a$ some fixed $K$ gives $I(K,m)\le2^{sm}$
for all sufficiently large $m$.

### First crossing of a multiplier

We use the
[[theory/g2_divergence/L13884_joint_images_of_affine_inputs/_proof|one-interval argument]]
on signed starts. The maximum exists since the counts
are integers between one and $2^m$. It is nonincreasing in $K$, since a common suffix preserves equality.
Suppose $\alpha>a$. Take $K\to\infty$,
choosing $m\to\infty$ after the parameters to realize
$2^{(\alpha+o(1))m}$ distinct endpoints. Keep one start per endpoint.

Put $e_i=y_i\bmod2$ and
$$
 J_r=\sum_{i<r}e_i,\qquad L_r=3^{J_r}2^{-r},\qquad W_r=y_r/L_r .
$$
The exact identity
$$
 W_r=x+\sum_{i<r}\frac{e_i/2+c_i}{L_{i+1}}
$$
holds for either sign of the states. Fix $H>0$ and $0<\nu<1$.
Group the paths with $L_r\le2^{-\nu m}$ at some $r\le Hm$ by the
first such $r$ and by $J_r$. Since $L_r\le L_{i+1}$ for $i<r$,
$$
        |y_r-L_rx|\le Hm=2^{o(m)} .
$$
Within a group $L_r$ is common. Hence the $y_r$ have diameter at
most $2^{(1-\nu)m}+2^{o(m)}$ and fit in an interval of $2^{m'}$
consecutive integers for $m'=\lceil(1-\nu/2)m\rceil$ and large $m$.

Choose fixed $K'$ with
$$
 (1-\nu/2)\limsup_{l\to\infty} l^{-1}\log I(K',l)<\alpha .
$$
Eventually $r+K'm'\le Km$. The states
at $r+K'm'$ are distinct, so each group has at most
$I(K',m')$ members. The $O_H(m^2)$ groups together have
strictly smaller exponential rate. Delete them.

The linear interpolants through $(r/m,m^{-1}\log L_r)$ start at
zero and have slopes $-1$ and $\log 3-1$. On $[0,H]$ they stay
above $-\nu-O(1/m)$. Cover these functions by finitely many
uniform balls of radius $\nu$ and retain a largest part. At fixed
$H,\nu$ the covering number is independent of $m$ and the deletion
costs a vanishing fraction. Thus we can take $H\to\infty$ and
$\nu\downarrow0$ sufficiently slowly to lose only $o(m)$ bits.
By compactness on successive bounded intervals a subsequence has
a common limiting profile $F$ with
$$
 F(0)=0,\qquad F\ge0,\qquad
 -v\le F(t+v)-F(t)\le(\log 3-1)v\quad(t,v\ge0).
$$
Uniformly on the retained family for $r/m$ in each compact interval,
$$
 \log L_r=mF(r/m)+o(m),\qquad W_r=x+O(2^{o(m)}).
$$
The second estimate follows by summing the exact increments, since
$1/L_i\le2^{o(m)}$ there.

### Transfer of the two matchings

Use the sections “Local bounds for parity classes” and “Two matchings
on the same family” of the
[[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_proof|matching argument]].
Labels (M1) through (M11) and the window notation below refer to
that proof. We check the inputs to its counting argument because
the bound for intervals starting at one alone would not give (E).

**Windows and symbols.** The future infimum $g(t)=\inf_{v\ge t}F(v)$,
contact length and window schedules use only the displayed conditions
on $F$. Fix the windows before taking $m$ large. Freeze $J_{r_i}$
and $J_{r_i+B_i}$ at each window, including the terminal residue
observation of its stated width. Keep a largest part. This costs
$O(\log m)$ bits at fixed windows.

The count bound (M2) follows from $\log L_r=(\log 3)J_r-r$.
At a window starting at $r$ of length $B$, the common translation
of the starting residue is zero since the corrections vanish.
The starting residue modulo $2^B$ determines the parity word
by iteration, including for signed inputs. It determines the
rounded increment of $W$ by the exact identity and the frozen
starting count. Thus the pair and four-point bounds (M3) and
the alphabet bound (M4) apply unchanged.

**Separation and completion.** The combinations used are differences
or differences of differences. Write their coefficients as $\eta_p$,
so $\sum_p\eta_p=0$ and $\sum_p|\eta_p|\le4$. At an observed date put
$U_i=\sum_p\eta_p y_{r_i}^{(p)}$. Since $L_{r_i}$ is common, for starts
in $(b,b+2^m]$ the real coordinate satisfies
$$
 X_i=\frac{U_i}{L_{r_i}}=\sum_p\eta_p W_{r_i}^{(p)}
     =\sum_p\eta_p(x_p-b)+O(2^{o(m)}),\qquad |X_i|\le2^{m+o(m)} .
$$
This cancels the origin before clearing denominators. The real
difference estimates (M5) sum increments using $g(t_i)$ from the
start of a window and $g(u_i)$ from its end. A vanishing rounded
increment combination gives the latter bound across the window
itself, with the same rounding error.

At a vanishing residue $2^{B_i}\mid U_i$, so
$X_i\in 2^{r_i+B_i}3^{-J_{r_i}}\mathbb Z$. Clearing by
$3^{\max_i J_{r_i}}$ preserves the product at infinity, two and
three and gives integer height at most $2^{O(m)}$ at fixed windows.
The coordinate forms at the finite places, successive differences
and last coordinate at infinity therefore give (M6) with the same
strict margin for the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
In the dimension reduction, if $i$ is the deleted predecessor and
$\iota$ began the next surviving group, then $t_\iota\ge u_i$.
The increase in the normalized log bound is at most
$$
 t_i+b_i+g(u_i)-(\log 3)J_{r_\iota}/m+o(1)\le o(1)
$$
by the multiplier profile. No absolute state size enters (M7) or
the count of completions. For two members, one zero $U_i$ gives
$|x-x'|\le2^{o(m)}$ by the two estimates for $W_{r_i}-x$.
This leaves at most $2^{o(m)}$ starts relative to a fixed member.

**Projections and counts.** In “Pair estimate before the late
observations” the first date is zero. Equality of the two side
vectors forces $U_1=0$, hence equal starts. The graph is simple,
and (M3) and the same completion bound give (M8). The contact
length comparison uses the same $F$. Thus the early and late
windows can be chosen by (M9) on this profile. Use the three
projections of “A single choice of early and late windows”.
In projection 1 the fixed low bits at the first late start cover
the last early increment. In projection 2 the last late increment
bounds the discrepancy at $G$ without observing it. In projection 3
the width $L+2/k$ at $G$ exceeds the remaining gain plus the start
error. Each comparison uses the same (M6) and (M7) as before.
Use projection 3 and the second matching only for late gain
$L<0.04$. The first matching applies in both cases.

In “Counting both matchings” keep one member per $(A,B)$ for
the match on $Z$ and one per $(B,Z,G)$ for the match on $(A,G)$.
Projections 1 and 3 respectively give a zero for equal retained
coordinates, so the relative bound on starts gives the same
selection cost in (M10). For the first graph the side shifts
use projection 1 and the matched shift uses projection 2.
For the second graph the $(B,G)$ and $Z$ side shifts use
projections 2 and 3 respectively, and the matched shift uses
projection 3. The initial $G$ value still costs its alphabet
size once on the $(B,G)$ side. Hence (M11) retains the square
root of that size, in addition to the appearance of $G$ in
(M10).

This gives all three inequalities (M1) for the present $\alpha$.
The last two use the same gains on the same family. The comparisons
in “Exponents” exclude late gain at least $0.04$ and otherwise
eliminate the two gains to give $\alpha<0.9067980384<a$, taking
$m$ to infinity first, then the contact tolerance to zero at fixed
window parameter, then that parameter to infinity. This contradicts
$\alpha>a$ and proves (E).

## Multiplicities of final pairs

Put $\rho=1-a$. Continue with zero corrections on signed starts. Given $\omega>0$, take $K$ from (E) so that $T^{K\ell}$ has at most $C_\omega 2^{(a+\omega)\ell}$ images on any interval of $2^\ell$ consecutive integers for every integer $\ell\ge1$. Enlarge $C_\omega$ for the finitely many small lengths.

Let $I$ have $2^m$ consecutive integers. For any $n$ put
$$
 M_n(j,y)=\#\{x\in I:J_n(x)=j,\ T^n x=y\}.
$$
Take $B$ a positive integer, $N=BK(m+2)$. Then
$$
 \sum_{j,y} M_n(j,y)^a
 \le 2^{(a+\omega+a/B)m+O_{B,K,\omega}(\log(m+2))}
 \qquad(n\ge N).                                               \tag{1}
$$
Indeed a pair at a common date determines every later pair. Combining groups can only decrease this sum since $(b+c)^a\le b^a+c^a$. We may therefore partition the starts and use a different intermediate date within each part, provided that the date is common in that part and at most $N$.

At any new multiplier minimum $r$,
$$
 0\le T^r x-L_rx=\sum_{i<r}\frac{e_iL_r}{2L_{i+1}}\le r/2.
$$
Separate paths with $L_r<2^{-m}$ by their first crossing through $N$ and by $J_r$. In one group $L_r$ is fixed, so the diameter at $r$ is at most $1+N/2$. Thus there are polynomially many pairs across all these groups, with at most $2^m$ starts each. They contribute at most $2^{am+O_{B,K}(\log(m+2))}$.

On each remaining path set
$$
 H_j=\min_{0\le i\le jK(m+2)}(m+\log L_i),\qquad 0\le j\le B .
$$
These minima decrease weakly from $m$ to a nonnegative value. Take the first $j<B$ with $H_j-H_{j+1}\le m/B$ and the first $r$ attaining $H_j$. Put $\ell=\lceil H_j\rceil+1$, $v=r+K\ell$. Then $1\le\ell\le m+1$, $\ell-2<H_j\le\ell-1$ and $v\le(j+1)K(m+2)$. Group by $j,r,J_r,J_v$. This fixes $\ell,v,L_r,L_v$ and costs polynomially many choices.

The states at $r$ in one group have diameter at most $2^{\ell-1}+N/2$. Cover them by $O(N+1)$ intervals of $2^\ell$ consecutive integers. The image estimate gives $O_\omega((N+1)2^{(a+\omega)\ell})$ pairs at $v$ because $J_v$ is fixed. For each pair, the fixed $W_v$ satisfies
$$
 0\le W_v-x=\sum_{i<v}\frac{e_i}{2L_{i+1}}
 \le N2^{m-\ell+1+m/B}
$$
since $m+\log L_i\ge H_{j+1}>\ell-2-m/B$ through $v$. This bounds multiplicity up to an additive one. Its $a$th power times the pair count has binary logarithm at most
$$
 (a+\omega)\ell+a(m-\ell+m/B)+O_{B,K,\omega}(\log(m+2)).
$$
Summing gives (1). No relative descent input or positivity of the states is needed.

## Multiplier moment in each ordinary pair

Write $\mu(x)=\min_{0\le i\le n}L_i$. Fix a pair $(j,y)$ of positive multiplicity at $n$. It fixes $W_n$ and
$$
 0\le W_n-x\le n/(2\mu(x)).
$$
Order the $M$ integer starts in this pair from largest to smallest. At rank $i$ the distance from $W_n$ is at least $i-1$. Since $\mu\le1$,
$$
 \sum_{x\ {\rm in\ the\ pair}}\mu(x)^\rho
 \le 1+\sum_{i=2}^M\big(n/(2(i-1))\big)^\rho
 \ll (1+n)^\rho M^a .                                        \tag{2}
$$
Sum (2) over the nonempty pairs at $N$. The factor $(1+N)^\rho$ is polynomial in $m$. For every $n\ge N$ the minimum on each start can only decrease, so the same total bound applies.

## Sparse families

Given $\epsilon>0$, choose $B,\omega$ with $\omega+a/B<\epsilon/3$, then $K$ and $A=3BK$. Now take $I$ of length $V\ge2$, $m=\lceil\log V\rceil$ and $n=\lceil A\log V\rceil$. For all large $V$, $N\le n\le(A+1)m$. Pad the interval to length $2^m$ for upper bounds. At dyadic width the same clock is exactly $Am$.

For each schedule $c$ use $y_{i+1}=T(y_i)+c_i$ starting from $y_0=x$. Define $J_i,L_i,\mu(x,c)$ from this path. Consider a common family $\mathcal F$ of at most $V^\delta$ schedules, each with at most $\delta\log V$ nonzero entries. Count every $(x,c)$ in $I\times\mathcal F$ in its corrected pair $(J_n,y_n)$, writing $M_n^{\mathcal F}$ for these multiplicities. Then for sufficiently small $\delta>0$,
$$
 \sum_{j,y} M_n^{\mathcal F}(j,y)^a+
 \sum_{x\in I}\sum_{c\in\mathcal F}\mu(x,c)^\rho
 \ll_\epsilon V^{a+\epsilon}.                                \tag{3}
$$
For the empty family both sums vanish. Otherwise counting only distinct starts per attainable pair can only decrease the first sum. The second sum bounds the sum over starts of the largest $\mu(x,c)^\rho$ over the family.

Indeed fix the schedule and the nondecreasing list of $J_{i+1}$ at its nonzero entries. Put
$$
 B_r=\sum_{i<r}2^{i+1}3^{-J_{i+1}}c_i,\qquad
 h\equiv B_n\bmod 2^n,\quad 0\le h<2^n .
$$
These rational shifts and the integer $h$ are fixed within the group. The denominators are odd. For $r<n$ the difference $h-B_r$ is divisible at two by $2^{r+1}$. Induction gives $T^r(x+h)-y_r=L_r(h-B_r)$ through $n$, since the difference is even before every step. This preserves all departure counts and $\mu$. At the final date the pair map is a translation in the endpoint for each fixed $J_n$. The map on starts is injective inside the group. Hence (1) and (2) bound both sums there on the translated interval, even when the corrections are arbitrarily large. The terminal identity requires the exact $B_n$. Its residue suffices for the parity sequence.

With $q$ nonzero entries there are at most $\binom{n+q}{q}$ lists. The number of groups has logarithm at most
$$
 m\left[\delta+(A+1+\delta)H_2\!\left(\frac{\delta}{A+1+\delta}\right)\right].
$$
Choose the bracket below $\epsilon/3$ after fixing $A$. Here $H_2$ denotes binary entropy. Sum over groups by subadditivity for the first term and addition for the second. The remaining slack absorbs polynomial factors and rounding. This proves (3). In particular the first sum bounds the number of distinct pairs. The same multiplicity bound holds at every later common date when each schedule is continued by a fixed suffix. Indeed within a schedule later pairs depend only on the earlier pair, and the proof already sums the bounds separately over schedules.

## Numerical descent at the same date

For any schedule, choose a date $r$ attaining $\mu$. The affine
identity and $L_r\le L_i$ for $0\le i\le n$ give
$$
 |y_r-L_r x|\le n/2+\sum_{i<n}|c_i|.
$$
Put $t=V^{u-1}$. By (3), apart from $O_\epsilon(V^{a+\epsilon}t^{-\rho})$
starts, every schedule in the family has $\mu<t/2$. If
$\sum_{i<n}|c_i|\le V^{au+\epsilon}$, we obtain $|y_r|<t|x|$ after also
discarding $|x|\le(n+2V^{au+\epsilon})/t$. This costs at most
$O_\epsilon(V^{1-\rho u+\epsilon})$ starts, since $n=O_\epsilon(V^\epsilon)$. Here $r\ge1$ because $L_0=1$.

For fixed $u>0$ and $0<\epsilon<\rho u$, no larger power than
$au+\epsilon$ works. Indeed, given $\tau>0$ and fixed $A,\delta>0$, take
one schedule adding the same positive integer at dates
$0,d,2d,\ldots<n$, with fixed integer $d>2(A+1)/\delta$.
For $q=\lceil n/d\rceil$ use the value
$D=\lfloor V^{au+\epsilon+\tau}/q\rfloor$. This schedule has at most
$\delta\log V$ nonzero entries for large $V$. For positive starts,
every state at dates $1$ through $n$ is at least $2^{1-d}D$
since each step retains at least half of its input. In $[1,V]$
at least a constant times
$\min(V,V^{1-\rho u+\epsilon+\tau}/\log V)$ starts therefore fail the
strict drop. This exceeds any constant times $V^{1-\rho u+\epsilon}$ eventually.

### Logarithmic cost

Take all schedules of cost $\sum_{i<n}\log(1+|c_i|)\le\eta\log V$. For sufficiently small $\eta>0$ these form a family as above. Indeed for $b>1$ their count is at most $V^{b\eta}(\sum_{c\in\mathbb Z}(1+|c|)^{-b})^n$. The series tends to one as $b$ tends to infinity by domination by the series at two. Choose $b$ large and then $0<\eta\le\delta$ small. Their support size is at most $\eta\log V$.

Let $D(x)$ be the maximum over these schedules of
$$
 \min\left(1,\min_{1\le r\le n}
 \max\{L_r, |y_r|/\max(1,|x|)\}\right).
$$
The product bound $1+\sum_i|c_i|\le\prod_i(1+|c_i|)$ bounds the error at the minimum by $n/2+V^\eta$. If the minimum is at zero, $\mu=1$ already bounds the displayed expression. Hence
$$
 D(x)\le \max_c\mu(x,c)+\frac{n/2+V^\eta}{\max(1,|x|)} .
$$
The sum of $\max(1,|x|)^{-\rho}$ over any $V$ consecutive integers is $O(V^a)$. Choose also $\eta\rho<\epsilon$. By (3) and subadditivity,
$$
 \sum_{x\in I}D(x)^\rho\ll_\epsilon V^{a+\epsilon}.
$$
At threshold $V^{u-1}$ this gives at most $O_\epsilon(V^{1-(1-a)u+\epsilon})$ exceptions with the same constants throughout $0\le u\le1$. Add $x=0$ separately for strict numerical descent. For every other start below threshold, the maximum in the inner test is strictly below threshold at one common date for both inequalities on each path. That date may depend on the path. Use (3) directly for the multiplier assertion with unrestricted magnitudes.

## Occupation

For the claim on starts never falling below $x$, use $u=1$,
zero corrections and $\epsilon=s-a$. For occupation apply (3)
to the zero schedule at that tolerance. Advance visits by
$n=\lceil A\log V\rceil$ steps, discarding at most $n$
final sites of a distinct segment. The remaining endpoints are
distinct, so there are at most $O_s(V^s)+n$ visits.
On a set where each iterate is injective there is no end loss.
For $p>a$ sum the estimate
with $a<s<p$ on the shells $2^j\le 1+|x-b|<2^{j+1}$. The sum
is bounded by a constant times $\sum_{j\ge0}2^{-(p-s)j}$.
