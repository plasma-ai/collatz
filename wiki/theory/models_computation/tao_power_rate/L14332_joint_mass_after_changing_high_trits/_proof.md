---
name: theory/models_computation/tao_power_rate/L14332_joint_mass_after_changing_high_trits/_proof
desc: |
  Invert a gap list and sum by total duration. A simultaneous
  merger fixes the binary beginning of many paths. Two inverse
  pairs complete them to a common target. Append a strict first
  hit to preserve most of the ternary digits.
tags: []
sources: []
created: 2026-12-23T00:47:44Z
updated: 2026-12-23T00:47:44Z
---

# theory/models_computation/tao_power_rate/L14332_joint_mass_after_changing_high_trits/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14332_joint_mass_after_changing_high_trits/_index|L14332]].
We use the density in L13786, the merger in L13804 and the
existence of strict arrivals in L14148. Write $\log=\log_2$,
$\theta=\log 3$, $\delta=\theta-1$ and $\nu=2-\theta$.
Use $T(2v)=v$, $T(2v+1)=3v+2$, and let $J_n$ count odd
departures in $n$ shortcuts. Write $G_n(x)$ for the total
number of shortcuts in $n$ odd returns from $x$.

## 1. A bound at each duration

By L13786 the real law has a density $f$ with
$f(v)\asymp(1+v)^{-2}$ on $v>0$. Extend it by zero elsewhere.
The ternary series converges since the $i$th term has
valuation $i-1$ at three.

For a list of $j$ sampled gaps put
$$
 H=H_j,\qquad P=\sum_{i=1}^j 3^{i-1}2^{H-H_i},
 \qquad X=\frac{2^H-P}{3^j}.
$$
The list fixes $Z\equiv2^{-H}P\bmod 3^j$ and gives
$U=2^{-H}(P+3^jU')$ with $U'$ an independent copy of $U$.
Its probability is $2^{-H}$. Changing variables from $U'$ to
$s=(U-1)/r$ gives its contribution to $B_j(t)$ at this residue
as
$$
                    \int_a^b f(X+2^{H-d}s)\,ds.                \tag{3}
$$
With $F_g(v)=(3v+1)/2^g$ and $I_g(v)=(2^g v-1)/3$, the
identity $F_{g_1}\circ\cdots\circ F_{g_j}(X)=1$ means that
the forward order from $X$ is the reverse of the sampled order.

At a fixed $H$ the numerator $P$ determines the list.
For $j>1$ the binary valuation of $P-3^{j-1}$ is $g_j$.
Divide the difference by $2^{g_j}$ and repeat, recovering
$g_1$ from $H$. At one residue $t$ and duration $H$ all
the $P$ are congruent modulo $3^j$, so distinct $X$ have
spacing at least one. At each $s$ the common shift in (3)
preserves spacing. Thus the summed integrand is bounded by
a constant, even for lists with $X<0$. If all shifted
arguments exceed $A\ge1$, the bound is $O(1/A)$ by summing
the quadratic tail.

Since $\mathbb E(3/2)^{g_i}=3$, all lists with $H>6j$
together cost at most
$$
                  2^d 3^j(3/2)^{-6j}\ll 2^{-c_0j}
$$
for some $c_0>0$, using $7/4+\theta<6(\theta-1)$.
This proves $M_j(j)\ll_{a,b}j$.

If $t\equiv1\bmod 3^m$ for $0\le m\le j$, the first $m$
sampled gaps invert one to a positive odd integer $z$.
Indeed the congruence says that the first inverse $I_{g_1}(1)$
is integral when $m>0$. Subtract the first term of the sum,
multiply by $2^{g_1}/3$ and continue with one less trit.
Each integral inverse of a positive odd integer is positive
and odd. Hence $S^m z=1$ with exactly these gaps reversed.

For $m=j$ the inputs $X$ are therefore exactly the positive
odd integers with $S^j X=1$, each once. A fixed successful
$X$ has $H=G_j(X)=2j+O_X(1)$ eventually, since $S(1)=1$
with gap two. Its term in (3) tends to zero by $a>0$, and
is bounded by $O_{a,b}((1+X)^{-2})$. Summable domination
proves $M_j(0)\to0$.

## 2. Many durations ending at one prescribed site

Call a rational odd if its numerator and denominator in lowest
terms are odd. Congruences modulo powers of two use the inverse
of the denominator. The shortcut uses parity at two and allows
even intermediate values. An odd rational has a next odd site
unless it is $-1/3$. For any odd rational $v$ and gap $g\ge1$,
$I_g(v)$ is odd and $3I_g(v)+1=2^g v\ne0$, so its return to
$v$ realizes exactly that gap.

Let $\ell$ be a sufficiently large integer, $N_0\ge40\ell$
an integer, and $w$ an odd rational with $1\le w\le2^\ell$.
For some absolute $c_1>0$ we construct at least $c_1\ell$
distinct paths to $w$ with the following inputs and durations.
$$
 \begin{aligned}
 x_i&=1+2^i(u-1),\qquad 0<u-1<2^{-4\ell},\quad 0\le i\le\ell/4,\\
 S^K x_i&=w,\qquad G_K(x_i)=H_*+i,\\
 K&=\kappa+2\ell+2N+1,\qquad H_*=5\ell+3N+b_0,\\
 N&=N_0+O(1),\qquad b_0=N_0\log(9/8)-\log w+O(1).
 \end{aligned}                                                 \tag{4}
$$
Here $1\le\kappa\le\ell$ is chosen using $\ell$ alone.
If the denominator of $w$ divides $3^L$, the denominators
of the $x_i$ divide $3^{K+L}$ by the inverse formulas.

### A binary residue for the beginning

By L13804 (1) and (2), for $D=\lfloor c\ell\rfloor$ with a
sufficiently small absolute $0<c<1$, there is a residue of
$v$ modulo $2^\ell$ for which
$$
 \big(T^\ell(3^p v+q),p+J_\ell(3^p v+q)\big)
              =\big(T^\ell v,J_\ell(v)\big)
       \qquad (0\le p\le D,\ |q|\le2^D)                       \tag{5}
$$
for integer $p,q$ and large positive lifts. This equality
extends to rational lifts with odd denominator. Indeed the
first $\ell$ parities in each expression depend only on the
residue, since one step loses just one binary digit. On that
residue the affine slopes in $v$ are $3^{p+J_\ell}/2^\ell$,
equal by (5), and the values agree at an integer lift.

Choose $e\in\{0,1\}$ to make $u=v+e$ odd. Fix one further
bit of $u$ to make $T^\ell u$ odd, since adding $2^\ell$
changes this image by an odd integer. The first $\ell$
shortcuts of $u$ now give a fixed word of
$\kappa=J_\ell(u)$ full odd returns. Denote its affine
composition by $P_0$.

For every $0\le i\le\lfloor D/4\rfloor$ put $c_i=1-2^i$.
The first $i$ shortcuts of $x_i=2^iu+c_i$ have the parities
of $c_i$, so
$$
       T^i x_i=3^{a_i}v+3^{a_i}e+T^i c_i,\qquad a_i=J_i(c_i).
$$
We use signed integers here only to compute the intercept.
Since $|Ty|+1\le(3/2)(|y|+1)$, we have
$|T^i c_i|+1\le3^i$. The shift is at most $2\cdot3^i$
in absolute value, within $2^D$ for large $\ell$. Equation
(5) thus merges all these inputs at $T^\ell u$ after
$\ell+i$ shortcuts with exactly $\kappa$ odd departures.

### Completing to the target over the reals

Append $2\ell$ gaps of two. Write $D_0=F_2^{2\ell}\circ P_0$
for the resulting affine map on the base input. Then
$$
   V=D_0(1)=1+O((27/32)^\ell),\qquad
   D_0'=(3/4)^{2\ell}3^\kappa 2^{-\ell}.
$$
Indeed $F_2$ fixes one, and formal evaluation of the prescribed
branches gives $0<P_0(1)\le2(3/2)^\ell$.

Put $\lambda=8/9$. Choose the least positive odd $b_0$ with
$\lambda^{N_0} I_{b_0}(w)>15/2$, then the least $N\ge N_0$
with $\lambda^N I_{b_0}(w)\le15/2$. Since $(9/8)^6>2$,
$N_0\ge40\ell$ and $w\le2^\ell$, we have $b_0>1$.
The identity $I_{g+2}(w)=4I_g(w)+1$ bounds the overshoot
by an absolute constant. This gives both estimates for
$b_0,N$ in (4), and
$$
             20/3<\lambda^N I_{b_0}(w)\le15/2.
$$
Thus $s_0=\lambda^N I_{b_0}(w)-V$ lies in $[5,7]$ for
large $\ell$.

The inverse compositions $I_1\circ I_2$ and $I_2\circ I_1$
send $y$ to $\lambda y-5/9$ and $\lambda y-7/9$.
The two images of $[5,7]$ under $s\mapsto\lambda s+5/9$
and $s\mapsto\lambda s+7/9$ cover $[5,7]$. Hence choose
$s_h\in[5,7]$ and $a_h\in\{5/9,7/9\}$ with
$s_{h-1}=a_h+\lambda s_h$ for $1\le h\le N$. Put
$R_h(y)=\lambda y-a_h$. Then
$$
 R_1\circ\cdots\circ R_N(I_{b_0}(w))
   =\lambda^N I_{b_0}(w)-s_0+\lambda^N s_N
   =V+\lambda^N s_N.
$$
Undoing $D_0$ gives $u=1+\lambda^N s_N/D_0'$.
The error is positive and at most
$7\lambda^{40\ell}(4/3)^{2\ell}2^\ell<2^{-4\ell}$
for large $\ell$, since $40\log(9/8)>5+2\log(4/3)$.

Inversion from $w$ keeps every odd site odd at two. In
particular the inverse of the prescribed word $P_0$ from
any odd terminal fixes the initial residue modulo
$2^{\ell+1}$, because differences are multiplied by
$2^\ell/3^\kappa$. Thus the recovered $u$ has the prescribed
bits and $u-e$ satisfies (5). All paths are positive by going
forward from $x_i>1$. The $2\ell$ twos, $N$ pairs and
final gap $b_0$ add $2\ell+2N+1$ returns and
$4\ell+3N+b_0$ shortcuts. This proves (4).

Whenever we append the same continuation from $w$ to one,
let $j$ be the new number of returns and $H+i$ the new
durations. The sampled words obtained by reversal have one
common label, since
$$
   1-2^{-H-i}3^j x_i\equiv1-2^{-H}3^j u\pmod{3^j}              \tag{6}
$$
by $2^{-i}x_i-u=2^{-i}-1$, integral at three. For
$j\ge K+L$ this label agrees with one through $j-K-L$
trits. If also $H+i\le d$, the arguments of $f$ in (3)
lie in $[1,2+b]$. L13786 gives each such distinct word
a contribution bounded below by a positive constant
depending only on $a,b$.

## 3. Preserving more than 94.66 percent of the trits

Set
$$
 s=8209/5000,\qquad \gamma_*=\frac{7/4-\theta}{\nu},
 \qquad \gamma=9466/10000.
$$
We need the two strict inequalities
$$
 \begin{aligned}
 s\log s-(s-1)\log(s-1)&>\theta,\\
 \gamma_*+(1-\gamma_*)\frac{\delta}{s-1}
       &=1-\frac{s-\theta}{4(2-\theta)(s-1)}>\gamma .
 \end{aligned}                                                 \tag{7}
$$
For short rational checks put $v=(x-1)/(x+1)$ for $x>1$.
Summing the geometric series after integration gives
$$
 0<\ln x-2\sum_{h=0}^6\frac{v^{2h+1}}{2h+1}
       \le\frac{2v^{15}}{15(1-v^2)} .
$$
Substitution gives the following strict bounds on $10^7\ln x$.
$$
 \begin{array}{c|rr}
 x&\text{lower}&\text{upper}\\
 3/2&4054650&4054652\\
 2&6931471&6931473\\
 s&4957931&4957933\\
 1/(s-1)&4434784&4434787
 \end{array}
$$
In particular $s\cdot4957931+(s-1)\cdot4434784>4054652+6931473$
and $\theta>4953/3125$. Substitution of this lower bound
for $\theta$ in the increasing expression on the second
line of (7) proves that line.

By (7) choose a fixed $C$ with
$$
        \gamma-\gamma_*< C <
                     (1-\gamma_*)\frac{\delta}{s-1}.
$$
At every large $j$ put $n=\lfloor Cj\rfloor$ and
$G=\lfloor sn\rfloor$. Use L14148 at target one and duration
$G$ with every profile entry $n/G$. In its notation
$H_2(p_*)=\theta p_*$ for binary entropy $H_2$ and
$p_*>1/2$. The first inequality of (7) gives
$H_2(1/s)>\theta/s$, so $n/G$ stays in a compact subset of
$(0,p_*)$. The nonempty family there supplies a positive odd
integer $z$ with $T^G z=1$, all earlier sites above one and
exactly $n$ odd departures. Thus $\tau(z)=n$, $G_n(z)=G$.

Multiplying step ratios gives
$$
 G=\theta n+\log z+
    \sum_{i=0}^{n-1}\log\left(1+\frac{1}{3S^i z}\right).
$$
All $n$ departures are distinct by first arrival, so sorting
bounds the sum by $O(\log(n+1))$. Put
$$
 L=\left\lfloor\frac{\log((z+1)/2)}{\delta}\right\rfloor,
 \qquad w=(2/3)^L(z+1)-1.
$$
This undoes $L$ gaps of one. The odd rational $w$ lies in
$[1,2)$ with denominator dividing $3^L$, and
$L=(s-\theta)n/\delta+O(\log j)$.

Take $\ell=\lfloor\epsilon j\rfloor$ with small fixed
$\epsilon>0$, choose $\kappa$ as in Section 2, and set
$$
 N_0=\left\lceil
       \frac{2j-d+2\ell-2\kappa-L+G-2n}{4-2\theta}
                       \right\rceil.
$$
Since $G=\theta n+\delta L+O(\log j)$,
$$
           2N_0=(1-\gamma_*)j-L-n+O(\ell+\log j).
$$
The leading coefficient of $j$ on the right, before the
error, is $1-\gamma_*-C(s-1)/\delta>0$. Thus $N_0\ge40\ell$
for sufficiently small fixed $\epsilon$ and all large $j$.

Apply (4) to $w$ and append the $L$ unit gaps to $z$, the
$n$ returns to one and $j-K-L-n$ gaps of two at one.
The last number is $\gamma_*j+O(\ell+\log j)>0$. Since
$b_0=N_0\log(9/8)+O(1)$ the base duration is
$$
 \begin{aligned}
 H&=H_*+L+G+2(j-K-L-n)\\
  &=2j+\ell-2\kappa-N+b_0-2-L+G-2n\\
  &=d-\ell+O(1).
 \end{aligned}
$$
Hence $H+i\le d$ for all constructed paths. Moreover
$j-K-L=\gamma_*j+n+O(\ell+\log j)>\gamma j$ by the strict
lower bound on $C$, decreasing $\epsilon$ if needed.
Thus $K+L\le K_j$. Equation (6) and the lower bound after
it give $M_j(K_j)\gg_{a,b}\ell\gg_{a,b}j$. This proves (1).

## 4. A sublinear number of free trits

Suppose the time bound in (2) holds, and take $k=o(j)$.
Put $m=j-k$. Section 1 gives a positive odd integer $z$
after the first $m$ inversions from one, with $S^m z=1$.
Let $h$ be the duration of the other $k$ gaps. Their forward
composition sends $X$ to $z$ with slope $3^k2^{-h}$ and
intercept between zero and $(3/2)^k-1$, by comparison at
zero with $k$ successive unit gaps. Thus $H=G_m(z)+h$ and
$$
 X\ge-2^{h-k},\qquad
 X+2^{H-d}s\ge 2^{h-k}(a2^{G_m(z)+k-d}-1)\quad(a\le s\le b).
                                                                    \tag{8}
$$

Choose $\eta>0$ so small that $\log(1+z)\le\eta j$ implies
$\tau(z)\le j/16$ on successful starts. For these $z$ the
remaining returns at one give
$G_m(z)\ge2m-\tau(z)\ge2m-j/16$. The exponent in (8)
is at least $3j/16-k$, so even for $X<0$ the shifted
argument grows exponentially in $j$.

If $\log(1+z)>\eta j$, the intercept bound gives $X>0$
for large $j$. Each step $F_g$ on positive inputs satisfies
$F_g(v)+1\le(3/2)(v+1)$, so
$X+1\ge(2/3)^k(z+1)>2^{\eta j-\delta k}$.
In both cases the spacing estimate of Section 1 gives
exponential decay per duration, uniformly over all allowed
residues. Sum through $6j$ and use the tail bound beyond it.

Conversely, failure of the time bound gives positive odd
integers $z\to\infty$ with $m=\tau(z)<\infty$ and
$\ell=\lceil\log(1+z)\rceil=o(m)$. Use (4) with $w=z$
and $N_0=40\ell$, and append the $m$ actual returns to one.
Now $j=K+m$, $k=K\asymp\ell=o(j)$ and $H_*+i=O(\ell)$.
Each odd departure up to the first visit is at least three,
so the product formula gives
$$
                G_m(z)\le m\log(10/3)+\log z .
$$
As $(10/3)^4<2^7$, the final durations $H_*+i+G_m(z)$ are
below $d$ for all sufficiently late choices. Take $L=0$ in
(6). One class agreeing with one through $m$ trits receives
$\gg\ell$ distinct contributions, giving $M_j(k)\gg_{a,b}k$.
Pass to strictly increasing $j$ and set $k_j=0$ off this
subsequence to contradict the left side of (2).
