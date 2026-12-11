---
name: theory/g2_divergence/L13776_descent_for_words_with_a_copied_stretch/_proof
desc: |
  Subtract the rational orbit of each periodic stretch and divide at its
  endpoint. The integer quotients satisfy a block recurrence to which the
  packing lemma applies. Its height bound gives the time bound, the copied
  fraction, the square and border cases, and the fixed-suffix comparison.
tags: []
sources: []
created: 2026-12-11T16:27:12Z
updated: 2026-12-11T16:27:12Z
---

# theory/g2_divergence/L13776_descent_for_words_with_a_copied_stretch/_proof

[[theory/g2_divergence/L13776_descent_for_words_with_a_copied_stretch/_index|..]]

***

We prove
[[theory/g2_divergence/L13776_descent_for_words_with_a_copied_stretch/_index|L13776]]
for $8M_{n+1}=9M_n-e_n$, with $e_n=M_n\bmod 8$. Write $\lambda=9/8$.
The digits preceding a window can take all eight values. In particular
$M_t\le M_0\lambda^t$ for $M_0\ge2$.

## 1. An integer at the end of each stretch

For a word $w$ of length $h$ put

$$
D(w)=\sum_{j=0}^{h-1}9^{h-1-j}8^j w_j .
$$

Iteration from $U$ to $W$ along $w$ gives $8^hW=9^hU-D(w)$.
For binary $w$ the sum lies between $0$ and $9^h-8^h$, by summing the
weights. Fix a block length $m$, a stretch of length $a$ starting after
$p$ digits of every block, and a period $b$, where $1\le b\le a\le m$
and $0\le p\le s=m-a$. The digits at distance $b$ within each stretch
agree. Each block may choose its own period word and phase.

Set $G=9^b-8^b$. If $v$ is the first $b$ digits of a stretch, let
$v^+$ denote the left rotation of $v$ by one place. Directly from the
weights, $9D(v)-8D(v^+)=Gv_0$. Thus $D(v)/G$ takes a step with digit
$v_0$ to $D(v^+)/G$. Continuing around the rotations gives a rational
orbit through the stretch. Write $l_i/G,r_i/G$ for its initial and final
values in block $i$, numbering the first block $0$. Both numerators are
in $[0,G]$. If the ordinary orbit runs from $U_i$ to $W_i$ on this same
stretch $w$, the two copies of $D(w)$ cancel and give

$$
8^a(GW_i-r_i)=9^a(GU_i-l_i),\qquad
Y_i=\frac{GW_i-r_i}{9^a}=\frac{GU_i-l_i}{8^a}\in\mathbb Z .
\tag{1}
$$

The equality gives the division in the ordinary integers because $8^a$
and $9^a$ are coprime. Since $W_i\ge2$, $r_i\le G<9^a$ and $r_i\ge0$,
we have $0<Y_i<W_i$.

Let $u_i$ be the $s$ digits from the end of stretch $i$ to the start of
stretch $i+1$. These are the last $s-p$ digits of block $i$ followed by
the first $p$ digits of block $i+1$. Substituting $8^sU_{i+1}=9^sW_i-D(u_i)$ into (1) gives

$$
8^mY_{i+1}=8^s(GU_{i+1}-l_{i+1})
=9^s(9^aY_i+r_i)-GD(u_i)-8^s l_{i+1}.
$$

With $A=9^m$, $B=8^m$ and $\beta=A/B$, this reads

$$
B Y_{i+1}=A Y_i-v_i,\qquad
v_i=G D(u_i)+8^s l_{i+1}-9^s r_i,\qquad |v_i|\le G9^s .
\tag{2}
$$

Indeed, $G D(u_i)+8^s l_{i+1}$ and $9^s r_i$ are both in $[0,G9^s]$.
The two different reference endpoints in (2) allow a new tape in each
block. The same calculation applies whenever the start and end reference
numerators satisfy $8^a r_i=9^a l_i-GD(w)$ with this common denominator
and these bounds.

## 2. Counting the smaller integers

We use the following form of the packing lemma of
[[theory/g2_divergence/L13775_packing_of_sums_of_states_of_a_low_follower/_index|L13775 (tier 0), clause (a)]].
Let $Y_0,\ldots,Y_L$ be integers satisfying
$BY_{i+1}=AY_i-a_0-g u_i$, with $a_0$ an integer, $g$ an odd integer and
all $u_i$ integers in an interval of width $R\ge1$. Suppose
$Y_i=\sigma\alpha\beta^i+\epsilon_i$, with $\sigma>0$, $\alpha\ge1$ and
$|\epsilon_i|\le\sigma$. For integers $d,K\ge1$ such that $KR\le B-1$ and
$L\ge19d+24$, the sums of $K$ terms from $Y_0,\ldots,Y_d$, allowing
repetition, take $\binom{K+d}{d}$ different values.

To see why the two hypotheses on $Y$ matter, a collision gives a nonzero
integer polynomial $F(X)=\sum_{j=0}^d c_jX^j$ with
$\sum c_j=0$ and positive and negative masses at most $K$. Whenever
$\sum c_jY_{i+j}=0$, the recurrence gives $B\mid g\sum c_j u_{i+j}$.
The odd $g$ is invertible modulo $B$, and $|\sum c_j u_{i+j}|\le KR<B$.
Hence the sum on the $u$'s vanishes and the collision advances one place.
At the highest nonzero coefficient $c_r$, the integer $B^rF(\beta)$ is
congruent to $A^r c_r$ modulo $B$. It is nonzero because $\gcd(A,B)=1$
and $0<|c_r|\le K<B$. Thus $|F(\beta)|\ge B^{-d}$. A collision propagated to
$i=L-d$ would give $\beta^{L-d}\le2KB^d$ by the error bound. In fact
$\lambda^{18}>8$ and $\lambda^6>2$, so $\beta^{18d}>B^d$ and
$\beta^{24}>16^m\ge2B$. This rules out the collision.

On a finite binary window set $z=0$ at its terminal time and work
backward by $z_n=(e_n+8z_{n+1})/9$. Then $0\le z_n\le1$, and
$M_{t+j}=(M_t-z_t)\lambda^j+z_{t+j}$. The marked endpoints occur at
$t+h+im$, where $h=p+a\le m$. Equation (1) therefore has the required
form with

$$
\sigma=\frac{G\lambda^h}{9^a},\qquad
\alpha=M_t-z_t\ge1,\qquad
\epsilon_i=\frac{Gz_{t+h+im}-r_i}{9^a},\qquad
|\epsilon_i|\le G/9^a\le\sigma .
$$

Apply the lemma to (2) with $a_0=0$, $g=1$ and the forcing $v_i$ of (2)
in the role of the lemma's $u_i$. By (2) the $v_i$ lie in
$[-G9^s,G9^s]$, an interval of width $R=2G9^s$. Put
$K=\lfloor(B-1)/R\rfloor$. For $K\ge1$,
$19d+25$ blocks provide $Y_0,\ldots,Y_{19d+24}$. Each of the distinct
sums is a positive integer at most $KGM_t\beta^{d+1}/9^a$, since
$W_i\le M_t\lambda^h\beta^i$. Unit spacing gives the entrance bound

$$
M_t\ \ge\ \frac{9^a}{G}\,
       \frac{\binom{K+d}{d}}{K\beta^{d+1}} .
\tag{3}
$$

## 3. The cube with a free prefix

Take $(m,s,a,b)=(16k,13k,3k,k)$ and $p=s$. Here
$k=\lceil\log_2((t+2)^4)\rceil$ and $d=\lceil t/k\rceil$. The time bound is
immediate at $t=0$. For $t\ge1$, we have $k\ge7$ and
$1\le d\le t+2\le2^{k/4}$. When $B/R\ge2$ the largest integer strictly
below $B/R$ is at least $B/(2R)$. Here $B/R>(8^{16}/9^{14})^k/2\ge2$.
Consequently, for $C=64^{16}/9^{30}$,

$$
\frac K\beta\ge\frac{64^{16k}}{4G9^{29k}}\ge\frac{C^k}{4}.
$$

The integer comparison $64^{160}>2^9\cdot 9^{300}$ gives $\log_2 C>9/10$.
For $1\le j\le d$, each factor $(K+j)/(j\beta)$ in
$\binom{K+d}{d}/\beta^d$ is at least $K/(d\beta)$. Its base-two
logarithm is at least $9k/10-2-k/4\ge k/3$. Using $dk\ge t$,
$9^a/G>1$ and $K\beta\le9^{16k}<2^{52k}$ (since $9^4<2^{13}$), (3)
gives in particular $\log_2 M_t\ge t/3-52k-1$. The strict inequality
$\lambda^4<2$ gives $\log_2 M_t<\log_2 M_0+t/4$ for $t>0$. Hence

$$
\frac{t}{12}<\log_2 M_0+52k+1 .
\tag{4}
$$

The right side grows only logarithmically with $t$ at fixed $M_0$. The
window consists of $16k(19d+25)\le304t+704k$ digits.

## 4. How much of a block must be copied

Put $\theta=(a-b)/m$ and $\tau=\log_9(81/64)$. With the full interval
width from (2) one has the exact identity

$$
\frac{B}{R\beta}
=\frac{64^m}{2\,9^{m+s+b}(1-(8/9)^b)}
=\frac{9^{(\theta-\tau)m}}{2(1-(8/9)^b)} .
\tag{5}
$$

The last denominator lies between $2/9$ and $2$. If $B/R\ge2$ then
$B/(2R\beta)\le K/\beta<B/(R\beta)$. Thus at fixed proportions the
budget $K/\beta$ has a positive exponential rate in $m$ exactly for
$\theta>\tau$. At $\theta\le\tau$ it is bounded, and the factor
$(K+j)/(j\beta)$ exceeds one only for $j<K/(\beta-1)$. At a finite
window the lower bound for the logarithm of every factor also pays
$\log_2(4d)$, since $K/(d\beta)\ge9^{(\theta-\tau)m}/(4d)$.

This also explains the logarithmic block scale. For any $m$, at most
$8K$ factors exceed one because $\beta-1\ge1/8$. Each factor is at
most $K+1$. Even allowing all those factors and $9^a/G\le9^m$, the
right side of (3) has logarithm at most
$8K\log_2(K+1)+m\log_2 9=O(m8^m)$. For $m=o(\log t)$ this is $o(t)$,
too small to exceed the available entrance estimate
$\log_2 M_0+t\log_2\lambda$ at late times.

Conversely, take any $\eta>0$ with $\theta\ge\tau+\eta$, and put
$\gamma=\eta\log_2 9$. For example, use
$m\ge (4/\gamma)\log_2(t+2)$ and
$d=\lceil 8(1+t/m)/\gamma\rceil$. For all sufficiently large $t$,
$B/R\ge2$ by (5), and $\log_2(4d)\le\gamma m/2$ since
$d=O_\eta(t+1)$. The product in (3) gains at least $\gamma md/2$
bits. After charging $\log_2(K\beta)\le m\log_2 9$, one still has
$\log_2 M_t\ge4(t+m)-m\log_2 9>t/3$. This excludes late windows
with $19d+25$ blocks. The length is $O_\eta(t+m)$, in particular linear
in $t$ on logarithmic grids.

For the square $uvv$ take $(s,a,b)=(7k,2k,k)$. For the border $xyx$
with $|x|=k$, $|y|=7k$, take $(s,a,b)=(0,9k,8k)$, since the word is a
prefix of the periodic tape with period word $xy$. Both have $\theta=1/9$.
In either case choose

$$
k=\max\{144,\lceil24\log_2(t+2)\rceil\},\qquad d=\lceil6t/k\rceil .
$$

For $t>0$, $B/R\ge(8^9/9^8)^k/2\ge2$ and
$K/\beta\ge (64^9/9^{17})^k/4$. Since $64^{81}>2\cdot9^{153}$ and
$d\le t+2\le2^{k/24}$, the logarithmic gain per factor is at least
$k/9-2-k/24\ge k/18$. Now $dk\ge6t$ and $K\beta\le9^{9k}<2^{117k/4}$.
Equation (3) gives $t/12<\log_2 M_0+117k/4+1$, also true at $t=0$.
The $19d+25$ blocks use at most $1026t+396k$ digits.

**A suffix held fixed across blocks.** If the blocks are $u_i w$ for
one word $w$ of length $a$, use the states $X_i=M_{t+im}$ themselves.
Splitting $D(u_iw)$ gives

$$
B X_{i+1}=A X_i-8^sD(w)-9^aD(u_i).
$$

The lemma takes $a_0=8^sD(w)$, the odd multiplier $g=9^a$ and
$R=\max(1,9^s-8^s)$. Here $\sigma=1$ and $\epsilon_i=z_{t+im}$.
With $K=\lfloor(B-1)/R\rfloor\ge1$, $19d+24$ blocks suffice, and the
count gives $M_t\ge\binom{K+d}{d}/(K\beta^d)$. As
$9^s/9\le R\le9^s$, the positive-rate condition becomes
$s/m<\log_9(64/9)=1-\tau$. The same margin argument applies. This
recovers the fixed-suffix threshold of
[[theory/g2_divergence/L13753_near_linear_dubickas_89pct_hankel_and_depth2_periodic_ceiling/_index|L13753 (tier 0), clause (a2)]]
at $9/8$ for integer followers. In its positive-deposit convention the
state is $M-1$ and the digit is $1-e$. No determinant enters this proof.

## 5. The alphabet, the deposit and the rational control

With digits in $\{0,\ldots,J\}$, for $J=1$ or $7$, the bounds become
$0\le l_i,r_i\le JG$, $0\le z_n\le J$ and $R=2JG9^s$. Take
$\sigma=JG\lambda^h/9^a$ and $\alpha=(M_t-z_t)/J$. At $M_t\ge2J$
the descent and (3) follow as before. For $J=7$ the cube has
$K/\beta\ge C^k/28$ when $k\ge16$, since
$(8^{16}/9^{14})^k/14\ge2$. Its logarithmic gain is at least
$9k/10-\log_2 28-k/4\ge k/3$ at those $k$. Starting from $M_0\ge8$,
the map increases by at least one at every step, so $M_t\ge14$ when
$k\ge16$. For $k<16$ we have $t\le11$ and (4) holds directly. This
proves (4) for octal $u,v$ with the same schedule. The integers
$2,\ldots,7$ are fixed and do follow constant octal words forever.

For the $3x+q$ macro system write $8N'=9N-qe$ with $q$ fixed and odd.
The shortcut triples $110,101$ send $x$ to $(9x+5q)/8,(9x+7q)/8$,
respectively. At odd block boundaries $N=(x+7q)/2$ is an integer and
these triples give $e=1,0$, respectively. For positive $q$ replace $l_i,r_i$
by $q l_i,q r_i$ in (1). Equation (2) now has forcing $qv_i$. The
packing lemma uses the same $R=2JG9^s$, because $q$ is odd. Use
$\sigma=qJG\lambda^h/9^a$ and $\alpha=(N_t-qz_t)/(qJ)$.
When $N_t\ge2qJ$, (3) holds for $N_t$, and (4) follows with $N_0$ in
place of $M_0$ for the cube at $k\ge7$ for $J=1$ or $k\ge16$ for $J=7$.
On an infinite orbit put
$z_n=\sum_{j\ge0}e_{n+j}8^j/9^{j+1}\in[0,7]$. Then
$N_n-qz_n=(N_0-qz_0)\lambda^n$, so $\lim N_n/\lambda^n=N_0-qz_0$
exists. If it is positive the orbit eventually meets the height
condition. The condition cannot be dropped: the $q=17$ cycle $8,9,8$
has digits $0,1$, zero expanding coefficient, and follows the
alternating word forever.

The late exclusion also holds for either sign of a nonzero expanding
coefficient. Negating $N,q$ together makes $q>0$ if needed. On a window
beginning at a large negative $N_t$, use $qJ-N$ with digits $J-e$.
This preserves all copies and gives a large positive entrance. Iteration
before the window with octal digits bounds $|N_t|$ by
$(|N_0|+7q)\lambda^t$, so the reflection costs only a fixed factor in
the entrance bound.

Finally, the rational cycle $9/17,8/17$ reads $1,0$ repeatedly. At
$t=2^j-2$, $j\ge1$, one has $k=4j$, so its alternating word satisfies
every required copy. Its periodic reference is the orbit itself. In (1)
every $Y_i$ is zero. All multisets therefore have the same sum, and the
real expanding coefficient is zero.
