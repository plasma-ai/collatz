---
name: theory/g2_divergence/L14449_parity_prediction_and_moment_balance/_proof
desc: |
  Compare two dates by a real linear form. Bound the periodic
  parts of excursions between changes of sign. Separate a
  finite set of moment differences on a tail and count sign
  patterns on the finite path.
tags: []
sources: []
created: 2026-12-23T02:50:06Z
updated: 2026-12-23T03:03:24Z
---

# theory/g2_divergence/L14449_parity_prediction_and_moment_balance/_proof

***

Use the [statement](_index.md) and binary logarithms. We first
prove the restrictions on one fixed escape. The proof of moment
balance starts in §7 and uses only §1. The finite counts in §11
use §1 and the indicated irrationality estimates.

## 1. The limit and the tail

For each date
$$
 z_{i+1}-z_i=e_i f_i/3,\qquad
 z_{i+1}/z_i=1+e_i/(3x_i).
$$
Thus $x\le z_i\le Cx$ with absolute $C$ while the departures
before $i$ are distinct, by the reciprocal sum in L6000.
Also $x_{s+h}-x_{t+h}=3^j(x_s-x_t)/2^h$ for two identical
$h$-bit words with $j$ ones. Hence their starts agree modulo
$2^h$. Conversely congruent starts give identical words by
induction. An escape cannot have a periodic parity tail, since
two starts a period apart would be congruent at every width.

On escape the distinct states tend to infinity. Thus
$z_i\uparrow L<\infty$, $f_i\to0$ and $\sum f_i<\infty$.
Write $u_i=L-z_i$, $R_i=u_i/f_i$. Infinitely many departures
are odd, and the $j$th future odd departure, numbered from zero,
has multiplier at least $f_i(2/3)^j$. Consequently
$$
 R_i=\sum_{t\ge i}\frac{e_t f_t}{3 f_i}\ge1,\qquad
 \sum_{t\ge i} f_t=4u_i-f_i.                                  \tag{4}
$$
For the second identity sum $f_{t+1}-f_t=f_t-4e_t f_t/3$.

Bounded $R_i$ is equivalent to uniform expansion. Indeed the
tail sum in (4) is then at most $C' f_i$ for a fixed $C'>1$,
so decreases geometrically by a factor at most $1-1/C'$ per
step. Conversely the finitely many ratios $f_{i+m}/f_i$ that
occur at a uniform length are all at most some $\rho<1$.
Summing in blocks
gives the bound. Uniform expansion implies $f_i\ll 2^{-c i}$
for some $c>0$, hence $v_->0$.

## 2. Algebraic limit and two arbitrary dates

Here assume $L$ is algebraic and use the Subspace Theorem with
algebraic coefficients at infinity. Take $0\le i<j$, $d=x_j-x_i$.
For the integral coordinates
$$
 A=2^j d,\qquad B=3^{J_j},\qquad C=2^{j-i}3^{J_i},
$$
replace $A$ at infinity by $A-L(B-C)=2^j(R_i-R_j)$, keeping
all other coordinate forms there and at two and three. The
product of absolute values over the three places is
$$
 |R_i-R_j|\,2^{-v_2(d)}3^{-v_3(d)}.                           \tag{5}
$$
Both $B$ and $C$ have product one. The maximum coordinate size
is $2^{O_x(j)}$ since $x_t\le 2^t x$. A violation of (1) by
$\epsilon j$ makes (5) at most $2^{-\epsilon j}$.

We detail the finite union implication in this application.
For bounded $j-i$ pass first to a fixed ratio $r=C/B$.
Use only $A,B$, replacing the first real form by
$A-L(1-r)B$, so (5) is unchanged. For growing $j-i$ use
all three coordinates. These systems have determinant one
at every place. In both cases the changed real form is bounded
by $2^{-\epsilon j}|A|$, since $2^{v_2(d)}3^{v_3(d)}\le |d|$.
All normalized evaluations (absolute values divided by the
local maximum coordinate size) are therefore at most one.

Divide by the common divisor to get primitive integral points.
This can only decrease the unnormalized product since
$g|g|_2|g|_3\ge1$ for a positive integer $g$. The projective
height $H$ is now the maximum coordinate size and tends to
infinity, since $A/B\ne0$ has $v_2(A/B)\ge j$. In dimension
$n=2$ or $3$, the normalized product is at most
$H^{-n}2^{-\epsilon j}\le H^{-n-2\delta}$ for some fixed
$0<\delta<1/2$. To apply
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|Theorem 3.1]],
pass to a subsequence where the logarithms of the normalized
evaluations divided by $\log H$ converge in $[-\infty,0]$.
Choose fixed nonpositive upper exponents with sum $-n-\delta$
valid eventually. This is possible by the strict slack,
using zero for any zero limit and allowing any finite negative
exponent at a limit of $-\infty$. An identically zero evaluation
has exponent $-\infty$ here. The base field is $\mathbb Q$,
so every conjugate of a point is itself, the determinant factors
are one and all form heights, counts and coefficient degrees
are fixed. Thus the theorem gives a fixed rational dependence
on a further subsequence.

In dimension two this would fix $A/B$, already impossible.
If $j-i\to\infty$, write the dependence as $aA+bB+cC=0$ in
integers. Then $2^{j-i}\mid b$ since $B$ is odd. Hence $b=0$
and $A/C$ is fixed and nonzero. Its binary valuation is
$i+v_2(d)$, forcing $i$ bounded. But for fixed $i$,
$|A/C|=2^i|x_j-x_i|/3^{J_i}\to\infty$. This proves (1).

For a repeat of length $\ell$, §1 gives $\ell\le v_2(d)$.
If $\log R_t=o(t)$, then $\max_{t\le N}\log R_t=o(N)$.
The bounded pairs of dates permit only bounded agreement, so
(1) proves the repeat assertion. If $\log x_i/i\to g=0$,
use $R_i\le L/f_i=O_x(x_i)$. For $g>0$ we have
$f_i=2^{-g i+o(i)}$. Sum the geometric upper bound with
exponent $g-\epsilon>0$ in (4) and divide by the lower bound
with exponent $g+\epsilon$. Letting $\epsilon$ decrease proves
$\log R_i=o(i)$.

## 3. The cost of separated periodic intervals

For this estimate use the rational finite-place Subspace Theorem.
Restart the notation at a segment of length $n=O(H)$ as
$H\to\infty$, with all states between $2^{cH}$ and $2^{CH}$ for
fixed $0<c<C$. Mark a bounded number of disjoint intervals of
departures having bounded periods. Stop at the last marked
endpoint. For each unmarked gap $G=[l,r)$, including any initial
gap, put
$$
 S_G=\max_{l\le i\le r}\{\theta(J_r-J_i)-(r-i)\}.
$$
The total marked length satisfies
$$
 \sum_{\text{marks }I}|I|\le\log x_0+\sum_G S_G+o(H).           \tag{6}
$$
All constants in the hypotheses are fixed. Gaps may be subdivided
a bounded number of times. By positivity of the carry,
$S_G\le\max_{i\in[l,r]}\log(x_r/x_i)$.

For an interval $I=[l,r)$ of length $g$ with $j$ odds write
$$
 B_I=2^g x_r-3^j x_l
     =\sum_{l\le i<r}e_i2^{i-l}3^{J_r-J_{i+1}} .
$$
For a gap $B_G\le g2^{g+S_G}$. On a mark, repeat its word
periodically, using the prescribed affine steps. The period
map has a unique rational fixed point since $2^p\ne3^b$ for
period $p$ with $b$ ones. Let $y_s$ be its successive phases.
There are only finitely many possibilities by bounded period.
Subtract the affine formulas to get
$B_I=2^g y_g-3^j y_0$, even for a partial last period.

Choose a fixed positive common denominator $D_0$ for all phases.
Take $X_0=D_0 3^{J_n}x_0$. For each gap add a coordinate
$D_0 2^l3^{J_n-J_r}B_G$, and for each mark add two coordinates
$$
 D_0 2^r3^{J_n-J_r}y_g,\qquad -D_0 2^l3^{J_n-J_l}y_0 .
$$
Omit zero corrections. The sum is $D_0 2^n x_n$.
All coordinates are integers of size $2^{O(H)}$, and each
correction is $o(X_0)$. Indeed by §1 each phase term divided
by $X_0$ is $O(2^{-cH})$, and each gap term divided by $X_0$
is a sum of at most $n$ terms $e_i f_i/(3x_0)=O(2^{-cH})$.

Use coordinate forms at infinity and three. At two replace the
leading coordinate form by the sum. The product is at most
$$
 O(1)\,2^{-n}x_0\prod_G\max(1,B_G),
$$
since powers of two and three cancel on the corrections. If (6)
fails by $\epsilon H$ along a sequence, the product is at most
$2^{-\epsilon H+O(\log H)}$.

Fix the dimension along a subsequence. Choose a rational subspace
of least dimension containing infinitely many of these points.
On it the first coordinate form is independent of the span of
the corrections by their relative smallness. Retain this form
and a basis chosen among the correction forms. The projected
points are integral, the projection is injective on the subspace
and the sum form still has first coefficient one. Each deleted
coordinate removes a factor $|w||w|_2|w|_3\ge1$ since $w$ is a
nonzero integer. Thus the same saving holds. In dimension one
the product is at least one. In higher dimension the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|rational Subspace Theorem]]
places the projected points in finitely many proper rational
subspaces, contradicting minimality. Indeed division by the
common divisor preserves the saving as in §2. The resulting
height is at most $2^{O(H)}$, and dividing the product by its
dimension-th power gives the required normalized inequality
with some fixed positive exponent. This proves (6).

## 4. Where a fixed sign can change

Assume eventual exactness on one escape. Write
$$
 H_i=-\log u_i,\qquad q_i=\log R_i,\qquad
 \log x_i=H_i+q_i+\log z_i.
$$
Thus $H_i\uparrow\infty$, $q_i\ge0$ and $f_i=2^{-H_i-q_i}$.
An even departure gives $(\Delta H,\Delta q)=(0,-1)$. An odd
departure gives
$$
 \Delta H=-\log(1-1/(3R_i)),\qquad
 \Delta q=\theta-1-\Delta H.
$$
Both steps are bounded, and $\Delta H=O(2^{-q_i})$.

Group each test by its original homogeneous degrees, giving
$\sum_d f^d P_d(1/z)$ with $P_d\in F[X]$, $\deg P_d\le d$.
Omit zero groups. If $L$ is transcendental over $F$, each
nonzero test has eventual constant sign from its least degree.
With constant signs and correct feedback the finite machine
enters a periodic tail, impossible by §1. Thus $[F(L):F]$ is finite.

Assume expansion is nonuniform, so $q_i$ is unbounded. For a
nonzero group let $m_d$ be the vanishing order of $P_d$ at $1/L$.
The group's eventual sign is fixed and its magnitude comparable to
$$
                  2^{-(d+m_d)H_i-d q_i}.
$$
For each pair $d<e$ in a test, retain any positive slope
$\beta=(m_d-m_e)/(e-d)-1$. Outside a bottom region $q\le B$
and bands $|q-\beta H|\le W$, each test has constant sign in
each intervening gap at late dates. Indeed by taking the fixed
$W,B$ large we separate every pair of exponents by enough to
make the largest term dominate all others. Crossings at zero
are covered by the bottom region. Choose $W$ also large enough
that a step cannot skip a band. The bands eventually separate.

During a visit to a gap the bits after at most $S$ initial dates
follow a periodic word of period $p\le S$, for as long as the
visit lasts. This follows by iterating the state map for the
fixed signs with true bit equal to prediction. For $j$ ones
in a period, the change of $q-\beta H$ over that period is
$$
             j\theta-p-(1+\beta)\Delta H_{\rm period}.
$$
Include $\beta=0$ in this calculation. All finitely many values
$j\theta-p$ are nonzero. Increase $B$ so the drift at every such
slope has their sign and at least half their magnitude. The
transient and partial periods give bounded displacements.
In particular a visit returning to its entrance boundary has
bounded length, and on each visit only boundedly many dates
can have $q$ in a given unit interval.

Above the highest band, negative drift cannot take the path
more than a bounded distance above its entrance. Positive drift
after deep penetration would keep it there forever, impossible
by §1. Discard a possible initial visit already in progress.
With no positive slopes the same argument above $B$ bounds $q$.
There must therefore be positive slopes. Write $\alpha,A$ for
the least and greatest. We have $q_i\le AH_i+O(1)$ eventually.

## 5. Duration above a positive slope

Fix $0<\eta<\alpha$. Every late interval with $q_i\ge\eta H_i$
has length $O(H)$ in terms of its initial value $H$ of $H_i$.
To prove this, consider its first $\lfloor MH\rfloor$ dates
if present, for a large fixed $M$. Throughout these dates
$$
 H_i=H+O(MH2^{-\eta H}),\qquad
 u_i=2^{-H}(1+O(MH2^{-\eta H})).
$$

Count starts in any of the bands of §4, widened by a fixed
amount. We show there are $O(H)$ such dates with a constant
independent of fixed $M$, once $H$ is sufficiently large
depending on $M$. Omit the last $\ell=\lceil(A+2)H\rceil$
dates. In the tests of §4 freeze $u$ at $2^{-H}$, so each
becomes a polynomial $P(f)$ with coefficients
$P_d(1/(L-2^{-H}))$. The relative changes of all nonzero
coefficients are $O(MH2^{-\eta H})$ by the vanishing orders.
If an actual sign differs, then for $f>0$
$$
 |P(f)|\le O(MH2^{-\eta H})\sum_d |[X^d]P(X)| f^d.
$$
Factoring $P$, the last sum is at most the absolute leading
coefficient times $\prod_\rho(f+|\rho|)$ over its complex roots.
A discrepancy therefore requires
$|f-|\rho||\le 2^{-cH}|\rho|$ for some nonzero root and
some fixed $c>0$. Indeed a zero root gives ratio one and at
least one ratio $|f-\rho|/(f+|\rho|)$ must be exponentially
small. Constant and identically zero tests need no such record.

Two visits to the same neighborhood are $\gg H$ dates apart
since $|2^s/3^j-1|\ge3^{-s}$ for $s>0$, $0\le j\le s$.
In a window of $\ell$ dates record the actual sign vectors
at all visits to any such neighborhood in order. This list
has bounded length. Within one widened band the starting
$\log f$ lies in a fixed-width interval. Pull back all neighborhood
boundaries and all positive frozen roots by the possible ratios
$2^s/3^j$ for $0\le j\le s<\ell$. For each $s$ only boundedly
many $j$ per boundary put a cut in the interval. This partitions
the starts into $O(\ell)$ classes, counting singletons.

The class, starting machine state and recorded list decode the
whole word. Previous bits give the current multiplier ratio,
so the class determines whether to read a list entry or use
the frozen signs, and in the latter case determines those signs.
Prediction is exact. Thus there are $O(\ell)$ words. Each occurs
at most once here since $x_i<2^\ell$ by the height bounds and
the starts are distinct. This proves the required count.

Between bands a return to the same band stays in a fixed widening
by §4. Crossings between different bands take $\gg H$ dates by
bounded steps. There are $O_M(1)$ crossings, as well as at most
two partial visits at the ends. Mark their periodic parts after
the bounded transients. The unmarked length is at most
$C_0 H+O_M(1)$ for $C_0$ independent of $M$, using the band count
with the widening just specified. Every internal gap stays close
to a single band since any crossing to another band was marked
apart from its transient. Consequently its log heights differ by
$O(1)$, and $S_G=O(1)$. Apply (6) from the first mark to the
end of the last. All log heights are between $H-O(1)$ and
$(1+A)H+O(1)$. Thus the marked length is at most
$(1+A)H+o_M(H)$. Taking $M>C_0+2+A$ gives a contradiction
even if there are no marks. This proves the duration bound.

## 6. Growth on the whole path

Consider visits above $B$ reaching the lowest band. Call each
such visit an excursion. All late visits end. In fact an infinite
visit staying in one gap is impossible. After reaching a band it
cannot remain above $q=\eta H$ forever by §5. To go below this
line from the first band it must travel an unbounded distance
into the lowest gap, hence must already follow negative drift
there. Bounded fluctuations within a period cannot bring it back
to the band, and it reaches $B$. A visit returning to $B$ without
hitting a band has bounded length by §4. Thus there are infinitely
many complete excursions, with $q$ bounded between them.

On the outward and final return legs in the lowest gap each
unit range of $q$ costs bounded time, so $\sum 2^{-q_i}=O(1)$
there. Thus $H_i$ changes by $O(1)$ on those legs. The middle
between them stays above $\eta H_i$ for large $H_i$, since
a return within the lowest gap to the same band is shallow.
By §5 this middle lasts $O(H)$ and changes $H_i$ by $o(1)$,
where $H$ denotes the entry value. Both legs have length $O(H)$
by the drift. Their periodic parts alone total at least
$$
 bH-O(1),\qquad b=\alpha\left(1+\frac1{\theta-1}\right).
$$
Indeed $q$ rises by at most $\theta-1$ per date and falls by
at most one. A single state could not produce both directions
in the lowest gap with the same signs.

Mark all periodic crossings as in §5, including both legs.
There are boundedly many per excursion, and the internal
gaps again cost $S_G=O(1)$. Let $H_n^*$ denote entry heights
in succession. Between successive excursions $q$ is bounded.
Each odd departure increases $H_i$ by at least a fixed positive
amount there, and even runs are bounded since they lower $q$ by
one per step. Thus the gap lasts $O(1+H_{n+1}^*-H_n^*)$.
Its final state is at most $2^{H_{n+1}^*-H_n^*+O(1)}$ times
any state in the gap, so its suffix cost is at most
$H_{n+1}^*-H_n^*+O(1)$, including bounded transients.

Apply (6) across $d$ successive excursions for any fixed $d$.
When their entry heights are comparable the length is $O_d(H_n^*)$
and all log heights are comparable to $H_n^*$. The initial log
height is $H_{n-d+1}^*+O(1)$ and the gap costs telescope. Hence
$$
             b\sum_{r=n-d+1}^n H_r^*\le H_n^*+o(H_n^*).
$$
To remove comparability, pass to any subsequence along which
all ratios to $H_n^*$ converge. Drop the initial terms with
zero limits and apply the argument to the remaining excursions.
The omitted terms are $o(H_n^*)$.

In particular $b\le1$. Choose $d>2/b$. Then eventually
$H_{n-d+1}^*\le H_n^*/2$, so the sum of the preceding positive
entry heights is $O(H_n^*)$ by geometric summation. This bounds
the total duration of completed excursions. The current one
costs $O(H_i)$ too, and the intervening low gaps, including any
partial one, satisfy the same total bound by telescoping.
Thus $i=O(H_i)$, giving $v_->0$. Comparing the first band hit
at log height $(1+\alpha)H+O(1)$ to the later exit at $H+O(1)$
gives $v_+\ge(1+\alpha)v_-$. Since
$\log x_i=J_i\theta-i+\log z_i$, the odd frequency cannot converge.

Now $\alpha\le1-1/\theta<1/2$. A pair realizing it with
$r=e-d>0$ has $m_d\ge r+1$ and $\alpha\ge1/r$, whence
$r\ge3$. The minimal polynomial of $1/L$ over $F$ divides
$P_d$ to order $m_d$ by separability. Thus
$e\ge [F(L):F]\cdot(r+1)+r\ge4[F(L):F]+3$.

Finally at the start $i$ of each outward periodic part after
the transient, $q_i,q_{i+p}$ are bounded for its period $p\le S$.
There are $\gg H_i\gg i$ matching bits at $i,i+p$. This contradicts
(1) for algebraic $L$. Uniform expansion then follows, and §1
and §2 give the longest-repeat bound.

## 7. When balance is impossible

Use the $f_i$ coordinates of (2). For a word $v$, let $\ell(v)$
sum its prefix products of the multipliers $2/3^{e}$ for lengths
zero through $h-1$. Then
$$
       f_i\ell(v_i)-f_{i+1}\ell(v_{i+1})=f_i-f_{i+h}.
$$
At a uniform expansion length $h$ these differences are positive,
and even summing all of them leaves the positive terminal deficit
$f_N\ell(v_N)$. On an eventual cycle the multiplier product of a lap
exceeds one by the positive carry around it. For all sufficiently
large $h$ this gives $f_{i+h}>f_i$ for every $i$, allowing for
the finitely many feeder sites and cycle phases. Nonnegative
fractions cannot yield the positive initial value. Every positive
orbit either escapes or eventually cycles.

For any finite solution set $c_{-1}=1,c_N=0$. The same coordinates
give
$$
 \sum_{0\le j\le N,\ v_j=v}(c_j-c_{j-1})f_j=0
                      \qquad\text{for every }v.                \tag{7}
$$
If each tested label uses a single fraction, take the earliest
minimum among the $N$ fractions. Unless all are one it is a
strict drop. Every other jump at its label is nonpositive, even
at the terminal date. This contradicts (7). All ones leave $U_N$
unpaid.

For distinct $x_0,\ldots,x_N$ and $x_N<2^h$, every other visit to
$v_N$ has height at least $2^h$ and lies in its class modulo $2^h$.
The sum of reciprocals of those states up to $2^{41h}$ is
$O(h2^{-h})$ by the harmonic sum on the progression. Above that
cutoff use L6000's count $O(2^{39k/40})$ through $2^k$.
Dyadic summation gives $O(2^{-41h/40})$ for these reciprocals
even when small states intervene. Since $x\le z_j\le Cx$, (7) gives
$c_{N-1} f_N\ll xh2^{-h}$ as claimed. For $x_N\ge2^h$ the bound
is automatic.

## 8. A correction supported on finitely many dates

Assume escape without uniform expansion. This part works with
any fixed finite labeling in place of the parity labels. The
spaces spanned over the reals by $\{U_j:j\ge i\}$ stabilize to
a space $V$. On every sufficiently late tail we claim a finite
subset of $\Delta_i=U_i-U_{i+1}$ has convex hull containing a
ball about zero in $V$.

Otherwise some nonzero linear functional on $V$ is nonnegative
on every difference there. Indeed if each unit functional is
negative on some difference, compactness gives a finite family
with this property, which by separation contains such a ball
in its convex hull. Extend the putative functional to all
coordinates. Its values $Y_i$ on $U_i$ are nonincreasing and
tend to zero by §1. They are strictly positive, since one zero
would annihilate an entire tail spanning $V$.

For every $m$ there is a start $s=s_m$ with $f_{s+j}\ge f_s$
for $0\le j\le m$. Otherwise concatenate drops of lengths at
most $m$. Their ratios are at most a fixed $\rho<1$ by finiteness,
and at any fixed large length the remaining factor is at most
$2^m$. This would yield uniform expansion. We have $s_m\to\infty$
since $f_i\to0$, and $u_s/f_s\ge(m+2)/4$ by (4). Pass to a
subsequence on which each fixed prefix of the labels and bits
stabilizes. Write $w_j$ for the limiting labels and $\lambda_j$
for the limiting ratios $f_{s+j}/f_s\ge1$. They are pairwise
distinct since no nonempty product is one. For fixed $j$,
$u_{s+j}/u_s\to1$ by §1.

With the functional coefficients $d_{v,a,b}$ write
$$
 Y_i=\sum_{p=1}^{2K} f_i^p A_{v_i,p}(u_i),\qquad
 A_{v,p}(u)=\sum_{a+b=p}d_{v,a,b}(L-u)^{-b}.
$$
Discard an initial part of the limiting word so only labels
recurring in it remain, keeping the original ratios. For those
labels expand each nonzero rational function at zero as
$\gamma_{v,p}u^{m_{v,p}}(1+o(1))$. Some term survives by
positivity at the corresponding actual dates. Normalize by
$$
         D_m=\max_{v,p}|\gamma_{v,p}| f_s^p u_s^{m_{v,p}}
$$
over the retained nonzero terms. Pass to a further subsequence
on which the signed terms divided by $D_m$ converge. At least
one limit has modulus one. For each remaining fixed $j$ this
gives $Y_{s+j}/D_m\to P_{w_j}(\lambda_j)$ with those limits
as polynomial coefficients and zero constant terms.

The resulting values are nonnegative and nonincreasing. A
zero forces all later values zero and hence infinitely many
distinct roots for every recurring polynomial, contradicting
normalization. Thus every such polynomial is nonconstant.
Bounded values for this finite family imply bounded $\lambda_j$.
Each cluster point solves one of the polynomial equations at
the limiting value, so their nonempty set is finite. Each has
a successor there obtained by multiplication by two or two
thirds, by fixing the next bit along a subsequence. A cycle of
these successors would give a nonempty product one. This proves
the ball assertion.

Fix a finite family as above before $M$. Express $-U_N$ as a
nonnegative combination of its columns for $N$ large. Eliminate
dependencies among the positive columns by moving the coefficients
along a null vector until one reaches zero. The finitely many
possible independent sets have fixed rational left inverses.
The coefficients are therefore rational and $O(\|U_N\|)=O(f_N)$
since $1/x_N\le f_N/x$. Subtract them from one at the chosen
dates, using one elsewhere. As $\sum_{i<N}\Delta_i=U_0-U_N$,
this solves (2).

The same inverses bound the common denominator by a constant
times $3^{KJ_N}x_N^K$. For any solution changed only before $M$,
sum the two pure degree-$K$ equations separately over labels.
Its common denominator $d$ satisfies
$$
 3^{KJ_N}\mid d\,3^{KJ_M},\qquad
 x_N^K\mid d\,\operatorname{lcm}_{0\le i\le M}(x_i^K).
$$
After the first odd departure $3\nmid x_N$. The terminal powers
are coprime, giving the matching lower bound.

## 9. Refining labels and measuring the necessary spread

Return to the $h$-bit labels. Increase $M$ past the selected
family until $\sum_{j\ge M}\|\Delta_j\|$ is below half the
ball radius. This is possible since $\sum f_j<\infty$.
Choose $H>h$ with $2^H>\max_{i<M}x_i$. The $H$-bit labels of
these first $M$ states are distinct by §1. Replace each chosen
column by the sum over its whole $H$-bit class before $N$.
The perturbation stays in $V$ and moves each column by less
than half the radius, so the convex hull still contains the
half-radius ball by testing each unit functional. Thus $-U_N$
is a nonnegative combination with total coefficient $O(f_N)$.
A minimum-sum representation can be taken rational, since
moving along a dependence can eliminate a column without
increasing the sum. Subtract each coefficient on its entire
class. This gives the second construction in (2).

For $w_i=f_i$ or $f_i/x_i$, let $A_N(w)$ be the matrix on all
labels ever seen obtained by using $a_{v_i}$ for $c_i$ in the
corresponding rows of the left side of (2). Its limit exists
by summability and acts at $v$ by
$$
 w_0 [v=v_0]a_v+\sum_{j\ge1,\ v_j=v} w_j(a_v-a_{v_{j-1}}).
$$
A positive maximum of a null vector must propagate to every
predecessor, hence to $v_0$, impossible by the initial term.
Negation handles a negative minimum. The two finite inverses
are therefore bounded for all large $N$.

For any signed real solution take one representative $a_v$
per label, and let $\omega$ denote its maximum within-label
spread as in the statement. Replacing the solution by these
representatives costs $O(\omega)$ by summability. Thus
$$
 A_N(w)(a-\mathbf1)=w_N\mathbf e_{v_N}+O(\omega).
$$
The second weight gives $\|a-\mathbf1\|\ll f_N/x_N+\omega$.
Substitute this into the first equation. Since $x_N\to\infty$,
we get $\omega\gg f_N$. The preceding constructions match
this order.

## 10. A finite control on converging paths

Take $h=K\ge2$, $D=2K$, $B=3K$, $P=3B$, $s=2B$, $t=s+D$,
$n=2D+4$ and $N=t+nP=36K^2+44K$. Prescribe the periodic word
$1^{2B}0^B$ through the first $N+h$ bits only. Each period
multiplies $f$ by $q=(8/9)^B<1/2$, since $2\cdot8^6<9^6$.

Such starts reaching one are arbitrarily large. For the
prescribed length $l=N+h$ and odd count $j$, write the affine
map as $2^l y=3^j x+C$. Choose $y=(4^r-1)/3$ in the required
class modulo $3^j$ for integrality of $x$. The order of four
modulo $3^{j+1}$ is $3^j$, since cubing increases $v_3(w-1)$
by one when $w\equiv1\bmod3$. Its powers thus exhaust the
classes congruent to one modulo three, with unbounded $r$.
The prescribed bits follow by reversing the steps in rationals
of odd denominator. Each inverse $2y$ or $(2y-1)/3$ has the
required parity, and the initial integer then follows the
prescribed forward steps in integers. The terminal $y$ reaches
one since $3y+1=4^r$. The finitely many distinct affine slopes
$1/f_i$ ensure distinct states for sufficiently large lifts.

At dates $s,\ldots,t$ the labels are $0^h$, $z_i$ is constant
and each active coordinate scales by $2^{a+b}$ per date.
Write
$$
          \sum_{j=0}^D A_j X^j=\prod_{p=1}^D(1-X/2^p).
$$
Thus $\sum_j A_j U_{s+j}=0$. The coefficients alternate with
decreasing magnitudes, since the sum of the $2^{-p}$ is below
one and bounds each successive elementary symmetric sum ratio.
Their sum exceeds $1/4$ by bounding the product after the first
factor below by $1-\sum_{p=2}^D2^{-p}$. Consequently
$$
           -U_t=\sum_{i=0}^{D-1}
              \frac{\sum_{j=0}^i A_j}{\sum_j A_j}\Delta_{s+i}
$$
with coefficients in $[0,4]$.

Set $T_j=t+jP$ and $Z_j=z_{T_j}$. All these dates have the
same label. By §1, $Z_{j+1}-Z_j$ is a positive constant times
$q^j$, so $Z_j$ is affine in $q^j$. The entries of
$Z_j^K U_{T_j}$ are polynomials of degree at most $2K$ in $q^j$
with zero constant, from $f_{T_j}^{a+b}Z_j^{K-b}$.
Interpolation at zero and $q^0,\ldots,q^{D-1}$ gives
$$
 U_N=\sum_{j<D}d_j U_{T_j},\qquad
 d_j=(Z_j/Z_n)^K q^{n-j}
      \prod_{\ell<D,\ \ell\ne j}\frac{q^n-q^\ell}{q^j-q^\ell}.
$$
The signs alternate ending positive. In $|d_j/d_{j+1}|$,
$j<D-1$, the prefactor contributes at most $q$ and the exchanged
numerator at most $q$. The exchanged denominators cancel in
magnitude. Earlier denominator ratios telescope to
$(1-q^{j+1})/(1-q)$ and later ones are below one. Thus the
ratio is at most $q^2/(1-q)<1$. Every suffix sum belongs to
$[0,d_{D-1}]$, and $d_{D-1}\le4q^{n-D+1}$ by the same product
bound as above, using $q<1/2$.

Now expand
$$
 -U_N=\left(\sum_{j<D}d_j\right)(-U_t)
                +\sum_{j<D}d_j\sum_{i=t}^{T_j-1}\Delta_i.
$$
The coefficients of the differences in the second term are
suffix sums. The two supports are disjoint. Taking the coefficients
as $1-c_i$ therefore gives rational fractions with
$$
 0\le1-c_i\le16q^{n-D+1}\le16(8/9)^{N/6}<1 .
$$
Indeed $B(n-D+1)=6K^2+15K>N/6$ and $N\ge232$.
They equal one from $T_{D-1}<N/2$ onward. Telescoping proves (2).

## 11. Counting accurate windows

For the finite problem write $F=f_i/x_0$, $Z=z_i/x_0$ at a
query, absorbing the rescaling in the coefficients after clearing
powers of $z$. Use $D$ as in (3). By §1, $1\le Z\le C$ and
$Z$ is nondecreasing over the entire sample. At counted starting
dates $2^{-k}\le F\le C$. Every queried $F$ in such a window
therefore lies in $[2^{-2k},C2^k]$ regardless of other visits.

In $k$ dates the logs of distinct multipliers differ by
$s-j\theta$, $1\le s\le k$, $0\le j\le s$. L328 for $j>0$ and
the integer bound otherwise give separation $\gg k^{-\nu}$
with $\nu=13.3$. Alternatively use
[[../library/wu_wang_2014_irrationality_measure_log3/theorem_1|Wu and Wang's Theorem 1]]
with coefficients $0,s,-j$ and slack $1/2000$, absorbing finitely
many small $s$ by irrationality. This gives $\nu=4.117$.
Grid the log range with step $w\asymp k^{-\nu}$ strictly less
than half this separation. Extend beyond both ends. There are
$O(k^{1+\nu})$ cells, open on the left and closed on the right.
No queried window visits any cell twice.

At each grid endpoint in $F$, track the signs of each test
$P(F,Z)$ and its $F$ derivatives through the degree. After
ignoring identically zero entries, these univariate polynomials
in $Z$ have $O((D+1)^2)$ roots in total per endpoint. Cut the
sample into consecutive pieces with all endpoint signs fixed.
Monotonicity of $Z$ gives $O((D+1)^2 k^{1+\nu})$ pieces including
equality plateaus. At most $k-1$ complete windows straddle each cut.

For fixed $Z$, count variations of signs in $P,P',\ldots$ at $F$,
ignoring zeros. This count is nonincreasing in $F$ and drops at
each root of the nonzero specialization $P$. Indeed at a string
of $m$ consecutive zeros the next nonzero derivative fixes all
their signs immediately on the right and makes them alternate
backwards on the left by Taylor expansion. Thus $m$ changes
disappear, with at most one gained at the left neighbor. An
initial string has no such neighbor. The value at the point
is the right limit. Omit identically zero higher derivatives,
and recognize a zero specialization by an all-zero endpoint list.

For each piece mark a test and cell if this variation drops
from its left endpoint to its right. At most $D$ pairs are
marked. The other signs in each cell are known from its right
endpoint, and agree across adjacent unmarked cells for that
test. Pull back the marked cell boundaries by every possible
ratio $2^s/3^j$, $0\le j\le s<k$. This splits the initial
range into $O((D+1)k^2)$ classes including singletons.

Record the class, initial machine state, error positions and
one sign for each marked pair, using a dummy sign for an unused
pair. Given the earlier decoded bits, the multiplier ratio is
known. The class then determines which signs to read and all
other signs. Reverse the prediction at each recorded error
and update with the true bit. No marked pair is needed twice.
There are at most $3^D$ sign records. Distinct counted starts
have distinct words by §1. Multiplying by the piece count
and adding the straddling windows gives the first bound of (3).

### Counting all pieces together for fixed degree

For each window in one piece take a representative $Z_*$ from
that piece. At each possible ratio $m=2^s/3^j$ record the
joint signs of
$$
       (\partial_F^a P)(2^{\pm w}m F,Z_*),
              \qquad 0\le a\le\deg_F P
$$
for all tests, with $F$ now the starting multiplier. Also
record the specialized degrees, including identically zero.
There are $O_D(k^2)$ polynomials in two variables and
$O_D(k^4)$ sign patterns, counting zeros.

Here is the planar count. Factor into distinct real irreducible
curves, retaining multiplicities to read the signs. There are
$O_D(k^2)$ factors. Each nonvertical curve splits into $O_D(1)$
arcs and points before intersections with the others. Cut the
first axis at the zeros of the leading coefficient and discriminant
in the second variable. These are nonzero polynomials of bounded
degree by irreducibility in characteristic zero. On the remaining
intervals the real roots are ordered continuous graphs and each
exceptional fiber has bounded size. Vertical lines are immediate.
Two distinct curves have $O_D(1)$ intersections by eliminating
the second variable with the nonzero resultant of bounded degree,
handling vertical lines directly. Subdivision at intersections
therefore gives $O_D(k^4)$ arcs and points. The planar graph
face bound, adjoining the point at infinity for unbounded arcs,
gives as many complementary regions in order. Signs are constant
on each resulting part.

For a nonzero specialization, if each derivative through its
specialized degree has the same strict sign at both endpoints
for the queried ratio, it keeps that sign throughout by
descending induction from the constant top derivative.
This interval contains the entire grid cell, so there is no
variation drop there and the actual sign agrees by the common
endpoint data of the piece. Otherwise a nonzero derivative,
possibly of order zero, has a root in the closed interval.
The intervals at distinct queried dates are disjoint by the
choice of $w$. Thus only $O_D(1)$ dates need actual sign vectors
recorded in order. This decoding needs no piece index. Counting
the patterns, states and error masks, then adding straddling
windows, gives the second bound of (3).

For the error consequence take $k=1+\lfloor\log\max_{i<N}x_i\rfloor$
and $r=\lfloor\delta k\rfloor$. The binomial sum is at most
$2^{kH_2(\delta)}$ by weighting terms with
$\delta^j(1-\delta)^{k-j}$. Thus the first bound is $o(N)$.
All but $o(N)$ starts have complete windows with more than $r$
errors and each error is counted at most $k$ times. This proves
the asserted proportion.

## 12. Height thresholds on a primitive lap

Insert singleton thresholds at the $E$ errors. On these singleton
bins give the correct output, keeping the old update from the
true bit. Each such height occurs only once. To begin at the
minimum, use the state fitted there and if necessary add a
singleton at the height just before the old cut, resetting
there to the original initial state. We obtain an exact machine
with at most $d'=d+E+1$ comparisons and at most $2d'+1$
ordered bins.

On a run of $n$ departures in one bin from height $y$, the
height through the exit is at most $(2^S y)^2$. For $n\le S$
use $T(x)\le2x$. Otherwise two machine states agree among
the first $S+1$ dates, at offsets $i<j\le S$. They yield
identical bits for $n-j$ steps, so $2^{n-j}$ divides the
nonzero difference of their heights, of magnitude at most
$2^S y$. Hence $2^n\le2^{2S}y$, giving the bound.

On a segment starting at its minimum $m$ induct on the number
of occupied bins. The prefix before the first top-bin entry
uses fewer bins, and its exit bounds that entry. Every reentry
starts at most twice as high as the first entry since it comes
from a lower bin. Apply the run bound to each top run. Thus
each added bin at most doubles the previous log height bound
and adds $2S+2$. Including the one-bin case gives
$$
        \log\max_{i<P}x_i\le 2^{2d'+1}(\log m+O(S+1)).
$$
On the complete lap the product formula in §1 gives
$0<P-J_P\theta\ll P/m$. By L328 this difference is
$\gg P^{-13.3}$, so $m\ll P^{14.3}$.
Use the first estimate of (3) with $r=0$ and $k$ the bit
length of the maximum. The positive comparisons are linear
tests in $1/x_i$ and $D=O(d')$. Adding at most $k-1$ incomplete
windows gives
$$
 P\le 2^{O(d'+1)} S(1+S+\log P)^{16.3}.
$$
Taking logarithms and absorbing the term $O(\log(1+\log P))$
proves $\log P=O(1+d+E+\log S)$.
