---
name: theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_proof
desc: |
  Keep a minimum when splitting the reversed gaps.
  One ternary digit then compares the three input
  classes. Normalize the mean by the initial allowance
  plus one and stop the resulting walk at a fixed
  input size.
tags: []
sources: []
created: 2026-12-14T05:25:53Z
updated: 2026-12-14T05:25:53Z
---

# theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_proof

[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|..]]

***

Use the notation of the statement, binary logarithms
and $\theta=\log 3$, $\gamma=1-\theta/2$. We prove
the class estimate first. At the end we use
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|the density of invariant sets]]
and [[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|the lower count for first visits]].

## 1. One input trit

For $\epsilon=1,-1$ take $U=T,T_-$ respectively.
For $X=2^b$, $b\ge2$, $d=\lfloor b/2\rfloor$ and
$Z_d=(D_d,R_d,U^d)$, we claim that for every $N>0$
and each $j\bmod3$,
$$
 \left\|\frac1X\sum_{1\le x\le X}
    (3[x\equiv j\bmod3]-1)\delta_{Z_d(x)}\right\|_1
                       \ll_N b^{-N}.                        \tag{1}
$$

Record the $d$ departure parities, with one for odd.
Adding $2^d$ to $x$ preserves this word and adds $3^p$
to its endpoint if there are $p$ ones. Indeed after
$i$ steps the difference is $2^{d-i}3^{J_i}$ by
induction. Thus the two lifts of each class modulo
$2^d$ have opposite next parities. Induction from
$d=0$ gives one class modulo $2^d$ per word.

Number the positions from the right starting at one.
For the ones in positions $s_1<\cdots<s_p$ put
$$
 Y_p=\sum_{i=1}^p 3^{i-1}2^{-s_i},\qquad
 M_p=\min_{1\le i\le p}(2i-s_i).
$$
Use $Y_0=0$, $M_0=+\infty$. Then
$$
 \begin{aligned}
 D_d&=2p-d,\qquad R_d=\max(0,D_d+1-M_p),\\
 U^d x&=\lambda_p x+\epsilon Y_p,\qquad
                  \lambda_p=3^p2^{-d}.
 \end{aligned}                                               \tag{4}
$$
Indeed the suffix of length $s_i$ has excess $2i-s_i$.
Just after its first departure the excess from the
start is $D_d-(2i-s_i)+1$. Only odd departures
increase the excess. The same departure contributes
$\epsilon 3^{i-1}2^{-s_i}$ to the endpoint by composition.

On this word the inputs $0<x\le X$, $x\equiv j\bmod3$,
give exactly the integers $y$ satisfying
$$
 \epsilon Y_p<y\le\epsilon Y_p+\lambda_p X,\qquad
 y\equiv \epsilon Y_p+\lambda_p j\pmod{3^{p+1}}.             \tag{5}
$$
Invert powers of two in the congruence. The word and
input trit specify a single progression of step
$3\cdot2^d$. Starting with any positive member, its
image has the indicated residue. Each displacement by
$3^{p+1}$ in that residue corresponds to a displacement
by $3\cdot2^d$ in the input. The interval in (5) gives
exactly $0<x\le X$. In particular even at $\epsilon=-1$
every such $y$ is positive. There is no restriction
on the parity of the endpoint in (5).

Since $s_i\ge i$, we have
$0\le Y_p\le(3/2)^p-1<3^p$. Replace the interval in
(5) by $(0,\lambda_p X]$, keeping its residue. At most
one point at each end changes for either sign. With
$D=2p-d$ and $R=\max(0,D+1-M)$ put
$$
 \Phi_{p,M}(c)=\frac{3\cdot 2^d}{X}
    \sum_{\substack{0<y\le\lambda_p X\\
                     y\equiv c\bmod 3^{p+1}}}
                       \delta_{(D,R,y)}.
$$
Its first norm is at most $1+3\cdot2^d/X$. For a
uniform word of length $d$ we therefore have
$$
 \left\|\frac3X\sum_{\substack{0<x\le X\\x\equiv j\bmod3}}
      \delta_{Z_d(x)}
   -\mathbb E\Phi_{p,M_p}(\epsilon Y_p+\lambda_p j)\right\|_1
                        \ll 2^d/X.                          \tag{6}
$$
Here each word in the expectation has mass $2^{-d}$.
The only digit of the residue that $j$ can change
is digit $p+1$, numbering the units digit as one.

## 2. A digit given the total and minimum

Take independent gaps with $\Pr(g_i=k)=2^{-k}$ for
integers $k\ge1$. Put $s_i=g_1+\cdots+g_i$ and define
$Y_p,M_p$ as above. For $h,p\ge1$ let $q_{h,p}$ be
the conditional law of digit $h$ of $Y_p$ given
$s_p,M_p$ and $Y_p\bmod3^{h-1}$. Digits are taken
in the least nonnegative residue modulo $3^h$.
With $u$ uniform on three digits we prove for every
$A>0$ that
$$
           \mathbb E\|q_{p+1,p}-u\|_1\ll_A p^{-A}.           \tag{7}
$$

**Splitting.** For a digit law $q$ set
$$
 I(q)=\left|\sum_{j=0}^2q_j e^{2\pi i j/3}\right|^2
      =\frac32\sum_{j=0}^2(q_j-1/3)^2\le1,\qquad
 I_h(p)=\mathbb E I(q_{h,p}).
$$
For $1\le k<\min(h,p)$ use primes for quantities from
the last $p-k$ gaps. Then
$$
 \begin{aligned}
  s_p&=s_k+s'_{p-k},\\
  M_p&=\min(M_k,2k-s_k+M'_{p-k}),\\
  Y_p&=Y_k+3^k2^{-s_k}Y'_{p-k}.
 \end{aligned}
$$
Reveal each block's total and minimum and the first
$h-1$ and $h-1-k$ digits of the respective sums.
These data determine the original conditioning and
the carry into digit $h$. The next two digits are
conditionally independent since the two blocks and
their respective observations are independent. The
combined digit is a translate of their sum modulo
three with the second digit multiplied by $2^{-s_k}$.
Translation and multiplication by a unit preserve
$I$. Independent addition multiplies the two values
of $I$ by the exponential formula. Thus the factors
depend on separate observations and their expectations
multiply. Forgetting the extra data can only decrease
the expectation by convexity, giving
$$
                 I_h(p)\le I_h(k)I_{h-k}(p-k).               \tag{8}
$$
In particular $a_p=I_{p+1}(p)$ is nonincreasing by
taking $k=1$ for $p\ge2$.

**Entropy.** Write $\mathcal H$ for entropy in bits.
Let $B_i=2^{s_i}Y_i$, $l=\lceil s_p/\theta\rceil$ and
$Q=\lfloor B_p/3^l\rfloor$. We have $B_1=1$ and
$$
                B_i=3^{i-1}+2^{g_i}B_{i-1}\quad(i\ge2).
$$
All $B_i$ are odd integers. Subtracting $3^{i-1}$ and
reading the valuation recovers $g_i$ and then $B_{i-1}$.
Thus $B_p,s_p$ determine all gaps, with $g_1$ given
by the total. The first $l$ digits of $Y_p$ and $s_p$
give $B_p\bmod3^l$, so adjoining $Q$ suffices.

For any integer variable $W$ of finite first moment,
comparison with probabilities proportional to
$(1+|w|)^{-2}$ and concavity of the logarithm give
$$
 \mathcal H(W)\le \log\sum_{w\in\mathbb Z}(1+|w|)^{-2}
                      +2\log(1+\mathbb E|W|).
$$
Here $\mathbb E s_p=2p$, $|M_p|\le s_p$ and
$0\le Q\le Y_p$ since $3^l\ge2^{s_p}$.
Also $\mathbb E Y_p=p/3$ since $\mathbb E2^{-g_i}=1/3$.
Thus $\mathcal H(s_p,M_p,Q)\ll\log(2p)$. Each gap
list has probability $2^{-s_p}$. Recovery gives
$$
 \mathbb E s_p=\mathcal H(g_1,\ldots,g_p)
 \le\mathcal H(s_p,M_p,Q)
      +\mathcal H(Y_p\bmod3^l\mid s_p,M_p).
$$
Since $\theta l\le s_p+\theta$, the last conditional
entropy is within $O(\log(2p))$ of $\theta\mathbb E l$.
At fixed $s_p,M_p$ the length $l$ is fixed. Apply
the chain rule there, using
$\theta-\mathcal H(q)\ge I(q)/3$ by Taylor's inequality
for $x\log x$ whose second derivative is at least
one on $(0,1]$, with continuity at zero. This gives
$$
          \sum_{h\ge1}\mathbb E\bigl[\mathbf1_{\{h\le l\}}I(q_{h,p})\bigr]
                               \ll\log(2p).                 \tag{9}
$$

Take $p=10v$ for a positive integer $v$. The mean and
variance of $s_p$ are both $20v$. Since $12\theta<20$,
Chebyshev's inequality gives $\Pr(l<12v)\ll1/v$.
Removing the restriction in (9) on $11v<h\le12v$
therefore costs at most $v\Pr(l<12v)\ll1$. By
monotonicity and (8) with $k=10v$,
$$
 a_{12v}\le\frac1v\sum_{11v\le m<12v}a_m
 \le\frac{a_v}v\sum_{11v<h\le12v} I_h(10v)
 \ll\frac{\log(2v)}v\,a_v .
$$
Indeed $m-10v\ge v$ in the second factor of (8).
For any fixed integer $k>2A$, iterate $k$ times from
$v=\lfloor p/12^k\rfloor$ for large $p$. Since
$12^kv\le p$ and $a_v\le1$, we get
$a_p\ll_k(\log(2p)/p)^k$. Cauchy–Schwarz gives (7)
since its left side is at most $\sqrt{2a_p}$.

## 3. Comparing the classes

For each fixed $p\ge1$ the part of the fair word law
with exactly $p$ ones is the independent gap law
multiplied by
$$
                     [s_p\le d]2^{s_p-d}.
$$
Indeed the positions $s_i$ then specify a word with
$d-s_p$ initial zeros and the weight is $2^{-d}$.
The multiplier is at most one and determined by the
retained total. Thus in this part of (6), replacing
digit $p+1$ of $Y_p$ by an independent uniform digit
costs $O_A(p^{-A})$ in first norm, by (7) and the
uniform norm bound on $\Phi$. Multiplication by
$\epsilon$ sends the three lifts of a residue $c$
modulo $3^p$ bijectively to the lifts of $\epsilon c$.
Adding $\lambda_p j$ translates the last digit by
$2^{-d}j\bmod3$. The resulting expectation is
independent of $j$ for either sign.

For the fair word the probability of $p<d/4$ is at
most $2^{d/4}\mathbb E2^{-p}=(2^{1/4}3/4)^d$.
Discard this part, including $p=0$, and sum the digit
errors over $d/4\le p\le d$ with $A=N+1$. The total
error including (6) is $O_N(b^{-N})$. Averaging the
three original class measures in (6) gives exactly
the full measure. This proves (1). The class and
full interval contain $X/3+O(1)$ and $X+O(1)$ inputs
respectively, so normalizing each measure to mass
one costs $O(1/X)$ in first norm.

## 4. The exponent along a shortcut path

Use $T$ from now on. For $x=2^a u$ with $a\ge1$ and
$u$ odd, $P(x)=2^{a-1}Tu$ is integral. It equals
$x$ for $u=1$. Otherwise
$$
                  P(x)/x=(3+1/u)/4\le5/6 .
$$
Thus the fixed points are the odd integers and powers
of two. At most $x$ iterations suffice from $x$.

For integers $r\ge0$ set $h_r(x)=H(2^r x)$ and put
$h_{-1}=0$. Then $0\le h_r(x)\le r+\log x$ and
$$
 h_r(x)=
 \begin{cases}
    h_{r+1}(Tx)&x\text{ even},\\
    h_{r-1}(Tx)&x\text{ odd}.
 \end{cases}                                                \tag{10}
$$
The even case rewrites the input. For odd $x$ use
one step of $P$ if $r>0$, and $H(x)=0$ if $r=0$.
The index after $t$ departures is $r-D_t(x)$ until
it reaches $-1$. Hence
$$
 h_r(x)=
 \begin{cases}
   h_{r-D_t(x)}(T^t x)&R_t(x)\le r,\\
   0&R_t(x)>r .
 \end{cases}                                                \tag{11}
$$

Write $f(x)=[x\in V]$. For every fixed $x$,
$$
          \frac{h_r(x)}{r+1}
                =f(x)+O_x\bigl((r+1)^{-1}\bigr).             \tag{12}
$$
Indeed a positive final exponent requires a power
of two. Each change by $P$ takes the current odd
part $u$ to the odd part of $3u+1$, the next odd
site under $T$. Thus a miss has $h_r(x)=0$ at every
$r$. On a visit to one at time $t$, take $r\ge R_t(x)$
in (11) and use $h_s(1)=s$ for $s\ge0$. This gives
$h_r(x)=r-D_t(x)$. The finitely many smaller $r$
are covered by increasing the constant in (12).

## 5. The normalized means

For real $b\ge0$ set
$$
 F_r(b)=\frac{2^{-b}}{r+1}\sum_{x\le2^b}h_r(x),\qquad
 A(b)=2^{-b}\sum_{x\le2^b}f(x).
$$
For $b\ge2$, (11) makes $h_r(x)/(r+1)$ a function
of $Z_d(x)$ bounded by $1+b$ on all inputs through
$2^b$. Pairing this function with (1) at $N=3$
gives, uniformly in $r\ge0$ and $j\bmod3$,
$$
 \frac{3\cdot2^{-b}}{r+1}
       \sum_{\substack{x\le2^b\\x\equiv j\bmod3}}h_r(x)
                 =F_r(b)+O(b^{-2}).
$$
Split $F_r(b)$ by parity using (10). The even inputs
give the whole interval through $2^{b-1}$. The odd
ones give the class $2\bmod3$ through $(3\cdot2^b+1)/2$.
For $r>0$ dropping the final half unit costs
$O((1+b)2^{-b})$ by the bound on $h_{r-1}$.
Apply the class comparison at $b+\theta-1$ to get
$$
 F_r(b)=\frac{r+2}{2(r+1)}F_{r+1}(b-1)
       +\frac{r}{2(r+1)}F_{r-1}(b+\theta-1)+O(b^{-2}).        \tag{13}
$$
The second term is omitted at $r=0$. The error is
uniform and the two coefficients sum to one.

Start at $(b_0,r_0)=(B,0)$ with $B>L>2$. At each
step take the two moves in (13) with their indicated
probabilities. Stop at the first $\sigma$ with
$b_\sigma\le L$. Both moves give
$$
                  b_t+\theta r_t/2=B-\gamma t .
$$
Since $r_t\ge0$ and a step drops $b_t$ by at most
one, we have
$$
 B-L\le\sigma\le\lceil(B-L)/\gamma\rceil,\qquad
                         L-1<b_\sigma\le L .
$$
Before stopping, the conditional mean increment of
$b_t$ is at most $-\gamma$ since the move by $-1$
has probability at least $1/2$. By the tangent
inequality for $1/x$, the conditional mean increment
of $1/b_t$ is at least $\gamma/b_t^2$. Thus
$$
 \gamma\,\mathbb E\sum_{t<\sigma} b_t^{-2}
     \le \mathbb E(1/b_\sigma)-1/B\le 1/(L-1).
$$
Summing (13) along the walk now gives
$$
              F_0(B)=\mathbb E F_{r_\sigma}(b_\sigma)
                                  +O(1/L).                  \tag{14}
$$

The probability of each stopped path is
$2^{-\sigma}(r_\sigma+1)$, since each step has
probability $(r_{t+1}+1)/(2(r_t+1))$. Dividing by
$r_\sigma+1$ gives the fair walk probability of
the same prefix. These prefixes are disjoint events
by first stopping. They all stay nonnegative through
$m=\lfloor B-L\rfloor$. Hence
$$
 \mathbb E\frac1{r_\sigma+1}
    \le 2^{-m}\binom m{\lfloor m/2\rfloor}\longrightarrow0
                         \qquad(B\to\infty,\ L\text{ fixed}).
$$
Indeed for each endpoint $i\ge0$, reflecting a path
through its first hit of $-1$ counts the excluded paths
as all walks from $-2$ to $i$. Subtracting and summing
over $i$ gives the displayed central binomial mass.

## 6. The limit and the criterion

At the stop only $x\le2^L$ occur. By (12),
$$
 F_{r_\sigma}(b_\sigma)
    = A(b_\sigma)+O_L\bigl((r_\sigma+1)^{-1}\bigr).
$$
We have $f(x)=f(Tx)$ even at $x=1$ since $T1=2$
and $T2=1$. By
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (b)]]
the set $V$ has natural density $\rho$, so $A(b)\to\rho$.
First let $B\to\infty$ at fixed $L$ in (14) to get
$$
 \limsup_{B\to\infty}|F_0(B)-\rho|
     \le \sup_{L-1<b\le L}|A(b)-\rho|+O(1/L).
$$
Let $L\to\infty$ and take $B=\log M$ to obtain
the equality of limits in (2).

By [[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
with $e=0$, for each fixed positive odd $z$ prime to
three, at least $c_z M$ odd starts through $M$ visit
$z$ for all sufficiently large $M$, with $c_z>0$.
The odd returns there are also visits under $T$.
Taking $z=1$ proves $\rho>0$. If any input misses
one, take its first odd site $u$ and let $z$ be
the odd part of $3u+1$. This $z$ is prime to three
and also misses one. Every start visiting it misses
one since a path through one stays in $\{1,2\}$.
Thus $\rho\le1-c_z<1$. Conversely if every input
visits one then $\rho=1$.

Finally
$$
 \frac1M\sum_{x=1}^M v_2(x)
   =\sum_{k\ge1}\frac{\lfloor M/2^k\rfloor}{M}
   \longrightarrow\sum_{k\ge1}2^{-k}=1
$$
by domination by the geometric series. This proves
(3). Since $\rho\le1$, a nonnegative upper limit
in (3) is equivalent to $\rho=1$.
