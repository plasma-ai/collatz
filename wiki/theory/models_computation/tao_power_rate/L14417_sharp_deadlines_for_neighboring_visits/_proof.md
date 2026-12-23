---
name: theory/models_computation/tao_power_rate/L14417_sharp_deadlines_for_neighboring_visits/_proof
desc: |
  Control finite waits only on binary classes where the pair
  has yet to agree. Build two separated finite waits by stopping
  the difference of odd counts. Transfer both waits together
  to progressions and evaluate permanent disagreement.
tags: []
sources: []
created: 2026-12-23T03:06:01Z
updated: 2026-12-23T03:06:01Z
---

# theory/models_computation/tao_power_rate/L14417_sharp_deadlines_for_neighboring_visits/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14417_sharp_deadlines_for_neighboring_visits/_index|L14417]].
Sections 1 and 2 give the uniform upper bound with L13744 and
L13822. Sections 3 to 5 use L14130, L14131 and L14135 to prove
sharpness. Only the progression and coefficient arguments in
Sections 6 and 7 use the finite-place rational Subspace Theorem.

## 1. Expose a short binary prefix

For any positive input $y$, the low $j$ bits determine the first
$j$ departure parities. Adding $2^j v$ preserves these parities
and adds $3^{J_j(y)}v$ to the site at date $j$. More precisely,
$$
 T^j y=3^{J_j(y)}\lfloor y/2^j\rfloor+C,\qquad
                         0\le C<3^{J_j(y)}.                    \tag{4}
$$
Indeed, writing the current site as $3^J u+C$ with departure
parity $e$, we have $0\le3^e C+e<3^{J+e}$. The quotient by
$3^{J+e}$ after the step is $\lfloor u/2\rfloor$. This proves
(4) by induction. On a fixed low class the remainder is constant
by the lift formula.

Let $F_j$ mean failure of $x,x+s$ to agree in both site and odd
count at date $j$. Agreement persists. The event $F_j$ depends
only on $x\bmod 2^j$ since at a count tie the two lifts agree
in slope. By L13744 (b1) on complete periods,
$$
                   \Pr(F_j)\ll b_s/\sqrt{1+j}\qquad(0\le j\le k).
                                                                    \tag{5}
$$
Fix a sufficiently small constant $\eta>0$ and set
$r=\lfloor\eta k\rfloor$. Every site on either path through
$r$ is at least $2^{k-r}$. Off $F_r$ the waits are identical,
including possible misses, and the paths already meet.

For either $y=x,x+s$ let $Z_j(y)=2J_j(y)-j$. Given $x\bmod 2^j$
for $j<k$, its next increment is a fair sign. Indeed the two
possible lifts differ by $2^j$ and the corresponding sites differ
by an odd number. Stop at the first agreement in both site and
count, capped at $r$, and denote the stopped date by $S$.
It is a stopping time for the increasing list of low bits.
Summing the conditional second moment increments gives
$$
 \mathbb E Z_S(y)^2=\mathbb E S
     =\sum_{j<r}\Pr(F_j)\ll b_s\sqrt k.
$$
On $F_r$ we have $S=r$, so for $D\ge1$,
$$
       \Pr(F_r,\ |Z_r(y)|>D\sqrt k)\ll b_s/(D^2\sqrt k).         \tag{6}
$$
This bounds the tail without assuming independence from $F_r$.

## 2. The time remaining on a selected class

For a positive integer $y$ let $p_y$ be the first date minimizing
$2^{j/128}T^j y$ over $j\ge0$, and write $P_y=T^{p_y}y$.
Choose $Y=Y_k\to\infty$ slowly enough that $\log_2 Y\le\sqrt k$
and the following two bounds hold.

- Every finite wait to one from $[1,Y]$ is at most $\sqrt k$.
- For every pair in $[1,Y]$ whose orbits intersect, there is an
  intersection with both dates at most $\sqrt k$.

Each fixed finite cutoff works eventually by taking the maximum
of finitely many finite witnesses. No effective choice is needed.

Discard the cases $2^r\mid y$ for either endpoint at total cost
at most $2^{1-r}$. On a remaining class of $x\bmod 2^r$, take
$i=v_2(y)<r$, $z=y/2^i$, $d=r-i$, $Q=2^{k+2-i}$ and
$B_0=\log_2 Q$. The stripped input $z$ is uniform in one odd
class modulo $2^d$ on an interval of length $Q/4$ inside
$[Q/4,3Q/4]$. Enlargement to $(Q/5,Q)$ within the same class
costs a bounded factor for upper estimates since
$Q/2^d=2^{k+2-r}$. Initial halvings strictly decrease the tilted
score. Thus $p_y=i+p_z$ and $P_y=P_z$.

Choose $\eta$ small enough that $1\le d\le\epsilon_0 B_0$ for
the allowance $\epsilon_0$ in L13822. Apply (1) and (3) there
with no trits, height $Y$ and $u=D\sqrt{B_0}$ for fixed $D\ge1$
and large $k$. We have $\log_2 Y=o(B_0)$ and $u\le B_0$.
Except with conditional probability $O(e^{-cD^2}+Y^{-c})$,
$$
 p_y\ge r,\qquad |Z_{p_y}(y)-Z_r(y)|\ll D\sqrt k,\qquad P_y\le Y .
                                                                    \tag{7}
$$
The centered count difference in (7) equals
$Z_{p_z}(z)-Z_d(z)$ since the same initial halvings occur in
both counts. For the last claim, $z$ enters $[1,Y]$ by $p_z$.
The minimizing site is at most the entry site because its time
factor is at least as large. Each error in (7) is uniform over
the retained classes.
Selection by $F_r$ therefore multiplies the error by at most
$\Pr(F_r)$.

Taking logarithms of the exact product gives
$$
 \begin{aligned}
 \gamma p_y&=\log_2 y-\log_2 P_y+(\theta/2)Z_{p_y}(y)+G_y,\\
 G_y&=\sum_{\substack{0\le j<p_y\\T^j y\ {\rm odd}}}
                \log_2(1+1/(3T^j y))\ll1 .
 \end{aligned}
$$
Indeed $T^j y\ge 2^{(p_y-j)/128}P_y$ for $j<p_y$.
By (5) to (7) and $\log_2 y=k+O(1)$, on $F_r$ both paths have
$|p_y-t|\ll D\sqrt k$ and $P_y\le Y$ outside probability
$$
          O\left(2^{-r}+
                 \frac{b_s}{\sqrt k}
                 (D^{-2}+e^{-cD^2}+Y^{-c})\right).              \tag{8}
$$

When $\tau(y)$ is finite, $p_y\le\tau(y)$ since every later
score exceeds the score at one. Hence $\tau(y)\le p_y+\sqrt k$
on the good event. If the original paths intersect, their two
minimizing sites have intersecting orbits by following the common
tail far enough. The second property of $Y$ now bounds both
witnessing dates from the original starts by
$\max(p_x,p_{x+s})+\sqrt k$. First take $k$ large at fixed $D$
so that the entire time range lies strictly between $h_-$ and
$h_+$, then send $D$ to infinity in (8) after scaling by
$\sqrt k/b_s$. Together with the exact agreement off $F_r$ this
proves the three uniform assertions. In particular it proves
sufficiency in (1).

## 3. Two heights with prescribed arrival parity

We construct the lower bound (2) without assuming a joint limit
law for two finite visits. Let $U$ be uniform real on $[1,2)$
and write $Y_b=\lfloor2^b U\rfloor$. Use the same $U$ at every
height. Give each positive input the label
$$
 f(y)=\begin{cases}
       \tau(y)\bmod2 & \tau(y)<\infty,\\
       \star & \tau(y)=\infty .
       \end{cases}
$$
Then $f(T^u y)=f(y)-u$ modulo two, keeping $\star$ fixed. This
holds even after a hit because $1,2$ form a cycle of length two.

By L14130, the invariant set of visitors has natural density
$p>0$, since one itself is a head for the tilt $2^{j/16}$.
For $4k/5\le b\le6k/5$,
$$
 \begin{aligned}
 \Pr(f(Y_b)\ne\star)&=p+o(1),\\
 \lim_{D\to\infty}\limsup_{k\to\infty}\sup_b
  \Pr(\tau(Y_b)<\infty,\ |\tau(Y_b)-b/\gamma|>D\sqrt k)&=0 .
 \end{aligned}                                                   \tag{9}
$$
The first line follows by subtracting initial segments, allowing
two partially weighted endpoints. For the second, each atom has
mass at most $2^{-b}$. Dominate by a constant times the initial
segment law through $2^{b+1}$ and use L14131 for the fixed target
one. The center changes by $1/\gamma$ and the scale is comparable
to $\sqrt k$. This use of (9) concerns finite waits only.

We first compare the pair of labels at heights $b,b+\theta d$
with the pair at $b',b'+\theta d$ for an integer $d\ge0$ of
order $O(\sqrt k)$. Suppose $b,b'$ lie in the range of (9) and
$|b-b'|\le 3\delta k$, with $\delta$ a sufficiently small fixed
positive number. On the second pair either keep both labels
or flip every finite parity, leaving each miss unchanged.
For either choice the total variation distance between the
two pair laws has upper limit $O(\sqrt\delta)$.
The constant is independent of the fixed bound on $d/\sqrt k$.

To prove this, take $b'\ge b$ and $\Delta=b'-b$. For any fixed
$0<\xi<1$ choose nonnegative integers $u,a$ with $u$ of the
prescribed parity and
$$
 u=\Delta/\gamma+O_\xi(1),\qquad
 0\le a\le u,\qquad a=u/2+O_\xi(1),\qquad
 |\Delta-u+\theta a|<\xi .
$$
Indeed start at the required parity a fixed large distance above
$\Delta/\gamma$ and increment by two. Since $\theta$ is irrational,
a bounded initial segment of this rotation modulo $\theta$ and
every translate form a $\xi$-net. Rounding $(u-\Delta)/\theta$
at a suitable step gives $a$, which lies between zero and $u$.

For $j=0,d$ put $Y=2^{b'+\theta j}U$. Compare
$T^u\lfloor Y\rfloor$ and $\lfloor3^aY/2^u\rfloor$. Writing
$Y=2^u V+w$ with integer $V$ and $0\le w<2^u$ gives the forms
$$
           3^{J}V+C,\qquad 3^a V+C',\qquad J=J_u(\lfloor Y\rfloor).
$$
Here $0\le C<3^J$ and $0\le C'<3^a$ by (4) and rounding.
Discarding the two incomplete blocks costs exponentially little
in $k$. On the complete blocks $w$ is uniform independent of
$V$, so $J$ has the binomial law with parameters $u,1/2$.
With $\delta$ small, $V$ has more than $k/3$ free binary
digits by a linear margin. In particular its low
$m=\lfloor k/3\rfloor$ bits are uniform up to exponentially
small error, as are those of each odd multiple.

Conditional on $w$, remove each offset by L14135 at count
offset zero, costing $O(\sqrt{(1+u)/k})$ in failure probability.
Compare the two pure multiples by factoring out $3^{\min(J,a)}$
and applying L14135 with count offset $|J-a|$ and zero intercept.
This costs $O((1+|J-a|)/\sqrt k)$. Identical arguments incur
no cost. These uses on odd multiples are valid because the
comparison at date $m$ depends only on the low $m$ bits. In the
second comparison the adjusted counts make the slopes equal
at a tie. In both cases equality of sites at the same date
suffices for equality of labels.

Average using $\mathbb E|J-a|\le\sqrt u/2+O_\xi(1)$ and add the
two marginal errors without changing the shared $U$. The pair of
real rescalings now has lower height $b'-u+\theta a$. Replacing
this by $b$ costs $O(\xi)$ by overlap of the intervals of the
lower real sample, the other sample being $3^d$ times that
sample. The $u$ steps made the prescribed parity change.
Taking $k$ large first and then $\xi\downarrow0$ proves the
comparison.

Fix an integer $m_0>8/p$ and a constant $H\ge2$ to be chosen.
Consider the $m_0$ heights
$$
                 k+i\theta\lceil H\sqrt k\rceil,
                         \qquad 0\le i<m_0 .
$$
Let $V_0,V_1$ count the finite labels of either parity and put
$V=V_0+V_1$. For large $k$, $\mathbb E V\ge m_0p/2>4$ by (9).
Thus
$$
 \sum_{\alpha=0,1}\mathbb E[V_\alpha(V_\alpha-1)]
 \ge (\mathbb E V)^2/2-\mathbb E V\ge m_0^2p^2/16 .
$$
Divide by the number of ordered distinct pairs and then split
the parities. Some pair $i<j$ has one common finite parity with
probability at least $p^2/32$. Take
$d=(j-i)\lceil H\sqrt k\rceil$, allowing the pair to depend on
$k$. By the comparison, for $\delta$ sufficiently small and
all sufficiently large $k$,
$$
 \Pr\big(f(Y_b)=f(Y_{b+\theta d})=\alpha\big)\ge p^2/64          \tag{10}
$$
for every $|b-k|\le2\delta k$ and either desired parity $\alpha$.
Indeed the chosen lower height differs from $k$ by $o(k)$.
Choose $D$ large by (9) to impose both wait bounds within
$D\sqrt k$ of their respective centers at total cost at most
$p^2/256$. The choices of small $\delta$ and large $D$ work
before fixing $H$, since all heights stay in the range of (9)
eventually for each fixed $H$.

## 4. Produce the required separation in odd counts

Prescribe the ordering $(e,l)$ of $x,x+1$ and require $l$ odd
and $e$ even initially, an event of probability $1/2$. Starting
with a lead of one after the first step, stop when
$J_s(l)-J_s(e)$ first reaches $d$. Here $s$ denotes the number
of steps, with spacing fixed at one. We claim that with probability
$\gg_{\delta,H,m_0}1/\sqrt k$ this happens before returning to
zero, at a date satisfying
$$
 s\le\delta k,\qquad |W|\le4\sqrt{\delta k},\qquad
                  W=J_s(l)+J_s(e)-s .                          \tag{11}
$$

For this estimate extend the fair low bits indefinitely. Each
next binary lift flips both new parities. Thus whether they
match is known before the next bit is drawn. Use one independent
stream of fair signs to choose the direction of every mismatch,
and another to choose the common parity on every match. This
gives the original fair law since each choice specifies one
of the two lifts. The lead moves as simple symmetric random
walk at mismatches. On a match $W$ changes by one fair sign,
and on a mismatch it stays fixed.

At the start of a visit to a level $i>0$ of the walk, the
current sites $P,Q$ of $l,e$ satisfy $P=3^iQ+c$ for an integer
$c$ determined by the past, by (4) and the common input lift.
The number of matches before moving is $v_2(P-Q)$ since each
match multiplies the difference by $1/2$ or $3/2$. Given
the past, $Q$ has uniform low bits by its odd slope. Thus
the probability of at least $a$ matches is at most
$$
                \min(1,2^{v_2(3^i-1)-a})
$$
by the congruence $(3^i-1)Q+c\equiv0\bmod 2^a$.
Compute this bound before conditioning on future move signs.
It still applies after fixing that stream because the event
of at least $a$ matches reads only fresh match signs. The
decision that a move occurs precedes the choice of direction.
As $v_2(3^i-1)\le 2+v_2(i)$ by factoring successive squares,
the mean number of dates through the move is $O(1+v_2(i))$.

Take $h=\lfloor c_0\delta k/d\rfloor$ with $c_0>0$ an absolute
small constant. For all large $k$ we have $1<h<d$ and
$h\gg\log d$. Require the move stream first to reach $h$ before
zero and then, from each successive multiple $i$ of $h$ below
$d$, to reach $\min(i+h,d)$ before $i-h$. By the linear exit
probabilities the chance is at least
$$
                h^{-1}2^{-\lceil d/h\rceil}\gg_{\delta,H,m_0}
                                  1/\sqrt k .                  \tag{12}
$$
Indeed $d/\sqrt k$ is bounded above and below by positive
constants, and $d/h$ is bounded for these fixed parameters.

For a walk started at $v$ in $(0,L_0)$, the expected visits
to $j$ before exit are
$2\min(v,j)(L_0-\max(v,j))/L_0$. This is the piecewise
linear solution with zero boundary data and value one plus
the mean of its neighbors at $j$. Conditioning on upper exit
multiplies it by $j/v$ by the Markov property. In the first
stage we get $2j(h-j)/h$. In subsequent stages the interval
length is at most $2h$ and success probability at least half.
The conditional visits per level are therefore $O(h)$ in
each stage, unchanged by later successes at fixed starting
levels.

Over the positive levels of one stage the sum of $1+v_2(i)$
is $O(h+\log d)=O(h)$, by counting multiples of powers of two.
Thus the expected number of actual steps given the required
moves is $O(h^2)$ per stage and $O(hd)$ in total. The constants
are absolute for all sufficiently large $k$. Taking $c_0$
small makes the conditional chance of exceeding $\delta k$
at most $1/4$. Independently of the move stream the chance
that any partial sum of the first $\lfloor\delta k\rfloor$
match signs exceeds $4\sqrt{\delta k}$ in absolute value
is at most $1/16$, by the maximal second moment inequality.
This proves (11) using (12) and the initial parity choice.

## 5. Return to the two adjacent integers

Retain only the event of first reaching $d$ before zero with
(11), discarding auxiliary restrictions on the streams. It
is a disjoint union of stopping words, each determined by the
first $s$ low bits alone. On such a word $x$ has a uniform
integer quotient $V$ on $[2^{k-s},2^{k-s+1})$. Put $r'=J_s(e)$
and $b=k-s+\theta r'$. By (4) the two sites are
$$
                    3^{r'}V+C,\qquad 3^{r'+d}V+C'.
$$
The carry from $x+1$ adds at most one copy of its slope,
so both offsets are nonnegative and at most $2\cdot3^s$.

Add an independent uniform fraction $u\in[0,1)$ to $V$ and
take the floors of the two pure multiples of $V+u$. This
gives the joint law of $Y_b,Y_{b+\theta d}$ in (10), since
$|b-k|\le2\delta k$. Conditional on $u$ the changes are fixed
translations of size at most $2\cdot3^s$. L14135 with zero
count offset on $\lfloor k/3\rfloor$ further bits bounds the
chance of failure to agree in either comparison by
$O(\sqrt\delta)+o(1)$. The odd slopes preserve uniform low
bits. No original or substituted trajectory has reached one
before the comparison dates since every input to these further
steps is at least $2^{k-s}$. On successful comparison the
original first times therefore equal the substituted first
times plus $s$, including possible misses.

Take $\delta$ sufficiently small also for this cost to be at
most $p^2/256$ for large $k$. Using parity $\alpha-s$ modulo
two in (10) and the two wait bounds there leaves conditional
probability at least $p^2/128$. The centers after transport are
$$
 \begin{aligned}
 s+b/\gamma &= t+\theta(W-d)/(2\gamma),\\
 s+(b+\theta d)/\gamma &= t+\theta(W+d)/(2\gamma),
 \end{aligned}
$$
since $2r'=s+W-d$. Choose $H$ large enough that
$\theta(H-4)/(2\gamma)>A+D+1$. The bounds on $W$ and
$H\sqrt k\le d\le m_0\lceil H\sqrt k\rceil$ put both
waits in (2) for some fixed $B>A$. Summing over the stopping
words proves (2).

If $(H_k-t)/\sqrt k$ does not tend to positive infinity,
some subsequence has $H_k\le t+A\sqrt k$ for a fixed $A>0$.
Use (2) with $A+1$ at $\lceil t+A\sqrt k\rceil$. Only one
has arrived there although both visits are finite. This
proves necessity in (1).

For these witnesses, summing the logarithmic identity to a
first visit gives
$$
        \tau(y)=\log_2 y+\theta J_{\tau(y)}(y)+O(\log k).
$$
All departures before that visit are distinct, so the positive
correction is bounded by a harmonic sum of length $O(k)$.
From the first visit to date $j$ there are
$\lceil(j-\tau(y))/2\rceil$ further odd departures. Thus for
every $j\ge\tau(l)$ the common arrival parity gives equal sites
and
$$
       J_j(l)-J_j(e)=
       \frac{\gamma}{\theta}(\tau(l)-\tau(e))+O(\log k).
$$
Any earlier equality of sites would preserve its count
difference. Consequently even allowing a fixed multiple of
$\sqrt k$ error in the counts at a common site leaves a mass
$\gg 1/\sqrt k$ of two finite visitors unmatched, by choosing
$A$ sufficiently large for that multiple.

## 6. Compare both waits in a prescribed class

Assume the finite-place rational Subspace Theorem from here on.
Use the prime set and $\epsilon$ of the statement. Denote
probability on the full octave by $\Pr$ and in a prescribed
class by $\Pr_q$, suppressing the residue. For neighbors,
every event $E$ determined by the two first times, including
their possible infinite values, and empty on identical times
satisfies
$$
                 |\Pr_q(E)-\Pr(E)|=o(k^{-1/2}) .                \tag{13}
$$
The error is uniform in the class and event. This is the
progression argument of L14311, proof Section 6, with the
first visits retained instead of just the eventual components.

Take $j=\lfloor\eta k\rfloor$ with $0<\eta<\epsilon/4$.
Since $q$ is odd, the law of $x\bmod2^j$ under $\Pr_q$ is
uniform up to total variation $O(q2^j/X)$ by counting in
each low class. This is exponentially small in $k$. Discard
classes where either count $g_i=J_j(x+i)$, $i=0,1$, differs
from $j/2$ by more than $k^{2/3}$. The fair cost is
$O(\exp(-c k^{1/3}))$ by the binomial tail, since each next
bit flips the corresponding parity. Off $F_j$ the event is
empty as neither path can hit one by $j$. By (5) the remaining
classes have total mass $O_\eta(k^{-1/2})$.

In one such class let $x_0$ be its first member on the
unrestricted octave. Write $x=x_0+2^j v$, $0\le v<M=2^{k-j}$.
The restriction on $x$ selects one class of $v$ modulo $q$.
Set $m=\min(g_0,g_1)$ and $z=3^m v$. At date $j$ both
arguments become
$$
             T^j(x_0+i)+3^{g_i-m}z,\qquad i=0,1 .
$$
They are positive throughout the integer interval $[0,3^m M)$.
Within this interval the two experiments give uniform samples
of $z$ in classes modulo $3^m$ and $q3^m$ respectively.
With $W'=\log_2(3^mM)$ we have
$$
 W'\asymp k,\qquad
 W'-\log_2(q3^m)\ge(\epsilon-\eta)k,\qquad
                         (g_i-m)\theta=O(k^{2/3}) .
$$
Adjoin three to the fixed prime set. Both moduli are at most
$(3^m M)^\beta$ for one fixed $\beta<1$ and both slopes have
logarithm $o(W')$.

Apply the general targets conclusion of L14125 to the two
forms with target set $\{1\}$ and any fixed $0<\xi<1-\beta$.
For example take the common further date
$\lceil\log_2(q3^m)/\gamma+W'\rceil$ in its joint comparison.
The result retains both first visit times even when later
than this date, including absence. Both laws differ by $o(1)$
in total variation from the law with $z$ unrestricted on this
same interval. Restoring $j$ to the finite waits gives the
original times. The uniform error multiplies the surviving
mass $O_\eta(k^{-1/2})$, proving (13).

The events in (1) and (2) are empty on equal waits. Therefore
(13) proves both progression assertions, allowing a reduction
of $c_A$ in (2). In particular the lower bound still holds
along any subsequence with bounded upper margin in (1).

## 7. Evaluate one direction with two deadlines

Apply L14311 with affine parameters $(0,1)$. Its fair limit is
the number $L$ of the statement, positive and finite. Its
component containing one is precisely the set of visitors.
One permanent visitor and one permanent miss imply permanent
failure of equality in site and count. For a fixed ordering
$(e,l)$ the count of $\tau(e)<\infty,\ \tau(l)=\infty$ through
an upper endpoint $Z=X$ or $2X$, with the prescribed restriction
on $x$, is consequently
$$
 \left(2L\sqrt{\gamma/\pi}\,p(1-p)+o(1)\right)
                                 \frac{Z}{q\sqrt{\log_2 Z}} .
$$
Here the probability of permanent failure is multiplied by
the conditional probability of the ordered pair of components
belonging to the visiting component and its complement in the
specified order. The latter tends to $p(1-p)$ by L14311 (3).
Rounding the sample size $Z/q$ costs $O(1)$. Subtract the two
formulas. Changing the interval to $[X,2X-1)$ also costs $O(1)$,
negligible since $X/q\ge X^\epsilon$.

For $b\ge a\ge h_+$, the finite test
$\tau(e)\le a,\ \tau(l)>b$ agrees with the permanent test
unless $D_h\ne D_\infty$ at some integer $h\ge h_+$.
Indeed a false positive gives such a discrepancy at $a$,
and on a false negative the sole visitor has yet to arrive
at $a$. By (1) in the class, a single error set of size
$o(X/(q\sqrt k))$ covers all such deadlines. This proves (3).

Here is a direct check of this last replacement for a fixed
linear margin $b\ge a\ge\lambda k$, $\lambda>1/\gamma$, using
only a single endpoint comparison. Choose
$1/\gamma<\lambda'<\lambda$ and take $\eta$ in Section 6
so small that
$$
           \lambda'-\eta>
                     \big(1+(\theta-1)\eta\big)/\gamma .
$$
Keep all low classes on $F_j$, with no count truncation.
For either arm with count $g$ its site ranges in a class
modulo $q3^g$ in an interval of length
$Y=2^{k-j}3^g$ beginning at $T^j(x_0+i)$, using the
half-open convention. By (4) this interval is contained in
$[1,4Y]$ for large $k$. Its log length $w$ satisfies
$$
 w-\log_2(q3^g)\ge(\epsilon-\eta)k,\qquad
          \lfloor\lambda'k\rfloor-j\ge w/\gamma+c k
$$
for some fixed $c>0$, even at $g=j$ in the second inequality.
L13794 (1) thus removes the class at this further duration
with uniform error $o(1)$ in the endpoint law. A finite visit
after $a$ requires that endpoint to lie in the visiting
component outside $\{1,2\}$, since $a-\lfloor\lambda'k\rfloor$
exceeds one for large $k$. In the unrestricted interval this
has probability $o(1)$ by L14131 on the enclosing initial
segment through $4Y$. Sum over both arms on the selected
classes of total mass $O(k^{-1/2})$. This gives the fixed
linear comparison without a rate for removal of the class.

Finally, if any positive integer misses one, the invariant
set of misses contains a head of L14130. Follow a missed
path past its first odd departure, after which all sites are
prime to three. The first minimizer of $2^{i/16}T^i y$
from there is odd since an even site decreases the score
at the next step. Its own first minimum is at date zero by
minimality on the suffix. It is therefore a missed head of
positive mass. Thus $0<p<1$ on any failure of convergence.
Under convergence $p=1$. Since $L>0$, (3) proves the claimed
equivalence.
