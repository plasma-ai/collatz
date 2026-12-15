---
name: theory/models_computation/tao_power_rate/L13890_odd_return_prime_kernel/_proof
desc: |
  Count square roots before a visit to a bounded site.
  After that visit bound the ratios for one product of primes,
  then count the starts for each ratio.
tags: []
sources: []
created: 2026-12-15T12:32:10Z
updated: 2026-12-15T12:32:10Z
---

# theory/models_computation/tao_power_rate/L13890_odd_return_prime_kernel/_proof

[[theory/models_computation/tao_power_rate/L13890_odd_return_prime_kernel/_index|..]]

***

Use the notation of the
[[theory/models_computation/tao_power_rate/L13890_odd_return_prime_kernel/_index|statement]].
Write $\log=\log_2$, $\theta=\log 3$, $\alpha=2-\theta$,
$T_b=b/\alpha$ and $N=T_b+b^{2/3}$. One shortcut halves an even
input or sends an odd $a$ to $(3a+1)/2$. Thus $G_t$ is the time
of the odd site after $t$ odd departures. Write $J_j$ for the
number of odd departures in the first $j$ shortcuts.

At $x_t=1$ we have $xD_t=-3^t x^2$. Consider only $x_t>1$
from now on. Then $x_j\ge3$ for $0\le j\le t$ and
$$
 2^{G_t}x_t=x\prod_{j<t}(3+1/x_j)\le x(10/3)^t,\qquad
 |D_t|\le x(10/3)^t.                                            \tag{2}
$$
Replacing $w$ by $\min(w,b)$ only strengthens the lower bound.
Outside $o(X)$ starts we have $K(x)>X/\sqrt w$. Indeed write
$x=3^e K(x)d^2$ with $e\in\{0,1\}$. A failure requires
$d\ge w^{1/4}/\sqrt3$. Sum $2X/d^2$ over these integers.

## Two estimates for the return times

Put $t_0=\lfloor\sqrt{\log w}\rfloor$. Outside $o(X)$ starts,
uniformly for $t_0\le t\le N$,
$$
              \max_{s\le t}|G_s-2s|=o(t).                      \tag{3}
$$
Also, for each fixed $\epsilon>0$, outside at most $\epsilon X$
starts for large $b$, there is a visit to an odd $z\le C_\epsilon$
with
$$
     x_n=z,\qquad n=T_b+O_\epsilon(\sqrt b),\qquad
     G_n=2T_b+O_\epsilon(\sqrt b).                               \tag{4}
$$

For $t_0\le t\le b/10$ the first $b$ shortcut parities are fair after
the initial odd bit. They run through all such words once in
the odd sample. Indeed adding $2^j$ preserves the first $j$ bits
and changes the next one, since the endpoints differ by $3^{J_j}$.
By summing binomial tails, except on a set of probability $o(1)$,
$|2J_j-j|\le 2j^{3/4}$ from $\lfloor\sqrt{t_0}\rfloor$ through
$b$. Earlier times have error at most $\sqrt{t_0}$. Since
$J_{3t}>t$, each $G_s$ for $s\le t$ is below $3t$ and
$J_{G_s}=s$. This gives (3) in this range.

For longer times apply (3) of the
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|proof of L13790]]
at initial height $b+1$. Start on all integers through $2X$.
Restricting to our odd sample costs at most a factor four in
any exceptional probability. Write $B_j$ for the centered fair
walk with increments $\pm1$ and put
$$
 V_j=b+1-\alpha j/2+\theta B_j/2,\qquad
 \tau=\min\{j:V_j\le R\}.
$$
For large $R<b$ the comparison fails with probability
$O_L(R^{-L})$ for every fixed $L>0$. On success, up to $\tau$,
$2J_j-j=B_j+O((1+V_j)^{1/4})$. By time
$j_0=\tau+\lceil C R^{1/8}\rceil$ the actual state agrees with
the result of running $j_0-\tau$ shortcuts from an integer
at most $2^R$. In particular its logarithm is $O(R)$.
Dividing out any remaining twos costs $O(R)$ further steps.

Take $R=b^{1/3}$. The maximal inequality for the fair walk gives
$\max_{j\le6b}|B_j|\le b^{3/5}$ except with probability $o(1)$.
Since $2T_b<6b$, the stopping date is $2T_b+O(b^{3/5})$.
At $j_0$ the odd count is $T_b+O(b^{3/5})$. Through $j_0$
the discrepancy $|2J_j-j|$ is $O(b^{3/5})$. If an odd return
through $N$ occurs later, it uses $O(b^{2/3})$ more odd steps.
Starting at $a$ with $h$ odd steps, the duration is at most
$\log a+2h$ by $3v+1\le4v$ and positivity. Thus the discrepancy
through these returns is $O(b^{2/3})$, proving (3) for $t\ge b/10$.
For (4) instead take $R$ a sufficiently large constant and bound
the maximum of the walk by a sufficiently large constant times
$\sqrt b$. The two failure probabilities can be made as small
as required. At the next odd site at or after $j_0$ the state is
bounded and the two counts satisfy (4).

## Counting at dates through the transition

For every $t\le t_0$ we have $G_t\le3t_0$ on (3). A shortcut
word of length $h$ with $a$ odd departures sends $v$ to
$(3^a v+C)/2^h$ with $0\le C\le 3^h-2^h$, by induction.
So $|D_t|\le3^{G_t}+2^{G_t}<\sqrt w$ for large $b$.
Then $K(xD_t)\ge K(x)/K(D_t)>X/w$.

For $t_0\le t\le N$ write $G=G_t$, $y=x_t$, $D=D_t$ and
$U=2^{\alpha t}$. We work on the set in (3) so all errors below
are uniform. The identity
$$
 y=3^t x/2^G+\sum_{s<t}2^{G_s-G}3^{t-1-s}
$$
bounds the sum by $2^{o(t)}$ using a geometric series of ratio
$3/4$. As $U\le X2^{o(t)}$, this yields
$$
 y\le(X/U)2^{o(t)},\qquad |D|\le2^{2t+o(t)},\qquad
 \left|\frac{y-1}{x}-\frac{3^t}{2^G}\right|\le2^{o(t)}/X.        \tag{5}
$$

Fix $\delta=1/20$. For given $t,G$ and
$A\le g=\gcd(x,D)=\gcd(x,y-1)<2A$, the distinct reduced
fractions $(y-1)/x$ are spaced by at least $A^2/(4X^2)$.
By (5) there are $O(1+X2^{o(t)}/A^2)$ of them. Each permits
$O(A)$ starts since the reduced denominator times $g$ is $x$.
Sum over $A=2^{\delta t},2^{\delta t+1},\ldots$ up to the
bound on $y-1$ in (5). The geometric sums cost at most
$$
 O\big((X/U)2^{o(t)}+X2^{-\delta t+o(t)}\big).
$$
There are $O(t)$ choices of $G$ and the sum over $t\ge t_0$
is $o(X)$. Thus we may take $g<2^{\delta t}$.

For fixed $t,G,y$ and sign, $|D|$ runs injectively with spacing
at least $3^t$, so there are $O(1+U2^{o(t)})$ possibilities.
The cost of $d=v_3(y-1)>\delta t$ is at most
$$
 O\big((X/U)2^{o(t)}3^{-\delta t}(1+U2^{o(t)})\big)
$$
per $t,G$, since $y-1$ is a positive multiple of the indicated
power of three. This too sums to $o(X)$. Otherwise $v_3(D)=d$ and
$$
 |D|/3^d=k v^2,\qquad k=K(D),\qquad 3\nmid kv.
$$
The left side belongs to a fixed unit class modulo $q=3^{t-d}$
for fixed $t,G,y$ and sign. Since $\theta(1-\delta)>1$ we have
$1\le v\le2^{t+o(t)}<q$. For each $k$ there are at most two
choices of $v$ by the square roots of a unit modulo a power
of three, hence at most two starts. Counting $k\le U2^{-\delta t}$
over the possible $y$ costs $O(X2^{-\delta t+o(t)})$ per $t,G$.
After these deletions, which again cost $o(X)$ in total,
$$
 K(xD)=\frac{K(x)K(D)}{\gcd(K(x),K(D))^2}
       \ge K(x)2^{(\alpha-3\delta)t}>X/w.
$$

## A bound for the number of ratios

Fix $\epsilon>0$ and choose one visit (4) for each start that
admits one. All $t>N$ are beyond this visit for large $b$.
Write $G=G_n$, $i=t-n$, $z_i=x_t$ and $H_i=G_t-G$. These
last two sequences are determined by $z$ alone. Put
$$
          r=\frac{D_t}{3^t x},\qquad \kappa=K(xD_t).
$$
For each fixed $\kappa$ the number of different $r$ is bounded
by an absolute constant, independent even of $\kappa$. We first
treat a bounded multiple of $b$ dates and then all larger dates.

For $i\le110b$ partition the range into a bounded number of
intervals of length at most $b/10$. Compare two observations
with the same $\kappa$ in one interval. Use primes for the
second observation. Put $l=\min(G_t,G'_{t'})$, $s=\min(t,t')$ and
$$
 A=3^{t'-s}x'D_t,\qquad B=3^{t-s}xD'_{t'} .
$$
They are odd and congruent modulo $2^l$, with $A/B=r/r'$.
Since $K(xD_t)=K(x'D'_{t'})$, their quotient is a rational
square times one of $1,-1,3,-3$. Reduction modulo eight forces
the multiplier one. Thus $A=c u^2$, $B=c v^2$ for a common
signed squarefree $c$ and positive odd $u,v$.

With $I=\min(i,i')$, (2) and (4) give
$$
 \begin{aligned}
 \log\max(|A|,|B|)
  &\le 2b+2+\log(10/3)(T_b+I+b/10+O_\epsilon(\sqrt b)),\\
 2l&\ge4T_b+2I-O_\epsilon(\sqrt b).
 \end{aligned}
$$
Indeed the extra power of three in each product raises the
exponent of $10/3$ at most to $\max(t,t')$. Since
$\log(10/3)<1.74$ and $T_b>2b$, the lower bound exceeds the
upper by more than four for large $b$. Hence $u+v<2^{l-1}$.
Now $2^l\mid(u-v)(u+v)$ and one factor has valuation one,
forcing $u=v$. There is only one ratio per interval.

### Arbitrarily late dates

We use the following specialization of Evertse and Ferretti,
*A further improvement of the Quantitative Subspace Theorem*,
Annals of Mathematics 177 (2013), p. 520,
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_2_1|Theorem 2.1]],
with the [[../library/evertse_ferretti_2013_quantitative_subspace/definitions|normalizations (2.4) to (2.15)]].
Fix a number field $F$ and at each place $w$ above $p$ use
$\|\cdot\|_w$ extending $|\cdot|_p^{a_w}$, where
$a_w=[F_w:\mathbb Q_p]/[F:\mathbb Q]$. Take an independent pair
of linear forms $L_{1w},L_{2w}$ over $F$ at each place, with at
most four distinct forms in total and determinant one at each
place. Let $\mathcal H$ be the product over places of the maximum
local norm of the determinants of any two of the distinct forms.
Take real weights $c_{jw}$ of finite support with
$c_{1w}+c_{2w}=0$ and $\sum_w\max_j c_{jw}\le1$.

With dimension two, form bound four and saving $1/100$, a list
of at most
$$
 10^6\,2^4\,2^{10}\,100^3\ln(1200)\ln(100\ln 12)
$$
proper subspaces suffices. For each real
$Q\ge\max(\mathcal H^{1/4},2^{100})$ some member contains all
points $(u,v)\in F^2$ satisfying
$$
      \prod_w\max_{j=1,2}
      \big(\|L_{jw}(u,v)\|_w Q^{-c_{jw}}\big)\le Q^{-.01}.
$$
The list is fixed before $Q$ varies. Only this large parameter
statement is used.

Take $t\ge200+100\log x$, which covers $i>110b$ for large $b$.
Put $Q=2^t$, $e=t\bmod2$ and write
$$
 3^e xD_t=c u^2,\qquad v=x3^{(t+e)/2},\qquad r=c(u/v)^2
$$
with $c$ signed squarefree and $u$ a positive integer. Both $u,v$
are odd. The four possible values $\pm\kappa,\pm3\kappa$ for $c$
are distinct modulo eight. Since $r\equiv-1\bmod 8$, this fixes
$c$ for the entire family with the given $\kappa$.
Take $\zeta^2=-1/c$ and $F=\mathbb Q(\zeta)$. At each place
above two use the valuation with $\operatorname{ord}_w(2)=1$.
The two integral factors $u\pm\zeta v$ have difference of
valuation one and product of valuation at least $t$, since
$$
      cu^2+v^2=3^e x(D_t+3^t x).
$$
One factor thus has valuation at least $t-1$. Split into at
most four choices for the signs over the places above two.
Within each choice take the following forms in variables $U,V$
and weights, multiplying each displayed weight by $a_w$.

* Above two use $U\pm\zeta V,V$ with the selected sign and
  weights $(-.495,.495)$.
* Above three use $U,V$ with weights $(.396,-.396)$.
* Elsewhere use $U,V$ with weights $(0,0)$.

The determinants are one. The weight sum of local maxima is
$.891$ since $\sum_{w\mid p}a_w=1$. The minors of the at most
four forms are among $0,\pm1,\pm\zeta,\pm2\zeta$. Therefore
$$
  \mathcal H\le2\prod_w\max(1,\|\zeta\|_w)
       =2\sqrt{|c|}\le2\sqrt{3x|D_t|}<Q.
$$
Here $x\le Q^{.01}/4$. By (2),
$|u|\le\sqrt{3x|D_t|}\le Q^{.879}$ and
$v\le x3^{(t+1)/2}\le Q^{.879}$, using
$10^{500}<2^{869}3^{500}$ and $3^5<2^8$.
This verifies the cutoff and bounds the archimedean contribution
by $Q^{.879}$. The product above two is at most $Q^{-.495}$
since $t-1\ge .99t$. Above three it is at most $Q^{-.396}$
since $|v|_3\le3^{-t/2}<Q^{-.792}$ by $2^{198}<3^{125}$.
All other factors are at most one. The total is at most
$Q^{-.012}$. Each subspace containing such a point fixes $u/v$,
as $v\ne0$. This proves the asserted absolute bound on ratios.

## Counting starts at a fixed ratio

Fix $r\ne-1$ and $z$. For any fixed value $y=z_i>1$ the equation
$$
      1+r=\frac{2^{G+H_i}(y-1)}{3^{n+i}x}                       \tag{6}
$$
determines $G+H_i$ by its valuation at two and hence determines
$3^{n+i}x$. Two distinct starts in $(X,2X]$ cannot differ by a
factor that is a power of three. Thus each eventually periodic
$z$ gives $O_\epsilon(1)$ starts per ratio. This includes paths
reaching one. There are only boundedly many such $z$ for fixed
$\epsilon$ and each visits finitely many sites.

It remains to consider an escaping $z$, whose shortcut states
are all distinct. Write $m_i=z_i-1$, $f_i=v_2(m_i)$ and
$L_i=H_i+f_i$. At an odd step of gap two we have
$4m_{i+1}=3m_i$, so $L_i$ is unchanged and $f_i$ drops by two.
The ratio in (6) and $\kappa$ are unchanged as well, since the
correction $D_t$ is multiplied by three. Replace each observation
by the last one on its stretch of such steps. This ends in finite
time. A gap one begins at $3\bmod4$ and a gap of at least three
at $5\bmod8$. Thus at each retained index $f_i$ is one or two,
respectively, and the label $L_i$ strictly increases at that step.
For the fixed ratio all retained labels satisfy
$$
                 L_i=v_2(1+r)-G .
$$
By (4) they lie in an interval of length $B=C\sqrt b$ with $C$
depending only on $\epsilon$.

### Large sites

Put $Y=2^{A\sqrt b}$, choosing $A>400\theta C$. Suppose two
distinct starts $x^{(i)},x^{(j)}$ have retained sites above $Y$
for this $r,z$. The indices differ by (6). Take $i<j$ and put
$h=H_j-H_i\le B+1$. The intervening shortcut word gives
$$
        0<|2^h m_j-3^{j-i}m_i|\le 2\cdot3^h.
$$
The strict inequality follows from the different labels.
The upper bound follows by subtracting $2^h-3^{j-i}$ from
the affine correction, which lies between zero and $3^h-2^h$.
Thus $d=\gcd(m_i,m_j)\le 2\cdot3^h$.

At every rational prime $p>3$, (6) equates the valuations of
$m_i x^{(j)}$ and $m_j x^{(i)}$. Choose $s$ among $i,j$
with smaller $v_3(m_s)$, choosing either in a tie. Then $m_s/d$
is prime to three and its odd part divides $x^{(s)}$.
Its power of two is at most four. Consequently
$$
          y-1\mid kx^{(s)},\qquad y=z_s>Y,\qquad
          1\le k\le B_0=8\cdot3^{B+1}.                          \tag{7}
$$

An escaping shortcut orbit visits $O(V^{.995})$ sites up to $V$.
Indeed take $l=\lfloor\log V\rfloor$. At most two such sites
have each specified parity word of length $l$ by binary lifting.
Words with more than $.55l$ ones account for
$O(2^l\exp(-l/200))$ sites by the binomial tail. All remaining
sites give endpoints at most $V3^{.55l}/2^l+(3/2)^l$ after $l$
steps by the affine bound. Those endpoints are distinct on escape.
Both bounds are $O(V^{.995})$. Summing over successive factors
of two now gives
$$
                \sum_{z_i>Y}1/(z_i-1)=O(Y^{-1/200}).
$$
For each $y,k$ in (7) at most $2Xk/(y-1)$ positive integers
through $2X$ are admissible, by counting multiples of
$(y-1)/\gcd(k,y-1)$. Delete all these starts over the bounded
set of escaping $z$. This costs
$O_\epsilon(X B_0^2Y^{-1/200})=o_\epsilon(X)$ independently
of the ratios. At most one large-site start now remains per $r,z$.

### Small sites

For an escaping $z$ there are at most $Y$ indices with
$1<y=z_i\le Y$. If $K(xD_t)\le X$ and $K(x)>X/\sqrt w$, then
$$
     K(D_t)\le\sqrt w\,\gcd(x,D_t)^2\le bY^2
$$
because $\gcd(x,D_t)\mid y-1$. Fix $i,n,G$ and the sign of $D_t$.
Now $t=n+i$ and $G_t=G+H_i$ are fixed. Put
$d=v_3(y-1)=O_\epsilon(\sqrt b)$ and $q=3^{t-d}$. We have
$t\ge2b$ for large $b$. As in the initial count,
$|D_t|/3^d=K(D_t)v^2$ lies in one unit class modulo $q$, with
$$
              v\le\sqrt{2X(10/3)^t}<q
$$
by (2), since $b/t\le1/2$ and $d/t=o(1)$. Each $K(D_t)$
therefore gives at most two starts. There are $O_\epsilon(b)$
pairs $n,G$ by (4). The total cost for all these small sites
and all kernels up to $X$ together is
$O_\epsilon(b^2Y^3)=o_\epsilon(X)$.

## Conclusion

After the deletions the late dates cost $O_\epsilon(1)$ starts
per $\kappa\le X$, by the ratio bound and the counts for periodic
and escaping paths. Summing over $\kappa\le X/w$ gives at most
$\epsilon X+o_\epsilon(X)+O_\epsilon(X/w)$ exceptions including
all earlier deletions. Let $b$ tend to infinity and then
$\epsilon$ decrease to zero. This proves (1).

For fixed $c>0$ choose an odd integer $d$ with $2/d^2<c$.
A positive fraction of the sample are multiples of $d^2$
congruent to three modulo four. Then $x_1>1$, $D_1=-1$
and $K(xD_1)=K(x)\le x/d^2<cX$.

If all starts reach one, take $w=b$ and use the first visit.
Conversely the small-product hypothesis and (1) imply that only
$o(X)$ odd starts in each interval miss one forever. Combining
two consecutive intervals gives the same vanishing fraction
in $(X/4,X)$. Apply
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
with ternary exponent zero to conclude positive convergence.
