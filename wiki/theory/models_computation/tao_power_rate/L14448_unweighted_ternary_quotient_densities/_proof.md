---
name: theory/models_computation/tao_power_rate/L14448_unweighted_ternary_quotient_densities/_proof
desc: |
  Count short gap lists between small numerator states. Split
  the denominator word in two and estimate the character sums
  uniformly over its real starting point. Center the weight
  of the total duration and couple the initial ternary digits.
tags: []
sources: []
created: 2026-12-23T03:12:24Z
updated: 2026-12-23T03:16:53Z
---

# theory/models_computation/tao_power_rate/L14448_unweighted_ternary_quotient_densities/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14448_unweighted_ternary_quotient_densities/_index|L14448]].
The analytic estimates use only L13786 as a corpus input.
Section 9 uses L13897 and L13795 for visits. All norms of
functions of a ternary argument use additive Haar probability
unless a different measure is specified. The positive constants
$c$ in exponential bounds may decrease from line to line.

## 1. Inverse words

By L13786 the zero extension of the pointwise density satisfies
$$
 Lf=f,\qquad LJ(u)=\tfrac13\sum_{g\ge1}J((2^g u-1)/3),
 \qquad f(u)\asymp(1+u)^{-2}\quad(u>0).
$$
Thus the transition probabilities sum to one. For a word
starting from $u>0$ use the real states $X_0=u$,
$X_i=(2^{g_i}X_{i-1}-1)/3$ and write
$$
 \begin{aligned}
 W_i&=3^i2^{-H_i},&
 P_i&=2^{g_i}P_{i-1}+3^{i-1},\qquad P_0=0,\\
 K_i&=P_i/3^i,&
 U_i&=W_iK_i=\tfrac13\sum_{j=1}^i W_j,\\
 X_i&=u/W_i-K_i,&
 q_i&=3^iX_i=2^{H_i}u-P_i .
 \end{aligned}                                                \tag{4}
$$
Reset these quantities on any new word. Positivity at the end
forces positivity throughout, since the reversed steps take
$v$ to $(3v+1)/2^g$. The word probability is
$3^{-i} f(X_i)/f(u)$. Under the independent gaps of mass
$3/4^g$, called the tilted law and denoted by a star, the word
has mass $3^i4^{-H_i}$. The likelihood ratio is therefore
$$
                       W_i^{-2} f(X_i)/f(u).                  \tag{5}
$$

At fixed length and total the integers $P_i$ are distinct.
For $i\ge2$, $P_i-3^{i-1}$ determines $g_i$ by its binary
valuation since $P_{i-1}$ is odd. Work back and use the total
for $g_1$. For positive odd integer $u$, $q_i$ itself is odd
and determines the whole word even without the total. Remove
the full power of two from $q_i+3^{i-1}$ to recover $q_{i-1}$.
Modulo $3^i$ we have
$$
               D_u\equiv u-U_i=2^{-H_i}q_i .                 \tag{6}
$$
Here and below negative powers of two in congruences use
the modular inverse.

## 2. The numerator at a random denominator

Write $h_m(z)=3^m\Pr(D_x\equiv z\bmod 3^m)$ and let $D$ have
either denominator law in the statement. For the quotient
the normalized mass of the cell of $z$ is
$p_m(z)=\mathbb E h_m(zD)$. This defines the histograms
before existence of a density is known. We prove, for $m\ge1$,
$$
 \|h_m\|_\infty\ll_x m^2,\qquad
 \sup_z\big(\mathbb E h_m(zD)^2\big)^{1/2}\ll_x m.           \tag{7}
$$
The expectation is over the denominator alone.

Use $u_i=q_i/3^i$ and $G_i$ for states and partial totals of
the inverse word from $x$. Each word in $h_m(L)$ contributes
$f(q_m/3^m)/f(x)$. By uniqueness of $q_m$, those with
$q_m>3^{3m}$ cost at most
$O_x(3^{2m}\sum_{q>3^{3m}} q^{-2})=O_x(3^{-m})$.
On retained words all $q_i\le3^{3m}$ by backward division.
Thus $G_i\le C m^2$ since $2^{g_i}\le q_i+3^{i-1}$.
At a fixed $G_m$ all $q_m$ lie in one class modulo $3^m$
by (6). Their total contribution is $O_x(1)$ by summing
the quadratic envelope on a grid of spacing one in $u_m$.
This proves the first bound.

After any denominator prefix each parity of the next gap has
conditional probability at least an absolute $\eta>0$. Indeed
for the real chain take the first $g\ge1$ with $2^g u>1$ and
also $g+1$. Each resulting state $v$ satisfies
$1+v\le2(1+u)$, so use the two bounds for $f$. For the tilted
law the smaller parity probability is $1/5$. In either case
the remaining offset, with sums restarted, has probability at
most $(1-\eta)^l$ in any specified class modulo $3^l$. Its
first trit in $2^{-g}(1+3Z')$ forces a gap parity. Given the
gap, the required class of $Z'$ has precision $l-1$.
Iteration proves the bound.

Fix $z$ and set $L=zD$, $b=\min(v_3(z),m)$ with
$v_3(0)=\infty$. By (6),
$$
 q_i\equiv 2^{G_i}L\pmod{3^i},\qquad u_i\ge3^{-(i-b)_+}.
$$
Call $i$ small if $u_i<1$, so $i>b$. We claim that outside
a denominator event of probability $O(e^{-c\sqrt m})$,
every retained contributing word satisfies
$$
 \begin{gathered}
 i,j\text{ small},\qquad I=i-b\ge\sqrt m,\qquad
 1\le j-i\le\epsilon I\\
 \Longrightarrow\qquad G_j-G_i<I
 \end{gathered}                                               \tag{8}
$$
for a sufficiently small absolute $\epsilon\in(0,0.01)$.

Take the first violating $j$ for $i$ and let $r$ be the last
small date in $[i,j)$. Then $G_r-G_i<I$. By the product of
the reversed steps,
$$
 2^{G_j-G_r}=3^{j-r}\frac{u_j+1/3}{u_r}
        \prod_{r<l<j}(1+1/(3u_l))
       \le 4^{j-r}3^{r-b}.
$$
The intermediate states are at least one. Since
$r-b\le(1+\epsilon)I$, the total $T=G_j-G_i$ lies in $[I,3I]$.

Fix $i$, a trial value of $G_i$ and the gap list from $i$ to
$j$. For $0<u_j<1$, the state $u_i$ is in an interval of length
$3^{j-i}2^{-T}\le3^{\epsilon I}2^{-I}$. In $(0,1)$ it equals
the representative of $2^{G_i}L\bmod 3^i$ divided by $3^i$.
Expose the first $I-l$ denominator gaps for $l=\lfloor I/2\rfloor$.
The coefficient of the remaining offset in $2^{G_i}L$ has
valuation $b+I-l=i-l$. Distinct residues of this offset
modulo $3^l$ therefore give points of a translated grid of
spacing $3^{-l}$, longer than the interval. Its probability
is at most $(1-\eta)^l$. This test is made before requiring
the existence of any contributing numerator word.

The increasing partial sums of a gap list of length $d$ are
a subset of $[1,3I]$. The number of lists is at most
$$
 \sum_{1\le d\le\epsilon I}\binom{3I}d
 \le (1+I)\exp\big(\epsilon I\ln(3e/\epsilon)\big).
$$
Take $\epsilon\ln(3e/\epsilon)<-\ln(1-\eta)/4$. The union
over these lists costs exponentially little in $I$ and
there are $O(m^3)$ pairs $i,G_i$. This proves (8).

On the complementary event write $a_i=\ln(1+1/(3u_i))$.
The nonsmall dates cost $O(m)$ in total. So do the small
dates with $i-b<\sqrt m$ by $a_i\ll 1+i-b$ there.
Divide the remaining distances $i-b$ into ranges $[R,2R)$
starting at $R=\sqrt m$ and doubling. Split each range
into $O_\epsilon(1)$ intervals of length at most $\epsilon R$.
In one such interval the first small date $i$ costs $O(R)$.
If there is a later small date, take the last one $j$ and use
(8) to get
$$
 \sum_{i<l\le j}a_l
 =(G_j-G_i)\ln2-(j-i)\ln3+\ln(u_i/u_j)
 \le I\ln2+(j-b)\ln3\ll R.
$$
Summation gives $\sum_{i\le m}a_i\ll m$. Hence
$G_m\ln2=\ln(q_m/x)+\sum_{i\le m}a_i\ll m$.
The bound per total gives $h_m(zD)\ll_x m$ outside the
exception in (8). The first bound in (7) covers that exception
in the second moment. This proves (7), including $z=0$ where
no date is small. In particular $\|p_m\|_\infty\ll_x m$.

## 3. Nearby large real arguments

For every $A>0$ there is $B$ large enough that, with $R=n^B$,
$$
 u\ge R,\qquad |v/u-1|\le e^{-n^{0.55}}
 \quad\Longrightarrow\quad f(v)/f(u)=1+O_A(n^{-A}).         \tag{9}
$$
There is no upper restriction on $u$. We give the details
because the gap total can be arbitrarily large.

Fix a smooth probability density $J$ supported on $[1,2]$,
extended by zero. Put $k=\lfloor n^{1/10}\rfloor$.
By L13786(1), $L^kJ$ differs from $f$ in supremum by
$O_E(n^{-E})$ for every $E>0$. Let $J_n$ retain just the
words in $L^kJ$ with total at most $n^{2/5}$. As a function
on the real line it is zero on nonpositive arguments and has
supremum and Lipschitz constant at most $\exp(O(n^{2/5}))$.
Indeed a positive gap list is specified by its increasing
partial sums and each affine argument has derivative at most
$2^{n^{2/5}}$.

We first estimate the truncation on $[R/2,2R]$. For large
$n$ any omitted word has a gap exceeding $r=8(k+1)$ since
$kr<n^{2/5}$. If $g_{i+1}$ is the first such gap and
$X_k\in[1,2]$, then
$X_j+1\le3(3/2)^{k-j}$ by reversal. Consequently
$$
 0<2^{H_i}u-P_i=3^i2^{-g_{i+1}}(1+3X_{i+1})
 \le 9\cdot 3^k 2^{-r}<2^{-r/2}.
$$
Thus $i>0$, $i\ge\log_{3/2}((u+1)/2)$, and each $H_i\le ir$
allows at most one prefix by (4). Two possible totals at
this date differ by more than $r/2$ since a smaller positive
shift of at most $r/2$ binary places would make the larger
integer part even, while $P_i$ is odd. There are $O(k)$
possibilities per date. All continuations of a prefix together
contribute $3^{-i}L^{k-i}J(X_i)\ll3^{-i}$ since $J\ll f$.
With $\gamma=\log_{3/2}3>2$, the absolute truncation cost
is $O(kR^{-\gamma})$. Taking $B$ large and then $E$ large,
we have $J_n/f=1+O_A(n^{-A})$ on this band. The Lipschitz
bound gives the same relative precision for comparing $f$
at two points of the band at distance at most $R e^{-n^{0.55}}$.

To reach the band from arbitrary $u\ge R$ use one common
tilted word. Put $V_i=W_i/u$, $d_i=U_i/u$ and
$\tau=\inf\{i\ge0:V_i\ge1/R\}$. The mean logarithmic increment
is $\mu=\ln3-\tfrac43\ln2>0$, so $\tau$ is finite almost surely.
Through $\tau$ we have $V_i\le3/(2R)$. The mean multiplier
is $9/7$. For every integer $l>0$,
$$
 \tfrac27\mathbb E_*\sum_{i<\tau\wedge l}V_i
       =\mathbb E_*V_{\tau\wedge l}-V_0\le3/(2R).
$$
Since $V_{i+1}\le3V_i/2$, (4) gives $\mathbb E_*d_\tau\ll1/R$.
Stop instead at $\sigma$, the earlier of $\tau$ and the first
$d_i>1/8$. For $w=u,v$ the processes
$$
             V_i^{-2} f\big((w/u-d_i)/V_i\big)
$$
are martingales by (5). They are bounded through $\sigma$
by the quadratic envelope since the overshoot in $d_i$ is
at most $1/(2R)$. Their stopped expectations are $u^2 f(w)$
by bounded convergence. The event $d_\sigma>1/8$ costs
$O(R^{-1})$ in each expectation. Otherwise both arguments
are in $[R/2,2R]$ and differ by at most $R e^{-n^{0.55}}$.
Apply the band comparison and use $u^2 f(u)\gg1$ to get
(9), increasing $B$ if necessary.

One consequence for $y\ge e^n$ is that every length-$n$
word is valid. Indeed $U_n\le(3/2)^n-1$ by (4), so
$X_n=v(1-U_n/y)$ with $v=y/W_n\ge y(2/3)^n$.
By (5) and (9) the likelihood relative to tilt is uniformly
$$
            \frac{v^2 f(v)}{y^2 f(y)}+O_A(n^{-A}).            \tag{10}
$$
The main term is bounded and depends only on $H_n$.

## 4. The character estimate for independent gaps

A character of the units modulo $3^n$ is primitive if it
does not factor through reduction modulo $3^{n-1}$. For
$n\ge2$ put $s=\lfloor n/2\rfloor$, $t=n-s$. Split after
$t$ gaps, using $H,P$ for the total and offset of the last
$s$ gaps in their own coordinates. For any $a\in3\mathbb Z_3$
put $q=2^{H_t}a-P_t$, a ternary unit. The denominator label is
$$
 a-U_n=2^{-H_t}q(1-3^t 2^{-H}P/q).
$$
The map $w\mapsto 1+3^tw$ modulo $3^n$ is a homomorphism
from the additive group modulo $3^s$ because $2t\ge n$.
With $e(z)=\exp(2\pi i z)$, a primitive character restricts
on this subgroup to $e(\kappa w/3^s)$ with $3\nmid\kappa$,
as seen by testing $w=3^{s-1}$. Up to a factor of modulus
one depending only on the first word, the character equals
$$
         e(\xi_q 2^{-H}P/3^s),\qquad
         \xi_q=-\kappa/q\bmod 3^s.                            \tag{11}
$$
Residues in $e(\cdot)$ use any integer representatives.

For every primitive character $\chi$ and any function $\psi$
of the total bounded by one in modulus we have
$$
          |\mathbb E_* \psi(H_n)\chi(a-Z_*)|\ll e^{-cn}.      \tag{12}
$$
For each half of length $l=t,s$, retain just the words with
$|H_l-4l/3|\le0.002l$ and $K_l\le e^{0.01n}$ in that half.
The discarded probability is exponentially small. The gap
has an exponential moment and mean $4/3$, so the exponential
Markov bound with a small fixed parameter of either sign
applies to the total. Also
$K_i=(2^{g_i}K_{i-1}+1)/3$ gives $\mathbb E_* K_l=l/3$
as $\mathbb E_*2^g=3$. Each retained word of that length
has tilted probability
$$
      3^l4^{-H_l}\le
      \exp\big((\ln3-(4/3-0.002)\ln4)l\big)\le e^{-0.74l}.
$$

Fix both totals and use the original, unnormalized word masses.
In the first half any $\xi_q$ has multiplicity $O(e^{0.01n})$
because the distinct $P_t$ lie in $[0,3^t e^{0.01n}]$ and
$t-s\le1$. In the second half $2^{-H}P\bmod 3^s$ has the
same multiplicity bound. For weights $b_w$ of tail words,
Parseval over all $3^s$ frequencies bounds the sum of squares
of the tail transform by
$$
 3^s\sum_z\Big|\sum_{w:\ 2^{-H}P_w\equiv z} b_w\Big|^2
             \ll 3^s e^{0.01n-0.74s}.
$$
Indeed the sum of all weights is at most one. By Cauchy with
the first word probabilities, the squared character sum at
these totals is at most the maximum first word mass times
the sum over first words of the squared tail values. Using
the first multiplicity bound, this is
$$
                O\big(\exp(s\ln3+0.02n-0.74n)\big).
$$
The exponent is negative by a fixed multiple of $n$.
The weight $\psi$ is constant on these words. Summing over
$O(n^2)$ pairs of totals proves (12).

## 5. Duration bounds for the conditional gaps

For the actual label we will prove the following approximation.
For any $A>0$ there is a positive measure $\nu_n$ on the units
modulo $3^n$, possibly depending on $y,A$, such that
$$
 \sum_z|\Pr(D_y\equiv z\bmod 3^n)-\nu_n(z)|\ll_A n^{-A},
 \qquad
 \sup_{\chi\ {\rm primitive}}\Big|\sum_z\chi(z)\nu_n(z)\Big|
                      \ll_A e^{-cn}.                          \tag{13}
$$
The exponent $c$ is absolute. For $y\ge e^n$ this follows
from (10) and (12) by taking the tilted measure with the main
weight in (10). Hence in this section and the next take
$y\le e^n$. In these two sections call a cost negligible if
it is $O_A(n^{-A})$ for a prescribed $A$. Choose $R=n^B$
with $B$ sufficiently large for that accuracy, including (9),
and then choose the accuracy of the smooth approximation
in Section 3. Polynomial factors depending on $B$ can be
absorbed in the exponential bounds below.

For the real chain from $u$,
$$
             \mathbb E_u(1+X_i)^{1/2}\ll (1+u)^{1/2}.          \tag{14}
$$
Indeed $V(u)=(1+u)^{-3/2}/f(u)\asymp(1+u)^{1/2}$ satisfies
$$
 \lim_{u\to\infty}\frac{\mathbb E_u V(X_1)}{V(u)}
          =\frac{\sqrt3}{2^{3/2}-1}<1
$$
by summing the geometric series, using $2^{-3g/2}$ times a
constant as majorant for $u\ge1$. On bounded inputs the sum
for $\mathbb E_u V(X_1)$ is bounded uniformly since it starts
with the first $2^g u>1$ and the succeeding $2^g u$ double.
Iterate the resulting inequality $\mathbb E_u V(X_1)\le
\lambda V(u)+C$ for some $\lambda<1$.

Write $\tau$ for the first date with $X_\tau\le R$, allowing
date zero and infinity. Through date $2n$, except on negligible
mass, all states are at most $e^{2n}$ and all those from
$\tau$ onward are at most $R^3$. For the first assertion use
(14) with $u=y$. For the second restart at $\tau$ and use
(14) with $u\le R$, giving total loss $O(n/R)$.
Since $q_i$ is a positive integer, $X_i\ge3^{-i}$.
On the retained paths every gap through $2n$ is $O(n)$
and the totals are $O(n^2)$.

With $k=\lfloor n^{1/10}\rfloor$ as before, outside another
negligible event we have
$$
       X_i\ge 2^{-n^{1/5}}\qquad (0\le i\le n+k).              \tag{15}
$$
For $i<k$ use the integer lower bound. Otherwise condition on
$X_{i-k}=u$. A violation requires $u+1\le2(3/2)^k$ by
reversing. At each trial total for the last $k$ gaps the
offset lies in an interval of length $3^k2^{-n^{1/5}}<1$.
At most one word fits and its mass is $O(3^{-k}(3/2)^{2k})$
by the bounds on $f$. Sum over the $O(n^2)$ possible totals
on the retained paths and over the dates. This bounds the
intersection with the state cap without conditioning on it.

We also need domination by tilt through a first crossing.
For any word of length $i\le n$ with all pre-step states
above $R$, including the step that first reaches $R$ or below,
$$
 X_i=\frac{u}{W_i}\prod_{j=1}^i
     (1-2^{-g_j}/X_{j-1})=\frac{u}{W_i}(1+O(n/R)).
$$
For $i\ge1$ this gives $X_i\ge R/2$ directly from its last
step. Thus (5) is bounded absolutely by the quadratic
bounds on $f$. This applies to disjoint stopped words by
summing their probabilities. In particular if
$u>\exp((\mu+0.003)l)$, the chance of reaching $R$ or below
within $l=t$ or $s$ gaps is negligible. At such a crossing
$\ln W_i\ge\ln(u/(2R))$ for some $i\le l$. Under tilt the
increments of $\ln W_i$ have mean $\mu>0$ and exponential
moments near zero. The exponential Markov bound gives
exponentially small probability even summed over $i\le l$,
since $\ln(2R)=o(l)$. The same argument works for any larger
threshold with logarithm $o(l)$.

We claim, outside negligible mass, that
$$
                       H_n-H_t\le2.01s .                      \tag{16}
$$
For the part of $(t,n]$ through $\tau$, if any, allow twice
its length plus $0.001s$. Failure costs exponentially little
by domination through the crossing. For each possible end
date use $\mathbb E_* 2^{g-2}=3/4$ and sum over the dates.

For the rest suppose $\tau<n$ and set $v=\max(t,\tau)$.
We may use the upper bound $R^3$ on the states from $v$
to $n$. Starting with $b=n-v$, repeatedly remove the last
$l=\lfloor b/3\rfloor$ gaps from this block and replace $b$
by $b-l$, until $b\le10k$. We bound the chance that any
removed part has total greater than $2.005l$.

For each possible $v,b$ condition at $v$ on a state $u\le R^3$.
At a fixed total over the next $b$ gaps, the offsets $P_b$
are distinct in an interval of length $3^b R^3$ if the final
state is at most $R^3$. Set $a=\lfloor2.005l\rfloor$. In
$$
             P_b=\sum_{i=1}^b3^{i-1}2^{H_b-H_i}
$$
with local totals, at most $l$ exponents are below $a$ on the
event in question. Their positions determine $P_b\bmod 2^a$
since they increase strictly when read from the last gap
and their ranks determine the powers of three. There are
at most $\sum_{j\le l}\binom aj\ll 2^a e^{-cl}$ possible
sets by the fair binomial tail bound, since $l/a$ stays
below $1/2$ by a fixed margin for large $l$. Each residue
allows $O(3^bR^3/2^a)$ offsets as $2^a\le3^b$. Each word
costs $O(3^{-b}R^6)$ by the envelope. Summing over $O(n^2)$
totals and all $v,b$ still gives negligible mass because
$l\gg k$ at each removal. On the original retained paths
the remaining $O(k)$ gaps cost $O(k(n^{1/5}+\ln R))=o(n)$
by (15) and the cap $R^3$. Adding both parts proves (16).

## 6. One approximation for all primitive characters

Continue with $y\le e^n$. Put $M=\exp(n^{0.7})$ and let
$\lambda$ equal one through $M$, decrease linearly to zero
on $[M,2M]$ and vanish thereafter. Split the mass of each
word by $\lambda(X_n)$ and its complement.

### Larger terminal states

Replace the complementary part by tilt with the bounded weight
$$
       \psi(H_n)=(1-\lambda(v))\frac{v^2 f(v)}{y^2 f(y)},
                   \qquad v=y/W_n .
$$
This costs negligible summed absolute mass. Indeed the true
complementary part with $\tau\le n$ is negligible by (14)
and $M>R^3$. For $\tau>n$ domination by tilt applies. Thus
in both measures $K_n>\sqrt R$ costs negligible mass by
$\mathbb E_*K_n=n/3$ and Markov's inequality. On the remaining
words with $v>M$, the state $X_n=v-K_n$ is positive. Hence
the word is valid. The cutoff changes by at most $\sqrt R/M$
and (9) gives $f(X_n)/f(v)=1+O_A(n^{-A})$. Apply (5).
For $v\le M$ both contributions are zero. Estimate (12)
now applies to the entire replacement.

### Smaller terminal states

Retain an initial list of words of length $t$ as follows.
Write $u=X_t$.

- If $\tau\le t$, keep $u\le R^3$ and require
  $y\le\exp((\mu+0.003)t)$. The discarded mass is negligible
  by Section 5. The initial word probability
  $a_w=3^{-t}f(u)/f(y)$ is at most
  $O(\exp((-\ln3+2(\mu+0.003))t))$.
- If $\tau>t$, keep $K_t\le\sqrt R$ and
  $|H_t-4t/3|\le0.002t$. Domination by tilt and the bounds
  in Section 4 give negligible loss and $a_w\ll e^{-0.74t}$.

In both cases $a_w\ll e^{-0.74t}$. The retained $u$ lie in
polynomially many intervals of polynomial length in $n$.
In the second case use $u=y/W_t-K_t$ for each retained total.
The integers $q=3^tu$ are distinct, and any one frequency
$\xi_q$ in (11) fixes $q\bmod 3^s$. In each interval the
spacing in $u$ for that frequency is at least $3^{s-t}\ge1/3$.
Thus each frequency occurs at most polynomially often.

For this part also require
$$
                  u\le\exp((\mu+0.003)s),\qquad H\le2.01s,
$$
where $H$ is the last total of length $s$. These restrictions
cost negligible mass by the crossing estimate from $u$ at
threshold $2M$ and by (16). We use no further restrictions
on the intermediate tail states.

Replace $\lambda f$ in the terminal weight by a nonnegative
Lipschitz function $\phi$ supported in $[0,2M]$, zero at
zero, with supremum and Lipschitz constant $\exp(o(n))$ or
smaller. We detail why one such function suffices. Through
$R$ use $J_n$ from Section 3. On $[R,2M]$ interpolate $f$
linearly on a grid of spacing between
$e^{-2n^{0.55}}/2$ and $e^{-2n^{0.55}}$, including the
endpoints, and multiply by $\lambda$. Blend the two choices
with linear weights on $[R,2R]$. The bounds on $J_n$ and
$f$ give the asserted Lipschitz bound. The interpolation has
negligible relative error before multiplication by $\lambda$
by (9). On $(0,2R]$ the full $L^kJ$ has negligible relative
error by L13786 and $f\gg R^{-2}$ there.

The truncation of $L^kJ$ on this last range is estimated in
summed mass. Its cost over any retained words is at most
$$
 \frac{3^{-(n+k)}}{f(y)}
 \sum_{H_{n+k}-H_n>n^{2/5}} J(X_{n+k})
 \ll \Pr_y(H_{n+k}-H_n>n^{2/5},\ X_{n+k}\in[1,2]).
$$
The sum uses all words of length $n+k$, and $J\ll f$.
On paths ending in $[1,2]$, all states on the added part
are bounded by $3(3/2)^k$ by reversal. By (15), except
on negligible mass the added gaps then total at most
$O(k(n^{1/5}+k))<n^{2/5}$. This proves the required error
bound without dividing an absolute approximation error at
small states by $f(y)$ alone.

For fixed $u$ and $\xi\bmod 3^s$ define
$$
 \mathcal T(u,\xi)=3^{-s}\sum_{\omega:\ H\le2.01s}
 \phi\big((2^Hu-P)/3^s\big)e(\xi\,2^{-H}P/3^s).
$$
Here $\omega$ ranges over positive gap lists of length $s$,
with $H,P$ computed on that list. A nonzero summand forces
positivity of every state in the tail. The character coefficient
of the smaller terminal replacement is consequently
$$
           \sum_w a_w \zeta_w \mathcal T(u,\xi_q)/f(u)
$$
with $|\zeta_w|=1$ by (11), over the retained initial words.

Take a band $L\le u<2L$ for dyadic $L\ge1$, or the band
$0<u<1$ with $L=0$. At each $u$ the number of tails with
final state in $(0,2M]$ is at most
$e^{o(n)}3^s/(1+L)^2$. Indeed their $f$ values are at least
$e^{-o(n)}$ and their sum is bounded by $3^sf(u)$.
At each total the allowed offsets lie in an interval of
length $2M3^s$, so each label $2^{-H}P\bmod 3^s$ has
multiplicity $O(1+M)$ there by distinctness of $P$. Summing
over totals gives multiplicity $e^{o(n)}$.

Put $E=2^{2.01s}/3^s$. The derivative of the argument of
$\phi$ is at most $E$. The same counts apply to derivative
terms almost everywhere. Group by label, use Cauchy within
each label and apply Parseval over all frequencies to get
$$
 \sum_{\xi\bmod 3^s}
 \big(|\mathcal T(u,\xi)|^2+E^{-2}|\partial_u\mathcal T(u,\xi)|^2\big)
       \le \frac{e^{o(n)}}{(1+L)^2}.                          \tag{17}
$$
The normalization is $3^s 3^{-2s}$ times the number of
contributing terms, their multiplicity and the subexponential
bounds. For an interval $I$ in this band of length at most
$1/E$, and any $u_0\in I$,
$$
 \sup_I |\mathcal T(\cdot,\xi)|^2
 \le 2|\mathcal T(u_0,\xi)|^2+
             2|I|\int_I|\partial_u\mathcal T(u,\xi)|^2\,du .
$$
Thus (17) also bounds the sum of the squared suprema up to
an absolute constant. After dividing by $f(u)^2$ the bound
is $e^{o(n)}(1+L)^2$.

There are $O(n)$ bands and the retained intervals need at
most $E$ times a polynomial in $n$ such parts. Use Cauchy
with the $a_w$, whose sum is at most one, then their maximum
and the frequency multiplicity. The squared coefficient
is at most
$$
 \exp\big(-0.74t+
 (2.01\ln2-\ln3+2(\mu+0.003))s+o(n)\big).
$$
The coefficient of $s$ is below $0.651$. All numerical
margins here and in Section 4 follow for example from
$0.6931<\ln2<0.6932$ and $1.0986<\ln3<1.0987$, by summing
$2\sum_{j\ge0} z^{2j+1}/(2j+1)$ through $j=9$ at
$z=1/3,1/2$ with a geometric tail bound.

Both parts define positive measures independent of the
chosen character. Adding them proves (13) for all $y$.

## 7. From characters to densities

At precision $j$ the increment $p_j-p_{j-1}$ subtracts
averaging over the last ternary digit. Set $p_0=1$.
For $j\ge4$ consider first a shell of valuation $b\le j/2$
and put $l=j-b$. Write $z=3^b v$ on it. For uniform units
$v\bmod 3^l$, averaging $h_j(3^b vD)$ over the denominator
is multiplicative convolution with its inverse law at
precision $l$. Subtracting last-digit averaging leaves
just the characters nontrivial on the kernel of reduction
to precision $l-1$, namely the primitive characters.

Replace the denominator by (13) at precision $l$ in this
calculation. Use its projection to precision $l-1$ in the
subtracted term, even if a separate approximation was
available there. By the first bound of (7), increasing the
accuracy in (13) gives supremum error $O_{A,x}(j^{-A-2})$
in the increment. For the tilted denominator use (12)
directly. By multiplicative Parseval the remaining term
has second norm at most $O_{A,x}(j^2 e^{-cl})$ on the shell
with normalized measure. Indeed each retained frequency
is multiplied by a coefficient bounded in (13) or (12).
The additive Haar mass of the shell is $(2/3)3^{-b}$.
The deeper shells including the zero cell have total mass
$O(3^{-j/2})$ and polynomial supremum by (7).

Summing the resulting estimates for $m<j\le2m$, we can
write $p_{2m}-p_m$ as a supremum error $O_{A,x}(m^{-A})$
plus a term of second norm $O_{A,x}(e^{-cm})$. The latter
has supremum $O_{A,x}(m)$ by (7) on the two original
histograms and subtraction of the error. Interpolation
therefore gives
$$
        \|p_{2m}-p_m\|_p
             \ll_{A,x} m e^{-cm/p}+m^{-A}\quad(p\ge2).
$$
For $m\ge p$ sum over $m,2m,4m,\ldots$, decreasing $c$
to absorb the geometric prefactors. This gives a limit in
$L^p$. Its integral over every ternary cell is the original
probability there because all sufficiently fine histograms
have that integral. Thus it is a density $F$, $p_m=\mathcal E_m F$
and all the limits agree almost everywhere. This proves the
error estimate in (1). At $m=\lceil p\rceil$ combine it with
(7) to obtain
$\|F\|_p\ll_x p$.

## 8. Centering the total duration

Put $N=\lfloor\ln y\rfloor$, initially large. Use (10) at
$n=N$. Normalize the main weight there to have tilted mean
one, then subtract one. This gives a bounded centered function
$w(H_N)$, and the actual likelihood is
$1+w(H_N)+O_A(N^{-A})$ uniformly in the word. Indeed its
mean is one, so the normalization changes the bounded main
term by $O_A(N^{-A})$.

For $1\le l\le N/2$ put
$d_l(h)=\mathbb E_*w(h+H'_{N-l})$ using an independent
total. Then
$$
 \big(\mathbb E_* |d_l(H_l)|^2\big)^{1/2}\ll\sqrt{l/N},
 \qquad |d_l(h)|\ll(h+l)/\sqrt N\quad(h\ge l).               \tag{18}
$$
In fact for $r=N-l$ the mass at $j\ge r$ of the remaining
total is $\binom{j-1}{r-1}3^r4^{-j}$. Dividing the mass
at $j+1$ by the mass at $j$ gives
$j/(4(j+1-r))$. The law is unimodal with mode $4r/3+O(1)$
and largest atom $O(r^{-1/2})$ by Stirling's bounds.
Translation by one costs twice the largest atom in summed
absolute mass. Thus $d_l$ has Lipschitz constant
$O(N^{-1/2})$ on the integers. Compare with an independent
copy of $H_l$, using centering and
$\operatorname{Var}_* H_l=4l/9$, for the first estimate.
Comparison of $h$ with that copy gives the second by
$\mathbb E_* H_l=4l/3$.

For $j\le N/2$ use the signed histogram
$$
 \Delta_j(z)=\mathbb E_* w(H_N) h_j(z(y-Z_*))
            =\mathbb E_* d_j(H_j) h_j(z(y-Z_*))
$$
for $j\ge1$, and $\Delta_0=0$. Only the first $j$ gaps
matter to the cell. Cauchy with (7) and (18) gives
$$
      \|\Delta_j\|_\infty\ll_x j^{3/2}/\sqrt N.               \tag{19}
$$
On the shell of valuation $b\le j/2$, use $l=j-b$.
The denominator at precision $l$ now has signed weight
$d_l(H_l)$. On totals at most $3l$ the weight is bounded
by $O(l/\sqrt N)$, so (12) gives primitive coefficients
$O(l e^{-cl}/\sqrt N)$ for that portion. The other totals
cost $O(e^{-cl}/\sqrt N)$ in absolute mass by the second
estimate in (18) and the exponential moment of the tilted
gaps. For example, on $H_l>3l$ bound the first moment there
by $2^{-3l}\mathbb E_*[(H_l+l)2^{H_l}]=O(l(3/8)^l)$.
Thus the factor $N^{-1/2}$ persists at every precision.
The preceding histogram is the projection of this same
signed law. Section 7 with the crude bound in (7) now gives
$$
             \|\Delta_j-\Delta_{j-1}\|_2
                \ll_x e^{-cj}/\sqrt N .
$$
For $b>j/2$ use (19) and the shell mass, and use (19) alone
for bounded $j$.

Take a power of two $J\in(N/4,N/2]$. Sum the second norm
estimates over $m<j\le2m$ and interpolate with (19) at the
two endpoints. The resulting block costs
$O_x(m^{3/2}e^{-cm/p}/\sqrt N)$ in $L^p$.
Sum over dyadic $m<J$, including the first increment
separately. The terms through $m=p$ sum geometrically in
$m^{3/2}$, and those above $p$ are summable after extracting
$p^{3/2}$ by the exponential factor. Hence
$\|\Delta_J\|_p\ll_x p^{3/2}/\sqrt N$. The difference of the
two actual histograms of $F_y,F^*_y$ at $J$ equals $\Delta_J$
up to supremum error $O_{A,x}(J^2N^{-A})$ by (7) and (10).

For $p\le J$ the two remaining tails cost
$O_x(N e^{-cN/p}+N^{-1})$ by (1). This is within the same
bound because $z^{3/2}e^{-cz}$ is bounded on $z\ge0$.
For $p>J$ or bounded $N$ use the individual norm bounds
in (1). Since $N\asymp\ln y$ this proves (2).

## 9. The conditional population

Write $y=6i-3$ with $i$ uniform from 1 to
$Q=\lfloor(Y+3)/6\rfloor$, and take
$t=\lfloor(\log_2 Y)/8\rfloor$. Whether a visit occurs
from date $t$ onward is a function of $T^t y$. A visit
before $t$ requires $y\le2^t x$ since $T^i y\ge2^{-i}y$
at every date. Thus both the hit indicator and its complement
are functions of the endpoint up to probability $O_x(Y^{-7/8})$.

Take $r=\lfloor\delta_0\ln Y\rfloor$ with $\delta_0>0$
sufficiently small. Apply L13897(2) with progression step
six, offset $-3$, index modulus $3^{r-1}$, error power four
and time coefficient $1/9$. Indeed $t\ge(\log_2 Q)/9$
and $6\cdot3^{r-1}\le Q^\delta$ for the exponent of that
result when $Y$ is large. The map $i\mapsto6i-3$ induces a
bijection of these index classes onto the multiples of three
modulo $3^r$. After the endpoint test and division by an event
probability at least $\beta$, the law of $y\bmod 3^r$ is
within $O_{x,\beta}((\ln Y)^{-3})$ of uniform on these
multiples in summed absolute mass.

Couple this residue to the residue of $a$ of Haar probability
on $3\mathbb Z_3$ by matching the smaller of the two masses
at each residue, then coupling the remainders. Complete each
draw from its own conditional law given its residue.
Failure to match or $y<\sqrt Y$ has probability
$O_{x,\beta}((\ln Y)^{-3}+Y^{-1/2})$. On this event use the
individual bounds in (1). Otherwise (2) costs
$O_x(p^{3/2}/\sqrt{\ln Y})$. The histograms of $F^*_y$
and $F^*_a$ coincide at precision $r$. For $p\le r$ their
distance is $O_x(r e^{-cr/p}+r^{-1})$ by (1), within the
same cost since $r\asymp\ln Y$. For $p>r$ use (1) directly
on the two densities. This proves (3), and the coupling
used no choice depending on $p$.

Finally take $3\nmid x$. By L13795 with exponent one and
class zero, a positive lower fraction of the sample visits
$x$. To obtain misses it suffices to find a positive odd
$z$ prime to three such that neither $x$ nor $z$ reaches
the other. Apply the same result at $z$. No path can visit
both. At five take $z=85$, since both go to one in a single
odd return. At one, given a miss, take an odd state on the
missed path and advance one odd return to ensure a unit at
three. If $x>1$ misses one take $z=1$. Otherwise for $x>1$
take $z=(4^l-1)/3$ above every state on the path of $x$ to
one, with $3\nmid l$. This $z$ is prime to three by reduction
modulo nine. Its first odd return is one and no later odd
state exceeds one. These choices prove the asserted lower
probabilities.
