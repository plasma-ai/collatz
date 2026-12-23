---
name: theory/models_computation/tao_power_rate/L14378_simple_primes_on_both_neighboring_paths/_proof
desc: |
  Count simple factors in affine progressions and remove
  small primes on every prefix before selecting pairs.
  Compare ordered records across residues and use two
  opposite orders of the same neighboring tracks.
tags: []
sources: []
created: 2026-12-23T00:44:13Z
updated: 2026-12-23T00:44:13Z
---

# theory/models_computation/tao_power_rate/L14378_simple_primes_on_both_neighboring_paths/_proof

***

In [[theory/models_computation/tao_power_rate/L14378_simple_primes_on_both_neighboring_paths/_index|L14378]]
first prove the prime assertion for an arbitrary set of pairs
of the required size. The one-head version then follows from
L14055. For the ordered version, extend the residue comparison
of L13875 and use the squared difference of two marks at a
common real argument. All logs are binary except $\ln$.
Put $\sigma=1/128$ and $\lambda=1/\gamma$. Thus
$4<\lambda<5$ by $2^3<3^2$ and $3^5<2^8$.

## 1. Time and count at the tilted minimum

Write $\tau(x)$ for the date of $P(x)$. For any fixed small
$\epsilon>0$ there is $C$ such that, apart from $O_\epsilon(X/d^6)$
starts in the octave,
$$
 |\tau(x)-\lambda d|\le\epsilon d,\quad
 |J_{\tau(x)}(x)-\lambda d/2|\le\epsilon d,\quad
 P(x)\le d^C .                                                   \tag{5}
$$
In particular both times on a retained pair exceed $4d$ and
only polynomially many records arise. We justify the small
exception since the pairs may already have small density.

Call a date a strict record if its tilted value is strictly
below all earlier values. A uniform start in the octave has
probability $O(1/y)$ of an odd strict record at $y$. Indeed
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (2)]]
bounds the reciprocal sum on odd strict arrivals in each octave
by $O(1/y)$ after subtracting the two endpoints. If the lower
endpoint is below $y$, use the upper bound alone since no
arrival starts below $y$. Passing to counts and summing over
the initial halvings gives $O(X/y)$ starts. If $3\mid y$ only
initial halvings are possible, giving the same bound.

In $[2^k,2^{k+1})$ call $y$ bad if for a fixed small $\nu>0$
some $|J_i(y)-i/2|>\nu k$ at $i\le k$ or there is no odd site
at dates $\lfloor9k/10\rfloor,\ldots,k-1$. The parity words
of length $k$ occur once each in this interval. Indeed the
two lifts of an $i$-bit class differ after $i$ steps by
$3^{J_i}$, which toggles the next bit. Binomial tails summed
over prefixes leave $O(2^k e^{-c_\nu k})$ bad sites. Summing
the strict record bound over bad odd sites at or above $d^C$ costs
$O(X/d^6)$ starts for $C$ sufficiently large. Also discard
initial halving runs longer than $C\log d$ at this cost.

At a remaining odd strict record $y\ge d^C$ take the earliest
tilted minimum relative to $y$ through $l=\lfloor9k/10\rfloor$.
For $i\le k$,
$$
 \log(T^iy/y)=-i+\theta J_i(y)+O(1),
$$
since the additive terms in the log formula are
$\log(1+1/(3T^r y))$ at odd departures and $T^r y\ge2^{k-r}$.
The tilted log change at $l$ is at most
$-(\gamma-\sigma)l+\theta\nu k+O(1)<-3k/20$ for small fixed
$\nu$ and large $k$. One step loses at most one bit. The
minimum is therefore at least $3k/20$ dates away. If its
site is even it must be at $l$, since halving decreases
the tilt. Continue then to the next odd site, reached before
$k$ by the second test. The chosen site is a strict record
relative to the original start. Its duration $r$ from $y$
satisfies
$$
   3k/20\le r\le k,\qquad J_r(y)=r/2+O(\nu r),\qquad
   \log(y/T^r y)=\gamma r+O(\nu r).
$$
Here $k$ grows at least as a constant times $\log d$, absorbing
the bounded log correction.

Iterate until the first chosen site below $d^C$. The log
height decreases by at least a fixed multiple of duration.
Thus the durations sum to $O(d)$ and the log losses telescope
to $d+O_C(\log d)$ after the initial halvings. The earliest
global minimum cannot precede this last strict record. Since
all sites are positive, it follows within $128C\log d$ more
steps and its site is at most $d^C$. Choose $\nu$ sufficiently
small in terms of $\epsilon$ to get (5).

## 2. Simple factors in one progression

For integers $b(x)=A-3^j x$, $j\ge0$, $3\nmid A$, write $q(b)$
for the product of the primes dividing $b>0$ exactly once.
In any interval of $U$ consecutive integers, the count with
$0<b(x)\le Z$ and $q(b(x))\le Q$, for $Z,Q\ge1$, is
$$
                  \ll Z^{1/5}Q^{4/5}+\sqrt{UQ}.                 \tag{6}
$$
Write $b=q a_2^2 a_3^3$, $q=q(b)$, using that every exponent
at least two is a sum of twos and threes. One variable is
at most $(Z/q)^{1/5}$. Fix this smaller variable $c$ and
let the other, $w$, have exponent $r=2$ or $3$. With
$M=3^j$ the condition on $w^r\bmod M$ specifies at most
three classes of $w$. For $j>0$ all factors are units.
A square root lifts uniquely from each sign modulo three.
Two cube roots agree modulo three and the quotient of their
difference of cubes by their difference has valuation one
at three, as substitution of $w+3s$ for one root shows.
They therefore agree modulo $3^{j-1}$. For $M=1$ there is
only one class.

The interval for $b$ has length at most $MU$. Concavity of
the positive $r$th root bounds the interval length for $w$
by $(MU/(qc^{5-r}))^{1/r}$. After division by $M$ and
rounding, the count is $O(1+(U/(qc^{5-r}))^{1/r})$.
Each $w$ fixes $x$. Summing the ones over $c,q$ costs
$O(Z^{1/5}Q^{4/5})$. The square-root terms cost
$O(\sqrt{UQ})$ since $\sum c^{-3/2}<\infty$. The cube-root
terms cost $O(U^{1/3}Z^{1/15}Q^{3/5})$ by summing $c^{-2/3}$
through $(Z/q)^{1/5}$. This is bounded by the sum in (6),
being the weighted geometric mean with weights $1/3,2/3$.

Given $\xi$ in (2), take $\xi<\xi'<(5-\lambda)/4$ and
$\epsilon>0$ so small that $\lambda+2\epsilon+4\xi'<5$
and $\lambda-\epsilon>4$. On a record $(z,t,j)$ in (5)
we have $j>0$ and $B=2^tz-3^j x>0$ by the positive odd
summand. After an odd departure every later site is prime
to three, so $3\nmid z$. Apply (6) with
$U=X$, $Z=X^{\lambda+2\epsilon}$ and $Q=X^{\xi'}$.
The upper bound for $B$ follows from (5). Both terms in
(6) save a fixed power of $X$, even after summing over
$O(d^{C+2})$ records. Apart from $O(X/d^6)$ starts we may
therefore use (5) and $\log q(B)>\xi' d$ together. Call
such starts good.

## 3. Small primes on the two paths

Use a full uniform octave for $x$. Write
$b=\lfloor\omega d\rfloor$ for a small fixed $\omega>0$.
A necessary condition for $T^d x\ne T^d(x+1)$ is that the
two affine functions in the unread quotient at $b$ still
differ. Denote this prefix event by $E$. Its probability is
$O(1/\sqrt b)$ by
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744 (b1)]].
Indeed a meeting with equal counts identifies both intercepts
and slopes. All low $b$ bits are fair on the octave.

Fix any one prefix $x=2^b u+r$. The free quotient $u$ takes
$D=2^{d-b}$ consecutive positive values. For either
$\ell=0,1$, the state at $b$ from $x+\ell$ is $3^i u+c'$
with $0\le i\le b$, even if $r+\ell=2^b$. After another
$\lfloor d/4\rfloor$ steps observe its state and odd count.
Append the earliest tilted minimum from that state and add
back both clocks, including the prefix. This defines a
record on every quotient. It agrees with the true record
for good inputs since their minimum has date above $4d$.

Use [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
with time coefficient $1/8$ and exponent $A>C+10$.
For its modulus exponent $\delta>0$, choose
$0<\omega<1/8$ with $\theta\omega<\delta(1-\omega)/2$.
Then for sufficiently small fixed $\kappa>0$ and any prime
$5\le p\le X^\kappa$ we have $3^b p\le D^\delta$.
For each listed record $(z,t,j)$, divisibility
$$
                   p\mid 2^t z-3^j(2^b u+r+\ell)
$$
specifies exactly one class of $u\bmod p$. The probability
on this prefix of that record and class together is bounded
by
$$
 (1/p+O(1/D))
 \big(\Pr(\text{reconstructed record}=(z,t,j))+O(d^{-A})\big)
$$
when the arm is required to be good. Indeed we may enlarge
to the reconstructed event on the whole class before using
the comparison. The probabilities on the right refer to all
quotients on the prefix. They sum to at most one over the
record list, even though the required class can change with
the record. The total bound is $(1+o(1))/p$ uniformly in the
prefix and $p$.

The sum of $(\log p)/p$ over primes up to $R$ is at most
$2\log R$, by counting first powers in $\lfloor R\rfloor!$.
Primes two and three cost at most $\log 6$ in a product of
simple factors. Thus the expected log loss from deleting
all simple primes through $X^\kappa$ on both good arms,
with the indicator of $E$, is
$$
                      O((1+\kappa d)/\sqrt b).
$$
This estimate precedes any restriction to the proposed
family. The fraction of the whole octave in $E$ losing
more than $(\xi'-\xi)d$ is at most
$O((1+\kappa d)/((\xi'-\xi)d\sqrt b))$. Choose $\kappa$
last, also less than one, to make this smaller than
$\rho a/(2\sqrt d)$ for all large $d$.

## 4. Excluding collisions and extracting the minor

If $x$ and $x+h$ have records $(z,t,j),(w,s,i)$ respectively,
a shared prime divides
$$
             3^i2^tz-3^j2^s w+3^{i+j}h .                        \tag{7}
$$
For $0<|h|\le X^{\kappa/2}$ and good starts this is nonzero,
since otherwise $2^{\min(t,s)}\mid h$ while $t,s>4d$.
It has $O(d)$ bits. Each candidate prime above $X^\kappa$
specifies a single class of $x$ by the first record, hence
at most $X^{1-\kappa}+1$ choices. Summing over shifts,
record pairs and primes removes at most
$$
                d^{O(1)} X^{\kappa/2}(X^{1-\kappa}+1)
                             =o(X/\sqrt d)
$$
starts. A start belongs to at most two neighboring pairs.
Deleting every pair with a bad start or a collision, together
with the loss in section 3, proves (2).

In any such initial set take $\rho=1/2$, then partition the
octave by the left endpoints into intervals of length
$\lfloor X^{\kappa/2}/4\rfloor$, with a possible shorter last
interval. Pigeonhole the interval and both records among the
retained pairs. One choice contains $X^{\kappa/2}/d^{O(1)}$
or more pairs. Keeping one parity for disjointness loses at
most a factor two. All their individual starts are within
distance $X^{\kappa/2}$, so (2) gives a prime for each as in
(1), with any fixed $0<c<\kappa/2$ for large $d$.

For the first assertion take the desired parity from the outset.
By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]]
the limiting mass of $z$ is positive.
[[theory/g2_divergence/L14055_rare_heads_and_neighbor_energies/_index|L14055 (1)]]
applied to the indicator of this head supplies
$\gg_z X/\sqrt d$ pairs of this parity unequal at date $d$.
Dropping an endpoint costs at most one pair. Inequality
at $d$ implies inequality at every earlier common date.
This proves the one-head result.

## 5. Removing an odd residue while keeping the counts

For (3) use the fair low bits of $y$ in the affine pair. After
$t$ steps the states are affine functions of the unread quotient
with slopes powers of three. Call equality of the two functions
fusion and write $g_t$ for the absolute difference of the slope
exponents. Use the fair-bit estimates through (5) of
[[theory/models_computation/tao_power_rate/L13875_ordered_pair_comparison/_proof|the proof of L13875]].
More precisely take
$$
 n=\lfloor\alpha d/2\rfloor,\quad K=\lfloor n/3\rfloor,\quad
 l=\lfloor n/32\rfloor,\quad
 s_j=2^j\lfloor n/(128A^2 2^J)\rfloor\quad(0\le j\le J),
$$
for fixed $A\ge1$ and positive integer $J$. Stop at the first
$t\in[s_0,s_J]$ with $g_t\ge A\sqrt t$, using infinity if none.
The estimates are
$$
 \mathbb E[\sqrt t\,{\bf1}_{t<\infty}]\ll_{D,e}1/A,\qquad
 \limsup_{d\to\infty}\sqrt n\,
 \Pr(t=\infty,\ \text{no fusion by }K)\ll_{A,D,e}1/J,           \tag{8}
$$
with integrand zero off the stopped set. These refer to fair
bits without any imposed residue. Without a stop, fusion by
$K$ kills the test even if the counts differ. The remaining
event uses only $K$ bits. Counting each prefix on the interval
and in one residue class costs $O(m2^K)$ in rounding after
weighting the class by $m$, since $m$ is odd.

On a stopped prefix $w$ write
$y=2^t(mv+i)+w$, $0\le i<m$. Exactly one $i_*$ selects the
required residue. In either coordinate at $t$ the state has
form $3^r(mv+i)+b$, $r\le t+D$, with $r,b$ fixed by the
prefix. Compare $i$ to $i_*$ at the same $v$. The common
slope in $v$ is odd and the distance is $3^r|i-i_*|$.
On complete periods of $2^l$ values of $v$, the translation
bound of L13744 (b1) makes the fraction failing to meet with
equal additional counts in either coordinate within $l$
more steps
$$
 \ll\sqrt{(1+t+D+\log m)/n}\ll\sqrt{t/n}.
$$
For the second bound choose $\eta$ small after $A,J$ so that
$\log m\le s_0$ and take $d$ large. The last constant is
independent of $A,J$. Counts through $t$ already agree between
$i$ and $i_*$ in each coordinate. On success the tests agree
since $t+l<h$.

For each full group the weighted discrepancy is the sum over
$i$ of the differences from $i_*$. Thus its cost per input
is bounded by the average over $i$. Unfinished groups and
periods cost $O(m2^{s_J+l})$ in total, using disjointness
of stopped prefixes, each of length at most $s_J$. Their
individual sizes are $Y2^{-t}+O(1)$ before grouping. By (8)
the total error scaled by $\sqrt d/Y$ has upper limit
$O_{\alpha,D,e}(1/A)+O_{\alpha,A,D,e}(1/J)$, since the
rounding errors vanish for small $\eta$. Take $A$ large,
then $J$ large, then $\eta$ small. This proves (3).

For adjacent inputs use also the bound
$$
           \#\{x\le V:P(x)>R\}\ll V R^{-\beta}                 \tag{9}
$$
for some $\beta>0$ from
[[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_proof|L14115, proof section 1]].
A minimum before $h$ on either coordinate has site at least
$Y2^{-h}$. Its contribution remains exponentially small
even after multiplication by $m$ on decreasing $\eta$.
Otherwise the two states and counts at $h$ recover the true
records by appending the two minimizing suffixes. If the
states agree the recovered heads agree. Thus a test vanishing
at equal heads satisfies (3). Taking every fixed error in
turn gives the assertion when $\log m=o(d)$.

## 6. A lower count for the two heads in either order

For the rest of the proof fix distinct fertile $z,w$. Write
$\pi$ for the limit in L13778 (a) and $\mathcal D=\{y:P(y)=y\}$.
The first minimizing site is the first visit to $\mathcal D$.
Its suffix minimizes at zero and any earlier such visit
would beat or tie the chosen minimum.

For fixed $M\ge\max(z,w)$ mark first entry to
$\mathcal D\cap[1,M]$ at $z$ or at $w$ by $f_z,f_w$ respectively.
Use both indicators zero if the set is missed. They are invariant
under $T$ except on that finite set and agree with the actual
head indicators whenever $P(x)\le M$. Also $f_y(x)=f_y(P(x))$
for $y=z,w$, so by L13778 their densities $p_y$ exist and
$p_y\ge\pi(y)>0$.

Take $Y'$ uniform real on $[0,2^b)$, $H$ a nonnegative integer
of size $O(\sqrt b)$. For an indicator $f$ of the above type
with density $p$, extended by zero at zero, the proposition
“Two marks on one real argument” in
`paper/parts/p02_two_starts/erased_digits.tex` gives
$$
 \tfrac12\mathbb E\big(f(\lfloor3^H Y'\rfloor)-
                          f(\lfloor Y'\rfloor)\big)^2
    =p(1-p)\big(2\Phi(H\sqrt{2\gamma/b})-1\big)+o(1),          \tag{10}
$$
uniformly as real $b\to\infty$, with $\Phi$ the standard normal
distribution function. This is the only additional paper input.
It also applies to $f_z+f_w$, since the marks are disjoint.
By subtracting two initial intervals, (10) holds on $2^b I$
for $I=[1,5/4)$, since the log heights at the two ends differ
by a constant. Add (10) for the two indicators and subtract
it for the sum. The left side counts exactly the probability
of one of each mark in either order, and the right side is
$$
             2p_zp_w\big(2\Phi(H\sqrt{2\gamma/b})-1\big)+o(1).
$$
Take $H=\lfloor\sqrt d\rfloor$ and $d/2<b<2d$. The leading
term is bounded below by a positive constant independent
of $M$. On this interval both marginal distributions of the
heads tend to $\pi$ by subtraction of proportional samples
in L13778. The cost of replacing the marks by the actual heads
is at most $2\pi((M,\infty))+o(1)$. Choose $M$ large first.
For all large $d$ the two actual heads are $z,w$ in some
order with probability at least $c_*>0$ uniformly in $b$.

## 7. Encoding both orders by integer neighbors

Put $Y=(27/96)X$. We prove that $\gg_{z,w} X/\sqrt d$ starts
$q\in[Y,2Y)$ have $(P(q),P(q+1))=(z,w)$ in the required order.
Use $q=27u+16$ and the two rows $u=128v+9$ and $128v+78$.
Seven steps give, respectively,
$$
 (729v+55,729v+56),\qquad (729v+449,729v+448).
$$
Indeed all four paths from the constant terms have three odd
departures, as seen in the following lists.
$$
 \begin{array}{rrrrrrrr}
 259&389&584&292&146&73&110&55\\
 260&130&65&98&49&74&37&56\\
 2122&1061&1592&796&398&199&299&449\\
 2123&3185&4778&2389&3584&1792&896&448
 \end{array}
$$
Adding $27\cdot128v$ preserves these seven bits and adds
$27\cdot3^3 v$ at the end. Restrict $v$ to integers in
$2^{d-13} I$ with $I=[1,5/4)$. Both rows then lie strictly
inside the required interval, since $q/X$ ranges from
$27/64$ to $135/256$ up to $O(1/X)$. In each row read the
two outputs in increasing order as $m,m+1$. The role of the
first input $q$ is reversed between rows.

Use the same low bits of $m$ in both rows. Each prescription
of $s$ bits fixes one class of $v$ modulo $2^s$ in each
row, by oddness of $729$. For each small fixed $\nu>0$,
a disjoint collection of such prefixes of lengths $s\le\nu d$
and total fair probability $\gg_\nu d^{-1/2}$ ends when the
odd count from $m+1$ first leads that from $m$ by $H$.
To see this require $m$ even, giving initial lead one. At
positive lead $i$ the changes of the lead form a fair walk
after deleting holds. As in the positive gap estimates of
L13875, at each visit the conditional mean time through
the next change is $O(1+v_2(i))$. Indeed the pair has form
$3^i V+e,V$ with $V$ of odd slope. Holding for $r$ steps
requires $(3^i-1)V+e\equiv0\bmod2^r$, with probability at
most $\min(1,2^{v_2(3^i-1)-r})$. Factoring differences
of squares gives $v_2(3^i-1)\le 2+v_2(i)$. Whether a change
occurs is determined by the offset parity, and its sign
uses a fresh fair bit.

For completeness choose large fixed $L$ and $R=\lceil H/L\rceil$.
First exit $(0,R)$ upwards from one. Then from each $jR<H$
exit $((j-1)R,\min((j+1)R,H))$ upwards. For large $d$ this
takes at most $L$ stages. The corresponding success probabilities
without a time cap are $1/R$ and at least $1/2$ by fair walk
exit probabilities. In a strip started $i$ above its lower end
the expected number of departing moves from any one level is
at most $2i$, by stopping the walk capped at that level, whose
drift there is $-1/2$. The sum of $1+v_2$ over the strip is
$O(R+\log H)$ by counting multiples of each power of two.
Thus the mean times to either exit are $O(R)$ then $O(R^2)$.
Capping each stage at $C' R^2$ bits for large absolute $C'$
leaves conditional success probabilities at least $1/(2R)$
then $1/4$. Choose $L$ so large that $1+LC'R^2\le\nu d$
eventually. The product, including the first even choice,
proves the desired lower bound. The successful prefixes are
disjoint since each ends at first arrival at $H$.

## 8. Transferring the first minimum

For a successful prefix write $v=2^s a+v_0$ in each row.
The free integers $a$ run over exactly $2^{d-13-s}I$ in both
rows, since the endpoints of that interval are integers.
The states after these $s$ steps, in the order from $m,m+1$,
are
$$
            3^r a+C_1,\qquad 3^{r+H}a+C_2,\qquad r=6+J_s(m).
$$
The common low bits ensure the same $r$ in both rows.
The offsets may differ but have $O(s+1)$ bits, by setting
$a=0$ and using $Ty\le2y$. Use one comparison pair for
both rows,
$$
      Z=3^r a+U,\qquad Z'=3^H Z+V,
$$
where $U,V$ are independent uniform integers in $[0,3^r)$
and $[0,3^H)$, independent of $a$. These are exactly
$\lfloor Y'\rfloor,\lfloor 3^H Y'\rfloor$ for a uniform real
$Y'$ in $2^b I$ with $b=d-13-s+\theta r$. Indeed the choices
of $U$ fill the unit cells and $V$ fills their subdivisions.
For small fixed $\nu$ we have $d/2<b<2d$.

At fixed $U,V$ each of the four comparisons is a translation
of $O(s+1)$ bits, since $H\le s$. The slope in $a$ is odd
and the interval contains complete periods modulo
$2^{\lfloor d/32\rfloor}$. Thus L13744 (b1) gives simultaneous
meetings by $\lfloor d/32\rfloor$ more steps except with
probability $O(\sqrt\nu)+o(1)$, uniformly in the prefix.

A meeting need not preserve a minimum that occurred earlier.
Take $\nu<1/1000$. Before the meetings, all original and
comparison paths stay above $2^{0.95d}$ by halving at worst,
including the initial $7+s$ steps for the originals. For
each comparison input the initial log height is at most
$1.01d$ for large $d$, and at least $d-13-s$. The first
$\lfloor d/2\rfloor$ parities of each separately are fair
by the odd slopes and the remaining free bits. With probability
$1-o(1)$ each has at most $0.26d$ odd departures in that
time. The sites to that date exceed $2^{0.48d}$, so their
additive log corrections sum to $o(1)$. The tilted log at
that date is then bounded above, even including the original
time offset, by
$$
  1.01d-\lfloor d/2\rfloor+0.26\theta d+
       (7+s+\lfloor d/2\rfloor)/128+o(1)<0.94d .
$$
Consequently each earliest minimum lies on the shared suffix.
A constant shift in dates multiplies all its tilted values by
the same factor.

Choose $\nu$ sufficiently small that the total error is
below $c_*/2$ for large $d$. Section 6 now gives probability
at least $c_*/2$ that the two heads are $z,w$ in some order
on the comparison pair and that both rows share these heads
in the order from $m,m+1$. Exactly one row then gives the
required order from $q,q+1$. The number of choices of $a$
giving that success in at least one row is bounded below
by the joint success probability times the interval length,
by averaging over $U,V$. Rows have distinct residues of $u$
and the prefixes are disjoint within a row. Summing over
prefixes gives the claimed $\gg_{z,w} X/\sqrt d$ starts $q$.

## 9. Lifting to the prescribed progression

Apply (3) to the records at $q,q+1$ on $[Y,2Y)$ with
$Y=(27/96)X$, restricting to the ordered heads $z,w$.
They are distinct, as required for the test. The class
$q=27r+1\bmod 27m$ selects $q=27v+1$ with $v=r\bmod m$.
Use $x=96v+3$. The two lists
$$
 \begin{array}{rrrrrr}
 3&5&8&4&2&1\\
 4&2&1&2&1&2
 \end{array}
$$
have two odd departures each. Adding $96v$ to each start
preserves all five bits, adding $27v$ at the end. Thus
$T^5 x=q$ and $T^5(x+1)=q+1$. The two dates and odd counts
increase by $(5,2)$ on each arm, provided neither minimum
occurs before date five. A failure forces a head of size
$\gg X$ and costs $O(X^{1-\beta})$ starts by (9).
Also $x=(96/27)(q-1)+3$ changes the interval endpoints by
bounded amounts. Both errors are negligible even after
multiplying by $m$ for small enough $\eta$. Absorb the
factor $27$ in the admissible modulus by decreasing $\eta$.
Take the error in (3) small compared with the lower bound
of section 8. This gives (4).

For these heads let $A_j$ count all lifted pairs of a given
clock tuple $j$ divided by $X$, and $A_{j,r}$ the corresponding
count in class $r$ divided by $X/m$. The tuple consists of
the two dates and two odd counts. Apply (3) for the class
$1\bmod27$ and for $27r+1\bmod27m$ with arbitrary signs
on the tuples after the common clock additions. Indeed the
two normalized counts on $q$ use respective weights $1$ and
$m$ on those classes, hence both compare with the full
count divided by $27X$. Taking the signs of the differences
yields
$$
          \sum_j |A_{j,r}-A_j|\le\epsilon/\sqrt d,\qquad
          \sum_j A_j\ge c_0/\sqrt d
$$
for any fixed $\epsilon>0$ on further reducing $\eta$.
The first bound is $o(1/\sqrt d)$ when $\log m=o(d)$.

Average the first inequality over $r$. The total $A_j$ on
tuples for which $A_{j,r}<A_j/2$ on more than a fraction
$\rho$ of classes is at most $2\epsilon/(\rho\sqrt d)$.
Choose $2\epsilon/\rho<c_0/2$. There are $O(d^4)$ tuples
since $\tau(u)\le128\log u$ by comparison at date zero.
Thus some remaining tuple has $A_j\gg d^{-9/2}$ and gives
the stated common count. For subexponential moduli let
$\rho$ tend to zero sufficiently slowly in the little-oh
estimate.

Finally use (4) at $m=1$ and discard the exceptions to (5)
on either arm. The remaining earliest minima have dates above
$4d$. Equal states at date $d$ would imply equal minimizing
heads on the common suffix, impossible for $z\ne w$. Hence
the full octave supplies the required set of pairs for
sections 3 and 4. This proves (1) with both heads prescribed.
The extraction does not impose a further class on $v$.
