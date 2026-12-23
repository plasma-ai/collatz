---
name: theory/models_computation/tao_power_rate/L14333_one_inverse_history_at_the_entropy_boundary/_proof
desc: |
  Bound ternary entropy at the critical geometric bias. Encode
  runs of count differences to control successive extensions of
  a binary word. Join to a fair final segment and reuse the
  same trits in shorter blocks on exceptional classes.
tags: []
sources: []
created: 2026-12-23T00:45:08Z
updated: 2026-12-23T00:45:08Z
---

# theory/models_computation/tao_power_rate/L14333_one_inverse_history_at_the_entropy_boundary/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14333_one_inverse_history_at_the_entropy_boundary/_index|L14333]].
We first construct large lists of inverse words for most unit
residues, with a uniformly small exceptional fraction. On those
exceptions use shorter lists on the same trits. The bound on
expected loss obtained this way gives both a single infinite
history and the exact duration counts.

For the lists we use only the equal-count upper bound of L14135
and the central arrival bound of L14147. The transfer from Haar
measure to $\nu_y$ uses L13786. All entropies are in bits.
We write $\mathcal H$ for entropy and $H_2$ for binary entropy.
Throughout, $\tau$ may vary in $[s,\tau_0]$. Put
$$
 \alpha=1/\tau,\qquad \rho=1-\theta\alpha,\qquad
 E(\tau)=g(\tau)-\theta,\qquad H_2(\alpha)=\alpha g(\tau).
$$
The constants can depend on $\tau_0$. Since
$g'(u)=\log(u/(u-1))>0$, $g(1+)=0$ and $g(2)=2$, the root is
unique. We use
$$
 \frac{19}{12}<\theta<\frac85,\qquad
 \frac{13}8<s<\frac53,\qquad (127/128)s>\theta .
$$
The first bounds follow from $2^{19}<3^{12}$ and $3^5<2^8$.
For the second use $13^{13}<3^8 8^8 5^5$ and $5^5>3^6 2^2$.
Thus $0<c_0<\ln(20/19)<1/19$ and $1-\rho\le e^{-c_0}$.
The function $d$ decreases to zero for large arguments. For any
fixed $0<a<b$ we have $d(v)/d(n)\to1$ uniformly on
$n^a\le v\le n^b$, since $\ln\ln v=z+O(1)$ and the derivative
of $z/(\ln z-1/2)$ tends to zero. Extend $d$ by positive values
at small integers.

## 1. The address and the finite cell bound

For an ordered list of gaps, the successive maps
$w\mapsto(2^a w-1)/3$ give
$$
              w_i=2^{h_i}3^{-i}(w-B_i).
$$
On $\mathbb Z_3$ they stay integral through step $n$ exactly
when $w\equiv B_n\bmod3^n$. Indeed $B_n\equiv B_i\bmod3^i$
for each $i\le n$. Call the word admitted in this case. If the
next step is admitted then $w_n$ must be a unit. For a positive
odd integer $x$ use the same formula over the rationals
for $V_i=b_i/3^i$.
With $b_0=x$,
$$
           b_i=2^{a_i}b_{i-1}-3^{i-1}.
$$
All $b_i$ are odd. When $B_n<x$ the sites are positive and
$v_2(3V_i+1)=a_i$ since $3V_i+1=2^{a_i}V_{i-1}$.
Thus forward iteration recovers the whole gap list from $b_n$
at depth $n$, even when a fraction reduces. Conversely any
numerator counted in (2) gives such a list by reversing its
forward gaps, with $B_n-x=-2^{-h_n}b_n$.

By L13786 the density $f$ satisfies
$$
 f(v)=\tfrac13\sum_{a\ge1}f((2^a v-1)/3),\qquad
 f(v)\asymp (1+v)^{-2}\quad(v>0),
$$
with zero extension for $v\le0$. Hence the chain from $y$ is
normalized. The probability of an individual positive prefix is
$3^{-i} f(V_i)/f(y)$. For any ternary cell of depth $i$,
$$
        \nu_y(t_0+3^i\mathbb Z_3)\ll_y (1+i)^2 3^{-i}.           \tag{3}
$$
In fact, in $j\le V_i<j+1$, $j\ge0$ integral, we have
$$
 h_i=\log(3^iV_i/y)+
             \sum_{k=1}^i\log(1+1/(3V_k))
          \ll_y 1+i^2+\log(2+j)
$$
by $V_k\ge3^{-k}$. At fixed duration the cell fixes
$b_i\bmod3^i$, hence at most one numerator in the indicated
interval for $V_i$. This gives at most one word. Sum the duration
bound times $(1+j)^{-2}$ over $j$. The same bound (3) holds for
Haar measure with constant one. We will change measures only
on finite strings, allowing extra independent random choices.

## 2. Entropy through the critical bias

Take independent gaps of probabilities
$\alpha(1-\alpha)^{a-1}$ for $a\ge1$. For a trit law $q$ define
$$
 Y(q)=\left|\sum_{a=0}^2q_a e^{2\pi i a/3}\right|^2 .
$$
Number trits from one, least significant first. Let $F_j$ be
the mean $Y$ for the law of trit $j$ of $B_\infty$ given its
lower trits. Let $I(m,j)$ be the analogous quantity for $B_m$
given also $h_m$, allowing $j>m$. In the first definition the
duration is hidden. We claim uniformly that
$$
 F_j\ll\frac{(\ln\ln j)^2}{\ln j},\qquad
 \mathcal H(B_m\bmod3^m)
       \ge m\theta-O\left(m\frac{(\ln\ln m)^2}{\ln m}\right)     \tag{4}
$$
for large indices.

Revealing the first gap gives $F_{j+1}\le F_j$. More generally,
in the split $B_\infty=B_m+3^m2^{-h_m}B'_\infty$ with independent
tail, reveal $h_m$, the first $m+k-1$ trits of $B_m$ and the
first $k-1$ of $B'_\infty$. These data determine the lower trits
of the sum. Its next trit is a known carry plus the two next
trits, the second multiplied by a unit. They are conditionally
independent. The squared moduli multiply, and the separated data
of the two words are independent. Forgetting information decreases
the mean square by convexity. Hence
$$
                      F_{m+k}\le I(m,m+k)F_k.                  \tag{5}
$$

For $v=Y(q)$ we have $2v=3\sum q_a^2-1$ and
$$
 \theta-\mathcal H(q)\asymp v,\qquad
 \mathcal H(q)\ll(1-v)\ln(e/(1-v)).
$$
The first estimate follows by a quadratic expansion at the uniform
law and compactness elsewhere. For the second, the mass off a
largest atom is at most $1-\sum q_a^2$. Given this mass, dividing
it equally between the two smaller atoms maximizes entropy.
Interpret zero terms by continuity.

The gap word has entropy $mg(\tau)\ge m\theta$ even at the
endpoint. Given $h_m$, the first $3m$ trits of $B_m$ determine
the word whenever $h_m\le3m$. Indeed the odd integer
$M_m=2^{h_m}B_m$ satisfies $M_m<3^{h_m}$ by induction from
$M_1=1$, using $2^a+1\le3^a$. For $m>1$ the valuation of
$M_m-3^{m-1}=2^{a_m}M_{m-1}$ recovers the last gap, and the
total fixes the first. The exceptional tail loses at most
$\mathbb E[h_m\,1_{h_m>3m}]$ bits given the total, exponentially
small by the geometric exponential moment and $\tau\le2$.
Also $\mathcal H(h_m)=O(\log(2m))$ by comparison to a geometric
law of the same mean. Thus
$$
      \mathcal H(B_m\bmod3^{3m}\mid h_m)\ge m\theta-O(\log(2m)).
$$

On the first $m$ digits, even without $h_m$ the entropy deficit
is at least a constant times $mF_m$ by monotonicity. On the
next $2m$ digits the conditional entropy given the preceding
digits and $h_m$ is at most $O(m b_m\ln(e/b_m))$ by concavity,
where
$$
 b_m=\frac1{2m}\sum_{k=1}^{2m}(1-I(m,m+k)).
$$
Combining the two bounds gives
$$
       F_m/\ln(e/F_m)\ll b_m+\ln(2m)/m.                         \tag{6}
$$
Indeed $v\mapsto v\ln(e/v)$ is increasing on $[0,1]$ and
its value at $v=u/\ln(e/u)$ is comparable to $u$ there.

If $F_N>0$, (5) gives for $3m\le N$
$$
 b_m\le\frac1{2m}\sum_{k=1}^{2m}(\ln F_k-\ln F_{m+k}).
$$
Sum over powers of two $m$. Each difference
$\ln F_i-\ln F_{i+1}$ occurs only for $3m>i$, with coefficient
at most $\min(i,m)/(2m)$, so its total coefficient is bounded.
Summing (6) and using monotonicity yields
$$
       (\ln N)F_N/\ln(e/F_N)\ll 1+\ln(1/F_N).
$$
If $F_N\ge1/\ln N$ this gives the first bound in (4).
Smaller values already suffice. Sum the trit deficits, using
the trivial bound through $\sqrt m$, to obtain the second.

For a shortcut word $W$ of length $l$, let $j_i(W)$ count
ones among positions $0,\ldots,i-1$ and put $j=j_l(W)$. Define
$$
 P(W)=\sum_{i<l}2^i W_i3^{j-j_{i+1}(W)},\qquad
 \mathcal B(W)=(j,P(W)\bmod3^j).
$$
If $W$ is read from $X$, then $2^l T^lX=3^jX+P(W)$.
The word corresponds bijectively to $X\bmod2^l$. Changing
input bit $i$ while fixing the lower bits toggles departure
$i$ by the odd multiplier in this formula.

For a product word $W^0$ of bias $\alpha$,
$$
 \mathcal H(W^0\mid\mathcal B(W^0))\le
 l(H_2(\alpha)-\theta\alpha)
          +O\left(l\frac{(\ln\ln l)^2}{\ln l}\right)             \tag{7}
$$
for large $l$, also if its first bit is fixed to one.
Read backwards, extending by fresh independent bits, and stop
after $k=\lfloor\alpha l-l^{2/3}\rfloor$ ones. Their successive
waiting times are geometric. In the fixed-bit case extend after
the last $l-1$ bits, omitting the fixed bit. Except with probability
$\exp(-\Omega(l^{1/3}))$ by the binomial tail these ones fit.
Then $2^{-l}P(W^0)\bmod3^k$ gives $B_k\bmod3^k$ from the label.
The error indicator and the unrecorded trits on failure cost
$O(1)$ bits in expectation. Apply (4) at $k$ to lower bound
the label entropy and subtract it from the word entropy.

## 3. Appending high bits and recording runs

Suppose $0<X<2^u$ is a random integer, $a=J_u(X)$ counts
odd departures before time $u$, $Y=T^u X$, and
$Z=\lfloor X/2^M\rfloor$ is uniform on $0,\ldots,2^{u-M}-1$
for some $M\le u$. Append $l$ bits by replacing $X$ by
$X+2^u A$. We require $A$ uniform on $0,\ldots,2^l-1$
independently of $(Z,a)$. It can depend on the rest of $X$.
The next parity word $W$ starts at $Y+3^a A$. Define
$$
       B=Y\bmod2^l,\qquad K=l-\mathcal H(B\mid Z,a).
$$
Here $B$ denotes an integer of $l$ bits, separate from the
offsets $B_i$.

We couple $W$ to a reference product word $W^0$ of bias $\alpha$.
Conditional on $(Z,a)$, generate the bits of $B$ in order from
low to high by the original conditional probabilities given its
previous bits. At step $i$ let $q$ be that probability of one.
Conditional on the joint past, the new parity bit is the xor of
the current bits of $B$ and $A$ and a known bit. Indeed toggling
either new bit changes the input modulo $2^{i+1}$ by $2^i$.
The past fixes the other contribution.

Write $e_i=j_i(W^0)-j_i(W)$ and $q_*=\min(q,1-q)$. Choose the
conditional parity bias $r$ by the following rule.
$$
 r=\begin{cases}
 \min(\alpha,1/2+q_*) & e_i=0,\\
 3/4 & e_i>0,\quad 2/5\le q\le3/5,\\
 1/2 & e_i>0,\quad q\notin[2/5,3/5].
 \end{cases}
$$
For the current bit of $B$ and $W_i$ use marginals $q,r$ with
joint mass $(q+r-1/2)/2$ at $(1,1)$. The four probabilities
are nonnegative since $|r-1/2|\le q_*$. Their xor is fair,
so the required bit of $A$ is fair given the past. Given $W_i$
draw $W_i^0$ using the monotone coupling of Bernoulli biases
$r,\alpha$, independently of the old bit conditionally on $W_i$
and the past. This gives $W_i^0$ bias $\alpha$ given the past.
When $e_i=0$, $W_i^0\ge W_i$. Otherwise the discrepancy can
drop by at most one. Thus $e_i\ge0$ throughout.

After drawing these bits complete the old sample by its original
conditional law given $(Z,a,B)$. This preserves its entire law.
The appended high bits have the required independence and the
reference word has its product marginal. Separate reference
words need no joint independence.

Call a position good if $2/5\le q\le3/5$. The entropy chain
rule gives
$$
 K=\mathbb E\sum_i(1-H_2(q))\gg\mathbb E\sum_i(q-1/2)^2.
$$
In particular the expected number of bad positions is $O(K)$.
While $e_i>0$ at a good position the conditional drift of $e_i$
is $\alpha-3/4$, bounded away from zero on the negative side.
At a good position with $e_i=0$ the discrepancy stays zero.
Since the drift on bad positions is at most one and $e_l\ge0$,
the expected number of positions with positive prior discrepancy
is $O(K)$.

The extension satisfies
$$
               \mathcal H(W\mid X)\ge lH_2(\alpha)-O(K).        \tag{8}
$$
In the entropy chain rule condition further on all earlier
reference bits. Given the old bits and $(Z,a)$, completing the
old sample reveals nothing further about the choices. Future
old bits are drawn using only the earlier old bits and $(Z,a)$.
Thus the conditional entropy contribution can be evaluated by
first fixing the joint past and then averaging over the current
old bit. At a good position with $e_i=0$ the two conditional
parity probabilities have mean $\alpha$ and differ from it by
$O(|q-1/2|)$ by the joint table. They lie in a fixed compact
subinterval of $(0,1)$. Taylor expansion gives entropy at least
$H_2(\alpha)-O((q-1/2)^2)$ on average there. The other positions
cost $O(K)$ in total.

Mark each run from a departure from zero discrepancy through
the return to zero, including both differing bits. End an
unfinished run at the end of the piece. Count adjacent runs
separately. Outside them the bits and prior counts agree.
Write $U,V$ for the number and total length of runs. The drift
bound gives $\mathbb E V\ll K$. At zero the chance of starting
a run is $(\alpha-1/2-q_*)_+$. We have
$$
             8(\alpha-1/2-q_*)_+\le1-H_2(q),\qquad
             \mathbb E U\le K/8.                              \tag{9}
$$
Indeed $\max_v(H_2(v)-8v)=\log(1+2^{-8})$ by differentiation,
and $8(\alpha-1/2)<12/13<1-\log(1+2^{-8})$.

For $U=m,V=v$ record the run starts and the reference counts
just before those starts. There are at most
$\binom lm\binom{l+m}m$ choices since the counts are ordered.
Encoding the lengths by a composition and both bit strings on
the runs costs at most $3v$ further bits, besides $O(\log(2l))$
for $m,v$. With $u_l=\mathbb E U$, the entropy of the record
is therefore at most
$$
      \frac{2u_l}{\ln2}\ln(l/u_l)+O(K+\log(2l))                 \tag{10}
$$
by the binomial bound and concavity.

Given the record and $\mathcal B(W)$ one recovers
$\mathcal B(W^0)$. Write $j^0=j_l(W^0)=j+e_l$. The record
determines every $e_i$ and the reference counts in the runs.
In the difference
$$
 3^{e_l}P(W)-P(W^0)=
 \sum_{i\ {\rm marked}}2^i3^{j^0-j_{i+1}(W^0)}
                          (3^{e_{i+1}}W_i-W_i^0)
$$
all unmarked terms cancel. Changing the representative of
$P(W)$ by $3^j$ changes the scaled expression by $3^{j^0}$.
Conversely the reference word and record give $W$. By
conditioning, $\mathcal H(W\mid\mathcal B(W))$ is bounded
by the reference cost (7) plus (10).

## 4. Iteration and the endpoint error

Fix a large constant $A$ to be chosen below. Write $d=d(n)$,
$L=\lceil D(n)\rceil$, $r=\lceil AL\rceil$, and set
$$
 N_0=\lfloor\tau(n-r)\rfloor,\quad H=N_0+2r,\quad
 M=\lceil\rho N_0+L\rceil,\qquad B_*=\frac{nz^2}{\ln n}.
$$
For large $n$ we have $M<N_0$ and $H\ge\tau n$ since
$\tau_0<2$. Start with $M$ departure bits of bias $\alpha$
with initial bit one. Use their unique representative
$0<X<2^M$. At each boundary $M\le u<N_0$ use Section 3 with
$$
                 l=\min(N_0-u,\lfloor M-\rho u\rfloor).
$$
Each step keeps the high part $Z$ uniform. Unless it finishes,
the remaining distance $m=N_0-u$ falls to at most
$(1-\rho)m-L+1$. Once $m\le L$ the next step finishes. The
number of steps, including one further cost at $N_0$ for
$l=L$, is at most
$$
           \ln(n/L)/c_0+O(1)=\frac z{\ln z-1/2}+O(1).           \tag{11}
$$

At a boundary let $R$ be the sum of prior deficits $K$.
For $R\le n$ and $1\le l\le M-\rho u$ we claim that the
next deficit is bounded by
$$
 K_{\rm next}=l-\mathcal H(Y\bmod2^l\mid Z,a)
         \le \frac{R}{4\ln2}\ln(n/R)+O(B_*+R).                  \tag{12}
$$
Use the continuous value at zero. The full parity word up to
the boundary has entropy at least $uH_2(\alpha)-O(1+R)$ by
(8), since its previous bits determine the old integer at
each cut. Given $Y$, disclose all piece counts. For a piece
of length $b$ with endpoint $v$ and count $j$, the label
is known because $P\equiv2^b v\bmod3^j$. Decoding its word
recovers its starting site. Thus the missing entropy is at
most the sum of the costs (7), (10) and the disclosures,
decoding backwards. Only the individual marginal comparison
laws enter these upper bounds.

The linear terms of (7) sum to $u(H_2(\alpha)-\theta\alpha)$.
For pieces of length at least $\sqrt n$ their errors sum to
$O(B_*)$. Shorter pieces cost $O(\sqrt n(1+z))$ in total.
The count disclosures and logarithmic overheads cost
$O((1+z)\log n)$. The sum $U_*$ of the expected run counts
is at most $R/8$ by (9). The logarithmic terms in (10) sum
by concavity to at most
$$
 \frac{2U_*}{\ln2}\ln(2n/U_*)
 \le \frac{R}{4\ln2}\ln(n/R)+O(R).
$$
The initial piece needs no record. Subtraction gives
$$
 \mathcal H(Y)\ge\theta\alpha u-
               \frac{R}{4\ln2}\ln(n/R)-O(B_*+R).               \tag{13}
$$

For the cumulative count along the full word,
$$
 \mathbb E\max_{i\le u}|J_i(X)-\alpha i|
                \ll \sqrt n(1+z)+R.
$$
Indeed on each separate product piece the expected centered
maximum is $O(\sqrt n)$ by the square maximal inequality.
Charge at most one additional error per marked position.
The same bound, plus $O(\log n)$, holds for
$\mathbb E\log(1+U')$ where $Y=3^a2^{-u}X+U'$. A one at $i$
contributes $3^{a-J_{i+1}(X)}2^{i-u}$ to $U'$, and
$\theta\alpha<1$.

Given $Z,a$ and $b=\lceil\log(1+U')\rceil$, possible $Y$ lie
in an interval of length at most $2^{M-u+\theta a}+2^b$.
After specifying $Y\bmod2^l$ there are at most
$1+2^{M-u+\theta a-l}+2^{b-l}$ choices. The expected log of
this number is at most $M-\rho u-l+O(B_*+R)$ by the two mean
bounds and $M-\rho u-l\ge0$. Giving $Z,a,b$ costs
$u-M+O(\log n)$ bits since $b=O(n)$ deterministically.
This upper bound on $\mathcal H(Y)$ together with (13)
proves (12).

Since $R\ln(B_*/R)\le B_*/e$ and $\ln(n/B_*)\le z$,
the multiplier on $B_*+R$ in one step is at most $(2/5)z$
eventually, using $1/(4\ln2)<2/5$. Iterating (11) from
$B_*=nz^2 e^{-z}$ gives
$$
 B_*+R\le n\exp\left[
   \big(\ln(2/5)+1/2+o(1)\big)\frac z{\ln z-1/2}\right]
           =o(nd^6).                                         \tag{14}
$$
Indeed $\ln(5/2)-1/2\ge6/7-1/2>6c_0$ by
$\ln v\ge2(v-1)/(v+1)$ for $v\ge1$. The same upper bound
holds for each earlier partial iteration. This justifies
$R\le n$ by induction.

## 5. Joining the final segment at a prescribed count

At $u=N_0$ append $L$ further high bits. This time let
$f_i=n-\lfloor(H-i)/2\rfloor$ and request a one at step $i$
precisely when $J_i<f_{i+1}$. As in Section 3, generate the
old bits by their true conditional probabilities. The appended
bit needed for the requested parity is either the current old
bit or its complement given the past. Couple it to a fair bit
with mismatch probability $|q-1/2|$. This preserves uniformity
of the high part and gives $O(\sqrt{LK})$ expected misses by
Cauchy-Schwarz, where $K$ is the additional cost in (11).

Initially $f_{N_0}=n-r$, so the expected absolute count error is
$O(1+\sqrt n(1+z)+R)$. A successful request holds zero error
at zero. During successive successes a nonzero absolute error
decreases at least once every two steps until it vanishes, as
the target increments alternate. Each miss can increase the
error by at most one. Thus the number of dates of nonzero error
is bounded by a constant times one plus the initial error and
the number of misses. By averaging and (14) there is a
deterministic $N\in[N_0,N_0+L]$ such that after truncating the
input to $N$ bits and calling it $X$ again,
$$
 j=f_N,\qquad
 J_N(X)=j,\qquad T^NX=3^j2^{-N}X+U_N,\qquad U_N\le2^{O(L)}     \tag{15}
$$
with probability $1-o(d^2)$. Indeed the mean error fraction
is $O((B_*+R)/L+\sqrt{K/L})=o(d^2)$. The offset bound follows
by Markov at $L$ on $\log(1+U')$ at $N_0$, then using at most
$L$ further steps. Each multiplies the offset by at most $3/2$
and adds at most $1/2$. Throughout $Z=\lfloor X/2^M\rfloor$
is uniform.

We also need a point probability bound. Write $P_0$ for the
law of the parity prefix through $N_0$ departures and $Q_0$
for the product law of bias $\alpha$. Its expected negative
log likelihood under $Q_0$, averaged using $P_0$, is
$N_0 H_2(\alpha)+O(B_*+R)$ by the mean count estimate.
Subtracting the entropy lower bound before (13) gives
$\mathcal D(P_0\Vert Q_0)=O(B_*+R)$. The expected negative
part of $\log(P_0/Q_0)$ under $P_0$ is bounded by an absolute
constant by $v\ln(1/v)\le1/e$. Discard the prefixes whose
positive part exceeds $L$ or whose count differs from
$\alpha N_0$ by more than $L$. This costs another $o(d^2)$
by (14). Every retained prefix and hence each retained $X$
has probability at most
$$
                     2^{-N_0 H_2(\alpha)+O(L)}.                \tag{16}
$$

Let $D=H-N$ in this section and put $k=\lfloor D/2\rfloor=n-j$.
Thus $2r-L\le D\le2r$. Take independent uniform integers
$0\le u_0<3^j$, $1\le v_0\le2^{D+1}$, independent of the past.
Form
$$
 v=3^j v_0+\left\lfloor\frac{3^jZ+u_0}{2^{N-M}}\right\rfloor,
       \qquad Y'=T^D v .
$$
Condition on $J_D(v)=k$ and $Y'$ odd. We use two features of
this construction.

**Fixed past.** Given the past and $u_0$, the low $D+1$ bits
of $v$ are uniform before conditioning. Thus the condition has
probability $2^{-D-1}\binom Dk\asymp1/\sqrt D$, independent of
both. For a retained past satisfying (15),
$$
 T^N(X+2^N v_0)=v+I,\qquad
 |I|\le1+3^j2^{M-N}+2^{O(L)}\le2^{O(L)}.
$$
Here the floor term approximates $3^j2^{-N}X$, with both
unrounded low parts in $[0,3^j2^{M-N})$. The shift $I$ is
fixed given that past and $u_0$. The last bound follows from
$M=\rho N_0+L+O(1)$ and $j=\alpha N_0+O(L+1)$. Its constant
is independent of $A$.

Put $b=\lfloor D/8\rfloor$. Under the conditioning, any prefix
of $b$ parity bits of $v$ with $e$ ones has density relative
to fair bits
$$
               2^b\binom{D-b}{k-e}\big/\binom Dk=O(1)
$$
by the central binomial bounds. This holds also for the low
$b$ input bits by parity coding. Agreement of $v,v+I$ at $b$
in both site and count depends only on these bits. When counts
agree, adding a common multiple of $2^b$ changes the two sites
equally. Thus L14135 at zero count offset applies on a complete
positive lift of these residues and costs $O(\sqrt{L/D})$ in
failure probability. If $I=0$ agreement is automatic. Agreement
persists, so success gives an odd input $X+2^Nv_0$ with exactly
$n$ odd departures by $H$ and odd endpoint $Y'$.

**Marginal output law.** Before conditioning,
$3^j Z+u_0$ is uniform on the integers in $[0,3^j2^{N-M})$.
Consequently $v$ is uniform on
$[3^j,3^j(2^{D+1}+1))$ in integers. Its residue modulo $3^j$
and its low $D+1$ binary digits are independent. Given the
condition, the $D$-bit word is uniform at count $k$ and fixes
the first $k$ trits of $Y'$ by the affine formula. Given the
word, the next $j$ trits are uniform by the independent residue.

For each unit class modulo $3^k$ take a positive odd lift.
By L14147 with $|D-2k|\le1$, that lift receives at least
$c2^D/(3^k\sqrt k)$ arrivals of count $k$ in time $D$.
They yield distinct words since word and endpoint determine
the start. Dividing by $\binom Dk$, each such class has
probability $\gg3^{-k}$. Thus under the condition each unit
class modulo $3^n$ has probability at least $c'3^{-n}$ with
an absolute $c'>0$.

**Counting.** The discarded conditional mass is
$O(A^{-1/2})+o(1)$ with leading constant independent of $A$.
Choose $A$ fixed and large. Among classes in either nonzero
first trit at most a fraction $1/8$ then lose more than half
of $c'3^{-n}$ for all large $n$. For every other class the
retained successful mass is at least $c'3^{-n}/2$.

By (16) the conditional mass for each retained pair $X,v_0$,
even summing over $u_0$, is at most
$$
         O(\sqrt D)\,2^{-D-N_0 H_2(\alpha)+O(L)} .
$$
Furthermore $Y'=O(3^n)$ since $v\le3^j(2^{D+1}+1)$,
$J_D(v)=k$, and the additive part is at most $(3/2)^D$ with
$D=o(n)$. Each class therefore permits only boundedly many
endpoint values. A full word and endpoint determine the input
and hence the pair. Reading the word backwards gives $n$ positive
waiting times of sum $H$ since the input is odd. They are its
reversed odd gaps, and $Y'\equiv B_n\bmod3^n$. Dividing the mass
by the pair bound and the multiplicity gives at least
$$
                  2^{nE(\tau)-O_A(L)}                          \tag{17}
$$
distinct admitted words in every retained class, since
$N_0H_2(\alpha)+D-n\theta=nE(\tau)+O_A(L)$. Even when (17)
is less than one the retained mass ensures a word exists.

Read one more trit at a chosen unit to test the final inverse
site. If it is divisible by three, increasing the last inverse
gap by two changes that site from $w$ to $4w+1$, now a unit.
The modification remains injective since every original total
was $H$. The new totals are $H$ or $H+2$.

## 6. Handling exceptional classes on the same trits

For each length $n$ construct a random rule on an input ternary
unit $w$. It reads at most the first $n+1$ trits and selects
an admitted word of $n$ gaps ending at a unit. Write $\kappa$
for the conditional probability of the selected word given
$w$, and $h$ for its duration. We will have
$$
 \tau n\le h\le8n,\qquad
 \mathcal L=h-\tau n+\big(nE(\tau)+\log\kappa\big)_+,\qquad
                   \mathbb E\mathcal L\le M_0D(n)               \tag{18}
$$
under Haar probability given either nonzero first trit. The
constant $M_0$ is uniform in $\tau$. In particular
$0\le\mathcal L\le10n$ since $0\le E(\tau)\le2$.

After reading $n+1$ trits, changing the input by $3^{n+1}v$
changes the new unit by $3\cdot2^h v$. Thus under Haar measure
the unread higher trits remain uniform given the data read
and the choices. The first trit of the new unit may be fixed.
When concatenating rules at deterministic block lengths use
fresh random choices. Given the entire input, the word
probabilities multiply because the blocks are readable in
order. The loss of the concatenation is at most the sum of
the losses by subadditivity of the positive part.

For small $n$ choose each gap in $\{3,\ldots,8\}$ to leave a
unit. The six powers of two cover all units modulo nine.
For larger $n$ use strong induction. On the classes retained
in Section 5 take a fixed list as there, with the unit repair,
and choose uniformly from it. Its words have loss at most
$C_A D(n)$ by (17) and the range of $H$. The remaining classes
have conditional probability at most $1/8$ for each first trit.

To bound the loss on these exceptions, first run the shorter
rules on the **original** Haar sample given its first trit.
Use a fixed partition of $n$ into $\asymp\sqrt n$ lengths
comparable to $\sqrt n$. The sum of their conditional means
given the successive revealed data is at most $2M_0 D(n)$
for large $n$ by induction and the ratio estimate for $d$.
The sum of squared bounds on the block losses is $O(n^{3/2})$.
For $M_0\ge1$ the probability that the sum exceeds $3M_0 D(n)$
is at most
$$
                  \exp(-\Omega(\sqrt n\,d(n)^2)).               \tag{19}
$$
Here and below subtract the conditional means to obtain
martingale differences. For a centered difference bounded in
absolute value by $b$, convexity gives conditional exponential
moment at most $\cosh(\lambda b)\le\exp(\lambda^2 b^2/2)$.
Iteration and minimization in $\lambda$ give the stated tail.

Now use this fallback only on the exceptional classes. Branch
selection depends only on the trits, so each conditional word
probability on that event is exactly its fallback probability.
The loss there contributes at most $3M_0 D(n)/8+o(1)$ in
expectation by (19) and the deterministic $10n$ bound. This
argument does not assume fresh trits after conditioning on
failure. The shorter rules together read at most $n+1$ trits
of the input. Choose $M_0$ large enough for the success cost
and all bounded lengths. This proves (18).

## 7. A single history

Begin at $w=x+t$ on the event that it is a unit. Choose a
first gap in six consecutive sufficiently large positive
integers to leave a unit. Use (18) at $\tau=s$ on consecutive
blocks of lengths $1,2,3,\ldots$. Every completed block has
duration at least $s$ times its length. At depth $i$ the
possible shortfall in an unfinished block is $O(1+\sqrt i)$.
Since $(127/128)s>\theta$, choose the first gap so large
that for some fixed $\epsilon>0$
$$
            (127/128)h_i-\theta i\ge C'+\epsilon i
                        \qquad(i\ge1) .                        \tag{20}
$$
We may prescribe $C'$ arbitrarily large. In particular
$\sum_i 3^{i-1}2^{-h_i}\le\sum_i 2^{-C'-\epsilon i}/3<1/2$.
Admissibility gives $B_\infty=w$ in the trits. Section 1
proves the numerator and forward identities. Since
$x/2<x-B_i<x$, the log numerator differs from $h_i+\log x$
by at most one.

At an odd lift $v\equiv w\bmod3^n$ the intermediate inverse
sites $2^{h_i}3^{-i}(v-B_i)$ are odd integers for $i\le n$.
Each exceeds $2^{h_i/128}v$ by (20) and $v-B_i>v/2$.
Between consecutive inverse odd sites one first doubles
$a_i-1$ times, which preserves the strict height bound,
including strictness from the first doubling at $v$.
This proves the integer assertion in (1). If the lift matches
one more trit the next inverse gap is admitted, so the last
integer is a unit.

Under Haar probability through $m$ complete blocks the sum
of conditional mean losses is $O(m^2d(m^2))$ by (18).
Indeed the lengths below $\sqrt m$ cost $O(m)$ altogether
and for the others use the ratio estimate for $d$.
The sum of squared ranges is $O(m^3)$, so the same bound
holds for the realized sum except with probability
$\exp(-\Omega(m\,d(m^2)^2))$ by the argument of (19).
The event uses only the first $2+m(m+1)/2$ trits of the
original address and the independent choices. By (3), the
exceptional probabilities remain summable under $\nu_y$.
Hence almost surely the bound holds eventually. Since
$E(s)=0$, each loss here is exactly the excess over $s$
times the block length. A partial next block adds at most
$8(m+1)$ steps, and $n$ is comparable to $m^2$ there.
This proves the duration bound at every large depth.
Conditioning on the address, almost every auxiliary sequence
of choices works for almost every compatible address. Take
the countable intersection over $x$.

## 8. Every duration above the moving cutoff

Fix $n$ and an integer $h$ in the range of (2). Use (18) with
$\tau=h/n-C_2d(n)$ where the constants $C>C_2$ will be chosen
below. Thus $s\le\tau\le\tau_0$. Choose one initial gap of size
$C_3\sqrt n+O(1)$ leaving a unit. Partition the next $n-3$ gaps
into fixed blocks of lengths comparable to $\sqrt n$. The last
two gaps are reserved. As in (19), for a constant $C_4$
independent of $\tau$, outside probability
$\exp(-\Omega(\sqrt n\,d(n)^2))$ under Haar on units and
the auxiliary choices we have
$$
                    \sum_{\rm blocks}\mathcal L\le C_4 D(n).
                                                                    \tag{21}
$$
Choose $C_2>C_4+1$ and $C>C_2$. These choices are possible
because the rule and the bound are uniform on $[s,\tau_0]$.
The remaining duration $D'$ on (21) is at least
$(C_2-C_4)D(n)-O(\sqrt n)$, hence at least 20 eventually.

At the current unit $w'$ choose $1\le i\le18$ with
$2^i\equiv2^{D'}w'-12\bmod27$. The right side is a unit
and $2$ has order 18 modulo 27 since $2^9\equiv-1$ and
$2^6\not\equiv1$. Use gaps $D'-i,i$. Reduction modulo three
allows the first step, and the resulting two-step value
$(2^{D'}w'-2^i-3)/9$ is a unit. The total is exactly $h$.
For sufficiently large fixed $C_3$ the initial gap ensures
(20) through the whole list since a partial block can lose
only $O(\sqrt n)$ and the two final gaps lose at most $2s$.
In particular $B_n<1/2$.

Except on an address set of at most twice the failure
probability in (21), at least half the conditional mass
satisfies (21). Each such word has probability at most
$$
  2^{-(n-3)E(\tau)+C_4D(n)}
         \le 2^{-nE(h/n)+O(D(n))}.
$$
Indeed all blocks can be read from the completed word, and
$g'$ is bounded on $[s,\tau_0]$. At a fixed $x$ the resulting
numerators are distinct by forward decoding. The exceptional
set can be tested with at most $n+1$ trits. Transfer it by
(3) and sum over $O(n)$ possible $h$ for each $n$. This is
summable, so the lower bound holds almost surely for every
late $n$ and all the indicated $h$ simultaneously.

For the upper bound each formal list of $n$ positive gaps
of sum $h$ fixes one cell of Haar probability $3^{-n}$.
Even dropping positivity of the real inverse sites gives
mean at most
$$
        \binom{h-1}{n-1}3^{-n}\le2^{n(g(h/n)-\theta)}.
$$
For the inequality give the gaps independent geometric law
of mean $h/n$. Every such list has mass $2^{-ng(h/n)}$.
Markov's inequality at $n^6$ times the upper bound, followed
by (3), gives a summable probability after the union over
$h$. The extra $6\log n$ bits are $o(D(n))$. Intersect over
$x$ as in Section 7 to obtain (2). The estimate for $h=sn+u$
follows by differentiation at $s$.
