---
name: theory/models_computation/tao_power_rate/L13785_shorter_congruences/_proof
desc: |
  The congruence allows rational starts. Their denominators
  clear close to the mean time. A cut at that time leaves a
  convolution of first visits with an independent gap law.
tags: []
sources: []
created: 2026-12-12T06:18:00Z
updated: 2026-12-12T06:18:00Z
---

# theory/models_computation/tao_power_rate/L13785_shorter_congruences/_proof

[[theory/models_computation/tao_power_rate/L13785_shorter_congruences/_index|..]]

***

Write $\theta=\log_2 3$, $h=2-\theta$, $c=\tfrac12\ln(4/3)$
and $d=m-j$. We use $\tau,G_j,A_j,p_j$ from the
[[theory/models_computation/tao_power_rate/L13784_balanced_first_visits/_proof|proof of L13784]].
The shortcut map $T$ divides evens by two and takes odd $x$
to $(3x+1)/2$. Use it also on rationals of odd denominator,
with parity taken modulo two.

## 1. An explicit bound along first visits

For a positive odd integer $z$ with $\tau(z)=j$, write
$$
 H=G_j(z),\quad u=2j-H,\quad
 D_z=3^j2^{-H}z=\prod_{a}\frac{3a}{3a+1},
$$
where $a$ runs through the odd departures before arrival.
Then
$$
           2^{-64}\le D_z\le1,\qquad
           \log_2 z=hj-u+\log_2 D_z .                         \tag{1}
$$
We include a bound for the numerical cutoff. The shortcut
states before arrival are distinct. For each $i\ge1$ the
first $i$ parity bits of starts in $[2^i,2^{i+1})$ run once
through all binary words of that length. Indeed lifting the
start by $2^b$ changes its state after $b$ fixed bits by an
odd integer, hence switches the next bit. This argument works
also for a fixed odd denominator $Q$. Lifting the numerator
by $2^b$ changes the state by $3^q/Q$ after $b$ bits with
$q$ ones, again switching parity.

In the shell at most $2^i e^{-i/50}$ starts have more than
$3i/5$ ones in those bits, by the binomial tail bound. Omit
also the last $i$ states of the path. All remaining shell
visits have distinct images after $i$ steps, at most
$$
            2\cdot3^{3i/5}+(3/2)^{3i/5}.
$$
Indeed the additive part of the affine map is maximized by
putting the ones last. The reciprocal sum along the path
before arrival is therefore at most
$$
 \sum_{i\ge1}\left(e^{-i/50}+i2^{-i}
       +2(3^{3/5}/2)^i+((3/2)^{3/5}/2)^i\right)<120.
$$
For example the last two bases are below $0.97$ and $0.64$.
Thus $-\log_2 D_z\le120/(3\ln 2)<64$. This proves (1).

## 2. Cutting a word at the last $j$ ones

For a word of length $b$ with $q$ ones at $i_1<\cdots<i_q$
write $P_b=\sum_{\ell=1}^q3^{q-\ell}2^{i_\ell}$ and
$U_b=2^{-b}P_b$. Its affine map is $x\mapsto 3^q2^{-b}x+U_b$.
For every retained word on the card set
$$
           k=(4^m-P)/3^j,\qquad x=k/3^d .
$$
The word is exactly the itinerary from $x$ to 1. Indeed
$3^m x+P=4^m$ forces the first parity modulo two, then gives
the corresponding equation after one step. Iterate. In $C$ the
cutoff is exactly $k>3^d$, and the weight including $3^j/4^m$
is then $1/k$.

Cut at time $t$ just before odd departure $d+1$. Each odd
departure through the first $d$ removes one power of three
from the displayed denominator, even if it was unreduced.
Hence the state $z$ at the cut is an odd integer. It is
positive, as nonpositive integers stay nonpositive. The
suffix $00$ is exactly the first-visit condition for this
integer path. Indeed the last two states before 1 are
either $4,2$ or $1,2$, and an earlier visit would force
the latter. Thus $\tau(z)=j$ and $t=2m-H=2d+u$.

Conversely every such $z$ with $t\ge d$ admits every prefix of
length $t$ with $d$ ones. For such a prefix
$$
         k=2^t(z-U_t),\qquad D=D_z(1-U_t/z).                    \tag{2}
$$
The integer $k$ gives the prefix parities by the same lifting
argument. Appending the path from $z$ gives exactly one
retained word before any real cutoff. This correspondence
includes any nonpositive $k$ in the bounded test.

Use the comparison sum
$$
 I(m,j)=\sqrt{\pi m}
       \sum_{\tau(z)=j,\ t\ge d}\frac1z\,2^{-t}\binom td ,
                                                                    \tag{3}
$$
over positive odd $z$. This assigns weight $2^{-t}/z$ per
prefix before normalization. For $j=m$ each prefix has only
zeros and every start exceeds one, so $I(m,m)=C(m,m)$.

## 3. Comparing the independent counts

Since $p_i$ is the law of $2i$ minus the sum of $i$ independent
positive gaps with masses $2^{-a}$,
$$
  2^{-t}\binom td=2p_{d+1}(1-u),\qquad
  I(m,j)=\sqrt{4\pi m}\,(p_{d+1}*A_j)(1).
$$
The first identity follows by fixing the sum of $d+1$ gaps
to be $t+1$. By (2), (3) and (6) of the proof of L13784,
$$
 I(m,j)=\sqrt{4\pi m}\sum_{\ell=0}^j
              (p_{m+1-\ell}*d_\ell)(1),\qquad
 \sum_{\ell,v}(1+|v-h\ell|)^b|d_\ell(v)|<\infty
                                                                    \tag{4}
$$
for each $b>0$, with $d_\ell$ the signed measures there.
Also $\sup_j\|A_j\|_1<\infty$. Among terms with $j<\ell\le m$,
those with $v<h\ell/2$ cost $O_b(j^{-b})$ before normalization.
The others require a centered sum of at most $m$ gaps to deviate
by at least $hj/3$ for large $j$. The centered log moment
generating function is $O(s^2)$ near zero. Tilting at a small
constant times $j/m$ bounds this probability by
$\exp(-c_0 j^2/m)$ for some $c_0>0$. Thus for any $A>0$,
$$
           I(m,j)=C(m,m)+O_A(m^{-A})
              \quad(j\ge K_A\sqrt{m\ln m}) .                   \tag{5}
$$
Here and below increase $K_A$ as needed. For arbitrary
$j\to\infty$ the difference is $o(1)$. Indeed for
$j<\ell\le m/2$ use $\sqrt m\max p_{m+1-\ell}=O(1)$
by the negative binomial formula and the summable tail in
(4). For $\ell>m/2$ use the preceding large deviation and
moment estimates with lower cutoff $m/2$.

## 4. Concentration for the rational prefix

For $0\le d\le m$ take $k$ uniform in a shell $[2^K,2^{K+1})$
with $0\le K\le2m$ and $2^{K+1}>3^d$. From $k/3^d$ the time
$t$ just before odd departure $d+1$ is finite since all states
are positive and a positive numerator cannot halve forever.
Except for probability $O_A(m^{-A})$ we have
$$
         |t-2d|\ll_A\sqrt{m\ln m},\qquad
         \log_2(1+U_t)\ll_A(\ln m)^3 .                          \tag{6}
$$

At time $a$ with $q\le d$ odd departures, write $r=d-q$ and
the state as $y/3^r$. Then
$$
               k=2^a y-3^r P_a .
$$
Consequently the probability at each fixed triple $(a,r,y)$
is at most $3^{-r}+2^{-K}\le3\cdot3^{-r}$. This unconditional
bound is valid with any extra restrictions on the past.

Take $D_*=\lceil(\ln m)^3\rceil$, $L=C_0\log_2 m$ with
$C_0$ large depending on $A$. Expose the first $K$ bits.
They are fair by the parity bijection. For fair bits the
expected intercept after $b$ steps is $b/4$, since the
mean multiplier is one and the mean addition is $1/4$.
Discard if at any $b\le K$ the intercept exceeds $2^{L-2}$
or the count differs from $b/2$ by more than $\sqrt{C_0m\ln m}$.
The loss is $O_A(m^{-A-1})$ by the first moment, the binomial
tail and a union bound. If $t<K$ this proves (6) there.
Otherwise at $a=K$ we have $r\ge0$ and
$y/3^r=k/(2^K3^r)+U_K\le2^L$.

At stage $s\ge1$ start with $y/3^r\le2^{sL}$. If $r>D_*$
take $b=\lceil\theta r\rceil$ more bits. For each fixed
$a,r$ each word specifies one class of $y$ modulo $2^b$.
There are at most $1+2^{sL}$ possible numerators per class.
By the triple bound the mass for this $a,r$ and any block
event is at most $12\cdot2^{sL}$ times its fair probability.
Discard a block with intercept above $2^{(s+1)L-1}$ or
with count $n$ satisfying
$$
                    |n-b/2|>2\sqrt{(s+1)Lb}.
$$
This costs $O((m+1)2^{-L})$ per $s,a,r$ by the fair mean
and the binomial tail. For $s\le 1+\lceil\log_4 m\rceil$,
$(s+1)L=o(D_*)$. Since $0<1-\theta/2<1/4$, on retained
blocks $0<r-n\le r/4$ and $3^n2^{-b}<1$ for large $m$.
The next state is at most $2^{(s+1)L}$. Induction justifies
the stage bound and gives $a=O(m)$ throughout. Sum the
cost over the polynomially many triples with $C_0$ large.
The accumulated count deviation is $O_A(\sqrt{m\ln m})$
by summing the convergent series of $\sqrt{(s+1)4^{-s}}$.

When $r\le D_*$ the numerator has $O_A(D_*)$ bits. At positive
remaining exponent $r$ an odd numerator $y$ changes to
$(y+3^{r-1})/2$, and even numerators halve. Thus the numerator
stays bounded by the larger of its initial value at this
stage and $3^{D_*}$. It takes $O_A(D_*^2)$ further steps
through the next odd state after the remaining departures.
The final state bounds $U_t$ from above by positivity. This
proves (6), since $D_*^2=o(\sqrt{m\ln m})$.

## 5. Comparing the weights

First take $j\ge K_A\sqrt{m\ln m}$. In $C$ apply (6) on
the $O(m)$ shells meeting $3^d<k\le4^m/3^j$. The reciprocal
mass on each discarded part is at most its shell probability,
since distinct words give distinct $k$. Increase the power
in (6) to absorb the shells and normalization.

In $I$ the contribution violating the time bound in (6) is
$O_A(m^{-A})$ by the binomial tail in (3), since $t\le2m$
and $\|A_j\|_1$ is bounded. For excessive intercepts drop the
count condition at each $z$ and use the fair mean $t/4$.
This proves the same error for both exclusions in $I$.
It also works in $B$, since by (2) its weight per prefix is
at most $2^{64}$ times that in $I$.

On the remaining pairs (1) gives $\log_2 z\ge hj/2$ for
$K_A$ large. Thus $U_t/z$ is exponentially small in $j$.
Also $2^t z/3^d=(4/3)^m D_z$, so $k>3^d$ by (2).
In $C$ the weight ratio relative to $I$ is $(1-U_t/z)^{-1}$.
In $B$ the ratio is $D_z/\max(D,2^{-64})$, between one and
the same upper bound. This proves (1) of the card by (5).

Finally let $j\to\infty$ with $j\le m/2$. For any $t$ with
$d/t>0.53$ the binomial factor in (3) is exponentially small
in $m$ since $t\ge d\ge m/2$. For the other $t$, conditional
on exactly $d$ ones, $\mathbb E\sqrt{U_t}=O(1)$ uniformly.
Indeed the expected square root of the multiplier of a suffix
of length $b$ is at most
$$
       \left(\frac{1+(\sqrt3-1)d/t}{\sqrt2}\right)^b .
$$
Expand the product and use that the chance of ones at $a$
specified positions is at most $(d/t)^a$. The base is bounded
strictly below one. Each additive contribution to $U_t$ is
at most half the multiplier of the suffix after it. Sum their
square roots to obtain the bound.

The ratio for $B$ differs from one by at most
$O(\sqrt{U_t/z})$, using the fixed cap when $U_t/z>1/2$.
Also $\sqrt m\,2^{-t}\binom td=O(1)$ here. Thus the difference
from (3) tends to zero by boundedness of $\|A_j\|_1$ and
$\min_{\tau(z)=j}z\to\infty$ on nonempty levels, since their
sets of odd starts are disjoint. Together with (4), (5) and
the limit for $C(m,m)$ in L13784 this proves (2) of the
card and the stated equivalence.
