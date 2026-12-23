---
name: theory/models_computation/tao_power_rate/L14389_biased_affine_overlaps/_proof
desc: |
  Rational representatives of the slope control long stretches
  away from slope one. At slope one the number of common odd
  letters controls the next displacement. Two consecutive blocks
  then distinguish slopes close to a power of three.
tags: []
sources: []
created: 2026-12-23T02:34:56Z
updated: 2026-12-23T02:34:56Z
---

# theory/models_computation/tao_power_rate/L14389_biased_affine_overlaps/_proof

***

We prove the [[theory/models_computation/tao_power_rate/L14389_biased_affine_overlaps/_index|affine moment and description bounds]]
directly from the parity bijection and the product law of the letters.

## The moment

Write $R_n=\mathbb Z/2^n\mathbb Z$ for $n\ge1$. Use the shortcut
$T(x)=(3^e x+e)/2$ with $e=x\bmod 2$. Write $X_t=T^t X$,
$e_t=X_t\bmod 2$ and $J_t(X)=\sum_{i<t}e_i$, starting at $i=0$.
Each step uses one bit of precision. The first $n$ letters
determine $X\in R_n$ and conversely. Indeed the two lifts of a
residue from $t$ to $t+1$ bits give states at time $t$ differing
by the odd number $3^{J_t(X)}$ modulo two.

For $0<p<1$, $p\ne1/2$, set
$$
 \mu_n(X)=p^{J_n(X)}(1-p)^{n-J_n(X)},\qquad f_n(X)=\sqrt{\mu_n(X)}.
$$
The letters under $\mu_n$ are independent with probability $p$ of
one. For an odd slope $a$ and an intercept $B$ put
$$
 A_n(a,B)=\sum_{X\in R_n} f_n(X)f_n(aX+B).
$$
This is the Hellinger affinity. We seek an integer $Q>0$
and a finite $C$ such that for every $n\ge1$
$$
 \sum_{a\in R_n^\times}\sum_{B\in R_n} A_n(a,B)^Q\le C.       \tag{1}
$$
Each residue occurs once in its sum. The identity contributes one.
At $p=1/2$ every summand is one. The constants can be chosen in
common for $p$ in any fixed nonempty compact subset $I$ of
$(0,1)\setminus\{1/2\}$. Use
$$
 p_*=\max_{p\in I}\max(p,1-p),\quad \beta=-\log p_*>0,\quad
 \rho=\max_{p\in I}2\sqrt{p(1-p)}<1,\quad
 \sigma=\min_{p\in I}p(1-p)>0.
$$
Unmarked logarithms are natural. Write
$H_2(x)=-x\log_2 x-(1-x)\log_2(1-x)$ for binary entropy.

## The pair law

For fixed $a,B$, write $Y=aX+B$ and use primes for the letters
of $Y$. Give each pair the mass $f_n(X)f_n(Y)$, and denote the
resulting measure by $\nu$. Its total is $A_n(a,B)$. Write $\Pr$
for the law obtained by drawing $X$ under $\mu_n$. Since $X\mapsto Y$
is a permutation, Cauchy gives $\nu(E)\le\sqrt{\Pr(E)}$ for every
event $E$. In particular the total mass is at most one.

With $\Delta_t=J_t(Y)-J_t(X)$ one has
$$
 Y_t=\alpha_t X_t+B_t \pmod{2^{n-t}},\qquad \alpha_t=a3^{\Delta_t}.
$$
Negative powers of three are taken by inversion. Starting at
$B_0=B$, the update is
$$
 2B_{t+1}=3^{e'_t}B_t+e'_t-\alpha_{t+1}e_t \pmod{2^{n-t}}.
$$
Thus the past fixes $B_t$. Its parity decides whether the two
letters at $t$ disagree. Given both prefixes of length $t$,
the suffix relation is again an affine permutation. The mass of a
pair factors into its prefix and suffix masses. Summing over a
suffix can only decrease the mass from that of the prefix alone.

Let $M$ count disagreements. On agreement the two possible next
mass factors are $1-p,p$. On disagreement they are both
$\sqrt{p(1-p)}$. Draw a left letter with bias $p$ on agreement
and a fair one on disagreement. Relative to this probability the
mass density is $(2\sqrt{p(1-p)})^M$. Hence
$$
                    \nu(M\ge u)\le\rho^u\qquad(u\ge0).          \tag{2}
$$

## Sparse descriptions

Fix $n\ge1$ and an integer $|d|\le20n$. Take $a=3^d$, including
the translation case $d=0$. Put
$$
 D_t=d+J_t(Y)-J_t(X),\qquad N=\#\{0\le t<n:D_t\ne0\}.
$$
At each entrance to $D_t=0$ for $t<n$, including $t=0$ if
$d=0$, take the whole run of agreements up to the next
disagreement or the end.
Its length $g$ can be zero. Count the run once. Put
$$
 r=n-t-g,\qquad L=\min\{r,\lceil2\log_2(g+1)\rceil\},\qquad
 U=M+N+\sum_{\text{runs at zero}} L.                            \tag{3}
$$
A terminal run costs no $L$.

We will give a description of $B$ from each pair, with cost
$U$. For fixed $n,d$ and every real $u\ge0$ it has both properties
$$
 \begin{aligned}
 \#\{\text{descriptions with }U\le u\text{ across all }B\}
       &\le 2^{K(u+1)},\\
 \nu(U\ge u)&\le C_1e^{-c_1u}\quad\text{for each }B.
 \end{aligned}                                                   \tag{4}
$$
Here $K=7$ suffices, and positive $C_1,c_1$ depending only on $I$
are given below. The description determines $B$ without having to
determine $X$.

Send both letters whenever $D_t\ne0$ and at every disagreement,
sending each such pair once. At zero, first send a flag for the
run. If $L<r$, send the binary length $k_g$ of $g+1$ in unary
($k_g$ ones and a zero), then $g+1$ and the common count of ones
in $k_g$ bits each. Since $L\ge2k_g-2$, the cost with the flag
is $3k_g+2\le2L+5$ bits. If $L=r$, send $r$ in unary and the
count modulo $2^r$ in $r$ bits, costing $2L+2$ bits with the
flag. The current position and $n$ give $g$ in this case.

The decoder starts at $D_0=d$. It advances over a run without
changing $D$, then reads the disagreement if $r>0$. This also
works for $g=0$. For $r=0$ the run ends the word. The signs of
the disagreements give every change of $D$, so the decoder knows
when to read a flag. There are at most $M+1$ runs. The length
is at most $2U+5(M+1)\le7U+5$, giving the first bound in (4)
since there are fewer than $2^{\lfloor7u+5\rfloor+1}\le2^{7(u+1)}$
binary strings through length $\lfloor7u+5\rfloor$.

Inverting the steps gives, for $0\le k\le n$,
$$
 X=S_k(X)+2^k3^{-J_k(X)}X_k\pmod{2^n},\qquad
 S_k(X)=-\sum_{i<k}e_i2^i3^{-1-J_i(X)}.
$$
In $S_n(Y)-3^d S_n(X)$ the letters in every run at zero cancel
term by term since $J_i(Y)=J_i(X)-d$ there. They affect later
terms only through their common count. Each later term already
contains $2^{n-r}$, and by
repeated squaring $3^{2^r}\equiv1\bmod 2^r$. Thus the transmitted
count suffices even when truncated. The difference gives $B$.

## Few disagreements away from slope one

The following estimate under $\Pr$ will be used both for (4) and
for general slopes. At any fixed time or stopping time for the
left letters with at least $h\ge1$ bits remaining, fix the past
and consider the next $h$ letters.
Allow any odd initial slope $a$ and any intercept, and start
$\Delta_t$ afresh at zero. The event
$$
 M\le\epsilon h,\qquad
 v_2(a3^{\Delta_t}-1)<h/8\quad(0\le t<h)                       \tag{5}
$$
has conditional probability at most $C_2e^{-c_2h}$. Here $M$ is
local to the block. For the valuation test use the first $h$ bits of the
slope, with valuation capped at $h$. At a later position only
the remaining precision is used in the affine relation.

Choose an integer $H_0\ge1000$ so large that
$\log(\ell+1)\le\beta\ell/2$ for $\ell\ge\lfloor H_0/5\rfloor$.
Set $s=H_0+3$. Take $0<\epsilon<1/2$ with
$$
 s\epsilon\le1/4,\qquad
 (H_2(\epsilon)+\epsilon)\log 2\le\beta/(8s).
$$
One can take $c_2=\beta/(8s)$ and $C_2=\exp(8s c_2)$, so it
suffices to treat $h\ge8s$.

Fix the disagreement positions and both letters at each of them.
This fixes the slope schedule. Discard schedules violating (5).
For each remaining schedule, expose successive disjoint blocks
while the number $R$ of unexposed letters is at least $h/2$.
At each entrance fix any past consistent with the schedule so far.
This fixes the intercept without conditioning on any future letter.
Put $b_0=\lfloor R/2\rfloor$. At the current slope $\alpha$ take
odd integers $P,P'$ with
$$
 P\equiv\alpha P'\pmod{2^{b_0}},\qquad
 H=\log_2\max(|P|,|P'|)
$$
minimized. A centered representative with denominator one gives
$H\le b_0$. The pair is coprime, since any common factor is
odd and could be cancelled without losing precision.

**Large height.** If $H\ge H_0$, take
$$
 \ell=\lfloor H/5\rfloor,\qquad
 m=\min\{\lceil2H+3\rceil,b_0+\ell\}.
$$
The block fits since $m\le b_0+\ell\le6b_0/5\le3R/5$.
Fix the last $m-\ell$ left letters of this block and the count
$j$ in its first $\ell$ left letters. The schedule fixes the
last $m-\ell$ right letters and the first right count $j'$.
There is at most one possible initial left word of length $\ell$.

To see this, a word $w$ of length $\ell$ and count $j$ acts by
$(3^j x+C_w)/2^\ell$, with $0\le C_w\le3^\ell-2^\ell$ by the
recursion $C_{we}=3^e C_w+2^\ell e$ for appending $e$. Suppose
two possibilities first differ at letter $i<\ell$. They differ
there on both sides, since mismatches have prescribed signs.
On both sides the two inputs have difference of valuation $i$
by the parity bijection. On each side the states after $\ell$
steps agree modulo $2^{m-\ell}$ by the fixed suffix. Thus the
input differences modulo $2^m$ are
$-3^{-j}\Delta C$ and $-3^{-j'}\Delta C'$ respectively, where
the differences of the word constants are taken in the same order.
Multiply these expressions by $3^{\max(j,j')}$ to obtain integers
$V,W$ with
$$
 \alpha V\equiv W\pmod{2^m},\quad v_2(V)=v_2(W)=i,\quad
 0<|V|,|W|<3^{2\ell}<2^H.
$$
Indeed $|\Delta C|,|\Delta C'|<3^\ell$, and $j,j'\le\ell$
so clearing the inverse powers multiplies either difference by
at most $3^\ell$. Also $3^{2\ell}=9^\ell<2^{5\ell}\le2^H$.

If $m=b_0+\ell$, dividing the congruence by $2^i$ leaves
$m-i>b_0$ bits. The odd numerator $W/2^i$ and denominator
$V/2^i$ give a smaller representative at precision $b_0$.
Otherwise $b_0\ge2H+3-\ell$ and $PV-P'W$ is divisible by
$2^{\min(b_0,m)}$. Since $18^\ell<2^{5\ell}\le2^H$,
$$
 |PV-P'W|<2^{1+H}3^{2\ell}<2^{2H+3-\ell}\le2^{\min(b_0,m)}.
$$
Thus $PV=P'W$. Coprimality gives $P'\mid V$ and $P\mid W$,
contrary to $\max(|V|,|W|)<2^H$. Both cases are impossible.

Given the past, the left letters are independent. Summing over
$j$ and averaging over the fixed suffix gives probability at most
$(\ell+1)p_*^\ell\le e^{-\beta\ell/2}\le e^{-\beta m/s}$ for
this block. Indeed $m\le2H+4\le10\ell+14\le11\ell$ since
$\ell\ge200$, and $s\ge22$.

**Small height.** If $H<H_0$, take $s$ letters. Since $h\ge8s$
and $R\ge h/2$, we have $b_0\ge\lfloor h/4\rfloor>h/8$ and
$b_0\ge s$. Thus (5) excludes $P=P'$. As $|P-P'|<2^{H_0+1}$
and $P'$ is odd, $v_2(\alpha-1)=v_2(P-P')\le H_0<b_0$.
Agreement throughout forces the two current inputs to coincide
modulo $2^s$. Thus
$(\alpha-1)X_t\equiv-B_t\bmod 2^s$ fixes at least the first
left bit if soluble, at probability cost at most $p_*=e^{-\beta}$.
Use the bound one if this block contains a prescribed disagreement.

**Summing the schedules.** Block lengths for the fixed schedule
are determined before drawing the letters. At least $h/2$ positions
are processed, of which at most $s\epsilon h$ receive the bound
one. Multiplying the conditional bounds gives $e^{-\beta h/(4s)}$
as an upper bound for the schedule. For $0<x<1/2$,
$\sum_{i\le xh}\binom hi\le2^{H_2(x)h}$, by weighting with the
binomial law of bias $x$. Including the two signs per mismatch
there are at most $2^{(H_2(\epsilon)+\epsilon)h}$ schedules.
This proves the bound for (5).

For nonzero integer $j$,
$$
 v_2(3^j-1)=
 \begin{cases}
 1 & j\text{ odd},\\
 2+v_2(j)& j\text{ even}.
 \end{cases}                                                     \tag{6}
$$
An odd power of three is $3\bmod 8$, its square is $1\bmod 8$,
and each further squaring adds one to the valuation. Negative
powers give the same valuation by inversion. In particular, starting
at exponent $d_0\ne0$, if all $h$ departures have nonzero exponent,
then the valuation in (5) is at most $2+\log_2(|d_0|+h)$. This is
less than $h/8$ for
$$
                  h\ge h_*(d_0)=128\log_2(2+|d_0|).
$$
Indeed $2+\log_2(|d_0|+h)\le3+\max(h/128,\log_2 h)$ in that
range. For $h\ge128$ both terms in this maximum are below
$h/8-3$, by comparison at $128$ and of derivatives thereafter.
The last step may land at exponent zero.

## The mass of long descriptions

We bound two sums under the left probability $\Pr$, then use
Cauchy and (2). In what follows enter a position just before
drawing its letter.

**Excursions away from zero.** Split the $N$ positions into
maximal consecutive excursions. There are at most $M+1$.
For each excursion let $d_0$ be its entrance exponent, $h_e$ its
length through the last nonzero departure, and $m_e$ its number
of disagreements. Include an excursion cut off at the end. Charge
$$
 W=(h_e-m_e/\epsilon)_+\,\mathbf1_{\{h_e\ge h_*(d_0)\}}.
$$
Given the past at entrance, if $h_e=h$ and $W>0$, then
$h\ge h_*(d_0)$, all $h$ departures have nonzero exponent
and $m_e<\epsilon h$. Thus (5) bounds the probability of this
joint event by $C_2e^{-c_2h}$ without conditioning on where the
excursion ends. Since $W\le h$ on it, for $0<\lambda\le c_2/2$,
$$
 \mathbb E(e^{\lambda W}\mid\text{past})
       \le1+\sum_{h\ge1}C_2e^{-c_2 h/2}
       =1+\frac{C_2}{e^{c_2/2}-1}.                              \tag{7}
$$

Call an excursion short if $h_e<h_*(d_0)$. Every entrance
after time zero has $|d_0|=1$ and $h_*(1)=128\log_2 3<256$.
A short initial excursion returning to zero, even at time $n$,
has $|d|\le M$ and length below $128(1+M)$ since
$2+M\le2^{1+M}$. If it does not return and is short, then
$n<128\log_2(2+20n)$ by $|d|\le20n$. This forces $n<4096$.
Indeed $2+20\cdot4096<2^{17}$, $128\cdot17<4096$, and the
derivative of the right side is at most $128/(n\log 2)<1$
thereafter. Thus short excursions use at most
$(4096+256)(1+M)$ letters. For all others $h_e\le m_e/\epsilon+W$,
giving
$$
                N\le M/\epsilon+4352(1+M)+\sum W.               \tag{8}
$$

**Tests after runs at zero.** At the start $t$ of a run the
length $g$ is $v_2(B_t)$ capped at $n-t$. Indeed the two states
have identical next $k$ letters exactly when they agree modulo
$2^k$. For each run with $L>0$ take the next $L$ positions,
starting with the disagreement, as a test. Keep the first test.
Keep a subsequent test if the midpoint $t+\lfloor g/2\rfloor$
is at or beyond the end of the last kept test, taking the end
to be the first position outside it.

The kept tests are disjoint. A rejected run starts no earlier
than the beginning of the preceding kept test. Its midpoint
is strictly before the end of that test, so the first
$\lfloor g/2\rfloor+1\ge g/2$ letters lie inside, even for
$g=1$. As $g+1\le2^g$, we have $L\le2g$. The runs are
disjoint, so the rejected lengths $L$ sum to at most four
times the kept lengths.

The decision to keep a test is known at the midpoint, even if
the run began inside another test. Condition on the past there.
The $k=\lceil g/2\rceil$ remaining left letters in the run are
fresh, as are the $L$ left test letters that follow. If $j$ is
the count in those $k$ letters, the displacement at the test
entrance is
$$
                         3^j z\bmod 2^L
$$
for a known odd $z$. Indeed the midpoint displacement has
valuation $k$ and is known modulo $2^{k+L}$, and every common
step multiplies the difference by $3^{e_i}/2$.

Reveal the $L$ left test letters. They determine the left state
modulo $2^L$, independently of $j$. Each prescribed right test
word determines the right state to that precision. For $L\ge3$
this specifies at most one class of $j$ modulo $2^{L-2}$ by (6).
Given just the past at the midpoint and the left test letters,
$j$ has the binomial law with parameters $k,p$. Its largest
atom is bounded by
$$
 \int_{-1/2}^{1/2}|1-p+pe^{2\pi i x}|^k\,dx
 \le\int_{-1/2}^{1/2}e^{-8\sigma k x^2}\,dx
 \le\sqrt{\pi/(8\sigma k)}.
$$
The first bound extracts a coefficient by integration. The
second uses $\sin(\pi|x|)\ge2|x|$ on that interval. In any
one class modulo $q$, a unimodal mass function of total one
and largest atom $m_*$ has mass at most $1/q+2m_*$. On each
side of a mode omit the class member nearest the mode, assigning
the mode itself to one side. Each remaining atom is at most the
average over the $q$ positions from it toward the mode, including
itself. These intervals are disjoint.

The binomial law is unimodal by the ratio of successive masses.
For $L\ge3$ take $q=2^{L-2}$. Since $k\ge g/2$ and
$L\le3+2\log_2 g$, each prescribed right word has probability
at most
$$
 2^{2-L}+\sqrt{\pi/(\sigma g)}
 \le C_5 2^{-L/4},\qquad C_5=4+2^{3/4}\sqrt{\pi/\sigma}.
$$
The last bound also covers $L=1,2$.
Choose $0<\delta_0<1/2$ with $H_2(\delta_0)<1/8$. Call a test
cheap if it has at most $\delta_0 L$ disagreements. There are
at most $2^{H_2(\delta_0)L}$ possible cheap right words for the
given left word. Averaging out the left test letters gives
$$
 \Pr(\text{cheap}\mid\text{past at midpoint})\le C_5 2^{-L/8}.
$$
For each kept test put $Z=L\mathbf1_{\{\text{cheap}\}}$. Its
conditional exponential moment at $\lambda\le(\log 2)/8$ is
at most $1+C_5$ for $\lambda>0$. The other kept tests use more
than $\delta_0 L$ disagreements each, so
$$
                  \sum_{\text{runs at zero}}L
                  \le5\left(M/\delta_0+\sum Z\right).           \tag{9}
$$

**Combining the bounds.** Take
$$
 \lambda=\min(c_2/2,(\log 2)/8),\qquad
 C_0=1+\max\{C_2/(e^{c_2/2}-1),C_5\}.
$$
For either list $W_i$ or $Z_i$, pad with zeros at the end.
The exponential moment at $\lambda$ of the sum of the first
$k$ entries is at most $C_0^k$ for each deterministic $k$.
Indeed the next entrance or kept midpoint is a stopping time
for the left letters, taken as $n$ if absent. All earlier charges
in the same list are known by then. Condition at that time and
iterate. This uses no conditioning on the number of entries.

By (8) and (9),
$$
 U\le D(1+M)+\sum W_i+5\sum Z_i,\qquad
 D=4353+1/\epsilon+5/\delta_0 .
$$
Put $\delta=\min(1/(4D),\lambda/(40\log C_0))$.
For $u\ge4D$ on $M<\delta u$, both lists have at most
$k=\lfloor\delta u\rfloor+1$ entries and $D(1+M)\le u/2$.
Thus $U\ge u$ there requires $\sum_{i\le k}W_i\ge u/4$ or
$\sum_{i\le k}Z_i\ge u/20$. Their union has probability at most
$2C_0^k e^{-\lambda u/20}\le2C_0e^{-\lambda u/40}$.
Taking the square root and adding $\rho^{\delta u}$ from (2)
proves (4), including smaller $u$ with
$$
 c_1=\min\{\lambda/80,\delta\log(1/\rho)\},\qquad
 C_1=e^{4Dc_1}+1+\sqrt{2C_0}.
$$

## Summing over intercepts

For $0<\tau<1$, if $A_n(3^d,B)>\tau$, some pair has cost below
$c_1^{-1}\log(C_1/\tau)$ by (4). Hence the number of such
intercepts is at most $2^K(C_1/\tau)^\gamma$ for
$\gamma=K(\log 2)/c_1$. For any integer $q>\gamma$, summing
over $2^{-i-1}<A_n\le2^{-i}$ for $i\ge0$ gives
$$
 \sum_B A_n(3^d,B)^q\le
 C_*=\frac{2^K(2C_1)^\gamma}{1-2^{\gamma-q}}.                    \tag{10}
$$

In fact the sum at any odd slope is bounded by the sum at one.
For $v\in R_n^{q-1}$ put
$$
 G(v)=\sum_{x\in R_n} f_n(x)\prod_{i=1}^{q-1} f_n(x+v_i).
$$
Expand the $q$th power and take the first left input as $x$,
the other inputs as $x+v_i$, and the first right input as
$y=ax+B$. Summing over $B$ sums over all $y$. Therefore
$$
 \sum_B A_n(a,B)^q=\sum_v G(v)G(av)
 \le\sum_v G(v)^2=\sum_B A_n(1,B)^q\le C_*                       \tag{11}
$$
by Cauchy and the permutation $v\mapsto av$.

## Summing over slopes

Write $F(a)=\max_B A_n(a,B)$. Take $n\ge128$ and ask whether
there is an integer $|j|\le\epsilon n$ with
$v_2(a3^j-1)\ge n/8$. If none exists, then $M\le\epsilon n$
implies (5). By (2), Cauchy and (5),
$$
 F(a)\le C_3 e^{-c_3 n},\qquad
 C_3=1+\sqrt{C_2},\quad c_3=\min\{\epsilon\log(1/\rho),c_2/2\}.
$$
There can be at most one such $j$, since two give a nonzero
difference $j_0$ of absolute value at most $2\epsilon n$ with
$v_2(3^{j_0}-1)\ge n/8$. By (6) the valuation is at most
$2+\log_2(2n)=3+\log_2 n<n/8$ for $n\ge128$.
If there is one, write $j=-d$ and set
$$
 b=\min\{n,v_2(a-3^d)\}\ge n/8,\qquad r=n-b.
$$
When $M<|d|$, $\Delta_t$ cannot reach $-d$, so (5) applies.
The other paths have mass at most $\rho^{|d|}$. Consequently
$$
                       F(a)\le C_3 e^{-c_3|d|}.                 \tag{12}
$$

**Distinguishing the remaining bits of the slope.** Cut at
time $t=\min(r,b)$. Since $n\le8b$, we have $r\le7b$ and
$t\ge r/7$. Suppose $t>0$ and $|d|\le t$.
Drop letters after $t+b$, which can only increase the affinity.
Split this shorter observation after $t$ letters. At the first
block's precision $t$, the slope is $3^d$. At the second block's
precision $b$ the slope is $3^{d'}$, with
$d'=d+J_t(Y)-J_t(X)$ and $|d'|\le2t\le2b$. Both meet the size
restriction of (4). The mass where either description costs more
than $u$ is at most $2C_1e^{-c_1u}$. For the first bound sum out
the suffix. For the second apply (4) separately at every prefix
and sum against the prefix masses.

We need the entire displacement $B'=Y-3^dX$ modulo $2^{t+b}$.
Writing $i=J_t(X)$ and $i'=J_t(Y)$ gives
$$
 B'=S_t(Y)-3^d S_t(X)+2^t3^{-i'}(Y_t-3^{d'}X_t)
                      \pmod{2^{t+b}}.                           \tag{13}
$$
Here $3^{d-i}=3^{-i'}3^{d'}$. Transmit $i,i'$ in addition to
the two descriptions. These counts determine $d'$, so the second
description supplies the parenthesis to precision $b$. In the
first block the omitted run terms still cancel at full precision
because (13) uses the reference slope $3^d$.

For the other terms we need the exact earlier counts. Write
$r_1$ for the number of positions left after a run in the first
block. A count sent modulo $2^{r_1}$ is known if $g<2^{r_1}$.
At the first run with $g\ge2^{r_1}$, supply its full count and
all the remaining $r_1$ left letters of the first block. The
first description gives the run lengths, hence identifies that
run, and gives every disagreement position. The extra left
letters therefore determine the remaining right ones too. This
covers $r_1=0$. If no such run occurs, send no extra letters
or count.

For fixed $t,b,d$ this decoder uses neither $B$ nor $a$.
There are at most $(t+1)^2$ choices of $i,i'$. At the run in
question the extra count and letters have at most
$(t+1)2^{r_1}\le(t+1)t$ choices since $2^{r_1}\le g\le t$.
By (4), when both costs are at most $u$, all values of (13)
therefore lie in a common set of size at most
$2^{2K(u+1)}(t+1)^3 t$. But
$$
                      B'=B+(a-3^d)X\pmod{2^{t+b}},
$$
and $v_2(a-3^d)=b$ since $r>0$. For fixed $a,B$, each value
fixes $X\bmod 2^t$. Its probability under the left law is at
most $p_*^t$ and its mass at most $p_*^{t/2}$. Hence
$$
 F(a)\le2C_1e^{-c_1u}+2^{2K(u+1)}(t+1)^3 t\,e^{-\beta t/2}.
$$
Take $u=\beta t/(8K\log 2)$, so $2^{2Ku}=e^{\beta t/4}$.
This gives $F(a)\le C_4e^{-c_4t}$ with
$$
 c_4=\min\{c_1\beta/(8K\log 2),\beta/8\},\qquad
 C_4=2C_1+2^{2K}\sup_{t\ge1}(t+1)^3t e^{-\beta t/8}<\infty .
$$

**The final sum.** If $|d|>t$, then $r+|d|\le8|d|$, so (12)
suffices. If $t=0$, then $r=0$. Otherwise in the range just
treated $r+|d|\le8t$. Set $c=\min(c_3,c_4)/8$ and
$C'=\max(C_3,C_4)$. We have $F(a)\le C'e^{-c(r+|d|)}$ in
all cases with a qualifying exponent, and $F(a)\le C'e^{-cn}$
when it is absent. For each $d,r$ there are at most $2^r$
slopes by the congruence modulo $2^{n-r}$. Choose an integer
$q'>(\log 2)/c$ and set $Q=q+q'$. Then (11) gives (1) with
$$
 C=C_*\left[2^{128}+(C')^{q'}
 \left(1+\sum_{r\ge0}\sum_{d\in\mathbb Z}
                  2^r e^{-cq'(r+|d|)}\right)\right]<\infty.
$$
Here $2^{128}$ covers smaller $n$ using $F\le1$. For larger $n$
the slopes without a qualifying exponent contribute at most
$2^n(C')^{q'}e^{-cq'n}\le(C')^{q'}$ to $\sum_a F(a)^{q'}$.
The two geometric sums converge since $cq'>\log 2$. All choices
of constants use $I$ only through $\beta,\rho,\sigma$, so the
same $Q,C$ work throughout $I$.

## Counts from the moment

Take any subset $S$ of the layer $J_n=j$ and let $q_2(B)$ count
$X\in S$ with $X+B\in S$. Each such pair has mass
$p^j(1-p)^{n-j}$, so for $z=\sqrt{p/(1-p)}$,
$$
 \left(\sum_B q_2(B)^Q\right)^{1/Q}
       \le C^{1/Q}(1+z^2)^n z^{-2j}.
$$
On the full layer at a mode of the binomial law of parameters
$n,p$, $q_2(0)=\binom nj\ge(1+z^2)^n z^{-2j}/(n+1)$ since the
largest of $n+1$ masses is at least $1/(n+1)$.

At $p=\kappa=\log_3 2>1/2$, each pair with both counts at least
$\kappa n$ has mass at least $2^{-H_2(\kappa)n}$. Their number
at $a,B$ is at most $2^{H_2(\kappa)n}A_n(a,B)$. By (1) at most
$C\eta^{-Q}$ affine maps can have at least
$\eta 2^{H_2(\kappa)n}$ such pairs, for any $\eta>0$ and
constants taken for $I=\{\kappa\}$.
