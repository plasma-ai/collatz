---
name: theory/g2_divergence/L14005_signed_crossing_rows/_proof
desc: |
  Iterate the conditional digit estimate down to
  bounded length. Locate a segment with many odd
  steps when an inverse sum is large.
tags: []
sources: []
created: 2026-12-16T15:41:14Z
updated: 2026-12-16T15:41:14Z
---

# theory/g2_divergence/L14005_signed_crossing_rows/_proof

[[theory/g2_divergence/L14005_signed_crossing_rows/_index|..]]

***

Use the positive shortcut $T$, binary logarithms, $\theta=\log 3$,
$\beta=\theta-1$, $D_0=2/(2-\theta)$ and $c_0=1/(4\log D_0)$.

## 1. The last ternary digit

We first prove (2). Take independent gaps of law
$\Pr(g=j)=2^{-j}$ for $j\ge1$, totals $L_i=g_1+\cdots+g_i$
and $Y_m=\sum_{i=1}^m3^{i-1}2^{-L_i}$, read modulo powers of
three. For the conditional probabilities $p_i$ of digit $h$
of $Y_m$ given $L_m$ and the lower $h-1$ digits, let
$$
 J_h(m)=\mathbb E\left[3\sum_{i=0}^2(p_i-1/3)^2\right],
 \qquad F_h=J_h(h-1)\quad(h\ge2).
$$
Digits start at one. By
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_proof|L13756, Step 1]],
$F_h\le2$ is nonincreasing and splitting after $p$ gaps gives
$F_h\le J_h(p)F_{h-p}/2$ for $1\le p\le h-2$.

Fix $D>D_0$ and $\theta D/2<R<D-1$. Put $p=\lfloor Rv\rfloor$
for a large integer $v$. On $p+v<h\le\lfloor Dv\rfloor$ the
sum of $J_h(p)$ is $O_{D,R}(\log(2v))$. Indeed the entropy
bound in that step, before restricting the digit range, gives
this bound for the sum of the expected quadratic statistics
with the indicators $h\le\lceil L_p/\theta\rceil$. The
restriction is determined by the conditioning variable $L_p$.
Since $\theta Dv<2p-\Omega_{D,R}(v)$ and the gaps have mean
two, the probability of losing any digit in this range is
exponentially small in $v$ by the geometric lower tail bound.
Each lost statistic costs at most two. Averaging the split over
these $\gg_{D,R}v$ digits gives
$$
                F_{\lfloor Dv\rfloor}\ll_{D,R}
                        v^{-1}\log(2v)F_v .
$$
For $h_j=\lfloor h/D^j\rfloor$ we have
$\lfloor D h_j\rfloor\le h_{j-1}$. Apply the bound with $v=h_j$
until the last $j$ with $h_j$ above a sufficiently large fixed
constant. There are $\log h/\log D+O_{D,R}(1)$ steps, with
$\log h_j=\log h-j\log D+O(1)$. Thus
$$
            F_h\le 2^{-(\log h)^2/(2\log D)
                        +O_{D,R}(\log h\log\log h)}.               \tag{5}
$$

We detail the substitution in
[[theory/g2_divergence/L14003_odd_and_shortcut_counts/_proof|L14003, Section 1]].
The comparison there uses one extra digit of
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814, proof (6)]].
For each final gap $g$, condition on $L_q=u$ and
$Y_q\bmod 3^q$. The shift $3^q2^{-u-g}$ permutes the three
lifts modulo $3^{q+1}$. At these lower digits and this total,
the sum of the absolute differences from the uniform lift is
at most $(3\sum_i(p_i-1/3)^2)^{1/2}$. In the notation of
L14003 the average of $\sum_u|A_g(v,u)-R(v,u)|$ over
$v\bmod3^{q+1}$ is exactly the expectation of that sum of
absolute differences. The normalizing powers of three cancel
on averaging. Hence $\operatorname{av} f\le\sqrt{F_{q+1}}$ by
Cauchy-Schwarz and $\sum_{g\ge1}2^{-g}=1$.

Use $\sigma=1/128$. In that comparison of strict words of
length $i=j+1$, $q=\lfloor\sigma j/1000\rfloor$, $p=j-q$.
Freezing the product and discarding prefixes cost exponentially
little in $j$. Packing costs $O(p\operatorname{av} f)$.
For the errors $E_i$ of that section, (5) therefore gives
$$
                 \|E_i\|_1\ll_{u_1}2^{-u_1(\log(i+2))^2}
                  \qquad(0<u_1<c_0)
$$
by choosing $D$ sufficiently close to $D_0$. All bounds are
uniform in the odd nonperiodic target. The convolution identity
there gives $\Delta G_{z,h}=\sum_{i\le h}E_i(h)$. For $i\le m/10$
summed over $h\ge m$ the geometric moment estimate there gives
exponentially small cost, since $6^{1/10}(3/4)<1$. For larger
$i$ sum the norms on successive dyadic intervals from $m/10$.
For $u<u_1$ the difference in exponents absorbs the linear
factor from the number of indices and the constant shift in
the logarithm. This proves (2), including bounded $m$ by
increasing the constant.

## 2. Uniform summation

For all positive integer $y$ and integer $d\ge0$,
$$
                  Q_d(y)=\sum_{T^d z=y}1/z\ll 2^{\beta d}/y.      \tag{6}
$$
Group by the number $e$ of even departures, with $t=d-e$.
Set $U=y2^d/3^t$. If $i_j$ is the zero-based position of
odd departure $j$ numbered from one, then $i_j\le e+j-1$.
Expansion gives
$$
    0\le U-z=\sum_{j=1}^t2^{i_j}/3^j\le 2^e(1-(2/3)^t)<2^e.
$$
There are at most $2^e$ integers in the half-open interval.
When $U\ge2^{e+1}$ their reciprocal sum is at most $2^{e+1}/U$.
Otherwise it is at most $1+e\ln2$ and $2^{e+1}/U>1$.
Sum $O((1+e)2^e/U)$ using
$2^e/U=2^{\beta d}(2/3)^e/y$ to get (6).

Fix $0<b<c_0/\beta$ and take $b\beta<u<c_0$. On
$d\le b(\log(a+2))^2$ we have $a+1-d\ge a/2$ for large $a$.
For each $d$ the reciprocal weight of the cuts is bounded by
(6). Apply (2) and sum geometrically in $d$. Writing $B=\log(a+2)$,
we get
$$
            W_P(a,y)\ll_b y^{-1}2^{-(u-b\beta)B^2+O_b(B)}
$$
with $u$ chosen at the midpoint, enlarging the constant for
bounded $a$. At each $a$ and $2^m\le y<2^{m+1}$ a crossing has
$y<3^K2^{-a}\le y+1/3<2^{m+1}$, so there are at most two
possible $K$, each determining at most one integer $y$.
Their reciprocal sum above $2^n$ is $O(2^{-n})$. A single
terminal there also has $1/y\le2^{-n}$. Summing in dyadic
blocks of $a+2$ proves (1), for example with $c=(u-b\beta)/2$.
To see that $3/16$ is admissible, $3^{200}<2^{317}$ and
$400^{100}<2^{227}83^{100}$ give $\beta<117/200$ and
$\log D_0<227/100$. Hence $4\beta\log D_0<16/3$.

## 3. A large contribution requires many odd departures

We prove (3) and (4) together. Use the following parameters,
rounding $A$ down.
$$
\begin{array}{c|ccc}
 & A & r & P\\ \hline
 (3)&2^{-21}M^{3/2}/\sqrt{\log M}&\lceil2048\log M\rceil&
       \text{all cuts}\\
 (4)&N^{1/64}&\lfloor3M/4\rfloor&
       a-d+h\le M/5\ \text{or}\ d-h\le r .
\end{array}
$$
Every crossing is aligned since $\log(1+1/(3y))\le1/(3y\ln2)$.
Fix an aligned $a,y$, $0\le a\le A$. Only $d\le a+1$ contributes.
For a cut $z$ write $s_i$ for its odd count through $i$ steps,
$t=s_d$, $g_i=i-\theta s_i$, and take the first maximizer $h$
of $g_i$ on $0\le i\le d$. The affine formula from each $i$ gives
$$
         y2^{g_d-g_i}-T^iz
         =\frac13\sum_{\substack{i\le j<d\\ T^jz\ {\rm odd}}}
                         2^{g_j-g_i}.                              \tag{7}
$$
In each nonempty group with $a,y,d,t,h$ fixed and $P$ satisfied,
let $G$ be the largest $g_h$ attained. The count $s_h$ can vary.
All starts lie in an interval of length at most $d2^G$ ending
at $y2^{g_d}$. Here $G\ge0$ and $G-g_d\le\beta(d-h)$.
As $(A+2)2^{\beta(A+1)}=o(2^N)$, the left endpoint is at
least $y2^{g_d}/2$ for large $M$. The jumps are bounded by (2).
Hence this group costs at most a constant times
$$
                      (d+1)2^{G-g_d}/y .                          \tag{8}
$$

Discard every $n\in[N,2N)$ admitting even one such cut with
$$
                    2^{g_h-g_d}/y>2^{-n}2^{\beta r}.              \tag{9}
$$
It must have $d-h>r$ and $n\le\log y<n+\beta(A+1)$. Put
$$
              k=K-t+s_h,\qquad B=a-d+h.
$$
Then $-1\le B\le a$, and in (4) necessarily $B\le M/5$.
We have $|3^K2^{-a}-y|\le2y2^{-n}$ for large $n$. At $h$
the error is multiplied by $2^{g_d-g_h}$ and so is smaller
than $2\cdot2^{-\beta r}$. By (7),
$$
 T^h z=\lfloor3^k/2^B\rfloor+j,\qquad |j|\le A+5 .
$$
Also $|n-\theta k|\le6(A+2)$ and $0\le k<4N$ for large $M$,
since $\theta k=\log y+a-\theta(t-s_h)+O(2^{-n})$.

Maximality at $h$ forces at least $r/\theta$ odd departures in
the next $r$ steps. Each parity word determines a unique residue
modulo $2^r$. Indeed adding $2^i$ leaves the first $i$ bits
unchanged and flips the next, as the numerator of the slope at
that time is odd. There are at most $2^{.95r}$ allowed residues:
under independent bits of mean $p=1/\theta>1/2$, each allowed
word has probability at least $2^{-rH_2(p)}$ with $H_2$ binary
entropy. Here $p>200/317$ and $H_2(200/317)<.95$ by
$$
 317^{20\cdot317}<2^{19\cdot317}200^{20\cdot200}117^{20\cdot117}.
$$
Thus for $B\ge0$ and fixed $B,j$ the top $r$ bits of $3^k$
modulo $2^{B+r}$ belong to at most $2^{.95r}$ blocks.

## 4. Counting the discarded exponents

First, if $H=B+r\le M$ and $B\ge0$, any prescribed block of
$r$ top bits costs $O(N2^{-r})$ values of $0\le k<4N$.
The order modulo $2^H$ is $2^{H-2}$ for $H\ge3$, by repeated
squaring from $\nu_2(3^{2^j}-1)=j+2$ for $j\ge1$. Count
$2^{H-r}$ residues in the block over complete periods.
For $B=-1$ the expression is $2\cdot3^k$, so any prescribed
residue fixes at most one residue for $3^k$ modulo $2^{r-1}$,
with the same cost. This covers (4) since $M/5+r\le M$.

Only (3) needs $H>M$. In its range $H\le A+r\le
2^{-20}M^{3/2}/\sqrt{\log M}$ eventually. Test each frequency
$1\le f<2^r$ at modulus $2^H$. Write $w=\nu_2(f)$,
$b'=H-w$, $l=\lfloor M/2\rfloor$. Split the $4N$ exponents
into intervals of $2^l$ successive exponents. At origin $k_0$
the summands are
$$
       \exp\left(2\pi\mathrm{i}\,
          (f/2^w)3^{k_0}3^i/2^{b'}\right),\quad 0\le i<2^l .
$$
Apply [[../library/korobov_1972_sbornik/theorem_4|Korobov, Theorem 4]]
with $p=2$, $q=3$, odd numerator, $\tau_0=1$, $\mu=1$,
and parameter $\nu_2(3^2-1)=3$ in his (7).
We have $b'>M-r>36$ and $1.5<b'/l<b'/24$ eventually.
The modulus of each normalized sum, and hence of their average,
is less than
$$
 3\cdot2^{-l^3/(3000000(b')^2)}\le 3M^{-13000},
 \qquad 2^{40}/(27\cdot3000000)>13000 .
$$
For a block on the circle of length $1/U$, $U=2^r$, center
the kernel $U^{-1}|\sum_{j=0}^{U-1}\exp(2\pi\mathrm{i}jx)|^2$
at its midpoint. The sine formula gives at least $4U/\pi^2$
throughout the block. On $3^k/2^H$ its average is at most
$1+6U M^{-13000}$ by expansion. Thus each block again costs
$O(N2^{-r})$ exponents.

For fixed $B,j$ there are now $O(N2^{-.05r})$ possible $k$.
Each fixes $n$ to within $O(A+2)$ by the bound on $|n-\theta k|$.
Count $O(A+2)$ choices of $j$ and either $O(A+2)$ choices of
$B$ in (3) or $O(M)$ in (4). The count does not require fixing
$a,d,t,h$ separately. This gives respectively
$$
 O((A+2)^3N2^{-.05r})=O(N M^{-80}),\qquad
 O(M(A+2)^2N2^{-.05r})=O(N^{1-1/200}).
$$
For the latter use $.05(3/4)-2/64=.00625>.005$.

## 5. Summing the groups

At a remaining exponent, (9) fails even for the cut attaining
$G$ in (8). At a single terminal sum over $a,d,t,h$ to get
$O((A+2)^5 2^{\beta r-n})$. For the crossing sum, use this
bound per octave through octave $n+A+2$, since there are at
most two targets per $a$ per octave. Above that range use (8)
with $G-g_d\le\beta(A+1)$ and the actual $1/y$. Geometric
summation absorbs $2^{\beta(A+1)}$ there. The combined bound
is $O((A+2)^6 2^{\beta r-n})$. This proves (3) and (4)
since $2048\beta<1200$ and $6/64+.59(3/4)<3/5$.
The exceptional proportions tend to zero also on initial
intervals by summing over the dyadic blocks.

## 6. A terminal on a fixed escape

For clarity, take an odd escaping start and its successive odd
sites $y_i$. Let $\eta_i=\sum_{j\ge i}\log(1+1/(3y_j))$.
By L14003, Section 5, $\eta_i\to0$ and $\eta_i\ll R(i)$,
where $R(i)$ is the remaining density of visitors. In fact
$\eta_i\ge\log(1+1/y_i)\ge1/y_i$. To see the first inequality,
expand the product over the next $m$ odd returns after multiplying
by $y_i$. Each successive odd contribution has numerator at least
$2^j$ at denominator $3^{j+1}$ for $0\le j<m$, since there is at
least one halving at each return. The sum tends from below to at
least one. The second inequality is concavity on $[0,1]$.

Set $I=\min\{i:\eta_i\le2^{-n}\}$. Then $y_I\ge2^n$ and
$\eta_I>2^{-n-1}$ for large $n$ since $y_i\le2y_{i-1}$ gives
$\eta_{i-1}\le2\eta_i$. Thus $R(I)\log(1/R(I))\gg n2^{-n}$
by eventual monotonicity of $u\log(1/u)$ near zero.
Over the shift from zero up to but excluding $\eta_I$, the
jumps of the old comparison at $y_I$ are
$Q_{a+1}(y_I)-Q_a(y_I)$ at
$\theta K-\log y_I-a$ strictly inside this interval, by the
ceiling in L14003. The term $a=-1$ costs at most $1/y_I$,
and earlier terms vanish. Each $a\ge0$ occurs at most once
and is aligned. Hence the indicated parts of the absolute jump
sum in (1), (3) and (4) are negligible compared with
$R(I)\log(1/R(I))$ on the respective sets of exponents.
The onset of this comparison can depend on the escape.
No estimate here bounds the full displacement.
