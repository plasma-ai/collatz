---
name: theory/models_computation/tao_power_rate/L14319_leading_bits_at_a_hidden_date/_proof
desc: |
  Stop a fair comparison at a height proportional to the number
  of input bits observed. Bound information on arbitrary subsets
  before dividing by their probabilities. A cover of inverse
  offsets at the first tilted minimum gives the lower bound.
tags: []
sources: []
created: 2026-12-23T00:38:31Z
updated: 2026-12-23T00:40:16Z
---

# theory/models_computation/tao_power_rate/L14319_leading_bits_at_a_hidden_date/_proof

***

We prove [[theory/models_computation/tao_power_rate/L14319_leading_bits_at_a_hidden_date/_index|L14319 (1) through (3)]]
in the notation of the statement. The inputs are the component
law of L13778, the local comparison in L13790 and the unrestricted
inverse cover in L14031. We first retain enough of the path to
use the comparison even for observations of very few leading
bits. All logs are binary except $\ln$.

## 1. The first tilted minimum

Put $\theta=\log 3$, $\gamma=1-\theta/2$ and $\sigma=1/128$.
For $x\ge1$ let $m=m(x)$ be the first date attaining the minimum
of $2^{\sigma i}T^i x$ over $i\ge0$. This quantity tends to
infinity with $i$ and $m\le128\log x$. Write
$$
 P=P(x)=T^m x,\qquad A=A(x)=J_m(x),\qquad
 D=D(x)=\log\frac{2^m P}{3^A x}.
$$
The site $P$ is odd since halving improves the tilted value.
Starting at $P$ scales all the remaining tilted values by
$2^{-\sigma m}$, so $P(P(x))=P(x)$.
For $1\le i\le m$ we have $T^{m-i}x>2^{\sigma i}P$.
Each odd departure from $u$ before $m$ adds
$\log(1+1/(3u))$ to $D$. Let $D_F$ retain only those terms
with $u\le F$. Thus $0\le D\ll1$ and for $F\ge1$,
$$
 0\le D-D_F\ll\sum_{i\ge1}\min(F^{-1},2^{-\sigma i})
                   \ll (1+\log F)/F .                         \tag{4}
$$
The log phase of the input satisfies
$$
            \log x\equiv\log P-\theta A-D\pmod 1.             \tag{5}
$$

By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]],
the density of an invariant set is its mass under a probability
on odd $z$ prime to three with $P(z)=z$, positive at every such
$z$. Each component contains such a point. Indeed after the first
odd departure the path stays prime to three, and taking the
tilted minimum from there gives such a $z$. Components are
invariant, so their densities are positive and sum to one.
Their probabilities on the octave converge to these densities
by subtracting two initial intervals. The same convergence holds
for any union of components. A path without repeats tends to
infinity because each bounded set is finite.

## 2. Stopping while retaining the correction

A uniform draw at real height $h$ means a uniform positive integer
through $2^h$. Starting at $h>R$ for large $R$, take independent
fair bits $\xi_j$ and put
$$
 S_i=\sum_{j=1}^i\xi_j,\qquad h_i=h-i+\theta S_i,\qquad
 \tau=\min\{i\ge0\mid h_i\le R\}.
$$
The drift is $-\gamma<0$, so $\tau$ is finite almost surely and
$R-1<h_\tau\le R$. Given the stopped word $L=(\xi_1,\ldots,\xi_\tau)$
draw $W$ uniformly at height $h_\tau$.

For $1\le F\le2^{R/2}$ we can couple a uniform draw $X$ at $h$
to this experiment so that
$$
 \begin{aligned}
 P(X)&=P(W),             &m(X)&=\tau+m(W),\\
 A(X)&=S_\tau+A(W),      &D_F(X)&=D_F(W)
 \end{aligned}                                                     \tag{6}
$$
except with probability $O_N(R^{-N})$ for every fixed $N>0$,
uniformly in $h>R$.

To see this first replace one step at any height $v>R$ by a fair
bit $\xi$ followed by a fresh uniform draw at $v-1+\theta\xi$.
For $d=1+\lfloor v^{1/8}\rfloor$,
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|Section 1 of the proof of L13790]]
couples the state and total odd count at date $d$ with error
$O_N(v^{-N})$. The fresh draw runs for $d-1$ actual steps and
adds $\xi$ to its count.

Consider each actual path separately. Except with probability
$O(2^{-v/4})$ its initial value is at least $2^{3v/4}$.
Even repeated halving then keeps its first $4d$ steps above
$2^{v/2}$ for large $v$. Its first $4d$ parities have total
variation distance $O(2^{4d-v})$ from fair bits. Indeed each word
of length $j$ specifies a single class modulo $2^j$, since adding
$2^j$ preserves those bits and changes the state at $j$ by the
odd integer $3^{J_j}$. Count these classes in the initial interval.
By the binomial tail bound and a union bound, except at cost
exponentially small in $d$, all counts through $4d$ differ from
half their durations by at most $d/20$. The log tilted value at
$j\le4d$ relative to the start is then
$$
       -(\gamma-\sigma)j+\theta(J_j-j/2)+O(d2^{-v/2}).
$$
Thus date $4d$ beats every date through $d$, since
$3(\gamma-\sigma)>2\theta/20$. This inequality and
$1/\gamma<49/10$ follow from $3^{17}<2^{27}$.

Both minima therefore occur on the common tail, on which the
two tilted values differ by a fixed factor. The first minimum
dates differ by one, the counts differ by $\xi$, and the
discarded prefixes contribute nothing to $D_F$. This proves the
one-step comparison of the four entries including on cyclic paths.

Iterate on their joint laws, adding the elapsed time and count
to the corresponding entries. At each step condition on the
fair bits already exposed. The expected number of visits to a
unit height interval is bounded absolutely. After the first
visit the probability of a visit $j$ steps later is at most
$\Pr(j-\theta S_j\le1)$ for a fresh walk, exponentially small
for large $j$. Summing the errors with exponent $N+2$ over unit
bands above $R$ costs $O_N(R^{-N})$. This total variation
comparison follows first with a bounded stopping horizon and
then by almost sure finiteness of $\tau$. Couple the two tuples
to agree outside that error and sample the original variables
conditionally on their tuples. This gives (6) with the stated
marginal law of $(L,W)$. No event selecting starts has yet been
imposed.

## 3. Entropy and the minimum date

For a uniform draw at height $h$ we have
$$
 H(P(X))=O(1),\qquad
 \mathbb E|A(X)-h/(2\gamma)|\ll\sqrt h
 \quad(h\ge1).                                                  \tag{7}
$$
Indeed $P(W)\le W$ and (6) give
$\Pr(\log P(X)>R)\ll_N R^{-N}$ for every large $R$, trivially
also for $R\ge h$. This bounds the mean of $\log P(X)$.
We use the entropy inequality $H(Z)\le\mathbb E[-\log q(Z)]$
for any positive probability mass function $q$ on the range,
by concavity of the log. Taking $q(j)$ proportional to $j^{-2}$
on the positive integers proves the entropy bound.

For the second bound take $R=\sqrt h$ for large $h$. For each
fixed $c>1/\gamma$ and integer $j\ge ch$, the event $\tau>j$
requires $h_j>R$, with probability exponentially small in $j$
by the binomial bound. Hence $\mathbb E\tau=O(h)$. In particular
the stopped word has finite entropy since the probability of
each possible word of length $j$ is $2^{-j}$. The sum of
the centered increments stopped at $\tau$ has second moment
$\mathbb E\tau/4$, by orthogonality of
$\mathbf1_{\{\tau\ge i\}}(\xi_i-1/2)$ and summability of their
second moments. Now
$$
 \gamma S_\tau=(h-h_\tau)/2+S_\tau-\tau/2 .
$$
Use (6), $A(W)\le128R$ and on failure $A(X)\le128h$. This gives
the mean deviation in (7).

At $h=b+1$ we also have
$$
                \Pr(m(X)>49b/10)\ll b^{-3}.                   \tag{8}
$$
Use the same stop, $m(W)\le128\sqrt h$, and choose
$1/\gamma<c<49/10$ in the tail bound. The octave has probability
exactly $1/2$ in this initial interval. All three bounds persist
on the octave and under any further conditioning of probability
bounded below, with constants depending on the lower bound.
For entropy one may use the same $q$.

## 4. A lower bound on escape

Take $C$ to be a fixed escaping component or the entire escape
event if it has positive density. Work on the octave conditioned
on $C$. Its prior probability is bounded below for large $b$.
Every value of $V_r$ thus has probability $O_C(2^{-r})$, giving
$H_C(V_r)\ge r-O_C(1)$. Also
$$
                     I_C(X,Y)=O_C(1).                          \tag{9}
$$
Given $X$, the $b$ dates give distinct endpoints, so
$H_C(Y\mid X)=\log b$. On $m\le5b$ specify $Y$ by $P$ and
$t-m$, which has at most $6b+1$ choices. Otherwise specify
$X,t$. Paying one bit for the event and using (7) and (8) gives
$$
 H_C(Y)\le 1+H_C(P)+\log(6b+1)+O_C(b^{-3})(b+\log b).
$$
Thus $H_C(V_r\mid Y)\ge r-O_C(1)$ by (9).

Now read the prefix backwards from $P=z$. For $1\le i\le m$
put $\beta_i=T^{m-i}X\bmod 2$ and
$$
 k_i=\sum_{j=1}^i\beta_j,\qquad w_i=3^{k_i}2^{-i},\qquad
 Z_i=\tfrac13\sum_{j=1}^i\beta_j w_j .
$$
Set $Z_0=0$ and $w_0=1$. By composition,
$z=w_i T^{m-i}X+Z_i$. Thus $Z_i\equiv z\pmod{3^{k_i}}$ with
powers of two inverted. The strict inequalities of Section 1
give $w_i<2^{-\sigma i}$. Appending zeros preserves both tests
and leaves $Z_m$ unchanged. If $3\mid z$ then only inverse
doublings are possible, so $Z_m=0$. Otherwise $Z_m$ belongs
to the unrestricted strict section $F(z)$ of
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031, proof Section 2]].
There is no requirement here that $i\ge2k_i$.

By (3) of that proof, the $2^{-r}$ neighborhood of $F(z)$ has
length $O(1/\sqrt r)$ uniformly in $z$. Each mesh cell of width
$2^{-r}$ meeting the section lies in this neighborhood, so
$O(2^r/\sqrt r)$ cells suffice. On the range allowed by (4),
$$
                   D=-\log(1-Z_m/z)
$$
has bounded derivative as a function of $Z_m$, since
$z-Z_m=z2^{-D}$ is bounded below absolutely. Thus $O(2^r/\sqrt r)$
cells of width $2^{-r}$ also cover the allowed values of $D$.

On $m\le5b$, knowing $P,Y$ fixes $t-m$ because the path from
$P$ never repeats. Adding $J$ fixes $A=J-J_{t-m}(P)$. By (5)
each cell for $D$ gives a bounded number of possibilities for
$V_r$. Indeed the fractional log wraps at most once and the map
$u\mapsto 2^u-1$ is Lipschitz on $[0,1]$. Given $P,Y,J$ this
leaves at most $O(2^r/\sqrt r)$ possibilities in total. Reveal
$P$ and the event $m\le5b$ at bounded cost. Charge $r$ bits on
its complement using (8). It follows that
$$
              H_C(V_r\mid Y,J)\le r-\tfrac12\log r+O_C(1).
$$
This proves the lower bound in (2).

## 5. An upper bound on any subset

For (3) first use the full initial interval at $h=b+1$. Take
$E$ to include the octave restriction, so $q=\Pr(E)=p/2$.
Extend $V_r$ arbitrarily outside the octave with the same set of
possible values. Choose $R=\lceil Kr\rceil$ with a sufficiently
large fixed $K$ and $F=\lfloor 2^{R/2}\rfloor$. If $h>R$ use
(6). Otherwise let $L$ be empty, $\tau=S_\tau=0$, $W=X$ and
take success certain. Let
$$
 G=E\cap\{\text{success in (6)}\}\cap\{m(X)\le5b\},
 \qquad q_0=\Pr(G).
$$
Draw $t$ independently of this whole construction. By (6) and
(8) we have $(q-q_0)r=O(1)$.

On $G$, equations (5) and (6) show that
$$
        \log X\equiv\log W-\theta S_\tau+D(W)-D(X)\pmod 1 .
$$
The last difference is $O(2^{-r})$ by (4) and agreement of
$D_F$. For each possible value $v$ we claim
$$
              \Pr(V_r=v,\ G\mid L)\ll 2^{-r}.                  \tag{10}
$$
Given $L$, that event restricts the fractional log of $W$ to
an arc of length $O(2^{-r})$ by the phase identity. For $h>R$
the conditional draw of $W$ before testing $G$ is uniform at
height in $(R-1,R]$. In each octave $[2^i,2^{i+1})$ the arc
allows $O(2^{i-r}+1)$ integers. Summing and dividing by the
size of the draw gives $O(2^{-r}+R2^{-R})=O(2^{-r})$. For the
empty prefix use the original mass $2^{-r-1}$ of one bin
inside the octave.

Writing $g(L)=\Pr(G\mid L)$, division in (10) for $g(L)>0$
bounds each conditional atom by $C_0 2^{-r}/g(L)$ with $C_0$
absolute. Hence
$$
 q_0 H_G(V_r\mid L)\ge q_0(r-\log C_0)
                 +\mathbb E[g(L)\log g(L)]\ge q_0 r-O(1).
$$
We use $0\log 0=0$. Thus $q_0 I_G(V_r,L)=O(1)$ even if
$q_0$ is small.

Given $L$ on $G$, the extra data
$$
                  Z=(P(X),A(W),t-m(X))
$$
determine $(Y,J)$ by (6) and the path from $P$. We have
$$
 q_0 H_G(Z\mid L)\le q_0\log(6b+1)
                    +\tfrac{q_0}{2}\log r+O(1).                \tag{11}
$$
Indeed $q_0 H_G(P(X))\le H(P(X))=O(1)$. For the count use
probabilities on the integers proportional to
$2^{-|j-a|/\sqrt R}$, where $a=R/(2\gamma)$ or $h/(2\gamma)$
in the empty case. Their normalizing sum is $O(\sqrt R)$ by
geometric summation. Before testing $G$, (7) gives
$\mathbb E|A(W)-a|=O(\sqrt R)$, uniformly over the possible
restart heights. Restricting this nonnegative cost to $G$ can
only decrease its unnormalized mean. The entropy inequality in
Section 3 gives the count term in (11), as $R\asymp r$.

For the entropy to subtract we have
$$
       H_G(Z\mid V_r,L)\ge H_G(t-m(X)\mid X,W,L)=\log b
$$
when $q_0>0$. The independent date still has all $b$ choices
because $G$ does not test it. The chain rule gives
$$
 \begin{aligned}
 q I_E(V_r,(Y,J))
 &\le q+(q-q_0)r+q_0 I_G(V_r,(Y,J))\\
 &\le O(1)+q_0 I_G(V_r,L)
         +q_0\big[H_G(Z\mid L)-H_G(Z\mid V_r,L)\big]\\
 &\le \tfrac q2\log r+O(1).
 \end{aligned}
$$
Here the first line reveals the indicator of $G$ within $E$.
The difference $\log(6b+1)-\log b$ is bounded. Multiplying
by two gives (3) on the octave. For the sets $C$ of Section 4
their probabilities are bounded below, so (3) and
$I_C(V_r,J\mid Y)\le I_C(V_r,(Y,J))$ finish (2).

## 6. Summing over components

On each fixed cyclic component $C$ the probability of entering
its cycle by $5b$ tends to one. Indeed $P$ is tight by Section 3.
On any fixed finite set of its values in $C$, the remaining
times to the cycle are bounded. The gap between $49b/10$ and
$5b$ absorbs that bound for large $b$, by (8).

Condition on $C$ and on entry by $5b$. For a cycle of period
$\ell$ there are at most $\ell(6b+1)$ possible pairs $(Y,J)$.
For each $X$ its $b$ dates give distinct pairs since a return
to the same endpoint adds at least one odd departure. Thus
the information the pair gives about $X$ is at most
$\log(\ell(6b+1))-\log b=O_C(1)$. Reveal the entry indicator
at cost at most one bit. Apply (3) to the event of membership
in $C$ and late entry, whose probability tends to zero. As
$\Pr(C)$ stays bounded below, this proves the cyclic estimate
for every $r\to\infty$ with $r\le b$.

Finally, $Y$ determines the component of $X$. For any finite
partition $\mathcal B$ into unions of components this gives
$$
 I(V_r,J\mid Y)=\sum_{B\in\mathcal B}\Pr(B) I_B(V_r,J\mid Y).
$$
For the lower bound in (1) retain the escape union
in (2) if $e>0$, and use nonnegativity if $e=0$. For the upper
bound keep finitely many cyclic components separately. Their
normalized contributions tend to zero. Apply (3) once to all
remaining starts. The upper limit is at most their combined
density. Exhaust the cyclic components using Section 1 to get
the upper limit $e$ and hence (1).
