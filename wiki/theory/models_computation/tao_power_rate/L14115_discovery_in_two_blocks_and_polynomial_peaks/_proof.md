---
name: theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_proof
desc: |
  Count the high targets of each piece relative to its own
  mass. Route stationary weights to low vertices to bound
  the energy error in the converse.
tags: []
sources: []
created: 2026-12-19T11:31:56Z
updated: 2026-12-19T11:31:56Z
---

# theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_proof

[[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_index|..]]

***

Use the notation of the statement. All intervals of labels
and dates are taken on the integers. Write $\log$ for
$\log_2$ and $\ln$ for the natural logarithm. Constants in
estimates may depend on fixed exponents.

## 1. Routes to the first tilted minimum

Set $\sigma=1/128$. Let $\tau(x)$ be the first minimizer
of $2^{\sigma j}T^j x$ over $j\ge0$ and $P(x)=T^{\tau(x)}x$.
By comparison at zero, $\tau(x)\le128\log x$ and $P(x)\le x$.
This path has no repetition since removing a lap would
reduce the final score. Its peak is at most $x^{129}$ by
$Ty\le2y$. Halving decreases the score, so $P(2x)=P(x)$
and $P(x)$ is odd. Comparing on the suffix gives $P(P(x))=P(x)$.

Call $P(z)=z$ a head, fertile when $3\nmid z$. Write $p_z$
for the limiting mass of a fertile head. These masses sum to
one by [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]].
For odd $w$, strict arrivals are odd $v$ with $T^j v=w$
and $T^h v>2^{\sigma(j-h)}w$ for every $h<j$, including
$v=w$ at $j=0$. For a head $w$ these are exactly the odd
inputs with $P(v)=w$.

We use [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1) and (2)]].
Through $X\ge w$ strict arrivals have reciprocal sum
$(b_w\ln(X/w)+O(1))/w$, where $2b_z/z=p_z\asymp1/z$ on
fertile heads. Subtract at the two ends of each octave,
using the upper end alone if the lower is below $w$.
Summing the counts gives $O(X/w)$ arrivals. This remains
true allowing initial halvings by summing at $X/2^l$ over
$l\ge0$. Two consequences of
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814, proof §6]]
are
$$
 \sum_{P(v)=v,\ v>D}1/v\ll D^{-\beta},\qquad
 \sum_{P(v)=v,\ 3\mid v,\ P(Tv)=z}1/v\ll 1/z                    \tag{1}
$$
for some $\beta>0$ and fertile $z$. The first is (11)
there. In the last paragraph there take the exponent
$1+t$ down to one by monotone convergence.

Consequently at most $O(XD^{-\beta})$ inputs through $X$
have $P(x)>D$. We also need, for some $c>0$ uniformly
in $X\ge1$ and $k\ge1$,
$$
 \#\{x\le X:\exists j\in[k,\tau(x)],\ T^j x>X2^{-j/8}\}
                         \ll X e^{-ck}.                         \tag{2}
$$
Fix such a date $j$. Let $i$ minimize $2^{br}T^r x$ for
$0\le r\le j$, taking the first tie, with $b=1/6$ in
this paragraph only. Then $i<j$ since the final score
exceeds $X$. Thus $w=T^i x$ is odd. The odd part of $x$
is a strict arrival at $w$ since $b>\sigma$. Put $h=j-i$.
By the two minima and the growth bound,
$$
        X2^{-j/8-h}<w\le X2^{-bi},\qquad w\ge2^{\sigma h}.
$$
Hence $h>\epsilon j$ for $\epsilon=(b-1/8)/(1+b)>0$.
Take $l=\lfloor\sigma\epsilon j\rfloor$. Then $2^l\le w$
and $T^l w\ge2^{-bl}w$.

The first $l$ parity bits are in bijection with residues
modulo $2^l$. Indeed the two lifts of a residue differ
after those steps by $3^q$, with $q$ odd departures, so
the next bit distinguishes them. Also
$$
 0\le T^l w-2^{-l}3^q w\le(3/2)^l-1
$$
by induction. Thus $3^q\gg2^{(1-b)l}$ since $2^l\le w$.
As $(1-b)/\log 3>1/2$, a fair binomial tail gives a
fraction $O(e^{-c' l})$ of eligible words for some $c'>0$.
On each possible octave $(V/2,V]$ we have $V\ge2^l$, so
there are $O(V e^{-c'l})$ eligible integers there. Each
costs $O(X/V)$ inputs by the strict arrival count.
There are $O(1+j)$ octaves by the bounds on $w$.
Summing over $j\ge k$ proves (2).

## 2. What a small piece pays

Fix $0<a<.001$. Throughout, a piece means one connected
component in the box, with no assumption about later
connections outside it. For each piece $C$ put
$$
 q_C=\pi(C),\qquad
 p_C=\sum_{z\in C,\ z\le J^a,\ z\ {\rm fertile}}p_z .
$$
For a fertile head $z\le J^a$ the mass in the whole box
with this head is
$$
 H^{-1}\left(p_z\ln(2J/z)+O(1/z)\right)\le (1+O(1/H))p_z .
$$
Sum the reciprocal formula at $2J/2^l\ge z$ with weights
$2^{-l}$. A head $v$ divisible by three has only the
inputs $2^l v$, since an odd departure gives a unit
modulo three and all later states remain units.

Choose $0<d<.01$ with $d<\eta(1-d-.001)$ for the
exponent $\eta$ of L13814 (1). Put $k=\lfloor d\log J\rfloor$.
In (2) take $e^{-ck}=O(J^{-\gamma})$ with $\gamma>0$.
We claim uniformly in $C$ that
$$
 q_C\le(1+O(1/H))p_C+
        O(J^{-a\beta}+J^{-\gamma}+J^{2d-1}).                    \tag{3}
$$

Indeed the head tail above $J^a/2$ and the violations
of (2) with bound $2J2^{-j/8}$ cost $O(J^{-a\beta}+J^{-\gamma})$
in stationary mass. Apply the two counts through each
$X=2J/2^l\ge1$ on $(X/2,X]$ and divide by $H$.
Thus later exits through the head are covered. The forward
paths from vertices in one piece all lead to the same
cycle or exit arrow. This follows along every edge.
In particular at most $2^{k+1}$ vertices in the piece
can exit by $k$, by indegree at most two. Each exceeds
$2J/2^k$ since $Tx\le2x$. This gives the last error.
The remaining heads of inputs from $C$ lie in $C$.
Each nonfertile one $v\le J^a/2$ gives a fertile
$z=P(Tv)\le2v$ in $C$ by the peak bound $(2v)^{129}$
and preservation of units. Their total extra weight per
$z$ is $O(1/(Hz))$ by (1) and the halving chains.
This proves (3). In particular the nonfertile term is
relative even when $p_C$ is smaller than $1/H$.

Call a target $i\in[J,2J)$ good if its head is fertile
and at most $J^a$, its route through the head stays in
the box and $T^j i\le2J2^{-j/8}$ for $k\le j\le\tau(i)$.
For these targets put
$$
          u_i=\frac8J\sum_{j<\tau(i)}T^j i\ge8 .
$$
For **every** choice $\mathcal Z$ of fertile heads up to
$J^a$, varying with $J$, we have
$$
 \frac1J\sum_{i\ {\rm good},\ P(i)\in\mathcal Z}u_i^{-2}
     =(b+o(1))\sum_{z\in\mathcal Z}p_z+O(J^{-\gamma}).          \tag{4}
$$

To prove this, fix a subinterval $I\subset[1,2)$ of
positive length. For each word of length $k$ containing
a one and each such head $z$, the number with $i/J\in I$,
that word and that head is
$$
                   (1+o(1))J|I|\,2^{-k}p_z                      \tag{5}
$$
uniformly. Strip $l$ initial zeros. The odd part now has
one prescribed odd residue modulo $2^{k-l}$ and is a
strict arrival at $z$. Apply L13814 (1) at the endpoints
scaled by $J/2^l$. The ratio to $z$ is at least
$J^{1-d-a}$, so the choice of $d$ permits all these bits.
Rounding errors are negligible since $J2^{-k}p_z\gg J^{1-d-a}$.
The all-zero word costs $O(J2^{-k}/z)$ by removing $k$
halvings and applying the unrestricted bound.

For such heads $\tau(i)>k$, since $T^j i\ge J/2^k$
through $k$. Discarding violations of (2) costs the
absolute error in (4). Thereafter no exit occurs past
$k$ on the route and the remaining resistance divided
by $J$ is $O(2^{-k/8})$. Read the word with even and odd
factors $1/2$ and $3/2$. For $j\le k$,
$T^j i/J=(i/J)B_j+O((3/2)^k/J)$. Thus one tests the maximum
of the products through $k$ and uses the sum before $k$.
The total additive error in the sum is $o(1)$.
To see the uniformity, split $[1,2)$ into fixed cells.
Bound the test and reciprocal square on each from above and
below using its endpoints, allowing the stated additive
errors in the test. Apply (5) and sum over words.
The fair truncated maximum and sum tend almost surely
to $M$ and $r/8$. Choose all internal cell boundaries
away from the countable atoms of $2/M$.
The first and last cells cost at most a constant times
their widths in the fair average. The weights are bounded
since $B_0=1$. Let the mesh go to zero to obtain (4).

## 3. From overlap to a peak bound

Write $K$ for the transition matrix. It is reversible for
$\mu_x=1/x$ and hence for $\pi=\mu/H$. Its off-diagonal
row sum is at most $(1+1/2+2)/8$ from the outgoing arrow,
even predecessor and possible odd predecessor. Thus
$2K-I$ is stochastic and $K$ has spectrum in $[0,1]$.
For a target $i$ in piece $C$ let $h(x)$ be its probability
of a hit at a position in $[0,m)$ from $x$ and put $D=\pi h$.
Condition on the states at $m-1,m$. The reversed first
block and the forward second block are then independent
walks from those states. The overlap probability is
$$
          \langle h,Kh\rangle_\pi\ge D^2/q_C,                   \tag{6}
$$
by projecting onto the indicator of $C$.

Here is a return estimate in the unnormalized conductances.
For $z\ne i$ in $C$, take voltage $f$ one at $i$, zero
at $z$, equal to the probability of hitting $i$ before
$z$ elsewhere in $C$, zero outside. Its energy
$$
 \mathcal E(f)=\sum_{x\to Tx}\frac{(f(x)-f(Tx))^2}{8x}
              =\langle f,(I-K)f\rangle_\mu
$$
sums over retained arrows. By harmonicity this equals
$1/i$ times the probability from $i$ of hitting $z$ before
the first positive return to $i$. The same formula holds
with $z,i$ interchanged, by taking $1-f$. A path of total
resistance $R$ from $i$ to $z$ gives $\mathcal E(f)\ge1/R$
by Cauchy on a simple path. Equality holds if the path
consists of bridges, since the voltage is constant on the
attached branches and the drops are proportional to the
resistances. Indeed each interior path vertex has the
same current on its two path edges by harmonicity.

Starting at $i$, the expected number of visits to $i$
before hitting $z$ is at most $R/i$ by geometric returns.
After reaching $z$ each position adds at most $z/i$ by
reversibility. Stop at the first hit of $i$ from stationarity.
The expected number of visits in the block therefore gives
$$
                   m/(Hi)\le D(R+mz)/i .
$$
For a good $i$ use $z=P(i)$ and $R=Ju_i$. Choose
$a<\min(.001,\theta)$, so $mz/J\le HJ^{a-\theta}=o(1)$.
Thus $D\ge(1-o(1))t/u_i$ uniformly.

Take $0<\kappa<\min(a,a\beta,\gamma,1-2d)$.
If $C$ contains $x\le J^\kappa$, remove the initial
halvings, take one odd step and follow the route to
its head. This gives a fertile head at most $2x$
in $C$ since $(2x)^{129}<2J$ for large $J$.
Thus $p_C\gg J^{-\kappa}$, so (3) gives
$q_C\le(1+o(1))p_C$. In (4) use precisely the heads
defining $p_C$. All good targets with these heads are
in $C$. Their contribution by (6) is at least
$(b-o(1))p_C/q_C\ge b-o(1)$, uniformly.

Under condition 3 all $x\le J^\kappa$ must therefore
belong to the piece of one for all sufficiently large $J$.
Every vertex there reaches the ordinary cycle inside
the box. Taking $J=\lceil x^{1/\kappa}\rceil$ enlarged
to a fixed minimum proves condition 1.

## 4. From polynomial peaks to the exact coefficient

Assume condition 1. Fix $0<a<.001$ so small that all
heads through $J^a$ reach one through $J^{1/4}$ for
large $J$. Keep $d,k,\gamma$ from Section 2. For every
target $i$ the corresponding $h$ satisfies
$$
 \mathcal E(h)\le 1/i,\qquad |h(x)-h(Tx)|\le8x/i                \tag{7}
$$
on retained edges. Indeed $(I-K)h$ is nonpositive off
$i$, by allowing one more position, and at most one at
$i$. This proves the energy bound. Sum $\mu(I-K)h$ over
the vertices above any level strictly between two endpoint
values. All crossing currents have the same sign and the
total is at most $1/i$. This gives the second bound.

Use the starts $W$ in the box with fertile head through
$J^a$, no exit through that head and $T^j x\le2J2^{-j/8}$
for $k\le j\le\tau(x)$. Then $\pi(W)=1-o(1)$.
The head tail and late violations cost $O(J^{-a\beta}+
J^{-\gamma})$ as in (3). All nonfertile heads together
cost $O(1/H)$ by their doubling chains and (1).
To exclude exits, on the octave $(X/2,X]$ for $X=2J/2^l$
the first $l$ steps stay inside. Apply (2) at $X$ from
$l+1$ onward. Summing gives $O(1/H)$ stationary cost.

Route $\pi_x$ from each $x\in W$ to its head. Let $F_u$
be total mass traversing the arrow from $u$. Then
$\sum F_u=O(\log J)$ and $F_u\le1$ by simplicity.
For $u>J^{1-d/16}$ all visits are before $k$, since
$2J2^{-k/8}<J^{1-d/16}$ eventually. There are at most
$2^{k+1}$ such sources, each at least $u/2^k$.
Thus $uF_u\ll 2^{2k}$ there. Consequently
$$
             \sum_u 8u F_u^2\ll J^{1-d/16}\log J .
$$
By Cauchy and (7),
$$
 \sum_{x\in W}\pi_x |h(x)-h(P(x))|
 \le \left(\sum_u8uF_u^2\right)^{1/2}\sqrt{\mathcal E(h)}
 \ll J^{-d/32}\sqrt{\log J}.
$$
The route from each such head to one has resistance
$O(J^{1/2})$ by simplicity through first arrival and
the assumed peak. Thus (7) gives uniformly in $i$
$$
                 \pi(W)h(1)\le D+O(J^{-d/40}).                 \tag{8}
$$
In particular the missing mass of $W$ enters only
multiplicatively.

For good targets the first $k$ arrows lead to $y=T^k i$
along bridges. Indeed the ordinary lap is the only cycle,
and these states are at least $J/2^k$. Write
$u'_i=8\sum_{j<k}T^j i/J$. Delete the last bridge and
write $a_i$ for the stationary mass on the side of $i$.
Other starts must visit $y$ to reach $i$, so $h\le h(y)$
there. For a hit from those starts, some visit to $y$
in the block is followed by a hit of $i$ before returning
to $y$. Allow this trial to continue beyond the block.
There are $m\pi_y$ visits to $y$ in expectation and the
success probability is $y/(Ju_i')$ by the bridge formula.
It follows that
$$
            D\le a_i+t/u'_i,\qquad
            \langle h,Kh\rangle_\pi\le a_i+D h(y).
$$
Now $u_i-u'_i=O(2^{-k/8})$ and (7) gives
$|h(y)-h(1)|=O(2^{-k/8}+J^{-1/2})$ using the tail and
the path from the head. Hence by (8), $D\le1$ and
$u_i'\ge8$,
$$
 \langle h,Kh\rangle_\pi
      \le(1+o(1))t^2/u_i^2+O(a_i+J^{-d/40}).                    \tag{9}
$$

To average $a_i$, a fixed start can be on the indicated
side only if its forward path passes the tail of the
deleted bridge. That path uses $O(J^{.98})$ distinct
vertices in the box before exit or first repetition.
Indeed take $l=\lfloor\log(2J)\rfloor$. At most
$2\cdot 2^{l H_2(.6)}$ labels through $2J$ have more
than $.6l$ odd departures in their first $l$ steps,
by parity lifting and the binomial bound, where the
binary entropy $H_2(.6)<.98$. Every other label has
$T^l x\le 2\cdot3^{.6l}+(3/2)^l=O(J^{.96})$.
Along the distinct list these images are distinct except
possibly for the last $l$ labels, which we drop from
this count. Since at most $2^k$ targets can give each
bridge tail, averaging over the start gives
$$
                  J^{-1}\sum_{i\ {\rm good}} a_i\ll J^{-.01}.
$$

Targets with exits by $k$ number at most $2^{k+1}$ per
piece. Their individual overlap probabilities are at most
$q_C$, so their summed cost divided by $J$ is $O(J^{d-1})$.
The remaining bad targets have fraction
$O(J^{-a\beta}+J^{a-1}+J^{-\gamma})$ by Section 1 and
the single representative of each halving chain in
$[J,2J)$. Thus averaging (9) and using (4) for all
fertile heads through $J^a$ gives
$$
 O_J(m)\le (b+o(1))t^2+
       O(J^{-d/40}+J^{-a\beta}+J^{-\gamma}).
$$
Choose **any fixed** $0<2\theta<\min(d/40,a\beta,\gamma)$.
Since $t\sim J^{-\theta}$, the additive error is $o(t^2)$.
Section 3 gives the reverse lower limit from the piece
of one, using its own smaller cutoff exponent $a$.
This proves condition 2. Condition 2 implies condition 3
since $b>0$.
