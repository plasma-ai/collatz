---
name: theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_proof
desc: |
  Joint entropy bounds preserve a central range of totals under
  inverse iteration. A final block fixes the initial ternary
  residue, while a decreasing path supplies the target.
tags: []
sources: []
created: 2026-12-12T04:33:01Z
updated: 2026-12-12T04:33:01Z
---

# theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_proof

[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|..]]

***

For odd positive $x$, write $Sx=(3x+1)/2^{g(x)}$
with $g(x)=v_2(3x+1)$. Each odd step costs $1+g(x)$
ordinary steps. Use $\theta=\log_2 3$, $\nu=2-\theta$,
and $\ln$ for natural log. We use [[theory/models_computation/tao_power_rate/L13781_polynomial_bit_length_inverse_classes/_index|L13781]]
only in the final section to reach the prescribed target.
The proof first produces a residue class of intermediate targets.
At every such target it keeps a positive amount of inverse weight
with the total number of halvings close to its mean. The last
block of inverse steps supplies the desired initial congruence
and the precise running time.

## 1. Entropy with explicit constants

Let $g_i$ be independent positive integers with law $\Pr(g_i=g)=2^{-g}$,
$H_r=\sum_{i=1}^r g_i$ and
$Y_r=\sum_{i=1}^r3^{i-1}2^{-H_i}$. Powers of two in denominators
are units modulo powers of three. Set $R_r=3^r\Pr(Y_r=\cdot\bmod3^r)$.
Write $J_h(r)$
for the expected $3\sum_{i=0}^2(p_i-1/3)^2$ of ternary digit $h$
of $Y_r$, digits numbered from 1, conditional on all lower digits
and $H_r$. Put $F_h=J_h(h)$. For $u<\min(h,r)$,
$$
 J_h(r+1)\le J_h(r),\qquad J_{h+1}(r+1)\le J_h(r),\qquad
 J_h(r)\le J_h(u)J_{h-u}(r-u)/2.
$$
For the first two reveal respectively the appended or prepended
gap. Given the total, the first change is a translation, the second
is the map $y\mapsto(1+3y)/2^g$, shifting the digits by one.
For the third reveal both totals and both sets of lower digits
through places $h-1,h-u-1$. This fixes the carry in
$Y_u+3^u2^{-H_u}Y'_{r-u}$. The two next digits convolve, up to
a fixed translation and unit factor. The displayed statistic is
twice the squared magnitude of a nontrivial Fourier coefficient
on three points. Independence gives the product, and forgetting
the extra conditioning decreases the average by convexity.

Let $L=H_r,\ N=\lceil L/\theta\rceil,\ A=2^L Y_r$. The pair
$(A,L)$ recovers the entire word since for $r>1$ the valuation
of $A-3^{r-1}$ is its final gap. Strip that gap and repeat.
The first $N$ digits given $L$ recover $A\bmod3^N$. The
quotient is at most $Y_r$, with
$$
 \mathbb E\sqrt{Y_r}\le(2\sqrt2-1-\sqrt3)^{-1}<11 .
$$
The entropy of the quotient is at most $11+\ln3$ by comparison
with probabilities proportional to $\exp(-\sqrt k)$, whose
normalizing sum starting at zero is at most $1+\int_0^\infty
\exp(-\sqrt s)\,ds=3$. The entropy of $L$ is at most
$\ln(2r)+1$ by comparison with a geometric law of mean $2r$.
All entropies here use nats. Since the word entropy is
$2r\ln2$ and $\mathbb E N\ln3\le2r\ln2+\ln3$, the sum of
expected conditional digit deficits through $N$ is at most
$\ln(2r)+15$. Each deficit bounds the digit statistic divided
by six, by the second derivative of $s\ln s$.

Take $v\ge 2^{11}, r=10v$. Then
$$
 \Pr(N<12v)\le ((31/33)^{10}(32/31)^{12\theta})^v
                  < 2^{-v/50}.
$$
This uses $\mathbb E t^g=t/(2-t)$. On missing digits charge
the maximal statistic 2. For some $11v<h\le12v$ we have
$J_h(10v)\le6(\ln(20v)+16)/v$. Splitting at $10v$
and using monotonicity of $F$ gives
$$
 F_{12v}\le F_h\le 3(\ln(20v)+16) F_v/v.
$$
Set $L_0=2^{42}$. For $h\ge L_0$, iterate eight times with
$v_i=\lfloor h/12^i\rfloor$, ending with $F_{v_8}\le2$.
All $v_i$ are at least $2^{11}$ and $1/v_i\le1.001\cdot12^i/h$.
Consequently
$$
 F_h\le2\left(\frac{64(\ln h+17)}h\right)^8 12^{28}
          \le 2^{-140}(h/L_0)^{-7}.                       \tag{1}
$$
The last comparison holds at $L_0$ by $\ln L_0<30$ and
decreases thereafter after multiplication by $h^7$.

To include extra digits, set $F_h(l)=J_h(h-l)$ for
$h>l\ge0$. For $v=\lfloor h/12\rfloor>l,\ v\ge2^{11}$
the same proof gives
$$
 F_h(l)\le3(\ln(20v)+16)F_v(l)/v .
$$
Indeed $F_h(l)$ decreases in $h$ at fixed $l$.
At the chosen digit $h'\in(11v,12v]$, the split after
$10v$ leaves $h'-10v>v>l$. Thus (1) holds for $F_h(l)$
whenever $h\ge L_0$ and $\lfloor h/12^8\rfloor>l$.

Let $L_0\le q\le d\le d+e\le4q$ with
$0\le e<\lfloor d/12^8\rfloor$. For $d$ gaps, keep
the joint law of the total and the low $q$ digits. Lift the
remaining digits through $d+e$ independently and uniformly.
Write $P$ for the original joint density of $H_d$ and
$Y_d\bmod3^{d+e}$ and $U$ for the lifted density.
The reference measures are counting measure on totals and
uniform probability on residues. With $w=q/L_0$,
$$
 {\cal D}(P\Vert U)\le\sum_{h=q+1}^{d+e}J_h(d)
       \le 2^{-96}w^{-6},\qquad
 \int ((1-\epsilon)U-P)_+\le 2^{-95}w^{-6}/\epsilon .       \tag{2}
$$
Here $0<\epsilon<1$. The first inequality follows from the chain
rule for relative entropy and $\ln u\le u-1$. For the second
use (1) with $l=0$ for the digits through $d$, by monotonicity
in the number of gaps. For higher digits use $l=h-d$.
There are at most $4q$ terms. For the one-sided estimate use
$u\ln u-u+1\ge(1-u)^2/2\ge\epsilon(1-\epsilon-u)/2$
on $0\le u\le1-\epsilon$ and integrate with $u=P/U$.
The estimates also hold if we translate the residue by
$3^d2^{-H_d}a$ given the total, since this preserves the lift.

## 2. Transferring an average to one target

For a chosen set of words of $p$ gaps, let $K f(t)$ sum
$3^p2^{-G} f(v)$ over the words with $G=H_p$ for which
$v=2^G(t-Y_p)/3^p$ is integral. Given a positive odd $t$
all these are genuine positive inverse branches ending at $t$.
Indeed divisibility gives successive integers by peeling gaps in
order, with each predecessor $(2^g t-1)/3$ positive and odd.
For $f$ nonnegative of period $3^r$, the mean of $K f$
over a period $3^{p+r}$ is the word probability of selection
times the mean of $f$. In fact each word selects one class
of $t$ modulo $3^p$, on which $v$ runs once through the
residues modulo $3^r$ as $t$ runs over a period. The unrestricted operator takes $R_r$
to $R_{p+r}$, directly by splitting the random sum.
For selected words at a fixed total $G$ with $Y_p\le B$, we have
$$
             K_G f(t)\le(B+3^{p+r}2^{-G})\operatorname{av}f.    \tag{3}
$$
For each residue of $v$, the distinct integers $2^G Y_p$
lie in one class modulo $3^{p+r}$ in $[0,2^G B]$.

Start at $p_0=16L_0$, and use $q_i=\lfloor p_i/16\rfloor$,
$p_{i+1}=p_i+q_i$. Select the first $p_0$ gaps and each
successive block of $q_i$ gaps when its total differs from
twice its length by at most the length divided by 2000. For a
block of length $b\ge L_0$ the probability of failure is
at most $2\exp(-b/10^8)<2^{-110}(b/L_0)^{-6}$, by applying
the geometric moment at $\exp(\pm 10^{-4})$.
Also require $Y_{p_0}\le2^{13}$. The initial probability
of selection exceeds $3/4$ by the half moment above. Every
selected prefix through $p=p_i$ has $Y_p\le B=2^{14}$,
since each appended contribution is at most
$3^p2^{-1.9995p}(3/2)^{p/16}<2^{-.3p}$.
For $r\le.21p$ the factor on the right in (3) is at most
$2^{15}$. There are at most $p$ possible totals.

For each $i$, consider the following measure $M_i(t)$
on totals through $p_i+q_i$ gaps. The first $p_i$
gaps pass the selection just defined, while the remaining
$q_i$ gaps are unrestricted. Set
$$
 M_i(t)(l)=3^{p_i+q_i}\Pr(\text{selection},\
     H_{p_i+q_i}=l,\ Y_{p_i+q_i}\equiv t\bmod3^{p_i+q_i}).
$$
This measure is periodic in $t$. Impose the same total test on
the final $q_0$ gaps of $M_0$ to obtain $M'_0$.
Its mass still exceeds $3/4$ on average by the bounds above.
Fix a class modulo $3^{17L_0}$ where that mass is at least $3/4$.

## 3. Keeping the total in the induction

Take any positive odd $t$ in this class. Set $p=p_i$,
$q=q_i,\ q'=q_{i+1},\ w=q/L_0,\ \epsilon_i=2^{-10}/w$.
Write $P_b$ for the law of $H_b$. We claim
$$
 \left\|((1-\epsilon_i)M_i(t)*P_{q'}-M_{i+1}(t))_+\right\|_1
 \le 2^{-22}w^{-4}.                                           \tag{4}
$$
Indeed apply (2) to $d=q+q'$ gaps, with $e=0$.
The lift keeps the residue through $q$ digits, which depends
only on the first $q$ gaps, and the full total. Thus the lifted
density at any residue is the joint density through $q$ gaps
convolved in the total with $P_{q'}$.
The cost in integrated positive part of this comparison is at
most $2^{-85}w^{-5}$. Removing words whose first $q$ gaps
fail the total test costs at most $2^{-110}w^{-6}$ more.

Apply the selected operator on $p$ gaps. At each head total $G$
it evaluates the subsequent density at $v=2^G(t-Y_p)/3^p$
and translates the subsequent total by $G$. This follows from
$Y_{p+d}=Y_p+3^p2^{-G}Y'_d$. Hence the actual expression after
removal is exactly $M_{i+1}(t)$, and the lifted expression before
removal is $M_i(t)*P_{q'}$. Since $q+q'<.21p$, (3) costs at
most $2^{15}$ per $G$ including the entire sum over subsequent
totals. There are at most $p\le17q$ choices of $G$.
This proves (4).

For $p=p_i\ge2^{110}$,
$$
      M_i(t)\{l:|l-2(p+q)|\le2.5\sqrt p\}\ge1/4 .                 \tag{5}
$$
To see this, iterate (4) using positivity and contractivity of
convolution by a probability measure. The reference measure is
$M'_0*P_{p+q-p_0-q_0}$. Since $q_{i+1}\ge1.06q_i$, the sum
of the multiplicative losses $\epsilon_i$ is below $1/40$
and the sum of additive losses is below $1/100$.
The initial deviation is at most $(p_0+q_0)/2000<\sqrt p/2$.
The independent total has variance at most $2(p+q)$.
Chebyshev's inequality gives a retained fraction at least
$1-2.125/4$, and
$(3/4)(1-1/40)(1-2.125/4)-1/100>1/4$.

## 4. First visits

Let $D=2^{2^{256}}$, let $z$ be any positive odd number
prime to three, and take $X\ge Dz$. Write $Q=17\cdot2^{42}$.
By [[theory/models_computation/tao_power_rate/L13781_polynomial_bit_length_inverse_classes/_index|L13781]] choose a nonperiodic positive odd
$t$ in the class from Section 2 with $S^s t=z$, $s=\lceil Q^{5/2}\rceil+1$,
and all $s$ gaps at least 4. Put $\ell=\log_2(t/z)$.
Then
$$
                10s<\ell<2^{249}.
$$
Indeed $250000Q^5<2^{249}$ since
$\log_2 Q<46.1$. Use the lower bound of L13781 for
the other side.
In particular $t>2^{16}$, the path from $t$ to $z$
decreases strictly, and $n=\log_2(X/t)\ge(3/4)\log_2(X/z)$.
Choose $p=p_i$ with $1.12\nu p\le n<1.19\nu p$.
This is possible because the ratios of successive $p_i$
are at most $17/16$. Then $p>2^{255}$ and
$w=q_i/2^{42}>2^{200}$.

Fix an integer $0\le e\le2^{-36}\log_2(X/z)$ and
a class $a\bmod3^e$. For each integer $n/\nu-\sqrt n\le j\le n/\nu$,
set $d=j-p,\ h=\lfloor n+\theta j\rfloor,\ q=q_i$.
Thus $.11p<d<.20p,\ d+e\le.21p<4q$ and
$e<\lfloor d/12^8\rfloor$ by $n<.5p$ and the bound on $e$.
Sum $3^{j+e}2^{-h}$ over selected heads and all final words
of length $d$ with the prescribed total and congruence. At
head total $G$ and head inverse $v$ the terminal density is
$$
  3^{d+e}\Pr(H_d=h-G,\
              Y_d+3^d2^{-H_d}a\equiv v\bmod3^{d+e}).
$$
The congruence says exactly that the resulting start is in the
required class. This follows by solving for the final inverse
$x=2^{h-G}(v-Y_d)/3^d$, where $Y_d$ now denotes the
independent final block. By (2) and (3), the full weight is at least
$$
        \tfrac12 (M_i(t)*P_{d-q})(h)-2^{-94}2^{15}w^{-6}.
$$
Indeed distinct $G$'s specify distinct remaining totals.
The shift by $3^d2^{-H_d}a$ leaves the lift unchanged.
As in (4), the low digits stop at $q$ gaps and the rest
of the total gives a convolution. For the mass in (5) and
$b=d-q>.047p$, one has
$$
 |h-l-2b|\le 1+\nu\sqrt n+2.5\sqrt p<14\sqrt b.
$$
Every such mass of $P_b$ is at least $2^{-640}/\sqrt p$.
At $2b$ it is at least $1/(4\sqrt b)$, and ratios outward
in this interval exceed $1-20/\sqrt b$, by
$P_b(H)=\binom{H-1}{b-1}2^{-H}$. In detail the ratios right and left
are $H/(2(H-b+1))$ and $2(H-b)/(H-1)$. At $2b$ use
$\binom{2b}b4^{-b}\ge1/(2\sqrt b)$, by induction.
The accumulated ratio is at least $\exp(-1120/3)$ since
$\ln(1-y)\ge-4y/3$ for $0\le y\le1/4$. Using $p\le17\cdot2^{42}w$, the full weight
is at least $2^{-644}/\sqrt p$.

All the words give $X/4<x<X$ since the full offset satisfies
$$
 0<Y_j\le B+3^p2^{-1.9995p}(3/2)^{.20p}<B+1<t/2
$$
and $x=2^h(t-Y_j)/3^j$ with $2^{n-1}<2^h/3^j\le2^n$.
Each word has weight at most $3^e2^{1-n}$.
Distinct words at one depth give distinct starts by determinism.
The starts at different depths are distinct by nonperiodicity of $t$. There
are more than $\sqrt p/2$ choices of $j$. Thus the count
is at least $2^{-646}X/(t3^e)>X/(Dz3^e)$.
They reach $z$ for the first time, since it is below every
earlier state on the seed segment and a prior visit before $t$
would make $t$ periodic. The seed uses at most $\ell+3s$
ordinary steps by $3y+1\le4y$. Finally
$$
 j+s\le n/\nu+s< (n+\ell-2)/\nu,\qquad
 h+j+\ell+3s\le 3n/\nu+\ell+3s<3(n+\ell-2)/\nu,
$$
and $n+\ell-2<\log_2(x/z)$, proving both rates.
