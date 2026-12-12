---
name: theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_proof
desc: |
  A random number of odd steps makes the output laws from different
  heights close. Logarithmic averaging then gives the mass at each
  tilted minimum by counting inverse words without fixing their time.
  These masses give a finite decoder for an invariant set.
tags: []
sources: []
created: 2026-12-12T00:20:07Z
updated: 2026-12-12T00:20:07Z
---

# theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_proof

[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|..]]

***

We prove [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778, the limiting law and decoder]].
The only input from another claim is
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756(a1), the two joint digit estimates (E2) and (E3)]].
We use neither a density theorem nor the existence of a bound on
the time to reach 1.

## The statistic

Use $T(x)=x/2$ for even positive integers and $(3x+1)/2$ for odd ones.
Put $c=1/128$, $\theta=\log_2 3$, $\beta=2-\theta$. Write $P(x)$ for
the state $T^h x$ at the first minimum of $2^{ch}T^h x$ over $h\ge0$.
It suffices to inspect $0\le h\le128\lfloor\log_2 x\rfloor+128$.
Compare the integers $2^h(T^h x)^{128}$. Every minimizing state is
odd, since halving beats the tilt. Every $z=P(x)$ satisfies
$2^{ci}T^i z\ge z$ for all $i\ge0$. Call these odd integers heads.
Conversely a head satisfies $P(z)=z$. Call a head fertile if
$3\nmid z$. If the first minimum occurs at time $h$, then for
$0\le r\le h$ we have $P(T^r x)=P(x)$. Cutting at $r$ multiplies
every remaining tilted value by the same factor $2^{-cr}$, so
the minimizing state is unchanged.

## An odd block

Let $S$ take one odd state to the next odd state. Use independent
positive gaps of masses $\Pr(g_i=a)=2^{-a}$ and put
$$
 H_j=\sum_{i=1}^j g_i,\qquad
 Y_j=\sum_{i=1}^j 3^{i-1}2^{-H_i},\qquad
 R_j(v)=3^j\Pr(Y_j\equiv v\bmod 3^j).
$$
In congruences invert two modulo the indicated odd modulus. Write
$\operatorname{av}$ for the mean over a full period. In particular
$\operatorname{av} R_j=1$.

Fix a large integer $n$, and put $f=\lfloor n^{1/5}\rfloor$.
Take a block of $s$ odd steps with $s$ comparable to $n$ and
$s\le n/500$. At its entrance take odd integers up to $X=2^a$ in
any one class $b\bmod 3^e$, uniformly, with $a\ge n/5$ and $0\le e\le f$.
The joint law of the time and the output is within $O(n^{-3/10})$
in total variation of the following law.

1. Take time $H_s$. On $H_s>6s$ use an arbitrary output.
2. Otherwise draw $v\bmod 3^f$ with probability $3^{-f}R_f(v)$.
   Draw uniformly among odd integers in that class up to
   $3^s2^{-H_s}X$.

To prove this, read the actual gaps in reverse order. For a fixed
word with total $h$ the odd outputs are precisely the odd integers in
$$
  (Y_s,Y_s+3^s2^{-h}X],\qquad
  Y_s+3^s2^{-h}b\bmod 3^{s+e}.
$$
Indeed inverting one step replaces $u$ by $(2^g u-1)/3$.
The congruence gives integrality at each step by reducing first
modulo three and then canceling three. The result is odd, and
the odd endpoint forces the exact forward valuation. Conversely
the affine formula gives the interval and class. Each positive
integral inverse of a positive odd state stays positive.

For $h\le6s$ remove the shift of the interval and give each word
mass $2^{-h}$. This costs in total
$O(2^{6s}3^e(1+(3/2)^s)/X)$ by counting the endpoints for each
word, since $Y_s\le(3/2)^s$ and the unrounded progression counts
have ratio $2^{-h}$ to the input count. The discarded mass is
exponentially small by the geometric moment bound and the same
count on the retained words. By (E2), keeping the time and the
first $f$ ternary digits and making the other digits uniform costs
$O_D(n^{-D})$ for every fixed $D$. Here $e\le\sqrt s$ for large
$n$, and the shift depending on $h$ fixes the low digits.
The uniform lift gives the uniform coarse progression at exponentially
small cost by counting its points in the fine classes.

Finally replace the contribution of the first $f$ gaps to the
total by an independent copy. Conditional on both prefixes the
remaining sum has a unimodal negative binomial law with maximum
$O(s^{-1/2})$, by its binomial formula and Stirling's bounds.
Translating a unimodal probability on the integers by $l$ changes
it in total variation by at most $|l|$ times its maximum. Thus
the replacement costs $O(f/\sqrt s)$ and leaves the low digits
independent of the time, as asserted.

We also use a full shell $[X,2X)$ with masses proportional to $1/x$,
or $[uX,vX)$ with uniform masses for fixed $1\le u<v\le2$. The
same estimate holds with the interval scaled by $3^s2^{-H_s}$ and
the same weighting rule. Its constant may depend on $u,v$.
For a uniform subinterval subtract the two
cumulative counts, using the same $s,f$. For a logarithmic shell,
multiply each cumulative law up to $w\in[X,2X]$ by its input count
divided by $X/(2\cdot3^e)$. This is $w/X$ up to exponentially
small error. It cancels the dependence on $w$ in the output
normalizer since the latter is $3^s2^{-h}w/(2\cdot3^f)+O(1)$.
Subtract at $X$ and mix the intervals using
$X/x=1/2+\int_x^{2X}X\,dw/w^2$. The total error has the same
order. This argument also shows that one may sample a continuous
real position in the scaled interval by the stated rule and round
down to the chosen odd progression, at exponentially small cost.

## Comparing two heights

Let $n\le m\le4n$ be integers. Sample $x$ in $[2^m,2^{m+1})$
with masses proportional to $1/x$. We will show that the law of
$P(x)$ is within $O(n^{-1/6})$ of one law independent of $m$.
The comparison also holds with error $o(1)$ for ordinary uniform
sampling on any fixed relative subinterval.

Remove the initial $v$ powers of two. The event $v>n^{1/5}$
costs $O(2^{-n^{1/5}})$ by counting multiples. Conditional on
$v$ the odd input has log height $a=m-v$ and the same rule of
sampling. Choose independently
$$
 J=\left\lfloor\frac{a-7n/10}{\beta}\right\rfloor,\qquad
 D=\lfloor n^{2/3}\rfloor,\qquad U\text{ uniform on }\{0,\ldots,D-1\}.
$$
Use $J+U$ odd steps. For a later comparison continue to a total
of $J'=\lfloor(a-n/4)/\beta\rfloor$ odd steps. Divide each of
the two portions into 8192 blocks of lengths as equal as possible.
All lengths are comparable to $n$ and below $n/500$ for large $n$.

The block estimates apply successively, retaining all previous
times. In the ideal process take independent totals for the blocks
and retain the last residue as the input class for the next block.
All block totals differ from twice their lengths by at most
$n^{3/5}$ except on an event of probability $O(n^{-1/5})$ by the
variance bound. Along these branches all lower log endpoints
are at least $n/4-O(n^{3/5})$. The total error is bounded by the
sum of the block errors and the probability of a discarded branch.
This follows by contraction under probability kernels, applying each
new comparison to the ideal conditional law. It gives both the
first endpoint law and, in a separate application, the final endpoint
and all the times. The two endpoint laws need not be coupled to each
other in the ideal process.

In the true process, through the first portion every state exceeds
$2^{3n/5}$ except for the stated errors. At block boundaries use
$T^h u\ge3^k2^{-h}u$ for $k$ odd departures, and inside a block
use worst-case halving over at most $6s$ steps. At the final
boundary the log height is at most $n/4+O(n^{3/5})$ and total
time, including $v$, is below $20n$ for large $n$.
Since $1/4+20c<3/5$, the first minimum is strictly after the
first portion. Thus it suffices to evaluate $P$ at the first
endpoint. All these probability errors are $O(n^{-1/5})$.

For the first endpoint, draw the residue independently as before.
Before rounding, the real log position has the law
$$
 a+\theta(J+U)-H_{J+U}+V,                                      \tag{1}
$$
where $V$ is independent and uniform on $[0,1)$ for logarithmic
sampling. For the ordinary subinterval it has a fixed density
proportional to $2^v$ on the corresponding subinterval of $[0,1)$.
Replace $H_{J+U}$ by $H_J+2U$. The expected absolute centered
change in the last $U$ terms is $O(\sqrt D)$ and the distribution
of $H_J$ absorbs it at cost $O(\sqrt{D/n})$ by unimodality.

When $V$ is uniform, the density of $V-H_J$ is a step function
with total variation as a function bounded by twice the peak
mass of $H_J$. Thus replacing $U$ in $-\beta U$ by a continuous
uniform on $[0,D)$ costs $O(n^{-1/2})$. Translation of the
resulting uniform interval by the remaining noise costs
$O((1+\sqrt n)/D)$ in expectation. Here
$0\le a-\beta J-7n/10<\beta$. We have obtained, up to total
variation $O(n^{-1/6})$, the uniform real log position on
$$
                 [7n/10-\beta D,7n/10].
$$
The independent residue and the rounding kernel are common to
all $m$. On any discarded nonpositive rounded output set the
statistic to 1. This proves the comparison.

For an ordinary subinterval, group $U$ into consecutive packets
of $q=\lfloor n^{1/4}\rfloor$ values, dropping a final incomplete
packet at cost $O(q/D)$. Conditional on a packet starting at $u_0$,
replace $V-\beta(U-u_0)$ by its fractional part, at cost
$O(q/\sqrt n)$ by absorbing the integer shift in $H_J$.
The average of the $q$ translated densities modulo one tends to
the constant one in $L^1$. Indeed $\beta$ is irrational by unique
factorization. For a trigonometric polynomial each nonconstant
mode averages to zero by the geometric sum. Approximation in
$L^1$ gives the assertion for the fixed density. The same reduction
works for a uniform $V$, so the two endpoint laws differ by $o(1)$.

Comparing successively doubled heights and summing the geometric
tail now proves total variation convergence of the logarithmic
shell laws of $P$ to a probability $\pi$, with error $O(n^{-1/6})$
at height $n$. Intermediate heights use the comparison to a common
height. The finite laws have computable rational masses. Some
positive integer bounds the absolute error constant, so there
exists an algorithm approximating $\pi$ in total variation to any
prescribed accuracy. This existence assertion supplies no practical
constant. The same limit holds for ordinary uniform inputs up to
$X$, by summing complete shells and approximating the last partial
shell by a fixed finite mesh before sending its mesh size to zero.

## Counting inverse words without prescribing a clock

We next show $\pi(z)\asymp 1/z$ for every fertile head $z$.
The argument averages over log heights, so it needs no local
limit estimate for the return time. With $w_j=3^j2^{-H_j}$ the
odd starting point of a reverse word at $t$ is
$$
             x_j=(t-Y_j)/w_j,\qquad
             t\equiv Y_j\pmod{3^j}.
$$
For a family of prefixes of length $p$ let $K_p F(t)$ sum
$w_p F(x_p)$ over its admissible words at $t$. When $F$ is
periodic modulo $3^Q$ and nonnegative, the mean of this expression
over $t\bmod 3^{p+Q}$ for a selection depending only on the word
is its selection probability times $\operatorname{av}F$. Each
word is admitted in one class modulo $3^p$ and the remaining
digits give each output residue once. The unrestricted operator
takes $R_q$ to $R_{p+q}$ by splitting the series.

For fixed $H_p=h$ and $Y_p\le B$, the sum at a given $t$ is at most
$$
              (B+3^{p+Q}2^{-h})\operatorname{av} F.              \tag{2}
$$
Indeed the integers $2^hY_p$ are distinct. Subtract the last
term $3^{p-1}$ and read the valuation of the remainder to get
the last gap, then repeat, with the first gap given by the total.
For each output class the integer is fixed modulo $3^{p+Q}$,
and lies in $[0,2^h B]$. This proves (2).

Take a sufficiently large integer $p_0$, then $q_i=\lfloor
p_i/1000\rfloor$ and $p_{i+1}=p_i+q_i$. Use nested prefix tests
with $w_{p_i}\le2^{-c p_i}$ and $Y_{p_i}\le B$ for a fixed $B$.
Write $K_i$ for the selected operator at length $p_i$.
For $Q\le q_i+q_{i+1}$, (2) summed over $h\le 10p_i$ costs
$O_B(p_i)\operatorname{av} F$, since $\theta Q<c p_i$.
For larger $h$ even dropping all congruences and using
$\max F\le3^Q\operatorname{av}F$ costs at most
$$
       3^{p_i+Q}\Pr(H_{p_i}>10p_i)\operatorname{av}F,
$$
exponentially small by $\mathbb E(4/3)^{g_1}=2$.

For the upper bound use prefix tests $w_j\le2^{-c H_j}$
at every $1\le j\le p_i$. These imply
$Y_{p_i}\le B=\sum_{j\ge1}2^{-cj}/3$. They are necessary for
the path to have its first tilted minimum at $z=t$ after these
and possibly more reverse steps. Indeed each earlier odd state
satisfies $x_j>2^{c H_j}t$. Put $M_i=K_i R_{q_i}$. Dropping the
next block's test gives
$$
 M_{i+1}\le K_i R_{q_i+q_{i+1}}
           \le M_i+O_D(p_i^{-D})
$$
for every fixed $D$, by (2) summed as above and (E3) with an
arbitrarily high power. Thus $M_i$ is uniformly bounded, since
the initial operator is bounded and $p_i$ increases geometrically.
For any $j$ between $p_i+q_i$ and $p_{i+1}+q_{i+1}$ the total
weight with the necessary tests is at most $K_i R_{j-p_i}$,
again within $O_D(p_i^{-D})$ of $M_i$. Bounded $j$ costs at
most $3^j$. This gives a uniform upper bound at every length.

For a matching lower bound use different prefix tests. Select the
first $p_0$ gaps with total at least $19p_0/10$ and offset at most
$B_0$, of joint probability at least $3/4$ for fixed large $B_0$
and all large $p_0$. Indeed $H_{p_0}$ has mean $2p_0$ and variance
$2p_0$, and
$\mathbb E\sqrt{Y_j}\le\sum_{l\ge1}3^{(l-1)/2}(2\sqrt 2-1)^{-l}$
is bounded. On each subsequent complete block require total at least
$19q_i/10$. The offset then stays below $B_0+1$ even through an
arbitrary last block of length at most $q_i+q_{i+1}$. The offset
added after $p_i$ is bounded by
$3^{p_i}2^{-19p_i/10}(3/2)^{q_i+q_{i+1}}$, summable from large
$p_0$. All complete heads have $w_{p_i}\le2^{-c p_i}$.

For these selections the comparison of $M_{i+1}$ and $M_i$
holds in absolute difference. Removing a block failing the new
total test costs exponentially little in its length in mean at
the input to $K_i$, by the operator mean identity and the geometric
moment bound. The summed bound (2) again makes this negligible
pointwise. Choose $p_0$ so the total errors are below $1/8$.
Since $\operatorname{av} M_0\ge3/4$, there is a fixed class
modulo $3^{p_0+q_0}$ on which $M_0\ge3/4$. On every lift of this
class the selected mass $K_i R_{j-p_i}$ is at least $1/2$ for all
large $j$ in the indicated ranges. We can impose $H_j\le10j$
and still keep at least $1/3$, since $3^j\Pr(H_j>10j)$ decays
exponentially.

Choose $a$ so $t=(2^a z-1)/3$ belongs to that class and
$$
       t-(B_0+1)>2^{ca+2p_0}z.
$$
The exponents solving the congruence form a progression of fixed
step because 2 generates the units modulo powers of three.
Indeed 2 has order two modulo three and $v_3(4^{3^r}-1)=r+1$
by cubing. The size condition holds for all sufficiently large
$a$ uniformly in $z$, so the chosen $a$ has an absolute upper
bound. For every reverse prefix of length $k\ge p_0$ of a selected
word, the preceding completed head gives
$H_k\ge(19/10)k/(1+3/1000)$, hence $(1-c)H_k>\theta k$.
For $k<p_0$ use $(1-c)H_k-\theta k>-2p_0$.
It follows that every earlier odd state
$(t-Y_k)2^{H_k}/3^k$ exceeds $2^{c(a+H_k)}z$.
Intervening even states also satisfy the strict inequality with
their own remaining times since halving decreases the tilted value.
Thus all these paths have first tilted minimum at $z$, including
when $z$ is on a cycle. No two lengths or words give the same
starting point, by uniqueness of that first minimum.

## From weights to frequencies

Under weights $1/x$ on $1\le x\le2^N$ normalized by their sum,
the limit law is also $\pi$ by the shell convergence. For $z>2B$
each admissible odd start in the upper count has $1/x\le2w_j/z$,
and $j\le128N+128$. Thus the sum is $O(N/z)$. Initial factors
of two cost at most a factor of two in harmonic mass. Bounded
$z$ are covered by increasing the constant. Conversely the selected
starts in the lower count have $1/x\ge w_j/t\gg w_j/z$ and
$x\le 2^{10j}t$. For fixed $z$ all sufficiently large $j\le N/20$
are therefore available as $N$ tends to infinity. This gives a
lower sum $\gg N/z$. The normalizer is asymptotic to $N\log 2$,
with natural logarithm. Finally a minimizing state divisible by
three must be the initial odd part, since an odd step enters the
units. Each such fixed value has zero limiting frequency.
This proves the support and mass assertions.

## Reading an invariant set from its density

For $x\in B\Longleftrightarrow T x\in B$ we have
$\mathbf1_B(P(x))=\mathbf1_B(x)$. Hence $\delta(B)=\pi(B)$.
An oracle for membership in $B$ computes this number to any
accuracy by the finite approximations of $\pi$. For a computable
enumeration of $B$, the measures of its finite portions give
rational lower approximations tending to $\delta(B)$ by taking
running maxima of certified lower bounds.

Given $x\le2^b$, remove powers of two and if necessary take one
odd step to reach a unit $u\le 2x$. Then $z=P(u)$ is fertile,
$z\le2^{b+1}$ and $x\in B$ exactly when $z\in B$. Fix a positive
rational $a_0$ such that $\pi(z)\ge a_0/z$ on fertile heads.
Given an upper bound $v$ within $a_0 2^{-b-2}$ of $\delta(B)$,
enumerate a finite portion $F$ of $B$ until
$v-\pi(F)<a_0 2^{-b-1}$ is certified. At each stage use a lower
approximation to $\pi(F)$ within $a_0 2^{-b-4}$. Since $\pi(F)$
tends to $\pi(B)$, the test succeeds at a finite stage.
No missing member can be one of the indicated $z$, since its
mass alone would contradict this inequality. Testing $z\in F$
therefore decides all the required answers. The same procedure
works for every enumeration with the same precision overhead.
For the basin of 1 use the enumeration by visits to 1. Simulating
the finitely many positive answers until arrival gives a common
deadline. This argument requires the supplied upper bound.
