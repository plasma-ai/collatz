---
name: theory/models_computation/tao_power_rate/L14126_first_hit_histories_at_reflected_cuts/_proof
desc: |
  Keep the cut date through a comparison of first entrances.
  Use the remaining time to one to transfer histories and to
  bound the mass of a list of possible histories.
tags: []
sources: []
created: 2026-12-19T18:46:53Z
updated: 2026-12-19T18:46:53Z
---

# theory/models_computation/tao_power_rate/L14126_first_hit_histories_at_reflected_cuts/_proof

[[theory/models_computation/tao_power_rate/L14126_first_hit_histories_at_reflected_cuts/_index|..]]

***

Use the statement page's notation. All logs below are binary.
Put $\theta=\log 3$ and write $J_j$ for the count of odd
departures in $j$ steps. In particular $p>0$ by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] since the head one has positive mass.

## 1. The ordinary first site

We need two facts about $E_M$. Its ordinary limiting law $\rho_M$
approximates the law through $X$ in total variation whenever
$X/M\to\infty$, allowing $M$ to vary. Also, as $M\to\infty$,
any list of $o(M)$ sites has $\rho_M$ mass $o(1)$.

For the first assertion use the odd record argument of
[[theory/models_computation/tao_power_rate/L13822_parities_at_first_entrance/_proof|L13822, proof §§1 and 2]].
Start with odd inputs above $M$. Among the odd sites strictly
before entry (all odd sites on nonentry), take the earliest
minimizer of $2^{j/128}T^j x$. On an infinite path this tends
to infinity so the minimum exists. Call an odd $z>M$ eligible
if this choice from $z$ is at zero. The inputs selecting $z$
are exactly its odd strict arrivals in [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
when $z$ is eligible, and none otherwise. Indeed an earlier
even site has strictly larger tilted value than the next odd
site. Conversely strict arrival keeps every earlier state
above $M$, and eligibility tests the remaining comparison.
The selected site determines $E_M$ including nonentry.

Eligible sites above $LM$ have total reciprocal weight
$O(L^{-c})$ for some absolute $c>0$ and $L\ge2$. On
$[2^a,2^{a+1})$ put $l=\lfloor a-\log M\rfloor$.
For $l\ge2$ there is no entry before $l$ by pure halving.
Either the last half of the first $l$ bits is zero, or at
some odd site with $l/2\le j<l$ eligibility gives
$$
 z\le 2^{j/128}T^j z
 \le 2^{j/128}3^{J_j(z)}(2^{-j}z+1),\qquad
 \theta J_j(z)\ge127j/128-1 .
$$
Here the affine bound follows by summing the additive terms
after division by $3^{J_j}$. Both alternatives cost
$O(\exp(-c' l))$ by parity lifting on full periods and binomial
tails, since $127/128>\theta/2$. Sum over the shells.

For odd inputs through $X$, the weight of each eligible $z$
is $(2b_z+o(1))/z$ uniformly up to $LM$ for fixed $L$ by
L13814 (1). The bound $O(1/z)$ holds everywhere by the same
estimate when $X/z$ is large and by counting integers in the
bounded ratio range using the following observation. A strict
arrival of duration $r$ needs $2^{r/128}z\le X$. Bounded $X/z$
bounds $r$, and each word gives at most one source.
The sum of $1/z$ on $M<z\le LM$ is bounded at fixed $L$.
Discarding inputs at most $M$ costs $O(M/X)$. Sending $L$ to
infinity gives the first assertion for odd inputs, with law the
image of the weights $2b_z/z$ on eligible sites. These sum to
one by taking the limit at fixed $M$. For all inputs condition
on the initial number of halvings and truncate its geometric
tail. For each fixed number the odd start is uniform on the
corresponding range. When that start exceeds $M$, no earlier
halving entered. The complementary inputs have vanishing mass.

The same law follows on any fixed proportional interval by
subtraction, and for $\lfloor HY\rfloor$ when $Y$ has a fixed
density on the positive half-line and $H/M\to\infty$. Approximate
the density by interval step functions in first norm and give
zero any label. For the second assertion apply L13822 (1) to
odd starts in $(X/5,X)$ at arbitrarily large $X$ for each large
$M$. A first entry from above lands in $(M/2,M]$ and cannot be
divisible by three since the input is odd and above $M$.
The upper bound for a list of relative size $a>0$ is
$O(a\log^2(2/a)+M^{-c})$, including the late entry error.

For fixed $h$ use $M=2^h$. A hit from above $M$ must leave
at least $h$ steps at first entry since each inverse step at
most doubles. Thus the entrance site determines $R_h$, with
nonentry giving a miss. This proves existence of $\lambda_h$
and zero limiting mass on insufficient length. For every fixed
$M$ the total mass under $\rho_M$ of sites hitting one is $p$.

## 2. Time remaining at entry

Let $D$ be the first hitting time of one from the entrance
site, infinite on nonentry or a miss. For $a=\log M\to\infty$,
$$
 \rho_M\{D\le a/\gamma+w\sigma\sqrt{a/\gamma}\}
          \longrightarrow p\Phi(w)                               \tag{2}
$$
at every real $w$.

Take a uniform integer $X$ through $2^b$ with $b$ integral
and arbitrarily large compared with $a$. Apply
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790, proof (3)]]
at $R=a+a^{1/3}$. For a fair sign sum $B_j$ put
$V_j=b-\gamma j+(\theta/2)B_j$ and stop at first $V_j\le R$,
at date $l$. Conditional on the stopped bits let $Y$ be
uniform through $2^{V_l}$, $R-1<V_l\le R$. Off vanishing
probability the two paths from $X$ and $Y$ agree from dates
$l+r,r$ onward for $r=\lceil C R^{1/8}\rceil$ with $C$ large.

Neither has yet entered, off vanishing probability. Indeed
discard $X<2^{b-R^{1/4}}$ and $Y<2^{V_l-R^{1/4}}$.
The count bound of the same coupling and positivity give
$$
 \log T^j X\ge \log X-j+\theta J_j(X)
 \ge V_j-R^{1/4}-O((1+V_j)^{1/4})\qquad (0\le j\le l).
$$
This exceeds $a+r$ throughout for large $a$. Use pure halving
for the extra $r$ steps and also from $Y$. Thus $D$ is the
same on the two paths. From $Y$ entry occurs within
$\lceil 3a^{1/3}/\gamma\rceil$ steps with probability tending
to one. The parities up to this length have vanishing distance
from fair bits by full periods, and the affine bound of §1
with their binomial count puts the last site below $M$ with
probability tending to one.

For a uniform integer $Y$ through $2^v$ at any growing real
height $v$, [[theory/models_computation/tao_power_rate/L14124_visitor_fractions_after_a_reflected_cut/_proof|L14124, proof §6]]
gives the normal limit of mass $p$ for the finite scores
$(2J_n(Y)-n)/\sqrt{v/\gamma}$ at first hit $n$.
On hits the pre-hit sites are distinct, so the sum of their
reciprocals is $O(\log(n+2))$. Taking logs of the product
along the path gives
$$
 \gamma n=\log Y+(\theta/2)(2J_n(Y)-n)+O(\log(n+2)).
$$
Since $\log Y=v+O_{\Pr}(1)$ this first gives
$n=O_{\Pr}(v)$ on hits and then the normal limit of mass $p$
for $(n-v/\gamma)/(\sigma\sqrt{v/\gamma})$ there.
Use $v=V_l=a+O(a^{1/3})$ uniformly and subtract the time
to entry, negligible on the square root scale. Letting $b$
tend to infinity for each $M$ gives (2) by §1. The comparison
errors above are uniform in sufficiently large $b$.

## 3. First entrances with the date retained

Use [[theory/models_computation/tao_power_rate/L14124_visitor_fractions_after_a_reflected_cut/_proof|L14124, proof §§1 to 5]] with its notation
for the local comparisons. First suppose
$\log M_t\le\gamma t+o(d)$ uniformly. For each date take an arbitrary real
test $f_t$ bounded by one on entrance labels and put
$$
 g_t(z)=f_t(E_{M_t}(z))-\rho_{M_t}(f_t).
$$
We show that the expected sum of $g_t(A_t)$ over the indicated
cuts is $o(\sqrt d)$. This suffices for (1) since an event
can use a different test at each date. The visit bound of
L14124 §1 makes $\sum_t\nu_d(t)=O(1)$.

Use even $K$ with $K/d\to\xi$ for small fixed $\xi<u/4$.
Replacing the first $K$ steps as in L14124 §2 costs
$O((\xi/u)^{1/4})+o(1)$ after division by $\sqrt d$.
The coupling preserves all dates and intercepts on this
interval off an event controlled by the visit second moment.
In the replacement keep the test at $T^t n_t$. It need not
agree with the test at $n_t$.

### The height left at agreement

As in L14124 (4) put $X=3^{d-K/2}2^K$, take a common fresh
word $b$ after $K$, and let $B_j$ count its first $j$ ones.
Write $p'=t-K$. Discard words with any
$|B_j-j/2|>K^{2/3}$ through the interval used, costing
$o(1)$ even after multiplication by $d$, by binomial tails
at fixed $\xi$. On a cut the last bit $b_{p'}=1$ gives
$$
 n_t\ge X\,2^{p'-1}3^{-B_{p'}}
      \ge X\,2^{\gamma(t-K)-O(K^{2/3})}.
$$
From the active interval onward the input for the selected
cut is this shifted $n_t$. The grid starts are
$x_{n_t}(v',j)=\lfloor 3^{v'/2+j}2^{-v'}n_t\rfloor$
with $v'\le t_*$, $\log X-\gamma t_*=K/2+O(1)$ and
$|j|=O(\sqrt K)$ on the fixed grids. Consequently their log
heights are at least $K/2+\gamma(t-K)-O(K^{2/3})$.
Each step of the comparison through its own delay has length
less than $K/8$ by the interval, gap and delay choices in
L14124 §§3 and 4. Pure halving still leaves log height
at least $\gamma t+(3/8-\gamma)K-O(K^{2/3})$.
Since $3/8>\gamma$, this exceeds $\log M_t$ even for the
allowed $o(d)$ excess at fixed $\xi$.

Select a rank in the second half of the active interval
$[s,s+l]$ as in L14124 (7). Through the earlier grid steps
we use only agreement of states and adjusted counts. Their
agreement by $s+r_0$, $r_0<l/4$, gives the correct choice
at $t=s+i$, $l/2<i\le l$. As in L14124 §4 the translation
by $\Delta_t$ adds the same $3^{J_t(n)}2^{-t}\Delta_t$ on
both paths at $t$, since $2^t$ divides $\Delta_t$ and the
counts match. Thus $T^t n_t=T^i x_{n_t}(s,j)$.
The shifted active path has no entrance through its agreement
with the next grid path. In each local equality
$T^{a'+r_0}x=T^{r_0}x'$ for a step of length $a'$,
neither path has entered through the displayed times. Hence
their entrance labels agree. These equalities compose even
for a final gap shorter than the delay. In particular
$$
                  g_t(T^t n_t)=g_t(x_{n_t}(t_*,j_*))
$$
on success, where $j_*$ is the terminal grid value.

### Summing the rank tests

This equality allows the terminal projection of L14124 §4.
For fixed common word $b$ and grid history the translated active word
determines the chosen date by the prefix test (7),
including the possibility of no choice. At a fixed date and
terminal grid value the integer in the last display is constant
on the leading bins outside the same exceptional bins counted
there. An arbitrary bounded function of that integer and date
therefore costs the same projection error. The local failure
bounds apply to the selected rank before summing over dates.
Restore the discarded common words at negligible cost in the
ideal experiment.

Truncate at $L\sqrt K$ ranks in each scored half with $L$
fixed and large. After division by $\sqrt K$ the comparison
costs $O(L\zeta)+o(1)$ for arbitrary small grid tolerance
$\zeta$ as in L14124 §4. Both discarded rank tails cost
$O(1/L)$ by the two second moment bounds in §5 there.
In adding the ideal expectations use one full active word
since its unused bits are fresh at each selected rank.
With all ranks restored, the joint weights of a cut at $t$
and terminal value $j_*$ given $b$ are
$$
 [b_{p'}=1]w_t(B_{p'},j_*),\qquad
                 \sum_{j_*}w_t(B_{p'},j_*)\ll K^{-1/2}.
$$
This uses a single partial count on the active word. Keeping
a rank restriction here would introduce more dependence on $b$.

Now apply L14124 §5, (8) and its real density comparison.
At fixed $t,j_*$ the terminal test of the real argument $y$
is $g_t(\lfloor Hy\rfloor)$ with
$$
 H=3^{t_*/2+j_*}2^{-t_*}X\,2^{p'}3^{-B_{p'}}.
$$
It uses $b$ only through the count. The summed first norm error
over counts in replacing the real argument by the fixed density
$\psi$ of that section thus costs $o(K^{-1/2})$ per date.
For $|B_{p'}-p'/2|\le K^{2/3}$,
$\log H=K/2+\gamma(t-K)+O(K^{2/3})$, so $H/M_t\to\infty$
uniformly. The remaining counts have negligible binomial mass.
Section 1 gives $\int g_t(\lfloor Hy\rfloor)\psi(y)\,dy=o(1)$
uniformly on the retained scales. The ideal sum is therefore
$o(\sqrt K)$ on the block. There are boundedly many blocks at
fixed $\xi$. Take $L$ large, then $\zeta$ small in the upper
limit, and finally let $\xi$ decrease to zero. This proves
the first comparison in (1) in this initial range.

## 4. From the entrance to the last steps

For $h_t\le t+o(d)$ take
$$
 M_t=\lfloor 2^{\gamma\max(t,h_t)+d^{2/3}}\rfloor.
$$
This is in range. Under $\rho_{M_t}$ the event $D<h_t$
has mass $o(1)$ uniformly by (2), since $d^{2/3}$ dominates
the clock fluctuation. Its total mass on actual cuts is
$o(1)$ by §3 and boundedness of $\sum_t\nu_d(t)$.
Off that event the entrance determines the entire record.
Indeed a miss stays a miss and otherwise the whole ending
is still to come. This proves the second comparison in (1)
in this initial range.

For the obstruction, any list of successful $h$-step records
uses at most one first entrance along each listed path.
An ordinary start realizing a listed record either has
$h\le D<\infty$ or first enters along that path. Thus for
a list of size $o(M)$ its $\lambda_h$ mass is at most
$$
                       \rho_M\{h\le D<\infty\}+o(1)              \tag{3}
$$
by §1. This argument takes the ordinary limit at each
fixed $M,h$ before varying them. Insufficient length has
zero ordinary limiting mass.

At date $t$ at most $2^t$ records can occur from the given
initial pair, by counting driver words. Take
$M=\lfloor2^{t+t^{1/4}}\rfloor$ in (3). For
$h_t\ge t/\gamma-C\sqrt t$ the right side is at most
$p\Phi(C\sqrt\gamma/\sigma)+o(1)$ by (2) and total hit
mass $p$. All errors are uniform by taking arbitrary sequences
of dates in the range. Testing ordinary successful records
outside the list gives the claimed lower bound.
In fact every band in (1) has positive lower limiting mass.
The conditional drift of $|D_j-d|$ equals the indicator
of departing $d$ by a move, since the move sign is fair
and movement is decided before the bit. Half those departures
in expectation are up. Downcrossings of the edge $(d,d+1)$
differ in number from upcrossings by at most one on the
band and are all cuts. By [[theory/models_computation/tao_power_rate/L14123_mixing_at_a_fixed_reflected_level/_proof|L14123, proof §2]],
$(D_{\lfloor ad\rfloor}-d)/\sqrt d$ tends to a centered
normal of variance $a/2$ at $a=u,v$. The level has bounded
martingale increments, so the scaled absolute first moments
converge. Subtracting at the endpoints gives
$$
       \liminf\sum_t\nu_d(t)\ge(\sqrt v-\sqrt u)/(2\sqrt\pi).
$$
The same normal limit gives $\Pr(C_t)=o(1)$ uniformly on
this band by taking subsequences with $t/d$ convergent.
Hence only $2^t\Pr(C_t)=o(2^t)$ driver words give cuts at
$t$. If $M_t\ge 2^t$ the possible entry sites have ordinary
mass $o(1)$ by §1, and nonentry costs $o(1)$ by L13822 (1).
Testing this support gives distance $\sum_t\nu_d(t)-o(1)$.

## 5. Sampling a uniform rank

Let $h=o(d)$. Take $M=2^h$ and fix any test of the record
bounded by one, allowed to change with $d$. At a cut
$A_t>3^d/2>M$ eventually. Thus the centered test is a
function of $E_M$ centered under $\rho_M$ by §1.
For this same test at all dates, §3 gives L14124 (1)
by first dropping $t\le ud$ at normalized cost $O(\sqrt u)$
and finally sending $u$ to zero. The bound holds along all
allowed sequences of starting intercepts, also with any
specified sublinear enlargement of the log allowance.

Apply the one-block argument of L14124 §7 with
$L=\lceil r\sqrt d\rceil$. It needs only this short mean,
boundedness and a test fixed across restarts. Indeed its
estimate (A) controls the enlarged allowance at returns.
A fixed mesh and restarts at the first cut in successive
intervals give the mean uniformly through dates $Cd$ for
fixed $C$. Conditioning at the earlier cut in the cross terms
gives the second moment $o(d)$ in (9) there. Stop at cut $L$
or $\lfloor Cd\rfloor$, whichever comes first. Subtracting
the conditional remaining mean from the conditional terminal
sum gives expected absolute centered sum $o(\sqrt d)$ through
this stop. The remainder through rank $L$ or death costs at
most $2L\Pr(T_L>Cd)$, with $T_L$ the date of cut $L$ or
infinity on absence. By (B) this probability has upper limit
$O(r/\sqrt C)$, also bounding absence. Send $C$ to infinity.
After division by $L$ this proves the assertion for every
sequence of tests, hence total variation for one uniform
rank. The supremum over tests is outside the expectation.

Conversely take a subsequence with $h\ge cd$, $c>0$. Fix
$0<\eta<\min(\gamma c,1/2)$ and list all successful records
possible through $\lfloor\eta d\rfloor$, at most $2^{\eta d+1}$.
With $M=\lfloor2^{(\eta+\gamma c)d/2}\rfloor$ this list has
ordinary mass $o(1)$ by (3) and (2), even after adjoining
insufficient length. By (B), for small fixed $0<b<r$ the
first $\lceil b\sqrt d\rceil$ cuts occur by $\eta d$ with
probability at least $1/2$ eventually. By L14124 the fraction
hitting one on this prefix when available is at least $p/2$
off vanishing probability. All those hits give records in
the enlarged list. The sampled mass there is at least
$bp/(4r)-o(1)$, proving necessity.

## 6. A longer first block

We now prove the first comparison of (1) for any fixed
$0<\beta<1$ and $\log M_t\le\beta t$. To leave almost $t$
bits of height at agreement, take $K$ close to the beginning
of the date range. The error from changing the first $K$
steps in §3 would no longer be small. We retain a bin of
the original driver count and make the replacement separately
in each bin. Sections 7 and 8 justify carrying this extra test.

Put $\rho=(1-\beta)u/8$. Split $(u,v]$ into finitely many
fixed intervals $(a,b]$ of length at most $\rho$. On one such
interval take $K=2\lfloor(a-\rho)d/2\rfloor$ and
$\delta=1-\rho$. For $ad<t\le bd$ we have
$\rho d\le t-K\le2\rho d+2$ and eventually
$$
          \delta K+\gamma(t-K)>\beta t+4\rho d .                 \tag{4}
$$
Indeed the difference from $\beta t$ is
$(1-\beta)t-\rho K-(1-\gamma)(t-K)$.

Fix $B_0$ large and $\omega>0$ small. Partition the integers
within $B_0\sqrt K$ of $K/2$ into intervals $I$ of radius at
most $\omega\sqrt K+1$ about integer centers $c$, with their
number bounded independently of $d$. In each case use
L14124 (3) with this $c$. Denote the sampled integer there
by $m$, to distinguish it from the entrance cutoffs. Take
$$
 q=3^{d-c},\quad X=q2^K,\quad 2^K\le m<2^{K+1},\quad
 x=A+qm,\qquad Y=-m/3^c .
$$
Use uniform $m$ with weight $H_I=[J_K(Y)\in I]$.
For each $c$ the residues of $Y$ run once through the binary
period. By parity lifting, summing the actual sides of (3)
with these weights gives exactly the true process restricted
to the retained counts. The first $K$ driver parities
determine the actual pair, independently of the lift.

Couple to the replacement of L14124 §2 by date $\lfloor ad\rfloor$.
The difference $g=|J_K(Y)-c|$ is at most $\omega\sqrt K+1$
on the retained words. In the comparison there the integer
displacement has log size $O(1+g+\log(1+V_K))$, where $V_K$
is the additive term of the first driver word. The second
inputs can be coupled conditionally on that word using fresh
bits. There are $\rho d+O(1)$ steps for their agreement.
Averaging the pair estimate and using the bounded half moment
of $V_K$ over the original words gives total failure mass
$O_\rho(\omega)+o(1)$. Each word was charged only once.
The omitted actual tail costs $O(B_0^{-2})$ by Chebyshev.
After that date use fresh common bits. Conditional on the
past, the expected number of cuts in the band on either row
is $O(\sqrt d)$ by the visit bound of L14124 §1. Hence these
exceptions cost $O_\rho(\omega+B_0^{-2})+o(1)$ after normalization.

It remains to show a centered sum $o(\sqrt d)$ in each
replacement with factor $H_I$, at fixed $B_0,\omega$. Use
§3 above, making the following choices in L14124 §§3 to 5.

* Put $N=\log X=\theta d+\gamma K+O_{B_0}(\sqrt K)$,
  $N-\gamma t_*=\delta K+O(1)$,
  $t_0=t_*-\epsilon K+O(1)$ with even times.
  Take $\epsilon>0$ sufficiently small, in particular
  $\epsilon<\delta/128$ and $\tau'=\gamma\epsilon<\rho/4$.
  Keep the leading bin of $m$ of width $2^{(\rho-\tau'/4)K}$.
* Take $l/K<\min(10^{-5},\rho/64)$ with $l$ proportional to $K$.
  The active intervals can be chosen with $K<s<s+l<d/2$
  by proportional margins. Keep ordinary intervals shorter
  than $\min(\delta K/512,\rho d/4)$ with the same delay
  conditions, and $\epsilon K<\rho d/4$. Each individual
  comparison through its delay now uses less than $2\rho d$
  steps. The ordinary lengths and delay can have uniform
  positive lower bounds relative to $K$ for small $\epsilon$
  so the final gap can still be taken small after the grids.

Here $K/N$ is bounded below, $d-c>t-K$ and $t_0>d/2$
by linear margins in the last two inequalities.
Thus (4) and (5) of L14124 still apply. With no leading
bin, the local estimates for the $x$ row alone use the
unchanged unbinned comparison of L14124 §3 at this $\delta$.
Indeed the start times are at most $t_*$ and the ordinary
steps, active interval and delays obey its total length
budget $\delta K/32$ for each local comparison. The sparse
comparison with a leading bin needs an additional row.

## 7. Joint spacing on two rows

Put $R=\lceil K^{2/3}\rceil$, $p_v=v/2-R$ at positive cell
starts, $p_0=0$. Use $z=qm+\text{constant}$ with integer
constant and $y=[-3^{-c}m]_{2^K}$, brackets denoting least
nonnegative residue. We can lift zero to $2^K$. On $z$ use
the active cell and ordinary cells of L14124 §3 through $t_0$.
On $y$ use ordinary cells inside $[\eta K,(1-\eta)K]$ for
fixed $0<\eta<1/10$. An ordinary cell at $v$ of length $a'$
reads
$$
        \lfloor3^{p_v}2^{-v}\,\text{input}\rfloor\bmod 2^{a'}.
$$
Use even endpoints. Within each row take disjoint interiors,
joining touching cells into runs. Keep the number fixed,
lengths and positive separations including from zero
proportional to $K$. No separation is required between rows.
Take total ordinary length at most $\xi_0 K/128$ with
$\xi_0=\min(\eta,\tau')$.

We claim the words are independent fair words independent
of the leading bin up to an exponentially small total
variation error. Use the run fractions and partitions of
L14124 §3, including its extra odd multiplier $3^{R+j}$ for
the active word at a prescribed grid input $j$.
As there, prescribe $m$ modulo $2^{a_0}$ in each complete
bin for the length $a_0$ of the initial $z$ run, zero if
absent. Counting gives an exponentially small error for that
word and for the incomplete end bins.

For the remaining runs with starts $v_i$ and lengths $a_i$
put $T_i=v_i+a_i-a_0$. Write $\star$ for the active run.
Choose $\lambda>0$ so $2\lambda K$ is below every positive
within-row separation and distance of a remaining run from
zero, and
$$
 \begin{aligned}
 a_0+\sum_{i\ne\star}(a_i+2\lambda K)&\le \xi_0 K/16,\\
 a_0+\sum_i(a_i+2\lambda K)&\le \rho K/8 .
 \end{aligned}
$$
This is possible by the length budgets. For nonzero integer
index vectors $|h_i|\le 2^{a_i+\lambda K}$ the frequency in
the step $2^{a_0}$ of $m$ is, modulo one,
$$
 F=\sum_z h_i q3^{p_{v_i}}2^{-T_i}
       -\sum_y h_i[3^{p_{v_i}-c}]_{2^{T_i}}2^{-T_i}.
$$
Indeed each $y$ run ends by $K$ and has $p_{v_i}\ge0$.
Use modular inversion for negative exponents inside brackets.

In the spacing arguments below fix the nonzero support on a
subsequence and omit the other coordinates. All rational
coordinates have height $2^{O(K)}$ and denominators supported
on two and three. Clear a common such denominator. The
product over infinity, two and three for independent forms
at each place is unchanged by this scaling. A saving
$2^{-\Omega(K)}$ forces a fixed rational relation on a
further subsequence by the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
In dimension one use the product formula. Within either
list of rational terms
$$
 P_i=h_i q3^{p_{v_i}}2^{-T_i}\quad(z),\qquad
 S_i=-h_i3^{p_{v_i}-c}2^{-T_i}\quad(y)
$$
no fixed relation is possible. The valuations at two lie in
$[-T_i,-v_i+a_0+\lambda K]$, separated by linear margins
by the gaps, also from an integer coordinate on the $z$ row.

### One row

With only $P_i$ terms, put $D=F-m'$ for the nearest integer
$m'$ and $H=\max |P_i|$. As in L14124 §3 include $-m'$
if nonzero. At infinity replace a coordinate attaining $H$
by the sum. Keep coordinate forms elsewhere. The product is
at most
$$
                \frac{|D|}{H}\max(1,|m'|)\prod_i |h_i|.
$$
With the active run present,
$\log H\ge \theta(d-c)-\gamma s-\theta R-a_\star+a_0>0$
eventually by $K,s<d/2$ and the length bound. Thus
$|D|>2^{-\rho K/2}$ eventually, since failure gives the
forbidden saving. Without the active run,
$|D|>2^{-(\rho-\tau'/2)K}$ eventually. Indeed if $m'\ne0$
use $|m'|\ll H$. Otherwise use $v_i\le t_0$ to get
$\log H\ge-(\rho-\tau')K-\theta R-\max a_i+a_0-O(1)$.
The index cost and $\max a_i$ together cost less than
$\tau' K/8$ bits. This proves the required saving on failure.

### A frequency involving the second row

Now some $S_i$ occurs. Write $D$ for the dyadic $F$ less its
nearest integer and
$$
                 Z=D-\sum_i P_i-\sum_i S_i .
$$
Then $D$ is integral at three and $Z$ is integral at two by
the modular inversions. We exclude fixed relations on this
larger list in three steps.

1. No nontrivial fixed integral combination of $S_i$ is integral
   at three along a subsequence. Each $v_3(S_i)\le-\eta K/3$
   by the upper endpoint $(1-\eta)K$ and the index bound.
   Replace one participating coordinate form at three by
   the combination, keeping all other forms coordinate forms
   on this list. Integrality would give product at most
   $3^{-\eta K/3}2^{\eta K/16}$, contradicting the within-row
   test. As $P_i$ are integral at three, this also excludes
   relations among the combined $P_i,S_i$ and gives $Z\ne0$.
2. A fixed integral combination involving an $S_i$ cannot be
   integral at two on a subsequence. Use the participating
   terms and replace one coordinate at two by the combination.
   If the active term participates, replace it. Its valuation
   is at most $-K+\xi_0K/128+a_0+\lambda K$ since $s>K$ and
   the ordinary length bound applies on its left. This saving
   beats the full index cost $\rho K/8$. Otherwise replace a
   participating $S_i$. Its valuation is at most
   $-\eta K+a_0+\lambda K$, beating the ordinary index cost
   $\xi_0 K/16$. Either saving contradicts step 1 and the
   within-row test.
3. In a fixed relation including $Z$ clear denominators.
   Since $Z$ is integral at two, step 2 excludes any direct
   $S_i$ coefficient. Substituting for $Z$ then forces a
   nonzero fixed multiple of $\sum S_i$ to be integral at
   three, contrary to step 1.

Replace the $Z$ coordinate by the sum at both infinity and
three. Keep coordinate forms at two. The product is at most
$$
            |D|\,|D|_3\,|Z|_2\prod_i|h_i|
                     \le |D|\,2^{\rho K/8}.
$$
Step 3 now forces $|D|>2^{-\rho K/2}$ eventually.

### From the frequencies to words

For each retained frequency, geometric summation within a bin
and initial class costs $O(2^{a_0-(\rho-\tau'/4)K}/|D|)$.
There are at most $2^{\xi_0 K/16-a_0}$ indices requiring the
weaker bound, and at most $2^{\rho K/8-a_0}$ in all, for
large $K$. Both sums decay exponentially. Add independent
Fejér noise of degrees $\lfloor2^{a_i+\lambda K}\rfloor-1$
on the run circles as in L14124 §3. The density after
smoothing differs uniformly from one by exponentially little.
The noise tails beyond $2^{-a_i-\lambda K/2}$ and the mass
this close to the $2^{a_i+o(K)}$ boundaries are exponentially
small. Removing the noise and reading cells within runs as
there gives the asserted comparison. For a selected shift
apply this result at each candidate, subtract the known
translation on the active word and restrict by its choice
event. The $y$ words use unchanged $m$. The sum over $O(K)$
candidates still gives exponentially small error.

## 8. Preserving the driver count test

We approximate $H_I$ by a finite sum of bounded functions
each reading a sparse set of the $y$ cells in §7.
The approximation error is in second norm on uniform $m$.
This marginal has uniform $y$ modulo $2^K$ and the same
first $K$ parities as $Y$.

Take $a'=2\lceil\eta K/2\rceil$. Replace the last $a'$
parities by their mean count $a'/2$. Given their count $U$,
the test changes on at most $2|U-a'/2|$ values of the
independent preceding count. Thus by the binomial peak this
costs $O(\sqrt\eta)$ in probability. Divide $[a',K-a']$
into $n$ nearly equal even cells. Their words together
with the initial $a'$-bit word are independent and uniform
under the marginal law by triangularity with odd multipliers.

Use the count comparison of
[[theory/models_computation/tao_power_rate/L14123_mixing_at_a_fixed_reflected_level/_proof|L14123, proof §6]].
Initialize at $j=J_{a'}(y)-a'/2$. Each interior word $W$ of
length $l'$ sends $j$ to
$j+J_{l'}(3^{R+j}W)-l'/2$ on $|j|\le R$ and fixes it otherwise.
Use the word as a binary residue. The final value agrees
with the centered count through $K-a'$ except with probability
$o(1)$ for fixed $\eta,n$. Indeed at each positive boundary
$v$ use $j=J_v(y)-v/2$ and discard $|j|>R/2$ or $V_v>K^4$,
of vanishing probability by the binomial and half moment bounds.
The actual input and the lifted word times $3^{R+j}$, using
the full floor in §7, differ by the integer
$$
         V_v+3^{R+j}\{3^{p_v}2^{-v}y\},
$$
fixed by the read bits. The displacement estimate there costs
$O(\sqrt{(1+R)/l'})=o(1)$ for matching the next count.
This works also with the separate initial length.

Instead start the interior composition at zero. The initial
centered count has mean absolute value $O(\sqrt{a'})$
and is independent of the interior words. The common suffix
estimate of L14123 §6 shows the final output changes with
probability $O(\sqrt\eta)+o(1)$, discarding initial
magnitudes above $R/4$ at negligible cost. Test membership in
$I$ after adding $K/2$ to the output.

Resampling interior word $i<n$ changes its outgoing exponent
by $O(\sqrt{K/n})$ in mean. This follows from the binomial
increments on each word. Both outgoing exponents are within
$R/4$ except on $o(1)$ mass. The common suffix then gives
mean square test change $O((n-i)^{-1/2})+o(1)$. Charge one
at $i=n$. The sum $O(\sqrt n)+o(1)$ equals twice the sum of
squared norms of the orthogonal components of the test on
word subsets, weighted by subset size. Keep components on
at most $n^{3/4}$ words. This gives a projection $P$ with
$$
        \|H_I-P\|_2\ll\eta^{1/4}+n^{-1/8}+o(1).
$$
Each term uses $O(n^{-1/4}K)$ bits and is bounded at fixed
$n$ by its finite conditional expectation expansion. Its
product-law mean uses exactly the marginal law of the words.

### Insertion in the rank comparison

Keep the weight $0\le H_I\le1$ through the local agreements
and clipping estimates of §3. At each selected date mask
its score if $|B_{p'}-p'/2|>K^{2/3}$ without changing the
rank count. Averaging over fresh words costs exponentially
little in $K^{1/3}$ even summed over dates. On scored dates
(4) and the last fresh one keep all shifted grid starts from
the active interval onward above log height
$\beta t+4\rho d-O(K^{2/3})$.
Thus the entrance labels agree through each local comparison.
The terminal floor has slope $2^{-\rho K+O(\sqrt K)}$ in
$m$. Its leading bins meeting a crossing or endpoint have
total mass
$O((2^{-K}+2^{-\rho K+O(\sqrt K)})2^{(\rho-\tau'/4)K})$,
still exponentially small summed over dates.

For fixed fresh word, rank and complete grid history project
the ordinary $z$ interval indicators as in L14124 §4.
The squared norm of any partial product of those projections
is at most $1+o(1)$ by the sparse comparison on $z$ alone
applied to the expanded square, since independent projection
factors have second norm at most one. The bounded factor
$H_I$ does not increase the Cauchy-Schwarz error in successive
replacements. Replace $H_I$ **last**, charging its second norm
error against the product and the bounded active and terminal
test. Apply §7 to the expanded terms. In the ideal product
law $P$ then supplies just its mean, within the displayed
error of $\Pr(\operatorname{Bin}(K,1/2)\in I)$.

Choose grids for a given comparison tolerance, then the
final gap, then $\eta$ small enough for the fixed number
of grid histories. Take both subdivisions sufficiently fine
for the projection errors and the joint length budget,
including the squares of the $z$ products. The active length
did not depend on $\eta$. All vanishing errors take $K$
to infinity at fixed subdivisions first. Thus the ideal
rank test acquires the same scalar for every rank and fresh
word up to arbitrarily small error.

Restore ranks as in §3. The two tail estimates persist since
the weights are bounded by one. Changing $c$ shifts the count
required in L14124 (7), leaving its binomial peak bound intact.
Again the cut weights at a date use the fresh word only through
the count and last bit. In L14124 (8) we now have
$\log H=\delta K+\gamma p'+O(K^{2/3})$ on retained counts
and $A/X\le 2^{-\gamma K+o(K)}$. Thus (4) gives
$H/M_t\to\infty$ uniformly. The density calculation of §3
gives $o(K^{-1/2})$ per date. Sending the rank comparison
error to zero at fixed rank truncation and then removing
that truncation proves the centered estimate for each bin.
Finally send $\omega$ down and $B_0$ up in §6.

For $h_t\le\beta t/\gamma$ choose
$M_t=\lfloor2^{(1+\beta)t/2}\rfloor$. Equation (2) gives
$o(1)$ mass to $D<h_t$ uniformly, since the margin is linear.
Section 4 now transfers the whole history as claimed.
