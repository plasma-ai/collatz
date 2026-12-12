---
name: theory/models_computation/tao_power_rate/L13788_zero_trits/_proof
desc: |
  The negative errors from shortening the congruence are
  summable. One escaping orbit would contribute an additional
  positive term at its first crossing of each large scale.
tags: []
sources: []
created: 2026-12-12T07:41:29Z
updated: 2026-12-12T07:41:29Z
---

# theory/models_computation/tao_power_rate/L13788_zero_trits/_proof

[[theory/models_computation/tao_power_rate/L13788_zero_trits/_index|..]]

***

Let $Sx=(3x+1)/2^{g(x)}$ on positive odd integers, with
$g(x)=v_2(3x+1)$, $b(x)=3x/(3x+1)$ and $\theta=\log_2 3$.
Take independent positive gaps of masses $2^{-a}$, their
partial totals $H_i$ and the ternary sum
$$
             Y_m=\sum_{i=1}^m3^{i-1}2^{-H_i}.
$$
Set $H_0=Y_0=0$. Write $p_m$ for the law of $H_m$ and
$C$ for convolution by $p_1$ in the total. Use the measures
$$
 R_m(y,t)=3^m\Pr(Y_m\equiv y\bmod3^m,\ H_m=t),\qquad
 u_m(y,t)=R_m(y,t)/y
$$
at positive integers $y$. Thus $R_m$ is periodic in $y$ with
mean $p_m$ over a full period. We first work on odd sites.
Write $J(y)=\lceil\log_3 y\rceil$ and
$$
 v_m(y,\cdot)=C^{m-j}u_j(y,\cdot),\qquad j=\min(m,J(y)).
$$
This uses only the shorter congruence and completes the total
with independent gaps.

## 1. A uniform bound for the shortfalls

Put $D_m=(v_m-u_m)_+$ pointwise and $l(x)=1+\log_2 x$.
We will show that for every $D>0$,
$$
 \sum_y l(y)^D\sup_{m\ge0}
 \left(\sum_t D_m(y,t)+\sqrt{m+1}\sup_t D_m(y,t)\right)
                        <\infty .                             \tag{1}
$$
The proof on the odd sites uses only the negative errors in
$u_m-v_m$. A positive error can follow a single path through
arbitrarily many steps.

Let $A$ send a mass at $(x,t)$ to $(Sx,t+g(x))$ multiplied
by $b(x)$. Then $u_{i+1}=Au_i$ by conditioning on the first
gap. Indeed $x=(2^a y-1)/3$ is positive odd when integral,
$g(x)=a$ when $y$ is odd and $b(x)/x=3\cdot2^{-a}/y$.
The operators $C,A$ commute. By Section 1 of
[[theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_proof|the proof of L13783]],
for every $L>0$,
$$
 e_i=u_{i+1}-Cu_i,\qquad
 \operatorname{av}_{3^{i+1}}\sum_t |x e_i(x,t)|
                    \ll_L (1+i)^{-L}.                         \tag{2}
$$
Here the average is over residues. The numerator $x e_i(x,t)$
is periodic, and $3^{i+1}$ consecutive odds give one of each
residue.

Put $w=[x=1]e_0$ and
$$
          \eta_i(x,t)=[x>3^i,\ Sx\le3^{i+1}]e_i(x,t).
$$
Expand $u_m-v_m=\sum_{i<m} C^{m-1-i}[J\le i]e_i$.
Since $e_{i+1}=Ae_i$ and $Sx\le2x$, subtracting $A(u_m-v_m)$
from that expansion at $m+1$ gives
$$
       A v_m-v_{m+1}=C^m w+\sum_{i<m}C^{m-1-i}A\eta_i .        \tag{3}
$$
For every $D,L>0$,
$$
             \sum_{i,x,t}(1+i)^L l(x)^D|\eta_i(x,t)|<\infty . \tag{4}
$$
Indeed at fixed gap $a$ the sites satisfy $3^i<x\le2^a3^i$
in a single progression of step $2^{a+1}$. They have distinct
residues modulo $3^{i+1}$. Since also $x\gg2^a$, the absolute
mass at this gap is
$O_B((1+i)^{-B}\min(1,3^i2^{-a}))$ by (2).
Now $l(x)\ll1+i+a$. Split at $a=\theta i$ and take $B$
arbitrarily large.

On $2^k\le x<2^{k+1}$ for sufficiently large $k$, call an odd
$x$ good if the first $k$ shortcut steps have at most $3k/5$
odd departures. Here a shortcut step takes odd $x$ to
$(3x+1)/2$ and even $x$ to $x/2$. All other sites, including
the small ones, are bad. Put
$$
 h(x)=\sup_m\left(\sum_t v_m(x,t)+\sqrt{m+1}\sup_t v_m(x,t)\right).
$$
Then $\sum_{x\ {\rm bad}} l(x)^D h(x)<\infty$ for every $D$.
In fact
$$
 h(x)\ll \frac{\sqrt{1+J(x)}}x\max_{i\le J(x)}\sum_t R_i(x,t)
$$
by separating $m\ge2J(x)$ from smaller $m$ and using
$\|p_n\|_\infty\ll(1+n)^{-1/2}$. This peak bound follows from
$p_n(t)=2^{-t}\binom{t-1}{n-1}$ for $t\ge n\ge1$ by Stirling.
All $k$-bit parities occur exactly once on the shell by
successive lifting, since changing the input by $2^i$ changes
the image after $i$ fixed parities by an odd number.
Thus the binomial tail leaves $O(2^k e^{-k/50})$ bad sites.
For $i\le k/100$ use $\sum_t R_i\le3^i$. For larger $i$
bound the increases in this sum by (2), summing the absolute
errors over the whole shell through depth $J(x)$. All
periods used have length $O(2^k)$, giving any inverse power
of $k$ after division by $x$ and summation over the sites.

Any path from $x$ using only good departures has length
$O(l(x))$ in odd steps and every site $y$ has $l(y)\ll l(x)$.
At a good departure take the block through the last odd
departure among the first $k$ shortcut steps, including all
halvings of its gap. Its final odd value is at most the
shortcut value at time $k$, hence at most
$2\cdot3^{3k/5}+(3/2)^{3k/5}$ by the affine formula.
This uses the fact that placing all odd steps last maximizes
the additive contribution. Thus the log height drops by a
fixed fraction for large $k$. A partial block increases log
height by at most $k$ since $Sz\le2z$. Stop if a bad departure
would occur before the block ends. Summing the lengths over
completed blocks and the last partial block proves both claims.

Let $A_G$ retain only good departures. By positivity and (3),
$$
 D_{m+1}\le A_G D_m+A([{\rm bad}]v_m)+C^m|w|
                      +\sum_{i<m}C^{m-1-i}A|\eta_i|.           \tag{5}
$$
Start at $D_0=0$ and expand (5). After one unrestricted
move from $x$ at most $O(l(x))$ more moves survive under $A_G$.
Each move translates the total, sends to just one site and
has multiplier at most one. For the bad input at time $m$,
after $d$ further moves the ratio of peak factors is at most
$\sqrt{d+2}$. For input $|\eta_i|$, the peak factor at time
$m+1+d$ times the convolution bound is
$$
            O\left(\sqrt{\frac{m+2+d}{m-i}}\right)
                          \ll\sqrt{2+i+d}.
$$
The $|w|$ input stays at 1 and is killed at the next move.
At fixed origin and number of further moves only one insertion
time contributes at any specified final depth. Hence these
uniform estimates apply after taking the supremum in (1).
Sum over the possible numbers of moves. Their number, the
peak factors and the final log weights cost only fixed powers
of $l(x)$ and $1+i$. Now (4) and the bound on the bad sites
prove (1) on the odds.

## 2. Even targets and the mean on the interval

In the last move use $A'$ from odd sites to all sites. Send
$x$ once to each $(3x+1)/2^a$ with $1\le a\le g(x)$, multiplying
by $b(x)$ and adding $a$ to the total. Thus $u_{i+1}=A'u_i$
and $e_{i+1}=A'e_i$ with odd inputs and all positive outputs.
Inversion still gives a unique odd input at each permitted gap.
In (3) use the cutoff $(3x+1)/2^a\le3^{i+1}$ separately on
each edge. For $x\le3^i$ all edges satisfy it. For the sum
in (4) the inputs at fixed $a$ now have step $2^a$ and still
give distinct residues modulo $3^{i+1}$. Thus the same bound
holds with a sum over edges.
Apply
$$
          D_{m+1}\le A'D_m+|A'v_m-v_{m+1}|
$$
with (1) on odd inputs. Each input sends at most $g(x)\ll l(x)$
copies and no output exceeds $2x$. Use (4) and the same peak
estimate on the last term. This proves (1) over all positive
integers.

Put $X=3^r$ and $m=X^2$. On a dyadic interval $(L,2L]$
inside $(0,X]$ with $L\ge\sqrt X/2$ replace $v_m$ by
$C^{m-b}u_b$, $b=\lfloor(\log_3 L)/2\rfloor$. Use either
the sum of absolute values over totals or the supremum over
totals multiplied by $\sqrt m$. In either norm the sum of
errors after multiplying by $y$ is $O_D(Lr^{-D})$.
Indeed telescope for $b\le i<J(y)$ and apply (2) over
periods of length $O(L)$. Each convolution has length
$m-O(\log X)$, giving the required peak bound.

After multiplication by $y$ each full period of the new
measure has mean $p_m$. By positivity the error of the end
pieces is $O(3^b p_m(t))$ at total $t$. Thus both
$$
 \sum_{L<y\le2L}\frac{y v_m(y,2m)}{p_m(2m)}
       \quad\text{and}\quad \sum_{L<y\le2L} y\sum_t v_m(y,t)
$$
equal $L+O_D(Lr^{-D})$, since $p_m(2m)\sim(4\pi m)^{-1/2}$.
Sum these intervals downwards from $X$, discarding at most
$\sqrt X$ in length. In both sums the total loss on replacing
$v_m$ by $u_m$ is $O_D(Xr^{-D})$ by (1).
The endpoints 0 and $X$ have zero $R_m$ since $Y_m$ is a
unit modulo three.

Under $H_m=2m$ the gaps are uniform compositions. Reading
$2m-i_m,i_m-i_{m-1},\ldots,i_2-i_1$ gives a bijection with
the words on the card and $Y_m=4^{-m}P$. Thus the two sums
using $u_m$, extended to all $0<y<X$ and divided by $X$,
are the two tests. The omitted sites have nonnegative mass.
This proves the unconditional lower bounds.

## 3. The excess from an unbounded orbit

Assume a positive odd unit $a$ escapes. Any unbounded orbit
gives such a site by removing powers of two and taking an
odd return. Repetition would force boundedness. There is
a fixed odd $z$ visiting $a$ and a constant $c_z>0$ with
$$
          \sqrt n\,u_n(z,t)\ge c_z
          \qquad(|t-2n|\le4\sqrt n,\ n\text{ sufficiently large}).
                                                                 \tag{6}
$$
To prove this put $R_i^*(z)=\sum_t R_i(z,t)$. For any fixed $b$,
on odd visitors to $a$ in $(L/4,L)$,
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
gives
$$
                   \sum_z R_b^*(z)\ge c_a L
$$
for sufficiently large $L$ depending on $b$, with $c_a>0$
independent of $b$. Indeed sum the lower count over classes
modulo $3^b$ with their nonnegative weights of mean 1.
Replacing $R_b^*$ by $R_{J(z)}^*$ costs $O_B(L(1+b)^{-B})$
by (2) over periods. Choose $b$ large first. On those visitors
the sum of $R_{J(z)}^*(z)/z$ is then at least $c_a/2$.

For fixed $z$, the lower limit of $\sqrt n\,v_n(z,t)$ over
the range in (6) is at least $c_*R_{J(z)}^*(z)/z$ for an
absolute $c_*>0$. Retain finitely many terms of the convolution
and apply Stirling to $p_{n-J(z)}$, then increase the retained
set. By (1) the peak shortfalls summed over these visitors
tend to zero as $L$ grows. Fix $L$ for which they are below
$c_*c_a/4$. At least one visitor satisfies (6).

For $X>2z$ let $y=S^d z$ be the first site above $X/2$.
Then $X/2<y\le3X/4+1/2<X$ for large $X$, and $d\le X$
by distinctness. Put $G_d=\sum_{i<d}g(S^i z)$ and
$B_d=\prod_{i<d}b(S^i z)$. We have
$$
              G_d=\theta d+\log_2(z/y)-\log_2 B_d,\qquad
                        2^{-64}\le B_d\le1 .
$$
The lower bound follows from Section 1 of
[[theory/models_computation/tao_power_rate/L13785_shorter_congruences/_proof|the proof of L13785]].
Its shell argument only needs distinct shortcut states above
1 before the endpoint. Hence $|2d-G_d|\le4\sqrt{m-d}$
eventually. This one path gives
$$
       u_m(y,2m)\ge B_d u_{m-d}(z,2m-G_d)\gg_z m^{-1/2}.
$$
For the test without conditioning, sum (6) over its entire
window at $n=m-d$ and translate by $G_d$. This gives
$\sum_t u_m(y,t)\gg_z1$.

At this site both $\sqrt m\,v_m(y,2m)$ and $\sum_t v_m(y,t)$
are $o(1)$ since $J(y)=O(\log X)$ and $R_j^*(y)\le2^j$.
Indeed a unit residue specifies the parity of the first gap,
of probability at most $2/3$, and a nonunit has zero mass at
positive depth. Conditioning one gap at a time proves the bound.
As $y/X>1/2$, the site therefore adds a positive constant to
each normalized sum of Section 2. The negative errors at all
other sites are $o(1)$ by (1). This proves both strict bounds.
