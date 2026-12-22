---
name: theory/g2_divergence/L14045_entropy_of_scheduled_affine_inputs/_proof
desc: |
  Count records at successive drops in the multiplier.
  Store partial counts in large additions.
tags: []
sources: []
created: 2026-12-17T10:11:10Z
updated: 2026-12-17T10:11:10Z
---

# theory/g2_divergence/L14045_entropy_of_scheduled_affine_inputs/_proof

[[theory/g2_divergence/L14045_entropy_of_scheduled_affine_inputs/_index|..]]

***

## Upper bound

Use binary logarithms and $g=1-(\log 3)/2>1/5$. Take $1\le r=o(m/\log m)$
positive inputs $x_i=\lfloor b_i+v_i t\rfloor$, $|v_i|\le2^m$,
with one uniform $t\in[0,1)$. Fix the dates $n_i$ and schedules
before sampling $t$, with positive paths and at most $q=o(m)$
nonzero corrections in total. Put $n_*=\min_i n_i$ and let $Y$
record the odd count and endpoint at each arm's date.
Cutting at the jumps of the inputs gives at most $1+r(2^m+1)$
records up to null sets. Thus $H(Y)\le m+o(m)$, and we may assume
$q\log r\le2m$.

### Crossings and their probabilities

Fix $0<\epsilon<1/10$, put $b=(m-gn_*)_++\epsilon m$ and divide
the parameter interval into $\lceil2^{b+\epsilon m}\rceil$ equal bins.
Each arm with $|v_i|\le2^{b+\epsilon m}$ has at most two initial
integers per bin. On each remaining arm put
$$
 w=\lceil\log|v_i|\rceil,\quad K=\lceil10/\epsilon\rceil,\quad
 d=\lceil(w-b)/K\rceil,\quad H=\lceil(1+\epsilon/2)d/g\rceil.
$$
Since $\epsilon m<w-b\le\min(gn_*,m)-\epsilon m$, we have
$d\gg_\epsilon m$ and
$$
 KH\le(\min(gn_*,m)-\epsilon m/2)/g+O_\epsilon(1).
$$
For large $m$ this gives $KH\le\min(n_*,5m)$,
$H\le\epsilon m/2$ and $w-jd\ge b-K>H$ for $0\le j\le K$.

Suppress the arm index. Write $e_s=y_s\bmod2$, $J_s=\sum_{h<s}e_h$
and $y_{s+1}=(3^{e_s}y_s+e_s)/2+c_s$ with $y_0=x_i$. Put
$D_s=s-J_s\log3$. Iteration gives
$$
 y_s=2^{-D_s}(x_i+\Gamma_s)+\tfrac13\sum_{h<s}e_h2^{D_h-D_s},
 \qquad \Gamma_s=\sum_{l=1}^s2^l3^{-J_l}c_{l-1}.                 \tag{1}
$$
Let $s_0=0$ and $s_j$ be the first date with $D_{s_j}\ge jd$,
when it exists. The only upward step is one, so
$jd\le D_{s_j}<jd+1$. The last sum in (1), including its factor,
lies in $[0,s_j/3]$ there.

For $j<K$ consider $s_j\le jH$. Group by $s_j$, $J_{s_j}$ and the list of
$J_l$ at all $1\le l\le KH$ with $c_{l-1}\ne0$. This fixes
$\Gamma_{s_j}$. Over the full parameter interval the initial span
is at most $2^w+1$ and each initial integer has probability at most
$2^{1-w}$. By (1) the states at $s_j$ in the group have span
at most $2^{-jd}(2^w+1)+s_j/3=O(2^{w-jd})$. Each such state
allows at most $1+2^{jd+1}s_j/3=O(m2^{jd})$ initial integers.

Any test of the next $H$ bits with probability $p$ under independent
fair bits accepts at most $p2^H$ starting residues modulo $2^H$.
Indeed, on the fixed suffix schedule, equal words of length $H$
multiply the initial difference by an odd integer divided by $2^H$.
Thus each word fixes a residue. Since $H\le w-jd$, at most
$O(p2^{w-jd})$ states in the span can pass. Multiplying the bounds,
$$
 \Pr(\text{group occurs and test passes})\ll mp.                       \tag{2}
$$
This bounds the joint probability even when the list specifies
future counts. The bins play no role in (2).

Let $a_i$ be the length of the list on arm $i$ and
$B_i=a_i\log(32m/a_i)$, interpreted as zero for an empty list.
The list is nondecreasing, so it has at most
$\binom{5m+a_i}{a_i}\le2^{B_i}$ possibilities for large $m$.
Uniformly $B_i=o(m)$ since $a_i\le q=o(m)$.

For the count $A$ in $\ell$ fair bits we use
$\Pr(|A-\ell/2|\ge z)\le 2\exp(-2z^2/\ell)$ for $z\ge0$.
This follows by exponential Markov with
$\mathbb E\exp(v(A-\ell/2))=\cosh(v/2)^\ell\le\exp(\ell v^2/8)$
and $v=\pm4z/\ell$.
If the first phase failing to finish in $H$ steps starts at $s_j$,
then $s_j\le jH$ and $D_{s_j+H}-D_{s_j}<d$. Under fair bits this
increment is $H-A\log3$ with mean $gH\ge(1+\epsilon/2)d$. Its lower tail is
$\exp(-\Omega_\epsilon(m))$. By (2), summing over lists and the
polynomially many choices of arm, phase, date and count leaves
failure probability $\exp(-\Omega_\epsilon(m))$.

### Encoding the counts

At a fixed phase start $s=s_j$ test all $H$ prospective bits.
Take the prescribed correction dates $s<l_1<\cdots<l_f\le s+H$
with $c_{l_k-1}\ne0$ and set $l_0=s$. Write
$$
 \ell_k=l_k-l_{k-1},\quad A_k=J_{l_k}-J_{l_{k-1}},\quad
 U=\sum_{k=1}^f\frac{(A_k-\ell_k/2)^2}{\ell_k}.
$$
Under fair bits each summand $Z$ has $\Pr(Z\ge z)\le2\exp(-2z)$
for $z\ge0$ by the binomial bound, hence $\mathbb E\exp(Z)\le3$.
The gaps of this one test are disjoint, giving
$\mathbb E\exp(U)\le3^{a_i}$. By (2) the probability of
$U>4(B_i+m/r)$ summed over lists at a fixed arm, phase, date
and count is at most
$$
 O(m)\,2^{B_i}3^{a_i}\exp(-4B_i-4m/r)\ll m\exp(-4m/r).
$$
Since $m/(r\log m)\to\infty$, the union over all these tests
costs $\exp(-\Omega_\epsilon(m/r))$. Tests may overlap.

On success retain only the gaps ending by $s_{j+1}$. These form
a prefix of the tested gaps, so their contribution to $U$ is no
larger. A correction at $l=s_{j+1}$ belongs to the phase just
completed. Thus the retained gaps on one arm are disjoint, end at
every correction through $s_K$ exactly once and have total length
at most $KH$. Set $a_i=B_i=0$ on arms handled by the bin alone.
By concavity, monotonicity on $[0,m]$ and $\sum_i a_i\le q$,
$$
 \sum_i B_i\le q\log(32rm/q)=O(m),
$$
using $q\log r\le2m$ and interpreting the expression as zero
when $q=0$. Summing the retained terms of $U$ over the $K$
phases and all arms therefore gives $O_\epsilon(m)$.

Record all crossing dates and counts in $O_\epsilon(r\log m)$ bits.
These fix the retained gaps since the supports are prescribed.
For $q>0$ put $L=m/q\ge1$. Give a count $z$ in a gap of length
$\ell$ weight $2^{-(z-\ell/2)^2/(\ell L)}$. Each retained count
vector has product weight at least $2^{-O_\epsilon(q)}$. The sum
of weights for one gap is $O(\sqrt{\ell L})$ by comparison with
a Gaussian integral. Pad this product bound to $q$ factors with
lengths one. The lengths sum to at most $5rm+q\le6rm$, so the
arithmetic-geometric mean inequality bounds the number of vectors by
$$
 2^{O_\epsilon(q)}(6rmL/q)^{q/2}.
$$
Its logarithm is at most
$\tfrac q2\log r+q\log(m/q)+O_\epsilon(q)=\tfrac q2\log r+o_\epsilon(m)$.
For $q=0$ the vector is empty.

The increments and crossing counts recover $\Gamma_{s_K}$.
In one bin the initial span is at most $1+2^{w-b-\epsilon m}$.
Since $D_{s_K}\ge w-b$, (1) leaves $O(m)$ possible states there.
The fixed continuation determines the observed pair. Including the
arms handled by the bin alone, the remaining cost is
$O_\epsilon(r\log m)=o_\epsilon(m)$. Thus on success the logarithm
of the number of records is at most
$$
 (m-gn_*)_++2\epsilon m+\tfrac q2\log r+o_\epsilon(m).
$$
The success flag costs at most one bit. Failure contributes $o(m)$
by its probability and the initial partition bound. Letting
$\epsilon$ decrease gives
$$
 H(Y)\le\min\{m,(m-gn_*)_++\tfrac q2\log r\}+o(m).
$$
The same upper bound holds for collision entropy by Jensen's inequality.

## Matching lower bound

Use binary logs. Put $U=2^m$, $\theta=\log 3$, $g=1-\theta/2$,
$n_*=\min_i n_i$ and $R=(m-gn_*)_+$. For any prescribed nonnegative
dates $n_i$, $1\le r=o(m/\log m)$ and total budget $q=o(m)$,
we construct joint records with
$$
 H(Y)\ge \min\{m,R+\tfrac q2\log r\}-o(m).
$$
All inputs $\lfloor b_i+v_it\rfloor$ and all states are positive.
We use slopes in $[U/2,U]$ and at most $q$ positive insertions at
steps $o(m)$. The coefficients and schedules are fixed before
sampling $t$ uniformly in $[0,1)$.

### Information from the earliest date

Choose one coordinate of date $n_*$. First follow its ordinary orbit
from $x=\lfloor b+vt\rfloor$. Write $J_s$ for its odd departure count
before $s$ and $D_s=s-\theta J_s$. Iteration gives
$$
 2^{D_s}T^s x=x+\tfrac13\sum_{i<s,\ T^i x\ {\rm odd}}2^{D_i}.
$$
Fix $0<\epsilon<1/10$. For each $b,v$ in the construction we
can discard a set of parameters of measure $o(1)$ uniformly in
$b,v$. Any two remaining good parameters with the same ordinary pair
$(J_{n_*},T^{n_*}x)$ satisfy
$$
 |t-t'|\le 2^{-R+2\epsilon m+O_\epsilon(\log m)} .
$$
When $gn_*>(1-2\epsilon)m$ take all parameters as good.

Otherwise set
$$
 K=\lceil10/\epsilon\rceil,\qquad
 d=\lceil(gn_*+\epsilon m)/K\rceil,\qquad
 H_-=\lfloor(1-\epsilon/2)d/g\rfloor .
$$
Then $d\gg_\epsilon m$, $m-Kd\ge\epsilon m-K$ and
$KH_- - n_*\ge\epsilon m/(2g)-K$. Since $g>1/5$, for large $m$
we have $H_-<\epsilon m/2$.

If $D$ reaches $Kd$ by $n_*$, some two successive first crossings
of the levels $0,d,\ldots,Kd$ are at most $H_-$ steps apart.
At the first crossing $s$ of $jd$, $0\le j<K$, we have
$jd\le D_s<jd+1$ because upward steps have size one. The crossing
of zero is at time zero. Freeze $s\le n_*<5m$ and $J_s$. At this
maximum $0\le T^s x-2^{-D_s}x\le s/3$. Thus the possible states lie
in an interval of length $O(2^{m-jd})$ and each has $O(m2^{jd})$
possible starts.

The next $h$ parities permute residues modulo $2^h$. Indeed a
difference $2^k$ times an odd integer preserves the first $k$ bits
and flips the next, since each shared step halves the difference
after multiplication by an odd number. For $1\le h\le H_-<m-jd$,
a test of fair probability $p$ on these bits therefore accepts at
most $O(p2^{m-jd})$ integers in the interval, by covering it with
complete periods. Each start has mass at most $2/U$, so the
unconditional probability of this group and test together is $O(mp)$.

The next crossing in $h$ steps requires a gain in $D$ of at least
$d-1$. The fair mean gain is $gh\le(1-\epsilon/2)d$. For a fair
binomial count the probability is at most
$\exp(-2(\epsilon d/2-1)^2/(\theta^2 h))$ for large $m$.
Summing over $j,s,J_s,h$ leaves exponentially small mass.
On the remaining set $\max_{s\le n_*}D_s\le gn_*+\epsilon m+K$.
Equal ordinary pairs fix the left side of the iteration identity
at $n_*$. The two starts thus differ by at most
$(n_*/3)2^{gn_*+\epsilon m+K}$. Allowing one for flooring and
dividing by $v\ge U/2$ proves the distance bound.

### Recording counts on all coordinates

Distribute $q$ blocks of length $r$ as evenly as possible over
the $r$ coordinates. Within each coordinate take consecutive
blocks starting at zero. Put $b'=r\lceil q/r\rceil\le q+r=o(m)$
and $Q=2^{b'}$. For the existence argument draw all origins and
slopes independently, uniformly on $[1,1+Q)$ and $[U/2,U]$
respectively.

On a coordinate with date $B=n_i$, choose an integer base $A$
larger than $3^B$ and all $T^B x$ for $1\le x\le U+Q+1$.
For every assigned block end $h_j=jr<B$, $j\ge1$, set
$c_{h_j-1}=2^{B-h_j}A^j$. Use zero elsewhere. At each time $s<B$
the difference from the ordinary state is divisible by $2^{B-s}$,
by induction. Thus all $B$ departure bits agree and the terminal
state is
$$
 T^B x+\sum_{h_j<B}A^j3^{J_B-J_{h_j}} .
$$
Its base $A$ digits and the recorded $J_B$ give the ordinary pair
and all counts at the inserted dates. For $h_j\ge B$ use
$J_{h_j}=J_B+J_{h_j-B}(T^B x)$. Hence even at $B=0$ the record
determines every assigned block count. The earliest coordinate
can carry blocks as well.

Fix $t,t'$ with $U|t-t'|\ge2Q$. On each coordinate
$(b_i+v_it)\bmod Q$ is uniform independently of $v_i$.
The increment $v_i(t'-t)$ is uniform on an interval of length
at least $Q$, so its density modulo $Q$ is at most $2/Q$.
The pair of floored residues has mass at most $2/Q^2$ at each
pair. Under independent uniform residues the two words of length
$b'$ are independent fair words. Their counts agree on a given
block with probability
$$
 w_r=4^{-r}\binom{2r}{r}\le(2r+1)^{-1/2},
$$
by summing squared binomial probabilities and using
$w_j/w_{j-1}=(2j-1)/(2j)$. Disjoint blocks are independent
under this comparison law. Paying the factor two once per active
coordinate gives probability at most $2^{\min(r,q)}w_r^q$ for
all block counts to agree. This includes $q=0$.

Take independent uniform $t,t'$. A collision of two good parameters
requires the distance bound above, uniformly over the coefficients.
At each fixed pair within that distance we drop the goodness
condition before bounding block agreement. Pairs with $U|t-t'|<2Q$ have
measure at most $4Q/U$. Thus the expected mass of collisions with
both parameters good is at most
$$
 2^{-m+o(m)}+
 2^{-R+2\epsilon m-(q/2)\log r+o_\epsilon(m)} .
$$
Choose deterministic coefficients giving at most this mass.
Conditioning on goodness divides it by the square of the good
probability, which tends to one. Entropy dominates the negative
log of collision probability by Jensen's inequality. Conditioning
on the goodness indicator shows that $H(Y)$ is at least the good
probability times the conditional entropy there. Letting $\epsilon$
decrease proves the claimed lower bound.

If $\liminf n_*/m\ge1/g$, then $R=o(m)$ and for each fixed
$\epsilon$ all parameters are good eventually. The collision
estimate therefore gives the same lower bound for
$H_2(Y)=-\log\sum_y\Pr(Y=y)^2$ itself. The upper bound
follows from $H_2(Y)\le H(Y)$.

## An early obstruction for collision entropy

Take $r=1$ and $n=\lfloor m/2\rfloor$. For every allowed input
and fixed schedule with $q=o(m)$,
$$
 H_2(Y)\le m-\lambda n+o(m),\qquad
 \lambda=2\log(1+1/\sqrt3)-1>g .
$$
Indeed $g<\lambda<1$ follows from
$2\cdot3^{-1/4}<1+1/\sqrt3<2$. If $|v|<2^n$, there are at most
$2^n+1$ starts, which suffices. Otherwise each starting residue
modulo $2^n$ has mass at least $2^{-n-1}$ by counting whole periods.
Fixed corrections cancel in the difference argument for the parity
bijection, so $\Pr(J_n=j)\ge 2^{-n-1}\binom nj$.

For the corrected path put $D_i=i-\theta J_i$. The identity becomes
$$
 2^{D_n}y_n=x+\sum_{i<n}2^{D_{i+1}}c_i+
                  \tfrac13\sum_{i<n,\ y_i\ {\rm odd}}2^{D_i}.
$$
The nondecreasing list of $J_{i+1}$ at nonzero corrections fixes
the middle sum and has at most $\binom{n+q}{q}=2^{o(m)}$ choices.
The last sum lies between zero and $2^n$ since $D_i\le i$.
The input span is at most $U+1$. For fixed $j$ and list this
leaves $O(2^{m-n}3^j)$ integer endpoints. Applying Cauchy to their
masses after taking the union over lists gives
$$
 \sum_y\Pr(Y=y)^2
 \ge 2^{-m-n-o(m)}\sum_{j=0}^n\binom nj^2 3^{-j}
 \ge \frac{2^{-m-n-o(m)}}{n+1}(1+1/\sqrt3)^{2n}.
$$
The last step applies Cauchy to the binomial expansion. This
proves the bound and gives a linear gap below the maximal
Shannon entropy at this date.
